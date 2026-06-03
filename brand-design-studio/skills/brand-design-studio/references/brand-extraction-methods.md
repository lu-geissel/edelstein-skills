# Brand Extraction Methods

This document describes how to extract brand information from various input types.

## Input Types

### 1. PDF Style Guides

**Use script:** `extract_from_pdf.py`

**What to extract:**
- **Colors:** Hex codes, RGB values explicitly mentioned or shown in color swatches
- **Typography:** Font families mentioned in sections about typography, fonts, or type hierarchy
- **Tone/Voice:** Descriptive language about brand personality, communication style
- **Target Audience:** Demographics, psychographics, customer profiles
- **Brand Values:** Mission, vision, core values
- **Logo Guidelines:** Logo variations, spacing, placement rules
- **Full Text:** Complete text content for context and reference

**Extraction approach:**
1. Extract all text from PDF
2. Parse for color codes (hex, RGB)
3. Search for font mentions using pattern matching
4. Identify sections about brand personality, voice, audience
5. Extract images if they contain logos or visual references

**Limitations:**
- Colors embedded in images (not text) require separate image extraction
- Some PDFs may have text as images (OCR may be needed)
- Font files themselves are not extracted, only names

### 2. Websites

**Use script:** `extract_from_website.py`

**What to extract:**
- **Colors:** From inline styles, CSS files, style attributes
- **Typography:** Font families from CSS rules
- **Visual Hierarchy:** How elements are styled and organized
- **Site Metadata:** Title, description for context

**Extraction approach:**
1. Fetch HTML content
2. Parse inline `<style>` tags
3. Follow and parse linked CSS files
4. Extract colors and fonts from all CSS sources
5. Filter out generic system fonts and extreme colors (pure black/white)

**Best practices:**
- Analyze the homepage for primary brand colors
- Check multiple pages if the brand uses color variations
- Look for "About" pages for brand story and values
- Note: This extracts technical implementation, not always the intended brand palette

**Limitations:**
- Only captures what's currently on the website
- May include UI colors that aren't part of brand identity
- Cannot extract fonts that are loaded via web fonts without font files

### 3. Images (Logos, Photos, Assets)

**Use script:** `extract_from_image.py`

**What to extract:**
- **Dominant Colors:** The most frequently occurring colors in the image
- **Color Percentages:** How much of the image each color occupies
- **Visual Reference:** The image itself serves as a style reference

**Extraction approach:**
1. Load and resize image for analysis
2. Count pixel color frequency
3. Filter out pure black, white, and neutral grays
4. Merge similar colors (within threshold)
5. Return top N dominant colors with usage percentages

**Best practices:**
- Use logo files for brand colors
- Use brand photography for visual style reference
- Multiple images can provide more complete palette
- Hero images often contain key brand colors

**Limitations:**
- Only extracts colors, not fonts or other elements
- Background colors may dominate if large areas
- Photos may introduce colors not part of brand palette

### 4. Text Descriptions

**Direct input, no script needed**

**What to extract:**
- Brand personality descriptors
- Color names or preferences
- Font preferences or styles
- Target audience descriptions
- Brand values and positioning

**Extraction approach:**
1. Read the provided text carefully
2. Identify explicit mentions of colors (e.g., "navy blue," "coral")
3. Note style keywords (e.g., "minimalist," "bold," "playful")
4. Extract audience information
5. Identify constraints or requirements

**Best practices:**
- Ask clarifying questions if descriptions are vague
- Confirm color interpretations (e.g., "blue" can mean many shades)
- Note any explicit "do not use" guidelines
- Capture both what to do and what to avoid

## Combining Multiple Sources

For the most comprehensive brand profile, combine multiple input types:

**Recommended combinations:**
- **PDF + Website:** Style guide provides rules, website shows implementation
- **PDF + Images:** Style guide provides context, images provide exact colors
- **Website + Images:** Website colors + logo ensures color accuracy
- **All three:** Most complete brand profile

**Consolidation process:**
1. Extract from each source separately using appropriate scripts
2. Save each extraction to JSON
3. Use `create_brand_profile.py` to merge all sources
4. Review consolidated profile for consistency
5. Resolve conflicts by prioritizing official style guides > logos > websites

## Handling Edge Cases

### Missing Information

**If colors are not specified:**
- Extract from images/website
- Ask user for color preferences
- Offer to create a palette based on industry/mood

**If fonts are not specified:**
- Extract from website
- Ask for style preferences (serif, sans-serif, etc.)
- Suggest fonts based on visual style keywords

**If no input can be extracted:**
- Have a conversation with the user about their brand
- Create a brand profile based on their verbal descriptions
- Offer to search for similar brands for inspiration

### Conflicting Information

**When sources conflict:**
- Prioritize: Official style guide > Logo colors > Website colors
- Ask user which source is authoritative
- Note discrepancies in the brand profile

### Incomplete Extractions

**When extraction is limited:**
- Use what's available and note gaps
- Ask user to fill in missing pieces
- Proceed with partial information if user confirms it's sufficient

## Quality Checks

After extraction, verify:
- [ ] At least 2-3 primary colors identified
- [ ] At least one font family identified
- [ ] Some information about tone/style/audience
- [ ] No obvious errors (e.g., all black colors, no fonts)
- [ ] Extracted data makes sense for the brand

If quality checks fail, try alternate extraction methods or request additional inputs from the user.
