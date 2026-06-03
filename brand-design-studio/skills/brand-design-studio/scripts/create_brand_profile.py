#!/usr/bin/env python3
"""
Consolidate brand information from multiple sources into a unified brand profile.
This creates a comprehensive brand guide from extracted data.
"""

import sys
import json
from pathlib import Path
from collections import Counter


def merge_colors(color_lists):
    """Merge and deduplicate colors from multiple sources."""
    all_colors = []
    for colors in color_lists:
        if isinstance(colors, list):
            all_colors.extend(colors)
    
    # Deduplicate and return
    return list(set(all_colors))


def merge_fonts(font_lists):
    """Merge and deduplicate fonts from multiple sources."""
    all_fonts = []
    for fonts in font_lists:
        if isinstance(fonts, list):
            all_fonts.extend(fonts)
    
    # Deduplicate and return
    return list(set(all_fonts))


def categorize_colors(colors):
    """Attempt to categorize colors into primary, secondary, accent."""
    if not colors:
        return {'primary': [], 'secondary': [], 'accent': []}
    
    # This is a simple heuristic - take first few as primary, rest as secondary/accent
    categorized = {
        'primary': colors[:3] if len(colors) >= 3 else colors,
        'secondary': colors[3:6] if len(colors) > 3 else [],
        'accent': colors[6:] if len(colors) > 6 else []
    }
    
    return categorized


def extract_visual_style(text_content):
    """Extract visual style descriptors from text."""
    style_keywords = {
        'minimalist': ['minimal', 'minimalist', 'clean', 'simple', 'sparse'],
        'bold': ['bold', 'strong', 'powerful', 'striking', 'dramatic'],
        'elegant': ['elegant', 'sophisticated', 'refined', 'graceful'],
        'modern': ['modern', 'contemporary', 'current', 'fresh'],
        'traditional': ['traditional', 'classic', 'timeless', 'heritage'],
        'playful': ['playful', 'fun', 'energetic', 'vibrant', 'dynamic'],
        'professional': ['professional', 'corporate', 'business', 'formal'],
        'organic': ['organic', 'natural', 'flowing', 'soft', 'warm'],
        'technical': ['technical', 'precise', 'geometric', 'structured']
    }
    
    detected_styles = []
    text_lower = text_content.lower() if text_content else ''
    
    for style, keywords in style_keywords.items():
        if any(keyword in text_lower for keyword in keywords):
            detected_styles.append(style)
    
    return detected_styles


