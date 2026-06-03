# Output Format Guidelines

This document provides guidance for creating brand-consistent designs across various output formats.

## General Approach

For any output format:
1. Understand the technical requirements (dimensions, resolution, file type)
2. Apply the brand profile appropriately
3. Use existing tools and skills when available
4. Ensure professional quality output

## Output Format Categories

### 1. Image Formats (PNG, JPG, PDF for Static Visuals)

**When to use:**
- Social media graphics
- Posters and prints
- Marketing materials
- Digital advertisements
- Print-ready artwork

**Recommended skill:** `canvas-design`

**Workflow:**
1. Extract/create design philosophy from brand profile
2. Use canvas-design skill to create artistic visual output
3. Apply brand colors, visual style, and personality
4. Create minimal-text, visually-driven design
5. Export as PNG or PDF

**Specifications:**
- **Social Media:** 1080x1080px (Instagram), 1200x628px (Facebook), 1200x675px (LinkedIn)
- **Print:** 300 DPI minimum, CMYK color mode
- **Web:** 72-150 DPI, RGB color mode
- **Posters:** A3 (297x420mm) or larger at 300 DPI

**Best practices:**
- Maintain visual hierarchy with brand colors
- Use high-quality imagery
- Ensure text is readable at intended size
- Include proper margins and safe zones
- Export in appropriate color space for medium

### 2. Presentation Formats (PPTX)

**When to use:**
- Business presentations
- Sales decks
- Pitch decks
- Reports and proposals
- Training materials

**Recommended skill:** `pptx` with `theme-factory`

**Workflow:**
1. Create custom theme from brand profile using theme-factory approach
2. Define color scheme (background, text, accent colors)
3. Set up font pairings (headline font, body font)
4. Create presentation using pptx skill
5. Apply custom theme consistently across all slides

**Specifications:**
- Standard: 16:9 ratio (10" x 5.625")
- Resolution: 1920x1080px recommended
- Fonts: Embedded or system-safe

**Best practices:**
- Consistent header/footer treatment
- Unified color scheme across slides
- Clear visual hierarchy
- Minimal text per slide
- Professional imagery

### 3. Document Formats (DOCX, PDF Reports)

**When to use:**
- Brand guidelines documents
- Marketing collateral
- Reports and white papers
- Proposals and contracts
- Documentation

**Recommended skill:** `docx` for editable docs, `pdf` for final versions

**Workflow:**
1. Set up document styling with brand fonts and colors
2. Create templates for headers, body, and callouts
3. Apply consistent formatting throughout
4. Export to PDF for final distribution

**Specifications:**
- A4 (210x297mm) or Letter (8.5"x11") standard
- 300 DPI for images
- Embedded fonts for PDF

**Best practices:**
- Consistent margins and spacing
- Brand colors for headers and accents
- Professional typography hierarchy
- Include logos in headers/footers
- Maintain readability

### 4. Vector Designs (SVG, Illustrator)

**When to use:**
- Logos and icons
- Scalable graphics
- Car wraps and large format prints
- Signage and environmental graphics
- Illustrations

**Workflow:**
1. Use Python libraries (svgwrite, cairosvg) to create SVG programmatically
2. Or create design and export to SVG from canvas-design
3. For complex work, provide AI/EPS format specs for professional tools

**Specifications:**
- Vector format (SVG, AI, EPS)
- Proper color profiles
- Outlined fonts (no live text)
- Organized layers

**Best practices:**
- Keep file clean and organized
- Use brand colors precisely
- Include bleed for print (typically 3mm)
- Provide variants (full color, single color, reversed)

**Note for car wraps:**
- Include measurement guides
- Account for curves and contours
- Provide installation guidelines
- Create templates adaptable to different car models

### 5. Web/Digital Formats (HTML, React)

**When to use:**
- Landing pages
- Email templates
- Web banners
- Interactive content
- Web applications

**Recommended skill:** `artifacts-builder` for complex interactive work

**Workflow:**
1. Extract brand colors and fonts
2. Create HTML/CSS or React components
3. Apply brand styling consistently
4. Ensure responsive design

**Specifications:**
- Responsive breakpoints (mobile, tablet, desktop)
- Web-safe fonts or web font imports
- RGB color values
- Optimized images (<200KB)

**Best practices:**
- Mobile-first approach
- Accessible color contrast
- Fast loading times
- Consistent interaction patterns
- Brand personality in micro-interactions

### 6. Canva Designs

**When to use:**
- Client wants editable templates
- Social media templates
- Quick marketing materials
- Collaborative design work

**Available tools:** Canva connector for generating and exporting

**Workflow:**
1. Use `Canva:generate-design` to create initial design
2. Or use `Canva:upload-asset-from-url` to upload brand assets
3. Apply brand colors and fonts within Canva
4. Export using `Canva:export-design`

**Best practices:**
- Upload brand fonts if custom
- Set up brand colors in Canva
- Create templates for consistency
- Provide usage guidelines

### 7. Specialized Formats

**Car Wraps & Vehicle Graphics:**
- Vector format essential (SVG or provide for AI/EPS)
- Include measurement adaptation notes
- Account for 3D surface contours
- Provide separate files for different car sections
- Include installation guide

**Packaging:**
- Die-cut templates
- Bleed and safety margins
- Both flat and 3D mockups
- Print specifications (materials, finishing)

**Environmental Graphics:**
- Scalable to large formats
- Consider viewing distance
- Durable material considerations
- Installation specifications

## Format Selection Decision Tree

**Question 1:** Does it need to be editable by the client?
- Yes → PPTX, DOCX, or Canva
- No → Continue

**Question 2:** Is it primarily visual/artistic?
- Yes → PNG/PDF via canvas-design
- No → Continue

**Question 3:** Does it need to scale infinitely?
- Yes → SVG vector format
- No → Continue

**Question 4:** Is it interactive/animated?
- Yes → HTML/React via artifacts-builder
- No → Continue

**Question 5:** Is it print or digital?
- Print → PDF at 300 DPI, CMYK
- Digital → PNG/JPG at 72-150 DPI, RGB

## Quality Checklist

Before delivering any format:

**Technical:**
- [ ] Correct dimensions for intended use
- [ ] Appropriate resolution (DPI)
- [ ] Correct color mode (RGB/CMYK)
- [ ] Proper file format
- [ ] Optimized file size

**Brand Consistency:**
- [ ] Brand colors applied correctly
- [ ] Brand fonts used (or suitable alternatives)
- [ ] Visual style matches brand personality
- [ ] Logo included if appropriate
- [ ] Aligns with brand guidelines

**Professional Quality:**
- [ ] Clean, polished appearance
- [ ] No technical errors or artifacts
- [ ] Proper margins and spacing
- [ ] Readable at intended size
- [ ] Suitable for the context

## Multi-Format Projects

When creating multiple outputs for the same campaign:

**Maintain consistency:**
- Use same color palette across all formats
- Keep typography system consistent
- Align visual style and tone
- Create a cohesive design language

**Adapt appropriately:**
- Adjust layouts for each format's strengths
- Optimize content for each medium
- Consider viewing context (mobile vs. print)
- Scale visual complexity to format size

**Document the system:**
- Provide style guide if creating multiple pieces
- Include color codes and font specifications
- Show approved usage examples
- Note any format-specific considerations
