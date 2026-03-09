#!/usr/bin/env python3
"""
Generate 50 SEXY MYLARA images - Much more provocative
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

MODEL = "brunneralexandre77-blip/mylara"

# 50 SEXY scenes - Much more provocative
SEXY_SCENES = [
    # Beach & Pool - Very Sexy (8)
    "MYLARA wet hair, tiny bikini, water dripping down body, beach sunset, sensual pose, looking at camera, photorealistic, 8k",
    "MYLARA topless, covering with hands, beach sunset, silhouette, sensual shadows, artistic nude, photorealistic",
    "MYLARA micro bikini, lying on stomach, arching back, poolside, sun-kissed skin, seductive pose, photorealistic",
    "MYLARA sheer wet t-shirt, nipples visible, beach waves, see-through, sensual, photorealistic",
    "MYLARA thong bikini, turning around, looking back at camera, beach sunset, provocative pose, photorealistic",
    "MYLARA topless sunbathing, lying on back, covering breasts with hands, tanning oil, glistening skin, photorealistic",
    "MYLARA wet bikini, coming out of pool, water dripping, see-through fabric, nipples visible, photorealistic",
    "MYLARA barely-there bikini, provocative pose, beach alone, intimate moment, sensual lighting, photorealistic",
    
    # Boudoir & Lingerie - Intimate (10)
    "MYLARA lace lingerie, lying on bed, arching back, bedroom eyes, intimate lighting, boudoir photography, photorealistic",
    "MYLARA sheer bodysuit, nipples visible through fabric, sitting on edge of bed, sensual pose, soft lighting, photorealistic",
    "MYLARA topless, covering breasts with hands, looking at camera, boudoir style, intimate, photorealistic",
    "MYLARA silk robe, open, revealing lingerie, bedroom setting, seductive pose, morning light, photorealistic",
    "MYLARA black lace lingerie, kneeling on bed, provocative pose, bedroom boudoir, intimate atmosphere, photorealistic",
    "MYLARA wet hair, towel dropping, just showered, steamy bathroom, sensual, photorealistic",
    "MYLARA fishnet bodysuit, sheer, body visible, artistic boudoir, dramatic lighting, photorealistic",
    "MYLARA red lingerie, lying on silk sheets, seductive pose, romantic lighting, intimate portrait, photorealistic",
    "MYLARA topless, side pose, covering with arm, shadows, artistic nude, elegant, photorealistic",
    "MYLARA see-through nightgown, backlit, silhouette, body contours visible, sensual morning, photorealistic",
    
    # Fitness - Sexy Athletic (6)
    "MYLARA sports bra, sweat glistening, post-workout, gym mirror selfie, toned abs, fit physique, photorealistic",
    "MYLARA tight yoga pants, bent over, stretching, gym setting, athletic body, provocative angle, photorealistic",
    "MYLARA sports bra and shorts, sweaty, heavy breathing, after workout, fit body, glistening skin, photorealistic",
    "MYLARA workout clothes, wet with sweat, see-through sports bra, nipples visible, intense workout, photorealistic",
    "MYLARA gym leggings, squats, from behind, athletic curves, fitness model, provocative pose, photorealistic",
    "MYLARA crop top, lifting weights, sweat dripping, toned muscles, strong and sexy, photorealistic",
    
    # Fashion - Sexy & Revealing (8)
    "MYLARA bodycon dress, very tight, curves emphasized, night out, club lighting, seductive, photorealistic",
    "MYLARA backless dress, no bra, side boob visible, red carpet, glamorous, provocative, photorealistic",
    "MYLARA sheer dress, nipples visible, high fashion, see-through, artistic, runway style, photorealistic",
    "MYLARA mini skirt, bending over, legs, provocative pose, street fashion, sexy, photorealistic",
    "MYLARA wet white dress, see-through, nipples visible, rain, sensual, photorealistic",
    "MYLARA plunging neckline, deep cleavage, evening gown, sophisticated sexy, red carpet, photorealistic",
    "MYLARA leather pants, tight, curves, crop top, midriff showing, edgy sexy, photorealistic",
    "MYLARA wet t-shirt contest style, white shirt, water, see-through, nipples visible, playful sexy, photorealistic",
    
    # Shower & Bath - Intimate (6)
    "MYLARA shower, water running down body, steam, wet hair, silhouette, sensual, back view, photorealistic",
    "MYLARA bubble bath, covered in foam, bare shoulders, seductive eyes, bathroom, intimate, photorealistic",
    "MYLARA hot tub, steam rising, bikini, wet skin, night time, romantic lighting, sensual, photorealistic",
    "MYLARA shower, washing hair, water cascading, naked silhouette, steamy, artistic, photorealistic",
    "MYLARA milk bath, flowers floating, bare skin visible, soft lighting, intimate portrait, photorealistic",
    "MYLARA outdoor shower, tropical, water dripping, bikini, wet look, vacation vibes, photorealistic",
    
    # Nightlife & Party - Sexy Social (6)
    "MYLARA club dress, very short, dancing, nightlife, party girl, provocative pose, photorealistic",
    "MYLARA lingerie top, sheer, club outfit, night out, seductive, fashion forward, photorealistic",
    "MYLARA after party, disheveled hair, smudged makeup, intimate moment, morning after vibe, photorealistic",
    "MYLARA VIP section, bottle service, short dress, sitting provocatively, nightlife elite, photorealistic",
    "MYLARA rooftop party, sunset, bikini top, short shorts, summer vibes, sexy casual, photorealistic",
    "MYLARA hotel bar, stranger encounter, mysterious, seductive eyes, intimate lighting, photorealistic",
    
    # Mirror & Selfie - Personal (6)
    "MYLARA mirror selfie, lingerie, phone covering face, bedroom, intimate, personal moment, photorealistic",
    "MYLARA bathroom mirror, towel only, just showered, steam on mirror, fresh faced, sensual, photorealistic",
    "MYLARA changing room, trying on lingerie, mirror selfie, intimate shopping moment, photorealistic",
    "MYLARA gym locker room, sports bra, mirror selfie, post workout, sweaty, fit body, photorealistic",
    "MYLARA elevator selfie, date night outfit, little black dress, provocative angle, photorealistic",
    "MYLARA car selfie, low angle, cleavage visible, seatbelt between breasts, provocative, photorealistic"
]

print("="*70)
print("🔥 GENERATING 50 SEXY MYLARA IMAGES")
print("="*70)

model = replicate.models.get(MODEL)
version = model.latest_version

progress_file = '/Users/milfred/AlexCorp/AI_Content/generated_images_progress.json'

# Clear old progress and start fresh with sexy images
print("\n⚠️  Starting fresh with sexier prompts...")
progress = []

for i, scene in enumerate(SEXY_SCENES, 1):
    print(f"\n[{i}/50] {scene[:60]}...")
    
    try:
        output = replicate.run(
            version,
            input={
                "prompt": scene,
                "negative_prompt": "blurry, low quality, distorted, ugly, cartoon, anime, deformed, old, wrinkles",
                "num_inference_steps": 35,
                "guidance_scale": 7.5,
                "aspect_ratio": "2:3",
                "output_format": "png",
                "output_quality": 100
            }
        )
        
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        progress.append({"success": True, "url": url, "prompt": scene})
        print(f"   ✅ Generated: {url[:60]}...")
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)[:60]}")
        progress.append({"success": False, "error": str(e), "prompt": scene})
    
    # Save after each image
    with open(progress_file, 'w') as f:
        json.dump(progress, f, indent=2)
    
    if i < 50:
        print(f"   ⏳ Rate limit wait...")
        time.sleep(12)

successful = len([i for i in progress if i.get('success')])
print(f"\n" + "="*70)
print("✅ SEXY IMAGE GENERATION COMPLETE!")
print("="*70)
print(f"Total generated: {successful}/50")
print(f"Total cost: ~${successful * 0.03:.2f}")
print(f"\n🔥 All images are sexy, provocative but tasteful!")
print(f"📁 Saved to: {progress_file}")
