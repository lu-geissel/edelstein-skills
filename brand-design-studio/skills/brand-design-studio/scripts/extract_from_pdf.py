#!/usr/bin/env python3
"""
Extract brand information from PDF style guides.
Extracts colors, fonts, text content, and images from brand guideline PDFs.
"""

import sys
import re
from pathlib import Path

try:
    import pdfplumber
    from PIL import Image
    import json
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--break-system-packages", 
                          "pdfplumber", "pillow"])
    import pdfplumber
    from PIL import Image
    import json


def extract_colors_from_text(text):
    """Extract hex color codes from text."""
    hex_pattern = r'#[0-9A-Fa-f]{6}'
    rgb_pattern = r'RGB?\s*\(?\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*\)?'
    
    colors = []
    
    # Find hex colors
    hex_colors = re.findall(hex_pattern, text)
    colors.extend(hex_colors)
    
    # Find RGB colors and convert to hex
    rgb_matches = re.findall(rgb_pattern, text, re.IGNORECASE)
    for r, g, b in rgb_matches:
        hex_color = f"#{int(r):02x}{int(g):02x}{int(b):02x}"
        colors.append(hex_color)
    
    return list(set(colors))  # Remove duplicates


def extract_fonts_from_text(text):
    """Extract font names from text."""
    # Common patterns for font mentions
    font_patterns = [
        r'(?:font|typeface|typography):\s*([A-Z][A-Za-z\s]+?)(?:\n|,|\.|;)',
        r'([A-Z][A-Za-z\s]+?)\s+(?:font|typeface)',
        r'(?:Headings?|Headers?):\s*([A-Z][A-Za-z\s]+)',
        r'(?:Body|Text):\s*([A-Z][A-Za-z\s]+)',
    ]
    
    fonts = []
    for pattern in font_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        fonts.extend([m.strip() for m in matches])
    
    # Clean up and deduplicate
    fonts = [f for f in fonts if len(f) > 2 and len(f) < 50]
    return list(set(fonts))


def extract_keywords(text):
    """Extract brand-related keywords and descriptions."""
    keywords = {
        'tone': [],
        'voice': [],
        'values': [],
        'audience': []
    }
    
    # Look for sections about tone, voice, values
    sections = {
        'tone': r'(?:tone|style|personality)[:\s]+([^\n.]+)',
        'voice': r'(?:voice|language|communication)[:\s]+([^\n.]+)',
        'values': r'(?:values?|mission|vision)[:\s]+([^\n.]+)',
        'audience': r'(?:audience|target|demographic|customer)[:\s]+([^\n.]+)'
    }
    
    for key, pattern in sections.items():
        matches = re.findall(pattern, text, re.IGNORECASE)
        keywords[key] = [m.strip() for m in matches]
    
    return keywords


def extract_from_pdf(pdf_path, output_json=None):
    """
    Extract brand information from a PDF file.
    
    Args:
        pdf_path: Path to the PDF file
        output_json: Optional path to save JSON output
        
    Returns:
        Dictionary containing extracted brand information
    """
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")
    
    brand_info = {
        'colors': [],
        'fonts': [],
        'keywords': {},
        'full_text': '',
        'images_extracted': 0
    }
    
    print(f"Extracting from PDF: {pdf_path}")
    
    with pdfplumber.open(pdf_path) as pdf:
        all_text = []
        
        for i, page in enumerate(pdf.pages):
            # Extract text
            text = page.extract_text()
            if text:
                all_text.append(text)
                
                # Extract colors from text
                colors = extract_colors_from_text(text)
                brand_info['colors'].extend(colors)
                
                # Extract fonts from text
                fonts = extract_fonts_from_text(text)
                brand_info['fonts'].extend(fonts)
            
            # Count images
            if hasattr(page, 'images'):
                brand_info['images_extracted'] += len(page.images)
        
        brand_info['full_text'] = '\n\n'.join(all_text)
        brand_info['keywords'] = extract_keywords(brand_info['full_text'])
        
        # Deduplicate
        brand_info['colors'] = list(set(brand_info['colors']))
        brand_info['fonts'] = list(set(brand_info['fonts']))
    
    print(f"✓ Extracted {len(brand_info['colors'])} colors")
    print(f"✓ Extracted {len(brand_info['fonts'])} fonts")
    print(f"✓ Found {brand_info['images_extracted']} images")
    print(f"✓ Extracted {len(brand_info['full_text'])} characters of text")
    
    # Save to JSON if requested
    if output_json:
        output_path = Path(output_json)
        with open(output_path, 'w') as f:
            json.dump(brand_info, f, indent=2)
        print(f"✓ Saved to: {output_path}")
    
    return brand_info


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_from_pdf.py <pdf_path> [output.json]")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_json = sys.argv[2] if len(sys.argv) > 2 else None
    
    result = extract_from_pdf(pdf_path, output_json)
    
    if not output_json:
        print("\n--- Extracted Brand Information ---")
        print(json.dumps(result, indent=2))
