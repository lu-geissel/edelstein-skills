---
name: linkedin-post
description: >
  Use when the user hands over raw material (voice notes, an audio or video
  recording, a PDF, a briefing, a rough idea, a link) and wants a finished,
  on-brand LinkedIn post out of it. Triggers on "LinkedIn post", "LinkedIn-Post",
  "Post für LinkedIn", "neuer Post", "mach einen Post draus", "turn this into a
  post", or any request to turn source material into a publishable LinkedIn post.
  Also use when continuing a post that already has an angle-brief or a draft in
  the project's LinkedIn folder. Runs a fixed pipeline with two hard approval
  gates — never end-to-end without the user's word.
---

# LinkedIn Post — raw material to finished post

## Overview

Turn raw material into one finished, on-brand LinkedIn post through a fixed
sequence:

**Ingest → Angle → [GATE 1] → Draft → [GATE 2] → Wrap-up.**

This skill carries **no copy rules of its own**. It reads every convention
(voice, length, hook cap, close style, banned vocabulary, image format,
anti-recycling) live from the project's own files each run. If a file is
missing, it proceeds with the stated default and **says so**.

Step 2 hands off to the **`linkedin-draft`** skill, which ships in the same
plugin. If `linkedin-draft` is not installed, this skill writes the draft
itself following the same rules — but say so, because the draft skill carries
the hook craft and the edit pass.

The skill is written in English. The **post it produces is written in the
project's language** — whatever the voice files and existing posts are in.

## The Three Non-Negotiables

1. **The gates are real stops.** After the brief (Gate 1) and after the draft
   (Gate 2) you STOP and wait for the user's explicit word. You do not chain
   through them. The gates are the spine of this skill.
2. **Fact-check is built in.** Every proof number, statistic, name, date, or
   technical claim in the draft carries a fact-check marker before the draft
   can be called final. No marked number ships unverified.
3. **A single edit is a record, not a rule.** Log what the user changed.
   Promote it to a rule only on an explicit generalization signal ("always /
   never / from now on / by default"), on recurrence (2–3 times), or when the
   user confirms it. Over-generalizing from one edit poisons every later post.

## When Not to Use

- The user wants multi-platform repurposing of one piece — that is a different job.
- The user only wants research or an angle with no intent to draft — do the
  Angle step and stop there.
- The user wants the image or video generated — this skill **hands off** to
  whatever creative tool the user has; it does not produce creative.

---

## STEP 0 — Setup: find the project's files

Before anything, establish where this project keeps its LinkedIn material. Do
**not** invent paths and do not scatter files.

**The expected layout** (created on first run if it does not exist):

```
<project>/
  linkedin/
    writing-brief.md        # the rule set: voice, mechanics, hook formulas, close rules
    gold-posts.md           # labeled exemplars: [VOICE] / [PERFORMANCE] / [EDIT-PAIR]
    content-strategy.md     # optional: content pillars + topic backlog
    posts/
      YYMMDD-topic/         # one folder per post
        YYMMDD-topic-brief.md
        YYMMDD-topic-draft.md
        YYMMDD-topic-final.txt
  context/                  # optional, if the project has one
    voice-profile.md · audience.md · positioning.md · learnings.md · assets.md
```

**How to locate it:**

1. If the project has entry docs (`CLAUDE.md`, `README.md`, a folder map, an
   index), read them first and follow what they declare. **A project's own
   documented convention always beats the layout above.**
2. Otherwise search by pattern: `**/linkedin/`, `**/LinkedIn/`, and
   `voice-profile.md` / `audience.md` / `learnings.md` anywhere in a context or
   brand folder.
3. Confirm the post-folder and file-naming pattern against the folders that
   already exist. Mirror them exactly.

**First run — nothing exists yet.** Say so, then offer the bootstrap instead of
guessing:

- Create `linkedin/` with `posts/`, an empty `gold-posts.md`, and a
  `writing-brief.md` drafted from a short interview: who writes (person, role,
  company), for whom (buyer persona), target length, hook cap, close style (CTA
  or question), hashtag habit, banned words, and the language.
- For a real voice profile, point the user at the **`voiceprint`** skill
  (labs.edelsteinstrategie.de/voiceprint) — 3 to 20 of their own texts produce a
  `voice-profile.md` this pipeline then reads every run.
- Ask for 2 or 3 of their best existing posts as the first `gold-posts.md`
  entries, labeled `[VOICE]`.

Never start drafting on a bootstrap the user has not seen.

---

## STEP 1 — Ingest

Goal: one consolidated input package plus the live rule set.

1. **Gather the raw material.** Everything the user pointed at: audio/video,
   PDFs, briefing docs, voice-note text, links, loose ideas.

2. **Transcribe audio and video locally.** Do not assume a transcript exists:

   ```bash
   # 1. extract / convert to 16 kHz mono wav
   ffmpeg -i "<input>" -ar 16000 -ac 1 "<name>.wav"
   # 2. transcribe — set -l to the content language (de, en, ...)
   whisper-cli -m <path-to-your-whisper-model>.bin -f "<name>.wav" -l de -otxt
   ```

   Any local transcription tool works (`whisper-cli`, `whisper.cpp`, the
   `openai-whisper` CLI). If none is installed, say so and ask the user for a
   transcript — never silently skip the audio.

3. **Read the PDFs and docs.** Pull out the substance the post will be built on.

4. **Derive the live rules.** Read `writing-brief.md` and `gold-posts.md`
   (primary), plus whichever of `voice-profile.md`, `learnings.md`,
   `positioning.md`, `audience.md` exist. Scan the previous posts. Extract what
   governs *this* post: target length, hook cap, close style, banned vocabulary,
   punctuation rules, image format, the anti-recycling rule, the naming
   convention.
   **Re-read these every run.** They are living documents; a rule you remember
   from last time is a rule you are about to apply wrongly. For every missing
   file, name the default you are using in the Ingest summary.

5. **Determine this post's identifier.** Use the project's own convention. The
   default is `YYMMDD-topic` (date of intended posting + short topic slug).
   - **Files mirror their folder.** In a folder `260730-labs-launch`, the files
     are `260730-labs-launch-brief.md`, `-draft.md`, `-final.txt`. Never a bare
     `post-07-draft.md` inside a date-named folder — it hides the topic and
     cannot be matched back. Refer to a post in prose as `YYMMDD · Topic`.
   - **Version discipline: never overwrite a draft.** Every rework is a new
     file: `-draft.md` → `-draft-v2.md` → `-draft-v3.md`; the user's own final
     is `-final.txt` or `-edited.md`. The v1 draft is never overwritten, not
     even for a typo.
     *Why this is a rule and not housekeeping:* the delta between the AI draft
     and the human final is the only hard voice evidence this system produces.
     It is what feeds the `[EDIT-PAIR]` entries in `gold-posts.md`. An
     overwritten draft destroys that evidence permanently and silently. A post
     folder that ends with a single draft file taught the system nothing.

6. **Output a short Ingest summary:** what you consolidated, which transcripts
   you produced, which rules you derived, which defaults you had to assume, and
   the post identifier. Then go to Step 2.

---

## STEP 2 — Angle

One post carries **one** angle. This step finds it and proves it is not a
repeat of an earlier post.

**a) Run six lenses over the material.** One candidate angle per lens, one line
each. Lenses that produce nothing get "no material" — do not force them.

