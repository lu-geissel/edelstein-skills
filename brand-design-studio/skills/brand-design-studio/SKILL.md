---
name: brand-design-studio
description: Create on-brand graphic designs for clients by extracting brand guidelines from multiple input types (PDFs, websites, images, text) and applying them to any design output format. Use when users provide brand materials and request designs like social media posts, presentations, marketing materials, car wraps, or any branded content. This skill works universally across clients by treating brand guidelines as session-specific input.
---

# Brand Design Studio

## Overview

This skill enables creation of professional, on-brand graphic designs by:
1. Extracting brand information from various sources (style guide PDFs, websites, images, text descriptions)
2. Creating a unified brand profile with colors, fonts, visual style, and brand personality
3. Applying that brand consistently to any design output format
4. Leveraging existing skills (canvas-design, theme-factory, pptx, etc.) for specific output types

The skill works universally across clients—brand guidelines are provided fresh each session, extracted, and applied to the requested design work.

## Core Workflow

### Phase 1: Brand Extraction

**When the user provides brand materials, extract brand information:**

1. **Identify input type(s):**
   - Style guide PDF
   - Website URL
   - Logo/brand images
   - Text description
   - Multiple sources combined

2. **Run appropriate extraction script(s):**

   **For PDFs:**
   ```bash
   python scripts/extract_from_pdf.py <pdf_path> <output.json>
   ```
   Extracts: colors (hex codes), fonts, tone/voice keywords, target audience, full text content

   **For websites:**
   ```bash
   python scripts/extract_from_website.py <url> <output.json>
   ```
   Extracts: colors from CSS, fonts from CSS, site metadata

   **For images:**
   ```bash
   python scripts/extract_from_image.py <image_path> [num_colors] <output.json>
   ```
   Extracts: dominant colors with percentages, color palette

   **For text descriptions:**
   No script needed—parse manually for colors, fonts, style keywords, audience, personality

3. **Consolidate into brand profile:**
   ```bash
   python scripts/create_brand_profile.py <input1.json> <input2.json> ... -o brand_profile.json
   ```
   Creates unified profile with categorized colors (primary/secondary/accent), font hierarchy, visual style descriptors, tone/voice, target audience

**Important:** For detailed extraction guidance, read `references/brand-extraction-methods.md`

### Phase 2: Design Creation

**Apply the brand profile to the requested output:**

1. **Understand the design request:**
   - What type of design? (social post, presentation, poster, etc.)
   - What is the purpose/message?
   - What format/dimensions are needed?
   - Are there any specific constraints?

2. **Select appropriate approach based on output type:**

   **For artistic/visual designs (posters, social posts, print materials):**
   - Use `canvas-design` skill
   - Translate brand profile into a design philosophy
   - Incorporate brand colors, visual style keywords, personality
   - Create minimal-text, visually-driven design
   - Export as PNG or PDF

   **For presentations:**
   - Use `pptx` skill with `theme-factory` approach
   - Create custom theme from brand profile:
     - Primary/secondary/accent colors for slide elements
     - Font pairings (headline font, body font)
     - Visual style translated to layout approach
   - Apply consistently across all slides

   **For documents/reports:**
   - Use `docx` skill
   - Apply brand fonts and colors to document styling
   - Create templates for headers, body text, callouts
   - Maintain professional formatting

   **For vector graphics (logos, car wraps, scalable designs):**
   - Create SVG programmatically or via canvas-design
   - Use exact brand colors
   - Ensure scalability for various sizes
   - For car wraps: include measurement adaptation guidelines

   **For web/interactive content:**
   - Use `artifacts-builder` skill for complex work
   - Apply brand colors to CSS
   - Use brand fonts (web-safe or import web fonts)
   - Ensure responsive and accessible design

   **For Canva designs:**
   - Use Canva connector tools
   - Upload brand assets with `Canva:upload-asset-from-url`
   - Generate designs with `Canva:generate-design`
   - Apply brand colors and fonts within Canva

3. **Maintain brand consistency:**
   - Reference `references/design-principles.md` for universal brand application principles
   - Apply color hierarchy (primary for dominance, secondary for support, accent for emphasis)
   - Use typography consistently (hierarchy, sizing, weights)
   - Reflect brand personality in visual decisions
   - Ensure professional quality output

4. **Adapt to context while staying on-brand:**
   - Digital vs. print (RGB vs. CMYK, resolution)
   - Large vs. small format (readability, detail level)
   - Professional vs. casual contexts
   - Different platforms (social media specs, print dimensions)

