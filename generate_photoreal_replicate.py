#!/usr/bin/env python3
"""
Generate 5 photorealistic MYLARA images using Replicate
Focus: Maximum realism, testing different approaches
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

MODEL = "brunneralexandre77-blip/mylara"

# 5 Photorealistic approaches - testing different techniques
PHOTOREAL_SCENES = [
    # Approach 1: iPhone candid with imperfections
    {
        "name": "iPhone_candid",
        "prompt": "MYLARA at beach club, candid iPhone photo, slight motion blur, natural skin texture with pores, messy wind-blown hair, candid laugh, other people in background, sunset lighting with lens flare, photorealistic, 8k, shot on iPhone 15 Pro, unposed moment",
        "negative": "perfect skin, smooth skin, doll-like, artificial, digital art, painting, drawing, anime, 3D render, CGI, symmetrical, sterile background, studio lighting"
    },
    
    # Approach 2: Professional photography with realistic lighting
    {
        "name": "professional_photo",
        "prompt": "professional photography of MYLARA, Canon EOS R5, 85mm lens, f/1.8, natural lighting, golden hour, shallow depth of field, bokeh background, realistic skin tones, detailed skin texture, professional model, fashion photography, photorealistic, 8k",
        "negative": "smooth skin, plastic, artificial, cartoon, anime, painting, drawing, 3D, CGI, low quality, blurry"
    },
    
    # Approach 3: Paparazzi/candid style
    {
        "name": "paparazzi",
        "prompt": "paparazzi photo of MYLARA leaving beach club, caught off guard, candid walking pose, motion blur, grainy photo quality, zoom lens, distant shot, surrounded by people, chaotic background, realistic candid moment, iPhone zoom, photorealistic",
        "negative": "posed, studio, perfect lighting, smooth skin, artificial, painting, drawing, anime, 3D render"
    },
    
    # Approach 4: Vacation snapshot with friends
    {
        "name": "vacation_snap",
        "prompt": "group vacation photo with MYLARA at resort pool, iPhone selfie, friends in frame, candid pose, natural lighting, pool water reflections, background vacationers, fun casual moment, photorealistic, Instagram photo, 8k",
        "negative": "solo, posed, studio, smooth skin, artificial, painting, anime, 3D, CGI"
    },
    
    # Approach 5: Lifestyle/editorial
    {
        "name": "lifestyle_editorial",
        "prompt": "MYLARA lifestyle editorial, natural morning light, bedroom window light, messy bed hair, minimal makeup, raw skin texture, freckles visible, realistic body proportions, documentary style photography, intimate moment, photorealistic, 8k",
        "negative": "perfect skin, smooth skin, doll-like, artificial, glamorous makeup, studio lighting, posed, anime, 3D"
    }
]

print("="*70)
print("📸 GENERATING 5 PHOTOREALISTIC MYLARA IMAGES (REPLICATE)")
print("="*70)
print("\nApproaches:")
for i, scene in enumerate(PHOTOREAL_SCENES, 1):
    print(f"{i}. {scene['name']}: {scene['prompt'][:50]}...")

model = replicate.models.get(MODEL)
version = model.latest_version

# Create folder
from pathlib import Path
from datetime import datetime
import urllib.request

dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Images/11_Replicate_Photoreal")
dest_folder.mkdir(parents=True, exist_ok=True)

progress_file = dest_folder / "photoreal_progress.json"
progress = []

for i, scene in enumerate(PHOTOREAL_SCENES, 1):
    print(f"\n[{i}/5] {scene['name']}")
    print(f"   Prompt: {scene['prompt'][:60]}...")
    
    try:
        output = replicate.run(
            version,
            input={
                "prompt": scene['prompt'],
                "negative_prompt": scene['negative'],
                "num_inference_steps": 50,  # Higher for quality
                "guidance_scale": 7.5,
                "aspect_ratio": "2:3",
                "output_format": "png",
                "output_quality": 100
            }
        )
        
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        
        # Download
        filename = f"MYLARA_{scene['name']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = dest_folder / filename
        
        print(f"   Downloading...")
        urllib.request.urlretrieve(url, filepath)
        
        progress.append({
            "success": True,
            "name": scene['name'],
            "url": url,
            "local_path": str(filepath),
            "prompt": scene['prompt']
        })
        
        print(f"   ✅ Saved: {filename}")
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)[:60]}")
        progress.append({
            "success": False,
            "name": scene['name'],
            "error": str(e),
            "prompt": scene['prompt']
        })
    
    with open(progress_file, 'w') as f:
        json.dump(progress, f, indent=2)
    
    if i < 5:
        print(f"   ⏳ Rate limit wait (12s)...")
        time.sleep(12)

successful = len([i for i in progress if i.get('success')])
print(f"\n" + "="*70)
print("✅ PHOTOREALISTIC BATCH COMPLETE!")
print("="*70)
print(f"Generated: {successful}/5")
print(f"Cost: ~${successful * 0.03:.2f}")
print(f"\n📁 Location: {dest_folder}")

if successful > 0:
    print(f"\n🖼️ Generated files:")
    for img in progress:
        if img.get('success'):
            print(f"   - {img['name']}: {Path(img['local_path']).name}")

print(f"\n💾 Progress: {progress_file}")
