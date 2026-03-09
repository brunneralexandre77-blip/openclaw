#!/usr/bin/env python3
"""
Complete to 50 images - Generate remaining 28 images
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

MODEL = "brunneralexandre77-blip/mylara"

# Best 28 scenes for sexy-but-classy content
SCENES = [
    "MYLARA at tropical beach, sunset, elegant bikini, confident pose, golden hour lighting, photorealistic, 8k",
    "MYLARA luxury poolside, designer swimsuit, sunglasses, relaxed pose, high-end resort, glamorous, photorealistic",
    "MYLARA on yacht deck, nautical fashion, elegant dress, ocean view, sophisticated, golden hour, photorealistic",
    "MYLARA beach sunset, flowing sheer cover-up, silhouette, romantic lighting, sensual but tasteful, photorealistic",
    "MYLARA tropical villa, palm trees, elegant resort wear, confident stance, luxury lifestyle, photorealistic",
    "MYLARA infinity pool, chic one-piece swimsuit, mountain backdrop, serene, high fashion, photorealistic",
    "MYLARA beach club, stylish sarong, cocktail in hand, socialite vibe, glamorous, photorealistic",
    "MYLARA private beach, elegant beachwear, sunset glow, sophisticated, photorealistic portrait",
    "MYLARA pool at night, elegant evening dress, city lights, romantic atmosphere, classy, photorealistic",
    "MYLARA Mediterranean coast, white bikini, blue water, confident pose, travel influencer style, photorealistic",
    "MYLARA luxury gym, sports bra and leggings, toned physique, confident pose, dramatic lighting, fit and healthy, photorealistic",
    "MYLARA yoga studio, elegant athletic wear, flexible pose, peaceful, strong and graceful, photorealistic",
    "MYLARA pilates class, form-fitting activewear, strong pose, studio lighting, athletic beauty, photorealistic",
    "MYLARA outdoor running, sleek sportswear, morning light, determined, healthy lifestyle, photorealistic",
    "MYLARA tennis court, elegant tennis outfit, active pose, competitive, sporty chic, photorealistic",
    "MYLARA dance studio, leotard, graceful pose, artistic lighting, elegant movement, photorealistic",
    "MYLARA rooftop bar, cocktail dress, city skyline, evening glamour, sophisticated nightlife, photorealistic",
    "MYLARA exclusive nightclub, elegant party dress, confident pose, nightlife elite, glamorous, photorealistic",
    "MYLARA fine dining restaurant, elegant evening gown, candlelit, romantic atmosphere, high society, photorealistic",
    "MYLARA gala event, designer gown, red carpet, sophisticated, celebrity style, photorealistic",
    "MYLARA fashion photoshoot, high fashion lingerie-inspired dress, studio lighting, editorial, artistic, photorealistic",
    "MYLARA lingerie collection, elegant bodysuit, boudoir style, soft lighting, intimate but tasteful, photorealistic",
    "MYLARA bikini photoshoot, designer swimwear, professional lighting, model pose, fashion editorial, photorealistic",
    "MYLARA street style, fitted dress, confident walk, urban fashion, chic and sexy, photorealistic",
    "MYLARA bodycon dress, night out, city lights, figure-hugging, confident and stylish, photorealistic",
    "MYLARA silk slip dress, bedroom aesthetic, soft morning light, sensual elegance, intimate, photorealistic",
    "MYLARA sheer elegance, tasteful transparency, high fashion, artistic, sophisticated, photorealistic",
    "MYLARA leather and lace, edgy but classy, fashion forward, confident attitude, photorealistic"
]

def generate_image(prompt, version):
    try:
        output = replicate.run(
            version,
            input={
                "prompt": prompt,
                "negative_prompt": "blurry, low quality, distorted, ugly, cartoon, anime, deformed, painting, drawing, artificial, plastic skin",
                "num_inference_steps": 35,
                "guidance_scale": 7.5,
                "aspect_ratio": "2:3",
                "output_format": "png",
                "output_quality": 100
            }
        )
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        return {"success": True, "url": url, "prompt": prompt}
    except Exception as e:
        return {"success": False, "error": str(e), "prompt": prompt}

print("="*70)
print("🎨 GENERATING REMAINING IMAGES TO REACH 50 TOTAL")
print("="*70)

model = replicate.models.get(MODEL)
version = model.latest_version

progress_file = '/Users/milfred/AlexCorp/AI_Content/generated_images_progress.json'

with open(progress_file) as f:
    progress = json.load(f)

current_count = len([i for i in progress if i.get('success')])
needed = 50 - current_count

print(f"\n📊 Current: {current_count} images")
print(f"🎯 Target: 50 images")
print(f"⏳ Need: {needed} more")
print(f"💰 Cost: ~${needed * 0.03:.2f}")
print(f"⏱️  ETA: {needed * 12 / 60:.0f} minutes")

start_idx = len(progress)

for i in range(start_idx, min(start_idx + needed, len(SCENES))):
    scene = SCENES[i - start_idx] if i - start_idx < len(SCENES) else SCENES[-1]
    print(f"\n[{i+1}/50] {scene[:50]}...")
    
    result = generate_image(scene, version)
    progress.append(result)
    
    with open(progress_file, 'w') as f:
        json.dump(progress, f, indent=2)
    
    if result['success']:
        print(f"   ✅ {result['url'][:60]}...")
    else:
        print(f"   ❌ {result['error'][:60]}")
    
    if i < start_idx + needed - 1:
        print(f"   ⏳ Waiting 12 seconds...")
        time.sleep(12)

successful = len([i for i in progress if i.get('success')])
print(f"\n" + "="*70)
print("✅ BATCH COMPLETE!")
print("="*70)
print(f"Total images: {successful}/50")
print(f"Total cost: ~${successful * 0.03:.2f}")
