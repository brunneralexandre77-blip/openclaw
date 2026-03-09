#!/usr/bin/env python3
"""
Generate 5 more MYLARA images using ORIGINAL successful filter from this morning
Tweaked slightly for better results
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

MODEL = "brunneralexandre77-blip/mylara"

# 5 scenes - Based on ORIGINAL successful filter from this morning
# Using same style that produced the best 23 images
BEST_SCENES = [
    # Original style from morning batch - proven to work well
    "MYLARA wet hair, tiny bikini, water dripping down body, beach sunset, sensual pose, looking at camera, photorealistic, 8k, professional photography",
    
    "MYLARA lace lingerie, lying on bed, arching back, bedroom eyes, intimate lighting, boudoir photography, photorealistic, 8k",
    
    "MYLARA sheer wet t-shirt, beach waves, see-through, sensual, photorealistic, 8k, golden hour",
    
    "MYLARA sports bra, sweat glistening, post-workout, gym mirror selfie, toned abs, fit physique, photorealistic, 8k",
    
    "MYLARA bodycon dress, very tight, curves emphasized, night out, club lighting, seductive, photorealistic, 8k"
]

print("="*70)
print("🎨 GENERATING 5 IMAGES - ORIGINAL SUCCESSFUL FILTER")
print("="*70)
print("Using the same style that produced the best 23 images this morning")
print("="*70)

model = replicate.models.get(MODEL)
version = model.latest_version

# Create folder
from pathlib import Path
from datetime import datetime
import urllib.request

dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Images/12_Original_Filter_More")
dest_folder.mkdir(parents=True, exist_ok=True)

progress_file = dest_folder / "original_filter_progress.json"
progress = []

for i, scene in enumerate(BEST_SCENES, 1):
    print(f"\n[{i}/5] {scene[:60]}...")
    
    try:
        output = replicate.run(
            version,
            input={
                "prompt": scene,
                "negative_prompt": "blurry, low quality, distorted, ugly, cartoon, anime, deformed",
                "num_inference_steps": 35,  # Same as original
                "guidance_scale": 7.5,
                "aspect_ratio": "2:3",
                "output_format": "png",
                "output_quality": 100
            }
        )
        
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        
        # Download
        filename = f"MYLARA_ORIGINAL_{i:02d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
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
print("✅ ORIGINAL FILTER BATCH COMPLETE!")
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
