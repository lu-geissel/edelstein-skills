---
name: session-handoff
description: >
  Give a project a file-based memory that survives every context reset. Closes a
  working session by writing what happened, where things stand, and why things
  were decided, so the next session (or the user, weeks later) picks it up
  without re-reading the history. Writes three files: status.md (live state,
  overwritten, max one screen), log.md (append-only history of what was done),
  decisions.md (append-only, only on a real decision, only with the user's
  sign-off). Trigger on "handoff", "Session-Stand festhalten", "wrap up the
  session", "update status.md", "ich mach Feierabend", "close out this session",
  or before /clear, /compact and /resume. Also use when the user asks where a
  project stands and the status file is out of date.
---

# Session Handoff

An AI session forgets everything. This skill is how a project remembers anyway.

You are about to end this working session. Capture the state so the **next**
instance can continue seamlessly — as if it were the user themselves. The
context of this conversation is still alive right now; use it. In an hour it is
gone.

The three files below are the memory. They are plain markdown in the user's own
project, which means they outlive this session, this model, and any tool: no
database, no service, nothing to subscribe to. The next session reads them and
knows what it would otherwise have to be told again — including the decisions it
must not quietly reopen.

You work against the files in the **current project folder**. You write
`status.md`, `log.md`, and — only on a real decision — `decisions.md`. Nothing
else. You never delete and never move anything.

Output language follows the project: write in the language the existing
`status.md` and `log.md` are written in. If there are none, follow the language
of the conversation.

## Why three files and not one

Each file answers a different question, and they never overlap:

| File | Holds | Lifetime |
|---|---|---|
| `status.md` | Where things stand **right now**, and what is next | volatile, overwritten every handoff |
| `log.md` | What was **done** — dated entries, newest first | append-only |
| `decisions.md` | What was **decided, and why** | append-only, only with the user's sign-off |

A line that is finished, a convention, or a rationale does not belong in
`status.md`. That is the whole discipline. Everything else below serves it.

## Step 0 — Locate the project (do not guess)

Check the current working directory for `status.md`.

- **It exists** → work against it, and against `log.md` / `decisions.md` next to it.
- **It does not exist** → say so and ask whether you are in the right folder.
  Do **not** wander into sibling directories and do not invent a location.
- **The user confirms this is the right folder and wants the set created** →
  bootstrap: create `status.md` in the four-section format below and a `log.md`
  with a header. Create `decisions.md` only when there is actually a decision to
  record.

If the project has entry documents (`CLAUDE.md`, `README.md`, a folder map) that
declare their own conventions for these files, **those win over this skill.**

## Step 1 — Go through the session

Summarize for yourself, before writing anything:

- What was worked on or changed — files, content, decisions?
- What is the current focus, the actual state?
- What are the concrete next steps?
- What is open, blocked, or unanswered?

Distinguish honestly between what is **done** and what is **half-done**. A
half-done thing that gets logged as finished is the single most expensive error
this skill can make: the next session will not look at it again.

## Step 2 — Drain into `log.md` first (append-only)

**Before** touching `status.md`: everything in it that is **finished** —
completed items, checked-off work, "background / done" sections — moves into
`log.md` as a dated entry. Plus everything that got finished in this session.

- Newest section first.
- Never modify existing entries.
- If `log.md` does not exist, create it with a short header comment.
- Entries state **what was done**, not what was decided and not what is planned.

**Nothing is lost. It only changes file.** This ordering matters: drain first,
then overwrite. The other way round destroys the very content you were supposed
to preserve.

## Step 3 — Overwrite `status.md` (hard limit)

- **Overwrite it. Do not append.** `status.md` is a dashboard, not a diary.
- **Max ~60 lines, one screen.** If it does not fit, something has to **leave**
  (into `log.md`, or into the file that owns it) — not be compressed into
  shorter wording. Shortening sentences to stay under the limit defeats the
  limit.
- Exactly four sections, in this order:

```markdown
<!-- status.md: live state. VOLATILE — overwrite. Max ~60 lines.
     Finished → log.md. Conventions → README.md / CLAUDE.md. -->
# Status — <Project>

> Last updated: <YYYY-MM-DD>

## Now
- max 3 points: where things actually stand

## Next steps
1. max 5, prioritized, each one concrete enough to start on

## Blockers / open questions
- what is stuck, and on whom or what

## References
- one-liners pointing at the real files, not retelling them
```

**What must never be in `status.md`:**

- Finished items → `log.md`.
- Conventions and "do not run into this again" rules → `README.md` / `CLAUDE.md`
  / the project's learnings file.
- Status tables that a dashboard or cockpit already generates.
- A second "Now" section. There is one present tense.

Detail lives in the file that owns it. `status.md` **points**; it does not retell.

## Step 4 — `decisions.md`, only on a real decision

- Append a dated entry — **what** and, more importantly, **why** — only if a
  real, durable decision was made in this session.
- Append-only. Never touch existing entries.
- **An activity is not a decision.** Editing a file, fixing a bug, or writing a
  draft is work, not a decision. When in doubt: write nothing.
- **Never write to `decisions.md` unseen.** Show the user the exact wording first
  and add it only after they confirm. The user must have read every line that
  lands in this log. (`status.md` and `log.md` you may write directly — this rule
  is `decisions.md`-only.)

## Step 5 — Verify and report

- Read back what you wrote and confirm the writes actually happened.
- **Count the lines of `status.md`** (`wc -l`). Over ~60 → thin it out again.
  Do not wave it through.
- Report in 2–4 lines: what is in `status.md` now, what drained into `log.md`,
  whether a `decisions.md` entry was added (or deliberately not), and close with:
  **"Handoff done — safe to /clear or /resume."**

## Red Flags

- Writing `status.md` before draining the finished items into `log.md`.
- Shortening the wording instead of moving content out, to hit the 60 lines.
- Logging a half-done thing as finished because it is "basically there".
- Adding a `decisions.md` entry the user has not seen.
- Turning one edit from this session into a permanent rule.
- Reporting "done" without reading the files back.
- Guessing the project folder because `status.md` was not where you expected it.

## Rationalizations (and the reality)

| Rationalization | Reality |
|---|---|
| "The session was short, a quick note is enough." | The next instance has zero context. Short session, short handoff — but the same four sections. |
| "This is important, it should stay in `status.md`." | If it is finished, it goes to `log.md`. If it is a rule, it goes to the README. `status.md` holds only the present. |
| "63 lines is close enough." | The limit exists because a dashboard nobody reads is worthless. Move something out. |
| "That was clearly a decision." | Then show the user the wording and let them confirm. |
| "I'll tidy the log later." | Later never comes. Drain first, then overwrite. |
