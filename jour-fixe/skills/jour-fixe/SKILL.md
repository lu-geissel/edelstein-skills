---
name: jour-fixe
description: >
  Prepare a recurring client or team status meeting — jour fixe, weekly, status
  call — end to end: pull the sources (time tracking, last meeting's deck, task
  board, verbal updates), reconcile what was planned last time against what
  actually happened, draft the slide content in chat, and after explicit
  approval generate the deck in the user's tool of choice (Gamma, Markdown,
  slide text, or a document). Trigger on "Jour Fixe", "JF vorbereiten", "jour
  fixe KW", "weekly vorbereiten", "prepare the status meeting", "status call
  vorbereiten", "wöchentliches Update", or when the user uploads a time sheet and
  last week's deck and wants the presentation built.
---

# Jour Fixe — Recurring Status Meeting

Runs the repeating workflow for a weekly (or biweekly, or monthly) status
meeting. Two phases, one hard gate between them:

1. **Content phase** — pull sources, reconcile, draft the slides in chat.
2. **Output phase** — after explicit approval, generate the deck.

**Never start phase 2 without approval.** Generating a deck from unapproved
content wastes the user's credits and their time re-doing it.

---

## Step 0 — Configuration (first run only)

The skill knows nothing about the user's sources. It reads them from a config
file in the project:

```
<project>/jour-fixe.config.md
```

**If the config exists**, read it and go to Step 1.

**If it does not exist**, do not guess and do not ask for everything at once.
Ask these questions in one message, then write the file:

1. **Who is the meeting for?** Client or team name, who attends, what they care
   about.
2. **Which sources should I pull every time?** For each one: where it lives and
   how to read it. Typical sources:
   - a **time tracking** sheet or file (Google Sheet, Excel, CSV) — used for
     reconciliation only, see the rule in Step 2,
   - the **previous meeting's deck** (PDF, PPTX, link) — the "next period"
     slide is the anchor for the reconciliation,
   - a **task board** (Notion, Jira, Linear, Asana, a markdown file),
   - **verbal updates** the user gives in chat,
   - anything else: analytics exports, campaign dashboards, inbox.
3. **What cadence and what does the cover line look like?** e.g. "KW 31 ·
   Monday's date", "Week of 28 July", "August · Week 2".
4. **Which output?** Gamma deck (needs a theme ID), Markdown outline, plain
   slide text to paste anywhere, or a document. See Step 5.
5. **Anything that must never appear in the deck?** Hours, rates, internal
   names, unreleased topics.

Write the answers into `jour-fixe.config.md`:

```markdown
# Jour Fixe — Config

**Meeting:** <client / team>, <attendees>, <cadence>
**Language:** <de / en>
**Cover format:** <e.g. "KW {nr} · {monday}">

## Sources
| Source | Where | How to read | Note |
|---|---|---|---|
| Time tracking | <URL / path / file ID> | <integration or manual upload> | reconciliation only, never in the deck |
| Last meeting | <folder / the user uploads it> | PDF or PPTX | anchor: the "next period" slide |
| Task board | <URL / database ID> | <integration> | filter: <what counts as relevant> |
| Verbal updates | chat | — | ask if none were given |

## Output
- Mode: <gamma | markdown | slide-text | document>
- Gamma theme ID: <id, if mode = gamma>

## Never in the deck
- <e.g. hours, rates, internal names>
```

Confirm the file with the user before the first run. From then on, the config is
the source of truth — re-read it every run, and update it when the user changes
a source.

---

## Step 1 — Collect the inputs

Pull every source listed in the config. For each one, state in one line what you
got and how current it is.

- **Missing source** → ask for it. Never guess and never silently skip it.
- **Stale source** — the time sheet does not cover this period yet, the task
  board was not touched — → say so plainly and ask, rather than reporting an
  incomplete week as complete.
- **A source you cannot reach** (no integration, no access) → ask the user to
  paste or upload it. Do not fabricate an equivalent.

If the user gave no verbal updates, ask for them. They usually carry the half of
the picture that exists nowhere in writing.

---

## Step 2 — Reconcile: last period vs. this one

**This is the most important step.** Everything before it is collecting;
everything after is formatting. Do it before drafting a single slide.

1. **Read the last meeting's deck**, specifically the "next period: focus and
   priorities" slide. That is the promise being measured.