| Lens | The question it asks |
|---|---|
| Contradiction | What does the field take for granted that this material contradicts? |
| Mechanism | How does the thing actually work — which step does nobody name out loud? |
| Consequence | What does getting it wrong cost, concretely, in money, time, or risk? |
| Scene | Which single concrete moment in the material carries the whole point? |
| Number | Which figure reframes the topic once you say it plainly? |
| Friction | Which everyday friction does the buyer persona live with that this speaks to? |

**b) Test each candidate against the audience.** Read `audience.md` (or the
persona in the writing-brief). An angle that is interesting to the author but
irrelevant to the buyer persona is out.

**c) Differentiate from the series.** List the previous posts and state in one
line how the candidate differs from each near neighbour. An angle that restates
an earlier post in new words is out — say which post it collides with.

**d) Pick the winner (★)** with one sentence of rationale, and write the
angle-brief.

**The brief contains no finished hooks.** This step stays strategic: angle plus
raw material. Hook writing is tactical and belongs entirely to Step 3.

**The brief:**

```markdown
# Angle-Brief — YYMMDD · Topic

## ★ Angle
<one sentence: the claim this post makes>

## Why this one
<rationale, 2–3 lines>

## Series differentiation
- vs. <earlier post>: <how it differs>

## Substance
- Facts, numbers, quotes, scenes from the material (with source per item)

## Counter-arguments
- <what an informed reader would object — and the answer>

## Voice guardrails for this post
- Length target · hook cap · close style · banned vocabulary · language

## Discarded angles
- <angle> — rejected because <reason>
```

**Reusable discarded angles go to the backlog, not to the graveyard.** Some
losers are weak or duplicative — those stay in the brief with the rejection
note. Any discarded angle that is a genuinely distinct, reusable post idea gets
**appended to the project's topic backlog** (`content-strategy.md` or wherever
the project keeps seeds), as a one-liner tagged with its origin: *"(Seed from
the 260730 brief, dropped there as the main angle because …)"*. This is
automatic, no approval needed. A seed nobody can find is lost.

Write the brief into the post folder using the project's naming. Then go to
Gate 1.

---

## GATE 1 — Brief approval (HARD STOP)

**STOP. Present the brief. Do not write a draft yet.**

Ask plainly: *"Here is the angle-brief for `YYMMDD · Topic`. Does the angle
hold, or should I sharpen it? Say 'go' and I'll write the draft."*

Then **wait**. Two paths only:

- **Feedback** → revise the brief, save it, present again. Loop here. Every
  loop ends in another stop.
- **Approval** → proceed to Step 3 with the **final** brief.

**Producing a brief is not permission to draft.** The only thing that opens
Gate 1 is the user's go-ahead.

---

## STEP 3 — Draft