def create_brand_profile(*input_files, output_json=None):
    """
    Create a unified brand profile from multiple extraction sources.
    
    Args:
        *input_files: Paths to JSON files from extraction scripts
        output_json: Path to save the consolidated profile
        
    Returns:
        Dictionary containing the unified brand profile
    """
    brand_data = []
    
    # Load all input files
    for filepath in input_files:
        path = Path(filepath)
        if not path.exists():
            print(f"Warning: File not found: {filepath}")
            continue
        
        with open(path, 'r') as f:
            data = json.load(f)
            brand_data.append(data)
        print(f"✓ Loaded: {path.name}")
    
    if not brand_data:
        print("Error: No valid input files provided")
        return None
    
    # Initialize profile
    profile = {
        'colors': {
            'all': [],
            'categorized': {}
        },
        'fonts': {
            'all': [],
            'primary': None,
            'secondary': None
        },
        'visual_style': [],
        'tone_voice': [],
        'target_audience': [],
        'brand_values': [],
        'guidelines': {},
        'sources': []
    }
    
    # Collect data from all sources
    all_colors = []
    all_fonts = []
    all_text = []
    
    for data in brand_data:
        # Track source
        source_type = 'unknown'
        if 'url' in data:
            source_type = 'website'
            profile['sources'].append({'type': 'website', 'url': data['url']})
        elif 'image_path' in data:
            source_type = 'image'
            profile['sources'].append({'type': 'image', 'path': data['image_path']})
        elif 'full_text' in data:
            source_type = 'pdf'
            profile['sources'].append({'type': 'pdf'})
        
        # Collect colors
        if 'colors' in data:
            if isinstance(data['colors'], list):
                # Handle simple color list (from PDF/website)
                if data['colors'] and isinstance(data['colors'][0], str):
                    all_colors.extend(data['colors'])
                # Handle detailed color info (from image)
                elif data['colors'] and isinstance(data['colors'][0], dict):
                    all_colors.extend([c['hex'] for c in data['colors']])
        
        # Collect fonts
        if 'fonts' in data and isinstance(data['fonts'], list):
            all_fonts.extend(data['fonts'])
        
        # Collect text content
        if 'full_text' in data:
            all_text.append(data['full_text'])
        if 'description' in data:
            all_text.append(data['description'])
        
        # Extract keywords
        if 'keywords' in data:
            keywords = data['keywords']
            if 'tone' in keywords:
                profile['tone_voice'].extend(keywords['tone'])
            if 'voice' in keywords:
                profile['tone_voice'].extend(keywords['voice'])
            if 'audience' in keywords:
                profile['target_audience'].extend(keywords['audience'])
            if 'values' in keywords:
                profile['brand_values'].extend(keywords['values'])
    
    # Consolidate colors
    profile['colors']['all'] = list(set(all_colors))
    profile['colors']['categorized'] = categorize_colors(profile['colors']['all'])
    
    # Consolidate fonts
    profile['fonts']['all'] = list(set(all_fonts))
    if profile['fonts']['all']:
        profile['fonts']['primary'] = profile['fonts']['all'][0]
        if len(profile['fonts']['all']) > 1:
            profile['fonts']['secondary'] = profile['fonts']['all'][1]
    
    # Detect visual style
    combined_text = '\n'.join(all_text)
    profile['visual_style'] = extract_visual_style(combined_text)
    
    # Deduplicate lists
    profile['tone_voice'] = list(set(profile['tone_voice']))
    profile['target_audience'] = list(set(profile['target_audience']))
    profile['brand_values'] = list(set(profile['brand_values']))
    
    print("\n=== Brand Profile Summary ===")
    print(f"Colors: {len(profile['colors']['all'])} total")
    print(f"  - Primary: {len(profile['colors']['categorized']['primary'])}")
    print(f"  - Secondary: {len(profile['colors']['categorized']['secondary'])}")
    print(f"  - Accent: {len(profile['colors']['categorized']['accent'])}")
    print(f"Fonts: {len(profile['fonts']['all'])} total")
    if profile['fonts']['primary']:
        print(f"  - Primary: {profile['fonts']['primary']}")
    if profile['fonts']['secondary']:
        print(f"  - Secondary: {profile['fonts']['secondary']}")
    print(f"Visual Style: {', '.join(profile['visual_style']) if profile['visual_style'] else 'Not detected'}")
    print(f"Sources: {len(profile['sources'])}")
    
    # Save to JSON if requested
    if output_json:
        output_path = Path(output_json)
        with open(output_path, 'w') as f:
            json.dump(profile, f, indent=2)
        print(f"\n✓ Brand profile saved to: {output_path}")
    
    return profile


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python create_brand_profile.py <input1.json> [input2.json ...] [-o output.json]")
        print("\nExample:")
        print("  python create_brand_profile.py pdf_extract.json website_extract.json -o brand_profile.json")
        sys.exit(1)
    
    # Parse arguments
    input_files = []
    output_json = None
    
    i = 1
    while i < len(sys.argv):
        if sys.argv[i] == '-o' and i + 1 < len(sys.argv):
            output_json = sys.argv[i + 1]
            i += 2
        else:
            input_files.append(sys.argv[i])
            i += 1
    
    if not input_files:
        print("Error: No input files provided")
        sys.exit(1)
    
    result = create_brand_profile(*input_files, output_json=output_json)
    
    if result and not output_json:
        print("\n--- Complete Brand Profile ---")
        print(json.dumps(result, indent=2))