2. **Evaluate the activity sources** — what was actually worked on: time
   entries since the last meeting, closed and moved tasks, delivered work.
3. **Fold in the verbal updates.**
4. **Reconcile, item by item:**
   - For every planned priority from last time: is there evidence — time booked,
     a task moved, an update given?
   - **No evidence for a planned item → ask. Do not ignore it and do not
     assume.** An unmentioned dropped priority is exactly the thing that blows
     up in the meeting.
   - New topics that were not planned → take them in as their own blocks.
   - Tasks that appear in the board but in neither the hours nor the updates →
     ask about those too.

Ask **all** open questions in a single message, not one at a time.

Wording that works: *"Last time [topic X] was a priority. I have no input on it
this period — is there an update, or should it not be mentioned this time?"*

**The time tracking is for reconciliation only.** It does not go into the deck.
Hours are an internal control instrument; some work is billed separately or
recorded elsewhere, so an hours slide is both incomplete and an invitation to
the wrong discussion. (Unless the config explicitly says the client wants it.)

---

## Step 3 — Derive the topic blocks

The blocks are **not fixed**. They come out of the inputs, every time. One block
per topic that shows up in the activity sources or the updates. A new topic gets
a new block; a finished topic drops out.

Order them by relevance to the audience, not by how much time they consumed.

---

## Step 4 — Draft the slides

Fixed structure:

**Slide 1 — Cover**
- The cadence line from the config (e.g. "KW 31 · 28.07.").
- Title of the meeting.
- Subtitle: the topics of this period, as a short list.

**Slide 2 — Overview**
- Every topic block in 1–2 sentences. Someone who reads only this slide knows
  where the project stands.

**Slides 3–N — One per topic block**
- Structure: *What happened?* → *Next steps / open points.*
- Numbered sub-points (01, 02, 03) when a topic has several strands.
- Status statements are concrete: "unchanged", "waiting on feedback since
  Tuesday", "not reached by phone" — never "ongoing".
- Decision points are named as such: "To clarify:", "Decision pending:".

**Slide N+1 — Next period: focus and priorities**
- Per topic block: what is coming.
- Clear actions with context, not "keep working on it".
- **This slide is the anchor for the next reconciliation.** Write it precisely
  enough that next time you can check it item by item.

**Closing thought**
- One sentence on the critical path of this period. It sits as an aside on the
  outlook slide, not as its own slide.

Tone throughout: factual and direct. No marketing filler, no padding, no
adjectives doing work the facts should do.

---

## Step 5 — Approval (HARD GATE)

Present the complete slide draft in chat. Then **wait** for the user to approve
explicitly ("passt", "ab in Gamma", "go", "generate it"). Work in change
requests and present again. Loop until approved.

**Producing a good draft is not approval.** Only the user's word opens this gate.

---

## Step 6 — Generate the output

Only after approval, in the mode set in the config:

### Mode `gamma`
Use the Gamma integration:

```
themeId:      <from the config>
textMode:     "generate"
imageOptions: { source: "noImages" }
textOptions:  { amount: "medium", language: "<config language>", tone: "professional" }
numCards:     <exactly the number of slides drafted in step 4>
inputText:    <the full approved slide content — do not summarize, do not cut>
```

- `textMode` must be `"generate"`. `"preserve"` does not apply custom themes
  correctly.
- Pass the **complete** approved content. Shortening it here undoes the work of
  phase 1.
- `numCards` must match the drafted slide count exactly, or Gamma invents or
  drops slides.

### Mode `markdown`
Write the deck as a markdown file into the project (one `##` per slide), named
for the period, e.g. `jour-fixe/2026-KW31.md`.

### Mode `slide-text`
Output plain, paste-ready text per slide — title, bullets, notes — for
PowerPoint, Keynote, or Google Slides.

### Mode `document`
Produce a one-page status document instead of slides, same content and order.

Whatever the mode: **archive the approved content** as a file in the project.
Next period's reconciliation needs it, and a deck that only exists in a
generator is not a source.

---

## Red Flags

- Generating the deck before the user approved the content.
- Drafting slides before the reconciliation in Step 2.
- Skipping a planned priority that has no evidence, instead of asking.
- Putting hours into the deck because they were in the time sheet.
- "Ongoing" as a status. It says nothing.
- A "next period" slide so vague that the next reconciliation cannot check it.
- Summarizing the approved content when handing it to the generator.
- Assuming last period's topic blocks are this period's.
