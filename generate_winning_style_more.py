#!/usr/bin/env python3
"""
Generate more MYLARA images using the BEST style (image 5 - bodycon dress)
Focus: Daylight, indoor/night out settings, bodycon style
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

MODEL = "brunneralexandre77-blip/mylara"

# 5 more scenes - Using the WINNING formula from image 5
# Daylight, bodycon/tight outfits, indoor/nightlife settings
WINNING_SCENES = [
    # Based on image 5 (bodycon dress) - BEST performer
    "MYLARA bodycon dress, very tight black dress, curves emphasized, rooftop bar, city skyline view, evening lights, sophisticated sexy, photorealistic, 8k",
    
    # Based on image 2 (lingerie bed) - Good performer, but brighter
    "MYLARA silk robe, morning sunlight through window, bedroom, natural light, sensual but elegant, photorealistic, 8k, daylight",
    
    # Based on image 4 (sports bra) - Good performer
    "MYLARA athletic wear, yoga pants, gym mirror selfie, bright gym lighting, fit body, confident pose, photorealistic, 8k",
    
    # New: Daylight cocktail dress
    "MYLARA cocktail dress, tight red dress, hotel lobby, afternoon light, luxury setting, elegant pose, photorealistic, 8k, daylight",
    
    # New: Daylight lingerie
    "MYLARA lace lingerie, white set, bright bedroom, morning sun, sitting on bed, natural lighting, photorealistic, 8k, daylight"
]

print("="*70)
print("🌟 GENERATING 5 MORE - WINNING STYLE (Image 5 formula)")
print("="*70)
print("Using bodycon dress/daylight style from best performing images")
print("Focus: Daylight, indoor settings, tight outfits")
print("="*70)

model = replicate.models.get(MODEL)
version = model.latest_version

# Create folder
from pathlib import Path
from datetime import datetime
import urllib.request

dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Images/13_Winning_Style_More")
dest_folder.mkdir(parents=True, exist_ok=True)

progress_file = dest_folder / "winning_style_progress.json"
progress = []

for i, scene in enumerate(WINNING_SCENES, 1):
    print(f"\n[{i}/5] {scene[:60]}...")
    
    try:
        output = replicate.run(
            version,
            input={
                "prompt": scene,
                "negative_prompt": "blurry, low quality, distorted, ugly, cartoon, anime, deformed, dark lighting, night",
                "num_inference_steps": 35,
                "guidance_scale": 7.5,
                "aspect_ratio": "2:3",
                "output_format": "png",
                "output_quality": 100
            }
        )
        
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        
        # Download
        filename = f"MYLARA_WIN_{i:02d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = dest_folder / filename
        
        print(f"   Downloading...")
        urllib.request.urlretrieve(url, filepath)
        
        progress.append({
            "success": True,
            "url": url,
            "local_path": str(filepath),
            "prompt": scene
        })
        
        print(f"   ✅ Saved: {filename}")
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)[:60]}")
        progress.append({
            "success": False,
            "error": str(e),
            "prompt": scene
        })
    
    with open(progress_file, 'w') as f:
        json.dump(progress, f, indent=2)
    
    if i < 5:
        print(f"   ⏳ Rate limit wait (12s)...")
        time.sleep(12)

successful = len([i for i in progress if i.get('success')])
print(f"\n" + "="*70)
print("✅ WINNING STYLE BATCH COMPLETE!")
print("="*70)
print(f"Generated: {successful}/5")
print(f"Cost: ~${successful * 0.03:.2f}")
print(f"\n📁 Location: {dest_folder}")

if successful > 0:
    print(f"\n🖼️ Files:")
    for img in progress:
        if img.get('success'):
            print(f"   - {Path(img['local_path']).name}")

print(f"\n💾 Progress: {progress_file}")