**Important:** For format-specific guidance, read `references/output-guidelines.md`

### Phase 3: Quality Assurance

**Before delivering, verify:**
- Colors match brand profile
- Fonts match brand profile (or suitable alternatives documented)
- Visual style reflects brand personality
- Design is appropriate for intended use
- Technical specs are correct (dimensions, resolution, format)
- Professional execution quality

## Decision Tree

**START: User provides brand materials and requests a design**

1. **Do you have brand information?**
   - No → Extract from provided sources (Phase 1)
   - Yes (from earlier in session) → Proceed to step 2

2. **What is the output type?**
   - Artistic/visual → Use canvas-design with brand-informed philosophy
   - Presentation → Use pptx + custom theme from brand
   - Document → Use docx with brand styling
   - Vector/scalable → Create SVG with exact brand specs
   - Web/interactive → Use artifacts-builder with brand CSS
   - Canva template → Use Canva connector with brand assets
   - Other → Consult output-guidelines.md for approach

3. **Apply brand consistently** (Phase 2)

4. **Quality check** (Phase 3)

5. **Deliver output**

## Key Principles

### Universal Across Clients
- This skill doesn't store client-specific information
- Brand guidelines are provided fresh each session
- Each project starts with extraction or brand description
- Treat every brand as a new case

### Multi-Modal Input Handling
- Accept PDFs, websites, images, or text descriptions
- Combine multiple sources for complete profiles
- Handle incomplete information gracefully
- Ask clarifying questions when information is missing

### Flexible Output
- Adapt to any design format requested
- Use existing skills when appropriate (canvas-design, pptx, docx, etc.)
- Maintain brand consistency across all outputs
- Balance brand guidelines with context-appropriate design

### Brand Consistency
- Colors: Use primary for dominance, secondary for support, accent for highlights
- Typography: Establish clear hierarchy, limit to 2-3 font families
- Personality: Translate brand personality into visual decisions
- Quality: Professional execution regardless of format

### Contextual Adaptation
- Digital vs. print requirements
- Platform-specific specifications
- Audience-appropriate tone
- Medium-specific best practices

## Example Usage Scenarios

**Scenario 1: LinkedIn Banner from Style Guide PDF**
```
User: "I have our brand style guide. Can you create a LinkedIn banner for our company?"
→ Extract from PDF (colors, fonts, personality)
→ Note LinkedIn banner dimensions (1584x396px)
→ Use canvas-design with brand-informed philosophy
→ Apply extracted colors and visual style
→ Create professional banner
→ Export as PNG
```

**Scenario 2: Social Media Series from Website + Logo**
```
User: "Check out our website at example.com and use this logo to create 3 Instagram posts"
→ Extract colors/fonts from website CSS
→ Extract dominant colors from logo image
→ Consolidate into brand profile
→ Create design philosophy incorporating brand elements
→ Use canvas-design for 3 variations (1080x1080px each)
→ Apply consistent brand colors/style across all three
→ Export as PNGs
```

**Scenario 3: Presentation from Text Description**
```
User: "Create a 5-slide pitch deck. Our brand uses navy blue and gold, clean sans-serif fonts, professional tone."
→ Parse text for brand elements (navy blue, gold, sans-serif, professional)
→ Create custom theme with these specifications
→ Use pptx skill to create presentation
→ Apply custom theme consistently
→ Deliver presentation with download link
```

**Scenario 4: Car Wrap Design from Complete Brand Package**
```
User: "I have our style guide PDF and logo files. Design a partial car wrap."
→ Extract from PDF (colors, fonts, guidelines)
→ Extract colors from logo
→ Consolidate brand profile
→ Create vector-based design (SVG)
→ Include measurement adaptation guidelines
→ Note installation considerations
→ Provide scalable design files
```

## Resources

This skill includes:

### scripts/
- `extract_from_pdf.py` - Extract brand information from PDF style guides
- `extract_from_website.py` - Extract colors and fonts from websites
- `extract_from_image.py` - Extract dominant colors from images
- `create_brand_profile.py` - Consolidate multiple extractions into unified brand profile

### references/
- `brand-extraction-methods.md` - Detailed guidance on extracting from each input type
- `design-principles.md` - Universal principles for maintaining brand consistency
- `output-guidelines.md` - Format-specific guidance for various output types

### assets/
Currently empty - this skill doesn't include pre-made templates since it works universally across clients with fresh brand inputs each session.
