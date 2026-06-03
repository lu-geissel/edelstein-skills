---
name: video-script-writer
description: Comprehensive workflow for creating production-ready animated video scripts (explainer videos and promotional videos). Use this skill when users request help writing video scripts, creating storyboards, or developing content for animated marketing/explainer videos. The skill handles the complete process from briefing analysis through iterative quality checks to final formatted output in a professional template.
---

# Video Script Writer for Animated Marketing Videos

Create production-ready scripts for animated explainer and promotional videos through a systematic workflow with built-in quality assurance.

## Workflow Overview

The workflow consists of 5 phases:
1. **Briefing Analysis** - Extract requirements from client briefing
2. **Framework Selection & First Draft** - Choose optimal narrative framework and create initial script
3. **Iterative Quality Control** (3 passes) - Technical, strategic, and creative refinement
4. **User Approval** - Present final script for review
5. **Template Output** - Generate formatted document using brand template

## Phase 1: Briefing Analysis

Extract and analyze:
- **Video type**: Erklärvideo or Werbevideo
- **Target audience** and pain points
- **Brand voice** and USPs
- **Technical specs**: Duration (seconds), word count limit
- **Story requirements**: Specific narrative requests
- **Must-haves and restrictions**

## Reference Examples (Optional)

High-quality briefing/script pairs are available in `references/examples.json` with 17 examples across industries.

**When to use:**
- Briefing lacks detail or context
- Unfamiliar industry, style, or target audience
- Need inspiration for tone, pacing, or structure
- User requests similar style to past work

**How to use:**
1. Read the file when helpful: `view references/examples.json`
2. Search by tags: `industry`, `business_type`, `video_style`
3. Focus on 1-3 relevant examples (not all 17)
4. Extract patterns: hooks, scene structure, tonality, visual descriptions
5. Adapt creatively - don't copy verbatim

**Example tags in dataset:**
- Industries: Automotive, Government, B2B Services, Healthcare, Tech, Retail
- Styles: Cartoon, Whiteboard, Mixed
- Durations: 30, 60, 90, 120 seconds

Only load when specifically valuable for the current task - avoid unnecessary context bloat.

## Phase 2: Framework Selection & First Draft

### Framework Selection

Choose the optimal narrative framework based on briefing requirements:

- **PAS** (Problem-Agitate-Solution) → Clear pain points exist
- **StoryBrand** → Complex B2B topics requiring structured clarity
- **Hook-Value-CTA** → Short performance videos (<30 sec)
- **AIDA** (Attention-Interest-Desire-Action) → Classic advertising campaigns
- **Before-After-Bridge** → Transformation or comparison stories
- **Golden Circle** (Why-How-What) → Value-driven brand messaging

### Create First Draft

Use the universal prompt located at `assets/universal_prompt.md` to generate the initial script. The prompt includes:
- Role definition and expertise
- Input requirements
- Task structure with framework selection
- Scene format specifications
- Tonality guidelines
- Quality checks

**IMPORTANT**: When the briefing provides limited information about the product/service or industry context, ALWAYS conduct web research to gather:
- Industry-specific terminology and communication patterns
- Competitor messaging approaches
- Target audience preferences and language
- Product/service category best practices

**Research Marking**: When web research is used, clearly mark any script elements informed by research with `[Research-based]` tags in your working notes. In the final script presentation to the user, include a section listing which scenes or claims were informed by web research so the user can verify accuracy.

## Phase 3: Iterative Quality Control

Execute three systematic quality passes:

### Iteration 1: Technical & Structural

Check:
- [ ] Total word count matches briefing exactly
- [ ] No scene exceeds 20 words of voice-over
- [ ] Total duration matches video length requirement
- [ ] Each scene has clear purpose
- [ ] Framework correctly implemented
- [ ] On-screen text strategically placed
- [ ] Scene transitions flow naturally

**Action**: Fix any issues and re-check before proceeding.

### Iteration 2: Strategic & Content

Check:
- [ ] Benefits emphasized over features
- [ ] USPs clearly communicated
- [ ] Target audience pain points addressed
- [ ] Call-to-action compelling and specific
- [ ] Brand tonality consistent throughout
- [ ] Core messages integrated
- [ ] Emotional arc functions (tension → resolution)
- [ ] **Hook test**: First 3 seconds/15 words create scroll-stop moment
- [ ] **Clarity test**: 12-year-old would understand core message
- [ ] **Emotion test**: At least one moment of emotional resonance
- [ ] **Specificity test**: Concrete claims vs. vague statements

**Action**: Revise content and messaging as needed.

### Iteration 3: Creative & Linguistic Excellence

Check:
- [ ] No AI clichés or buzzwords
- [ ] No generic phrases ("kein X, sondern Y")
- [ ] Natural, conversational language
- [ ] No advertising clichés without proof
- [ ] Creative touches present
- [ ] Visual descriptions production-ready
- [ ] Strong hook maintained
- [ ] No unsupported superlatives
- [ ] Active voice where appropriate
- [ ] No filler words (eigentlich, quasi, einfach, halt)

**Action**: Final polish for excellence.

## Phase 4: User Approval

Present the polished script to the user for review. Include:
- Complete script in markdown format
- Framework justification
- Technical summary (length, word count, scene count)
- Any research-based elements clearly identified

Wait for user approval before proceeding to Phase 5.

## Phase 5: Template Output

### Prerequisites

Ensure python-docx is installed:
```bash
pip install --break-system-packages python-docx
```

### Generate Formatted Document

Use the script `scripts/fill_template.py` to generate the final document:

```bash
python3 scripts/fill_template.py <briefing_company_name> [--creator <name>]
```

The script will:
1. Load the template from `assets/template.docx`
2. Extract data from briefing and approved script
3. Fill template tables:
   - **Metadata table**: STIL (from briefing), GEBUCHTE OPTION (from briefing), SPRECHER*IN ("Noch offen"), STIMMUNG (from briefing), WÖRTER (from script), CREATOR (configurable via the `--creator` argument or the `CREATOR` environment variable; defaults to "Creator")
   - **Script table**: Scene-by-scene with Sprechertext and Animation (italic)
4. Maintain original formatting:
   - Helvetica Neue Light, 10pt
   - Purple CI color (#49115b)
   - Logo and disclaimer preserved
5. Save as: `{CompanyName}_IB_v01.docx`

**Important**: Company name must be extracted from the briefing document. Use underscores instead of spaces in the filename.

### Output Location

The final document is saved to `/mnt/user-data/outputs/` for user download.

## Critical Guidelines

### On-screen Text Placement
Place on-screen text in the Animation field as a separate line:
```
Animation description here.

On-screen: "Text to display"
```

### Web Research Protocol
When briefing information is limited:
1. Conduct targeted web research for context
2. Mark research-informed content during drafting
3. Include research disclosure in user presentation
4. Allow user to verify accuracy before template generation

### Quality Standards

**Never compromise on**:
- Exact word count adherence
- Brand voice consistency  
- Scene flow and pacing
- Visual production feasibility
- Emotional engagement

**Always eliminate**:
- Generic AI language patterns
- Unsupported marketing claims
- Passive voice overuse
- Filler words and clichés

## Common Pitfalls to Avoid

1. **Skipping iterations** - Each quality pass catches different issues
2. **Vague visuals** - Every scene must be concretely visualizable
3. **Weak hooks** - First 3 seconds determine viewer retention
4. **Feature dumps** - Always lead with benefits and transformation
5. **Ignoring word limits** - Production timing depends on exact counts
