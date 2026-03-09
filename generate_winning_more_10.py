#!/usr/bin/env python3
"""
Generate 10 more MYLARA images using winning prompts
- Fashion Editorial (best from custom batch)
- Tank Top/Denim (good performer)
- Annie Leibovitz style (good performer)
- Pool/Bikini (tweaked to pass filters)
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate
from pathlib import Path
from datetime import datetime
import urllib.request

print("="*70)
print("🎨 GENERATING 10 MORE WINNING MYLARA IMAGES")
print("="*70)

MODEL = "brunneralexandre77-blip/mylara"

# 10 scenes - Mix of winning formulas
WINNING_SCENES = [
    # Fashion Editorial - THE BEST (4 images)
    "MYLARA, cinematic fashion portrait, wearing elegant silk slip dress, luxury hotel suite, morning light through windows, composed elegance, blending retro glamour with contemporary photography, natural window light, ultra-detailed, high-resolution, fashion editorial style, hyper realistic award winning picture, photorealistic, 8k",
    
    "MYLARA, fashion editorial, wearing designer lingerie, styled bedroom with white linens, soft diffused morning light, intimate atmosphere, high fashion photography, dramatic yet elegant, hyper realistic award winning picture, photorealistic, 8k",
    
    "MYLARA, cinematic portrait, satin robe, luxury bathroom, marble tiles, golden hour light, sophisticated sensuality, fashion magazine style, hyper realistic award winning picture, photorealistic, 8k",
    
    "MYLARA, high fashion editorial, bodycon evening dress, penthouse balcony, city skyline at dusk, glamorous pose, professional lighting, Vogue style, hyper realistic award winning picture, photorealistic, 8k",
    
    # Tank Top/Denim - Good performer (2 images)
    "MYLARA, casual street style, loose white tank top, denim shorts, confident pose, urban background, natural daylight, charismatic look, long blonde hair, hyper realistic award winning picture, photorealistic, 8k",
    
    "MYLARA, summer casual, cropped top, high-waisted jeans, rooftop terrace, sunny day, relaxed pose, youthful energy, hyper realistic award winning picture, photorealistic, 8k",
    
    # Annie Leibovitz style - Good performer (2 images)
    "MYLARA, cinematic portrait, soft natural window light, realistic skin tones, shallow depth of field, film-like grain, elegant composition, centered balanced, subtle sensuality, no vignette, hyper realistic award winning picture, photorealistic, 8k",
    
    "MYLARA, portrait photography, moody atmosphere, natural curves, textured fabrics, dramatic lighting, artistic composition, hyper realistic award winning picture, photorealistic, 8k",
    
    # Pool/Bikini - Tweaked to pass filters (2 images)
    "MYLARA, resort wear, elegant one-piece swimsuit, tropical poolside, palm trees, luxury vacation, confident stance, golden hour lighting, sophisticated beach style, hyper realistic award winning picture, photorealistic, 8k",
    
    "MYLARA, beach fashion, stylish sarong, Mediterranean coast, turquoise water, elegant vacation look, natural pose, sunny day, hyper realistic award winning picture, photorealistic, 8k"
]

model = replicate.models.get(MODEL)
version = model.latest_version

dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Images/16_Winning_Batch_More")
dest_folder.mkdir(parents=True, exist_ok=True)

progress_file = dest_folder / "winning_more_progress.json"
progress = []

for i, scene in enumerate(WINNING_SCENES, 1):
    print(f"\n[{i}/10] Generating...")
    print(f"   {scene[:70]}...")
    
    try:
        output = replicate.run(
            version,
            input={
                "prompt": scene,
                "negative_prompt": "blurry, low quality, distorted, ugly, cartoon, anime, deformed, black vignette, dark lighting",
                "num_inference_steps": 35,
                "guidance_scale": 7.5,
                "aspect_ratio": "2:3",
                "output_format": "png",
                "output_quality": 100
            }
        )
        
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        filename = f"MYLARA_WIN_{i:02d}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = dest_folder / filename
        
        print(f"   Downloading...")
        urllib.request.urlretrieve(url, filepath)
        
        progress.append({
            "success": True,
            "url": url,
            "local_path": str(filepath),
            "prompt": scene[:100]
        })
        
        print(f"   ✅ Saved: {filename}")
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)[:60]}")
        progress.append({
            "success": False,
            "error": str(e),
            "prompt": scene[:100]
        })
    
    with open(progress_file, 'w') as f:
        json.dump(progress, f, indent=2)
    
    if i < 10:
        print(f"   ⏳ Rate limit wait (12s)...")
        time.sleep(12)

successful = len([i for i in progress if i.get('success')])
print(f"\n" + "="*70)
print("✅ WINNING BATCH COMPLETE!")
print("="*70)
print(f"Generated: {successful}/10")
print(f"Cost: ~${successful * 0.03:.2f}")
print(f"\n📁 Location: {dest_folder}")

if successful > 0:
    print(f"\n🖼️ Images:")
    for idx, img in enumerate(progress, 1):
        if img.get('success'):
            print(f"   {idx}. ✅ {Path(img['local_path']).name}")

print(f"\n💾 Progress: {progress_file}")
print(f"\n📊 TOTAL IMAGES READY FOR REVIEW: 50+")