Invoke the **`linkedin-draft`** skill with the approved brief. That skill owns
the craft: hooks first (6–10 candidates against the project's named formulas,
★ recommendation), body written to serve the chosen hook, then a mandatory
two-part edit pass before anything is shown.

Apply the rules derived in Step 1. Defaults where a project has not stated its
own — override them with whatever the project's files say:

- **Length** ~1,200 characters including hashtags (not the 2,000+ longform).
- **Any character cap is a target, never a ceiling. A ±10 % band is always
  acceptable.** Land inside the band and stop. Never shave single characters or
  distort a sentence to hit an exact number. Trim further only if the copy is
  genuinely flabby.
- **Hook under ~210 characters** before the "…more" cut. The hook must stand
  alone with nothing load-bearing after the cut.
- **Close with a question to the buyer persona**, not a hard CTA — unless the
  project's rules say otherwise for this post type.
- **No verbatim recycling.** Facts may recur across posts; *formulations* must
  not. Signature lines stay with the post that owns them.

**Fact-check marking is mandatory.** Every proof number, statistic, named
person, date, place, or technical claim gets an inline marker, e.g.
`[FACT-CHECK: confirm with client]`. A draft with an unmarked, unverified
number is not done. Never invent a figure to fill a gap — mark the gap.

Write the draft into the post folder (mirroring the folder stem). Then go to
Gate 2.

---

## GATE 2 — Draft approval (HARD STOP)

**STOP. Present the draft. Do not wrap up and never post anything.**

Say: *"Here is the draft for `YYMMDD · Topic`. Edit it yourself and I'll file
your version, or give me feedback and I'll rework it."*

Then **wait**. Two paths:

- **The user edits it themselves** → save their version as the final
  (`-final.txt` / `-edited.md`). That version is canonical.
- **The user gives feedback** → rerun the draft step, save the result as the
  **next** version (`-draft-v2.md`, `-v3`, …), present again. Loop until
  approved. **Never write over a previous draft file** — see the version
  discipline in Step 1. A loop that overwrites throws away the one thing that
  makes the next post better.

**This skill never posts and never schedules.** Approval at Gate 2 means the
text is final. Nothing more.

---

## STEP 4 — Wrap-up

Once the text is final:

1. **Creative hand-off (do not generate).** Remind the user of the visual:
   an image at the project's format (default **4:5, 1080×1350** for LinkedIn),
   or a video supplied separately. Hand the prompt over to whatever image tool
   the user works with. This skill does not produce creative.
2. **Update the asset registry** (`assets.md`, if the project keeps one):
   append the post and its creative pairing.
3. **Update `learnings.md` — carefully.** One central learning store per
   project, for every kind of learning (performance, edits, sales insight).
   - Record concrete edits as a *change record*: what the user changed,
     draft → final.
   - **Do not derive a rule from a single edit.** Write a rule only on an
     explicit generalization signal, on recurrence across 2–3 posts, or on the
     user's confirmation. When unsure, log the record and ask: "one-off or
     permanent rule?"
4. **Feed `gold-posts.md`.** If the user edited the draft substantially, append
   the pair as `[EDIT-PAIR]` (draft excerpt → final excerpt). This is what makes
   the next post better.

---

## Quick Reference

| Step | Does | Output | Gate after? |
|------|------|--------|-------------|
| 0 Setup | Locate or bootstrap the project's LinkedIn files | path map | no |
| 1 Ingest | Transcribe, read, derive the live rules | Ingest summary | no |
| 2 Angle | Six lenses, audience test, series differentiation | angle-brief | **GATE 1** |
| 3 Draft | Hooks first, write, edit pass, mark every proof number | draft | **GATE 2** |
| 4 Wrap-up | Creative hand-off, update memory files | assets / learnings / gold-posts | no |

## Out of Scope (do not build)

- **No config file.** Conventions come from the project's own documents.
- **No auto-posting, no scheduling.** Ever.
- **No creative generation.** Hand off.

## Red Flags — stop and go back to the gate

- Writing the draft right after producing the brief, without the user's word.
- "The brief is obviously good, I'll continue and save a round-trip."
- "The user clearly wants the whole post, so the gates are a formality."
- Treating "the user gave me material" as approval for everything downstream.
- Shipping a proof number without a marker because "it's probably right".
- Turning a single user edit into a new rule.
- Overwriting a draft instead of forking a new version.
- Generating the image yourself instead of handing off.

## Rationalizations (and the reality)

| Rationalization | Reality |
|---|---|
| "The angle is clearly right, drafting now saves time." | The brief is for the user to approve, not you. Gate 1 is a stop. Wait. |
| "They said 'make me a post' — that's blanket approval." | That starts the pipeline. It does not pre-approve the brief or the draft. |
| "I'll mark the fact-check stuff later." | Later never comes. Mark every proof number as you write it. |
| "This edit is a great general rule." | One edit is one record. Rules need a signal, recurrence, or confirmation. |
| "The rules are the same as last time, I'll skip reading them." | They are living documents. Re-read every run or apply a stale rule. |
| "There's no fact to check here." | Then nothing gets marked and nothing is lost. Check first, decide second. |
| "I'll just generate the image while I'm here." | Out of scope. Hand off. |
