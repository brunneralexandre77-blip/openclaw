#!/usr/bin/env python3
"""
Generate 5 MAXIMUM photorealistic MYLARA images
Focus: Remove AI look, make it look like real iPhone photography of a real girl
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

MODEL = "brunneralexandre77-blip/mylara"

# 5 Ultra-Photorealistic prompts - Focus on removing AI look
ULTRA_REAL_SCENES = [
    "iPhone 15 Pro photo of MYLARA at Amalfi Coast beach club, candid moment laughing with friends, slight motion blur, natural skin texture with pores and freckles, imperfect hair blowing in wind, tiny bikini, sunglasses tan lines on nose, background tourists and umbrellas slightly out of focus, golden hour sun glare on lens, authentic vacation snapshot, photorealistic, 8k, shot on iPhone",
    
    "Candid iPhone photo of MYLARA at Miami pool party, mid-conversation turned to camera, surprised expression, natural makeup slightly melted from heat, water droplets on skin, crowded pool background with real people, DJ visible in distance, harsh afternoon sunlight creating sharp shadows, slight grain/noise from phone camera, unposed authentic moment, tiny neon bikini, photorealistic, real life",
    
    "Real photograph of MYLARA walking on Malibu beach, windy day, hair messy and natural, candid side profile, footprints in sand, waves crashing, seagulls flying, other beachgoers in background, natural body imperfections, cellulite visible on thighs, not photoshopped, realistic skin tones, iPhone portrait mode with background blur, authentic California beach day, carefree vibe, photorealistic",
    
    "iPhone selfie of MYLARA in Tulum hotel bathroom mirror, after shower, steam on mirror, towel on head, no makeup natural face, skin redness and blemishes visible, bathroom products on counter, candid unposed expression, window light from side creating natural shadows, realistic bathroom tiles, personal intimate moment, authentic selfie lighting, photorealistic, real girl",
    
    "Candid paparazzi-style photo of MYLARA leaving beach club in Tulum, caught off-guard, carrying beach bag and sandals, wind-blown messy hair, natural walking pose, street photographers in background, real bystanders watching, harsh midday sun, overexposed highlights, authentic candid shot, see-through cover-up over bikini, iPhone zoom quality slightly pixelated, real life moment, photorealistic"
]

print("="*70)
print("📱 GENERATING 5 ULTRA-PHOTOREALISTIC IMAGES")
print("="*70)
print("\nFocus: Removing AI look - making it look like real iPhone photos")
print("\nKey elements:")
print("  ✅ Natural skin (pores, freckles, blemishes)")
print("  ✅ Imperfect hair (wind-blown, messy)")
print("  ✅ Real backgrounds (crowds, tourists, blur)")
print("  ✅ Natural lighting (harsh shadows, glare)")
print("  ✅ Candid moments (motion blur, surprised expressions)")
print("  ✅ iPhone camera artifacts (grain, noise, overexposure)")
print("  ❌ NO perfect AI skin")
print("  ❌ NO sterile backgrounds")
print("  ❌ NO overly posed looks")
print("="*70)

model = replicate.models.get(MODEL)
version = model.latest_version

# Create folder for ultra-realistic images
from pathlib import Path
from datetime import datetime
import urllib.request

dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Images/09_Ultra_Photorealistic")
dest_folder.mkdir(parents=True, exist_ok=True)

progress_file = dest_folder / "ultra_real_progress.json"
progress = []

for i, scene in enumerate(ULTRA_REAL_SCENES, 1):
    print(f"\n[{i}/5] Generating ultra-realistic image...")
    print(f"   Scene: {scene[:60]}...")
    
    try:
        output = replicate.run(
            version,
            input={
                "prompt": scene,
                "negative_prompt": "perfect skin, plastic, doll-like, smooth skin, artificial, digital art, painting, drawing, anime, cartoon, 3D render, CGI, overly perfect, symmetrical, sterile background, studio lighting, professional photoshoot look, model pose",
                "num_inference_steps": 50,  # Very high for quality
                "guidance_scale": 7.0,  # Slightly lower for more natural look
                "aspect_ratio": "2:3",
                "output_format": "png",
                "output_quality": 100
            }
        )
        
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        
        # Download immediately
        filename = f"MYLARA_ULTRA_{i:02d}_{datetime.now().strftime('%Y%m%d')}.png"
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
    
    # Save progress
    with open(progress_file, 'w') as f:
        json.dump(progress, f, indent=2)
    
    if i < 5:
        print(f"   ⏳ Rate limit wait (12s)...")
        time.sleep(12)

successful = len([i for i in progress if i.get('success')])
print(f"\n" + "="*70)
print("✅ ULTRA-PHOTOREALISTIC GENERATION COMPLETE!")
print("="*70)
print(f"Generated: {successful}/5 images")
print(f"Cost: ~${successful * 0.03:.2f}")
print(f"\n📁 Saved to: {dest_folder}")

if successful > 0:
    print(f"\n🖼️ Generated files:")
    for img in progress:
        if img.get('success'):
            print(f"   - {Path(img['local_path']).name}")

print(f"\n💾 Progress: {progress_file}")
