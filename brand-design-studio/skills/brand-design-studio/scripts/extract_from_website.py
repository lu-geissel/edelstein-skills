#!/usr/bin/env python3
"""
Extract brand information from websites.
Scrapes CSS, analyzes visual styling, and extracts colors and fonts.
"""

import sys
import re
import json
from pathlib import Path
from urllib.parse import urljoin, urlparse

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--break-system-packages",
                          "requests", "beautifulsoup4"])
    import requests
    from bs4 import BeautifulSoup


def extract_colors_from_css(css_text):
    """Extract color values from CSS."""
    colors = []
    
    # Hex colors
    hex_colors = re.findall(r'#[0-9A-Fa-f]{6}', css_text)
    colors.extend(hex_colors)
    
    # RGB/RGBA colors
    rgb_pattern = r'rgba?\s*\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})'
    rgb_matches = re.findall(rgb_pattern, css_text)
    for r, g, b in rgb_matches:
        hex_color = f"#{int(r):02x}{int(g):02x}{int(b):02x}"
        colors.append(hex_color)
    
    return list(set(colors))


def extract_fonts_from_css(css_text):
    """Extract font families from CSS."""
    font_pattern = r'font-family\s*:\s*([^;}]+)'
    fonts = re.findall(font_pattern, css_text, re.IGNORECASE)
    
    # Clean up font names
    cleaned_fonts = []
    for font in fonts:
        # Remove quotes and split by comma
        font_list = [f.strip().strip('"\'') for f in font.split(',')]
        # Filter out generic families
        generic = {'serif', 'sans-serif', 'monospace', 'cursive', 'fantasy', 'system-ui'}
        font_list = [f for f in font_list if f.lower() not in generic and f]
        cleaned_fonts.extend(font_list)
    
    return list(set(cleaned_fonts))


def extract_from_website(url, output_json=None):
    """
    Extract brand information from a website.
    
    Args:
        url: URL of the website to analyze
        output_json: Optional path to save JSON output
        
    Returns:
        Dictionary containing extracted brand information
    """
    print(f"Fetching website: {url}")
    
    try:
        response = requests.get(url, timeout=10, headers={
            'User-Agent': 'Mozilla/5.0 (compatible; BrandExtractor/1.0)'
        })
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching website: {e}")
        return None
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    brand_info = {
        'url': url,
        'colors': [],
        'fonts': [],
        'title': '',
        'description': '',
        'css_links': []
    }
    
    # Extract title and description
    if soup.title:
        brand_info['title'] = soup.title.string.strip() if soup.title.string else ''
    
    meta_desc = soup.find('meta', attrs={'name': 'description'})
    if meta_desc and meta_desc.get('content'):
        brand_info['description'] = meta_desc['content'].strip()
    
    # Extract inline styles
    inline_styles = []
    for style_tag in soup.find_all('style'):
        if style_tag.string:
            inline_styles.append(style_tag.string)
    
    inline_css = '\n'.join(inline_styles)
    brand_info['colors'].extend(extract_colors_from_css(inline_css))
    brand_info['fonts'].extend(extract_fonts_from_css(inline_css))
    
    # Extract linked CSS files
    for link in soup.find_all('link', rel='stylesheet'):
        css_url = link.get('href')
        if css_url:
            css_url = urljoin(url, css_url)
            brand_info['css_links'].append(css_url)
            
            try:
                css_response = requests.get(css_url, timeout=5)
                css_text = css_response.text
                brand_info['colors'].extend(extract_colors_from_css(css_text))
                brand_info['fonts'].extend(extract_fonts_from_css(css_text))
            except requests.RequestException:
                print(f"  Warning: Could not fetch CSS: {css_url}")
    
    # Extract colors from inline styles
    for element in soup.find_all(style=True):
        style = element['style']
        brand_info['colors'].extend(extract_colors_from_css(style))
        brand_info['fonts'].extend(extract_fonts_from_css(style))
    
    # Deduplicate and clean
    brand_info['colors'] = list(set(brand_info['colors']))
    brand_info['fonts'] = list(set(brand_info['fonts']))
    
    # Filter out very dark/light colors that might be text/background
    def is_interesting_color(hex_color):
        # Convert to RGB
        r = int(hex_color[1:3], 16)
        g = int(hex_color[3:5], 16)
        b = int(hex_color[5:7], 16)
        # Filter out pure black, white, and very close to them
        if (r + g + b) < 30 or (r + g + b) > 735:
            return False
        return True
    
    brand_info['colors'] = [c for c in brand_info['colors'] if is_interesting_color(c)]
    
    print(f"✓ Extracted {len(brand_info['colors'])} colors")
    print(f"✓ Extracted {len(brand_info['fonts'])} fonts")
    print(f"✓ Found {len(brand_info['css_links'])} CSS files")
    
    # Save to JSON if requested
    if output_json:
        output_path = Path(output_json)
        with open(output_path, 'w') as f:
            json.dump(brand_info, f, indent=2)
        print(f"✓ Saved to: {output_path}")
    
    return brand_info


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_from_website.py <url> [output.json]")
        sys.exit(1)
    
    url = sys.argv[1]
    output_json = sys.argv[2] if len(sys.argv) > 2 else None
    
    result = extract_from_website(url, output_json)
    
    if result and not output_json:
        print("\n--- Extracted Brand Information ---")
        print(json.dumps(result, indent=2))
