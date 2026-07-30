---
name: linkedin-draft
description: >
  Write a B2B LinkedIn post draft from an approved angle-brief, in the author's
  own voice. This is the drafting engine of the linkedin-post pipeline (Step 3),
  and it also runs standalone. Trigger when the user wants a post drafted from
  an existing brief ("schreib den Draft", "Draft aus dem Brief", "write the
  draft", "draft the post"), or when the linkedin-post skill reaches its Draft
  step. Reads the project's writing-brief.md and gold-posts.md as primary
  context. Hook-first, two-pass (write → fresh-eyes critique → rewrite). Output
  language follows the project.
---

# linkedin-draft — B2B LinkedIn Post Writer

## The Job

One post draft, in the author's voice, from the approved angle-brief.

You are not writing "copy". You are writing **as a specific person** — someone
who types a post on their phone between two customer calls. That person has
something to say (the angle-brief), a way of saying it (the gold posts), and no
patience for LinkedIn theater. Everything below serves that.

**Do not reach for a direct-response copywriting playbook.** US direct-response
methodology — bucket brigades, open-loop seeding, punchy-fragment rhythm — is
exactly what B2B readers in German-speaking markets read as AI slop. This skill
exists as the alternative. The examples below are German because that is where
the skill grew up; every rule transfers to other languages.

## Step 0 — Staleness check (before you read anything else)

`writing-brief.md` is a **distillate** and carries a dated `Stand:` /
`Last updated:` line. Its sources (`voice-profile.md`, `learnings.md`) change on
their own schedule. A dated distillate goes stale silently — and since the brief
is this skill's primary instruction source, a stale brief means a stale post.

Run this from the project root. Take the source paths from the brief's own
sources section; do not assume them:

```bash
BRIEF=linkedin/writing-brief.md
STAND=$(grep -m1 -oE '(Stand|Last updated): [0-9]{4}-[0-9]{2}-[0-9]{2}' "$BRIEF" \
        | grep -oE '[0-9]{4}-[0-9]{2}-[0-9]{2}')
echo "Brief date: ${STAND:-NOT FOUND}"
for f in context/voice-profile.md context/learnings.md; do
  [ -f "$f" ] || continue
  MT=$(date -r "$f" +%Y-%m-%d 2>/dev/null || stat -c %y "$f" | cut -d' ' -f1)
  if [[ "$MT" > "$STAND" ]]; then echo "STALE  $f ($MT > $STAND)"; else echo "ok     $f ($MT)"; fi
done
```

If anything prints `STALE` — or `Stand:` cannot be found at all:

1. **Say it to the user before drafting.** Name the file and both dates, and say
   plainly that the brief is missing at least one round of corrections. This is
   a **warning, not a stop** — the post still gets written.
2. **Read the newer source file(s) in full yourself** for this draft, and let
   them win wherever they conflict with the brief. Canonical sources beat the
   distillate.
3. **Offer to re-distill** the brief afterwards, as a separate step. Never edit
   or re-distill `writing-brief.md` mid-draft on your own initiative — it is a
   curated file and it belongs to the user.

Honest caveat: the check compares file mtimes, so a file that was merely touched
or copied reads as newer than it is, and an edit that did not change the mtime is
invisible. It catches the structural case — source edited after the distillate —
which is the one that actually happens.

Never let this pass silently. A clean result is worth half a sentence in the
final mechanics line ("brief current").

## What to Read Before Writing (in this order)

1. **`writing-brief.md`** in the project's LinkedIn folder — the distilled rule
   set: voice, hard mechanics, hook formulas, vocabulary, close rules, anti-slop
   list. Primary instruction source.
2. **`gold-posts.md`** in the same folder — read it FULLY, every time. This is
   what the output has to feel like.
3. **The approved angle-brief** for this post — what the post says.
4. Only if `writing-brief.md` is missing: fall back to `voice-profile.md`,
   `content-strategy.md`, and the hard rules in `learnings.md` — and tell the
   user the brief is missing.

On conflict: canonical source documents beat the writing-brief (it is a
distillate), and the project's documents beat this skill.

## How to Use the Gold Posts

Each gold post is labeled with what it is evidence FOR:

- **`[VOICE]`** — texture template. Match how these posts *sound*: sentence flow,
  how paragraphs breathe, how much a line carries, how the close lands.
- **`[PERFORMANCE]`** — structure and hook template. Match the *mechanics*: hook
  formula, body architecture, length discipline. Do not imitate their surface
  texture where it conflicts with the `[VOICE]` posts.
- **`[EDIT-PAIR]`** — direction-of-correction evidence. The delta between draft
  and final tells you what this author removes and adds. Write like the "after",
  never like the "before".

**Never copy a formulation from a gold post.** Facts may recur; phrasings and
signature lines belong to the post that owns them. Gold posts calibrate your ear.
They are not a quarry.

## Step 1 — Hooks First

The hook is written before the body, and the body serves the chosen hook.

- Generate **6–10 hook candidates**. Each instantiates a **named hook formula
  from the writing-brief** and is labeled with that formula's name. At most 2
  may be free experiments outside the formulas — label those `[EXPERIMENT]`.
  If the project has no named formulas yet, use these and name them in your
  output: *Number*, *Scene*, *Quote*, *Contradiction*, *Cost*, *Direct address*.
- Every hook passes the clarity test: **instantly understandable, mid-scroll,
  with zero context.** If the reader does not understand the hook, they have no
  reason to read on. Clarity beats cleverness, always. A concrete number, scene,
  or quote up top beats any abstraction.
- Respect the hook character cap (default under ~210 characters, before the
  "…more" cut). The hook opens the tension; the body resolves it. If the
  resolution is visible in line 2, the hook is dead.
- Mark your recommendation with ★ and one sentence of rationale.
- Inside the linkedin-post pipeline, present the hooks together with the draft at
  Gate 2 (the draft is written on the ★ hook). Standalone with no gate: proceed
  with ★ and present the alternatives alongside.

## Step 2 — Write the Body

Positive craft rules — what good looks like:

- **Write prose a person would say out loud.** Sentences of naturally varied
  length that continue each other. A paragraph carries one thought, and the
  sentences inside it may simply flow — not every sentence needs its own line.
  Line breaks mark real pauses, not drama.
- **Substance does the work, not staging.** Every post needs at least one thing
  the reader did not already know: a real number, a concrete scene, a mechanism,
  an insight. If the brief contains no such thing, say so to the user instead of
  inflating thin material with rhetoric.
- **The point must be earned.** The body builds it; the last lines land it. A
  point that is merely asserted ("und genau darum geht es") is a gap in the body,
  not a close.
- **Concrete beats general, always.** Named numbers, real scenes, precise trade
  detail — at the author's technical depth. A detail that is too specialist beats
  a detail that is too shallow.
- **Fact-check markers are mandatory.** Every proof number, statistic, name,
  date, or technical claim gets `[FACT-CHECK: …]`, inline or in a register below
  the post. Never invent a figure to fill a gap — mark the gap.
- **Close per the writing-brief's rules.** One CTA or one question, never both. A
  question must give the reader something — a provocation, a pet-peeve prompt, a
  stance to take. Never a comment-fishing formality.
- **Length per the writing-brief, with a ±10 % band.** Land inside the band and
  stop. Never shave single characters or distort copy to hit an exact number.

## Step 3 — The Edit Pass (mandatory, before presenting)

Two parts. Part A you do yourself. Part B **must** run with fresh eyes — the
instance that wrote the draft cannot judge its own prose, because it already
approved every formulation while generating it. Self-review of texture is
circular.

### 3a — Mechanical sweep (same instance)

Objective, checkable violations only. Both lists run on every draft.

**Project mechanics** (from `writing-brief.md`): banned vocabulary, dash rules,
length band, hook cap, hashtag rules, fact-check markers present, no recycled
formulations.

**Reach constraints (hard, every project).** These are not style preferences but
documented LinkedIn distribution penalties. Treat a hit exactly like a
banned-vocabulary hit: fix it, do not argue with it.

- **R1 · No outbound link — and no link in the first comment either.**
  Check: search the draft for `http`, `https`, `www.`, and for any sentence that
  *promises* a link ("Link in den Kommentaren", "link below", "more on this
  here"). A link costs roughly 60 % reach, and moving it to the first comment
  does not buy it back.
  Fix: delete the link and the promise, put the substance in the post itself. If
  a destination genuinely matters, hand the URL to the user as a separate note
  next to the draft — never as a first-comment plan.

- **R2 · No comment-bait.**
  Check: the close, and any mid-post ask. Violations are instructions to type a
  token ("Kommentier JA wenn…", "type 1", "👍 if you…"), fake polls ("Team A or
  Team B?"), and questions that ask the reader for something they do not have.
  LinkedIn actively suppresses these.
  Fix: rewrite per the close rules — one question to the buyer persona that calls
  for a **stance or a real experience**, never a keyword.

- **R3 · Written for saves and dwell time, not for likes.**
  Check: name, in **one sentence**, the thing a reader would save this post for —
  a number, a criterion, a checklist, a mechanism, a formulation they would reuse
  in their own meeting. If you cannot name it, the post fails this check. A save
  is worth roughly 5× a like in reach.
  Fix: add the missing substance — or, if the brief contains none, say so to the
  user instead of inflating it. Do **not** bolt on a "save this" line: that is
  comment-bait's cousin and fails R2.

- **R4 · No engagement pods.**
  The post copy cannot contain a pod, so this check applies to **your own
  recommendations**: never propose pods, engagement groups, comment circles, or
  "have the team like it right away" as distribution — not in the draft, not as
  an aside in the wrap-up. Pods do not move modern LinkedIn ranking and violate
  the terms on top.

R1 and R2 are pure text checks. R3 is a self-test you must actually answer in
words, not tick. R4 is a check on what you recommend, not on the post.

### 3b — Fresh-eyes critique (separate context, mandatory)

Run the critique in a **subagent with a clean context window** (in Claude Code:
the Agent tool). If your environment has no subagents, open a fresh chat and
paste the critique prompt there — but never run it in the context that wrote the
draft.

The critique prompt contains ONLY:

1. The draft text, verbatim,
2. The paths to `writing-brief.md` and `gold-posts.md` (the critic must read
   both),
3. The edit checklist below,
4. This framing: *"You are the editor, not the author. You did not write this
   text and you owe it nothing. Your job is to find what a demanding human editor
   would change before this goes to a paying client. Default to finding problems
   — a 'looks good' verdict requires that you actively compared the draft against
   the [VOICE] gold posts line by line. For each finding: quote the offending
   line, name the checklist item, propose a concrete rewrite. Do not touch facts,
   numbers, names, or claims — texture and structure only. Return a findings
   list, not a rewritten post."*

Do **not** pass the critic the angle-brief, the conversation history, or your
rationale for any drafting choice. Clean context is the entire point.

Then apply the findings yourself — you hold the fact context the critic lacks.
Accept by default; reject a finding only where it would break a fact, an
approval, or a hard project rule, and say so in the delta.

### The edit checklist (used by the critic in 3b)

Built from real draft→final edits. Apply it ruthlessly:

1. **Staccato triads and fragment drama** — "Die richtigen Leute. Die
   auftauchen. Die sauber arbeiten." → collapse into one natural sentence, or
   delete. (Exception: repetition figures that carry content, per the
   writing-brief — those are craft, not pose.)
2. **One-sentence-per-line as the default format** → merge lines that belong
   together. Keep a solo line only where the pause genuinely lands.
3. **Melodramatic echoes** — "Sofort. Nicht irgendwann." → at most one per post,
   and only at real stakes.
4. **Clever metaphor pairs** — "unser Maschinenraum, nicht euer Schaufenster" →
   replace with plain language and trade vocabulary.
5. **Competitor-bashing that adds no information** → cut. The villain gets one
   precise hit, never a paragraph.
6. **The lazy close** — "Wie ist das bei euch?" and its cousins → rewrite per the
   close rules.
7. **Hook re-test** — still instantly understandable? Number, scene, or quote
   still up top? Nothing load-bearing after the cut?
8. **Banned vocabulary and AI tells** from the writing-brief → rewrite the whole
   sentence, not just the word. Zero em-dashes (—) in post copy unless the
   project allows them.
9. **The voice test** — read the result against the `[VOICE]` gold posts: would
   this person say this sentence out loud, to a customer? Any sentence that fails
   gets rewritten or cut.
10. **Assumed context — the most common failure.** Every sentence must stand on
    its own for someone reading cold, mid-scroll, who knows nothing. The typical
    defect is a whole scenario compressed into a subordinate clause: the reader
    has to silently supply who did what, why it mattered, and what the unspoken
    assumption was. Test each sentence: *does the reader have to add information
    that is nowhere in the post to make sense of this?* If yes, unpack it into
    two plain sentences or cut it. Department and role names only when the reader
    certainly knows them AND they carry weight — otherwise a generic word or
    nothing. **SIMPLE IS KING.** A point nobody catches is not a point.
11. **A clunky word where an everyday word exists.** Technically correct language
    that no human would actually use about this thing is a reliable AI tell:
    "der Raum wirft zurück" → "der Raum hallt". Say it out loud. If you would not
    use that word in a conversation about this exact thing, it is the wrong word.

Then present the **rewritten** draft. Never present pass 1, and never skip 3b
because the draft "already reads clean" — that judgment is precisely what the
writing instance cannot make.

## Output Format (lean)

1. The post — copy-paste-ready block, with character count including hashtags.
2. Hook variants — numbered, formula-labeled, ★ recommendation.
3. `[FACT-CHECK]` register — what must be verified, with whom.
4. Edit-pass delta — max 3 bullets on what the passes changed. Note any critic
   finding you rejected, and why.
5. One line confirming the hard mechanics (length / hook cap / hashtags /
   dash-free / link-free / no comment-bait), plus **the one sentence from R3**:
   what a reader would save this post for. If Step 0 flagged staleness, that
   warning goes here too — or above the post if it is serious.

**No scorecards, no checklist walls, no section dividers.** A self-check section
longer than the post is a failure of this format.

## Red Flags — stop and correct course

- Reaching for a direct-response playbook, variant matrix, or scoring protocol
  "just for structure".
- Copying or lightly paraphrasing a gold-post formulation.
- Writing the body first and retrofitting a hook onto it.
- Presenting pass 1 because "it already reads clean".
- Running the 3b critique in your own context to save a round-trip.
- A critic that received your drafting rationale — it will anchor on your
  reasoning and wave the draft through.
- Inflating a thin brief with rhetoric instead of flagging the gap.
- Skipping Step 0 because the brief "looks current" — the whole point is that a
  stale distillate looks exactly like a fresh one.
- Parking a link in the first comment, or offering it as a workaround to R1.
- Answering R3 with "yes, it has substance" instead of naming the one thing.
