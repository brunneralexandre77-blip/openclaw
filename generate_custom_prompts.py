#!/usr/bin/env python3
"""
Generate 4 MYLARA images using your custom prompts
Adapted for MYLARA character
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
print("🎨 GENERATING 4 CUSTOM MYLARA IMAGES")
print("="*70)

MODEL = "brunneralexandre77-blip/mylara"

# 4 Custom prompts adapted for MYLARA
CUSTOM_SCENES = [
    {
        "name": "Pool_Bikini_Candid",
        "prompt": "MYLARA, 25 years old, light skin with natural texture, slim-curvy body, long blonde hair damp and loose. Casual phone photo taken by her partner during the day. She is standing at the pool edge wearing a high-cut bikini bottom and a minimal bikini top. She is mid-movement, adjusting the bikini strap, body slightly turned, sunlight creating strong highlights and shadows. Natural posture, youthful but clearly adult sensuality, spontaneous and real. vertical 9:16, photorealistic, 8k, hyper realistic award winning picture",
    },
    {
        "name": "Tank_Top_Denim",
        "prompt": "MYLARA captured in a candid moment confidently looking at the viewer. She has a charismatic appearance. Long blonde hair, She's wearing a very loose white tank top that has a very low plunging neckline, while short denim shorts show off her natural beauty and confident demeanor, slight smile, High dynamic range, vivid, rich details, clear shadows and highlights, realistic, intense, enhanced contrast, extremely intricate details. realistic. The image is rendered in an incredibly detailed, ultra-high-resolution cinematic style. Filmed in 8K UHD with HDR color depth, sharp focus, and superb lighting. The artwork features highly detailed textures and exquisite facial features. Digital painting style with rich colors and dramatic yet elegant composition. Masterpiece quality, best quality, ultra-realistic, hyper realistic award winning picture",
    },
    {
        "name": "Annie_Leibovitz_Style",
        "prompt": "MYLARA, cinematic portrait photograph with soft natural lighting, realistic colors, and a slightly moody atmosphere. Shallow depth of field with a blurred background, subtle film-like grain, and a focus on texture and details in fabric and skin. Composition centered and balanced, with an elegant yet subtly provocative allure that emphasizes sensuality without being explicit. Natural curves. Inspired by the portrait style of Annie Leibovitz. No black vignetting on the image. hyper realistic award winning picture, photorealistic, 8k",
    },
    {
        "name": "Fashion_Editorial_Bedroom",
        "prompt": "MYLARA, cinematic fashion portrait, wearing elegant silk nightwear. The subject is posed with composed elegance, photographed in a styled bedroom featuring luxury white linens and soft morning light. The atmosphere is intimate, blending retro glamour with contemporary photography aesthetics. Natural window light, and carefully staged composition. Ultra-detailed, high-resolution, fashion editorial style. hyper realistic award winning picture, photorealistic, 8k",
    }
]

model = replicate.models.get(MODEL)
version = model.latest_version

dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Images/15_Custom_Prompts")
dest_folder.mkdir(parents=True, exist_ok=True)

progress_file = dest_folder / "custom_prompts_progress.json"
progress = []

for i, scene in enumerate(CUSTOM_SCENES, 1):
    print(f"\n[{i}/4] {scene['name']}")
    print(f"   Prompt: {scene['prompt'][:60]}...")
    
    try:
        output = replicate.run(
            version,
            input={
                "prompt": scene['prompt'],
                "negative_prompt": "blurry, low quality, distorted, ugly, cartoon, anime, deformed, black vignette",
                "num_inference_steps": 35,
                "guidance_scale": 7.5,
                "aspect_ratio": "2:3",
                "output_format": "png",
                "output_quality": 100
            }
        )
        
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        filename = f"MYLARA_CUSTOM_{i:02d}_{scene['name']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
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
    
    if i < 4:
        print(f"   ⏳ Rate limit wait (12s)...")
        time.sleep(12)

successful = len([i for i in progress if i.get('success')])
print(f"\n" + "="*70)
print("✅ CUSTOM PROMPTS BATCH COMPLETE!")
print("="*70)
print(f"Generated: {successful}/4")
print(f"Cost: ~${successful * 0.03:.2f}")
print(f"\n📁 Location: {dest_folder}")

if successful > 0:
    print(f"\n🖼️ Images:")
    for img in progress:
        if img.get('success'):
            print(f"   ✅ {img['name']}: {Path(img['local_path']).name}")

print(f"\n💾 Progress: {progress_file}")
