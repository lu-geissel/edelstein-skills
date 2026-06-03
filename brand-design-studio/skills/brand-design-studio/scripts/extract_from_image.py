#!/usr/bin/env python3
"""
Extract brand colors from images using dominant color analysis.
Useful for logo files, brand images, and visual references.
"""

import sys
import json
from pathlib import Path
from collections import Counter

try:
    from PIL import Image
    import numpy as np
except ImportError:
    print("Installing required packages...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--break-system-packages",
                          "pillow", "numpy"])
    from PIL import Image
    import numpy as np


def rgb_to_hex(rgb):
    """Convert RGB tuple to hex color."""
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def color_distance(c1, c2):
    """Calculate Euclidean distance between two RGB colors."""
    return np.sqrt(sum((a - b) ** 2 for a, b in zip(c1, c2)))


def is_interesting_color(rgb):
    """Filter out pure black, white, and very close shades."""
    r, g, b = rgb
    total = r + g + b
    # Filter out colors too close to black or white
    if total < 30 or total > 735:
        return False
    # Filter out pure grays (where R, G, B are very similar)
    if abs(r - g) < 15 and abs(g - b) < 15 and abs(r - b) < 15:
        return False
    return True


def merge_similar_colors(colors, threshold=30):
    """Merge colors that are very similar to each other."""
    if not colors:
        return []
    
    merged = []
    used = set()
    
    for i, (color, count) in enumerate(colors):
        if i in used:
            continue
            
        similar = [(i, color, count)]
        used.add(i)
        
        for j, (other_color, other_count) in enumerate(colors[i+1:], start=i+1):
            if j in used:
                continue
            if color_distance(color, other_color) < threshold:
                similar.append((j, other_color, other_count))
                used.add(j)
        
        # Average the similar colors weighted by frequency
        total_count = sum(cnt for _, _, cnt in similar)
        avg_color = tuple(
            int(sum(c[idx] * cnt for _, c, cnt in similar) / total_count)
            for idx in range(3)
        )
        
        merged.append((avg_color, total_count))
    
    return sorted(merged, key=lambda x: x[1], reverse=True)


def extract_from_image(image_path, num_colors=10, output_json=None):
    """
    Extract dominant colors from an image.
    
    Args:
        image_path: Path to the image file
        num_colors: Number of colors to extract
        output_json: Optional path to save JSON output
        
    Returns:
        Dictionary containing extracted color information
    """
    image_path = Path(image_path)
    
    if not image_path.exists():
        raise FileNotFoundError(f"Image not found: {image_path}")
    
    print(f"Analyzing image: {image_path}")
    
    # Open and resize image for faster processing
    img = Image.open(image_path)
    img = img.convert('RGB')
    
    # Resize to reasonable size for analysis
    max_size = 400
    if max(img.size) > max_size:
        ratio = max_size / max(img.size)
        new_size = tuple(int(dim * ratio) for dim in img.size)
        img = img.resize(new_size, Image.Resampling.LANCZOS)
    
    # Get all pixels
    pixels = list(img.getdata())
    
    # Count color frequency
    color_counts = Counter(pixels)
    
    # Filter out uninteresting colors
    interesting_colors = [(color, count) for color, count in color_counts.items() 
                          if is_interesting_color(color)]
    
    # Sort by frequency
    interesting_colors.sort(key=lambda x: x[1], reverse=True)
    
    # Merge similar colors
    merged_colors = merge_similar_colors(interesting_colors[:num_colors * 3], threshold=30)
    
    # Take top N colors
    top_colors = merged_colors[:num_colors]
    
    brand_info = {
        'image_path': str(image_path),
        'image_size': img.size,
        'total_pixels': len(pixels),
        'unique_colors': len(color_counts),
        'colors': [
            {
                'hex': rgb_to_hex(color),
                'rgb': color,
                'frequency': count,
                'percentage': round(count / len(pixels) * 100, 2)
            }
            for color, count in top_colors
        ]
    }
    
    print(f"✓ Extracted {len(brand_info['colors'])} dominant colors")
    print(f"✓ Analyzed {brand_info['total_pixels']} pixels")
    print(f"✓ Found {brand_info['unique_colors']} unique colors")
    
    # Print color palette
    print("\nColor Palette:")
    for i, color_info in enumerate(brand_info['colors'][:5], 1):
        print(f"  {i}. {color_info['hex']} ({color_info['percentage']}%)")
    
    # Save to JSON if requested
    if output_json:
        output_path = Path(output_json)
        with open(output_path, 'w') as f:
            json.dump(brand_info, f, indent=2)
        print(f"\n✓ Saved to: {output_path}")
    
    return brand_info


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_from_image.py <image_path> [num_colors] [output.json]")
        sys.exit(1)
    
    image_path = sys.argv[1]
    num_colors = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    output_json = sys.argv[3] if len(sys.argv) > 3 else None
    
    result = extract_from_image(image_path, num_colors, output_json)
    
    if not output_json:
        print("\n--- Extracted Brand Information ---")
        print(json.dumps(result, indent=2))
