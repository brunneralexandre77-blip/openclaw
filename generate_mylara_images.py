#!/usr/bin/env python3
"""
Batch image generator for MYLARA character
Handles rate limits by adding delays between requests
"""
import os
import json
import time

# Load credentials
with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

# Model config
MODEL = "brunneralexandre77-blip/mylara"
TRIGGER_WORD = "MYLARA"

# 100 scene variations - Hyper-realistic, Sexy but Classy
SCENES = [
    # Beach & Pool - Sexy but Classy (12)
    "MYLARA at tropical beach, sunset, elegant bikini, confident pose, golden hour lighting, photorealistic, 8k, professional photography",
    "MYLARA luxury poolside, designer swimsuit, sunglasses, relaxed pose, high-end resort, glamorous, photorealistic",
    "MYLARA on yacht deck, nautical fashion, elegant dress, ocean view, sophisticated, golden hour, photorealistic",
    "MYLARA beach sunset, flowing sheer cover-up, silhouette, romantic lighting, sensual but tasteful, photorealistic",
    "MYLARA tropical villa, palm trees, elegant resort wear, confident stance, luxury lifestyle, photorealistic",
    "MYLARA infinity pool, chic one-piece swimsuit, mountain backdrop, serene, high fashion, photorealistic",
    "MYLARA beach club, stylish sarong, cocktail in hand, socialite vibe, glamorous, photorealistic",
    "MYLARA private beach, elegant beachwear, sunset glow, sophisticated, photorealistic portrait",
    "MYLARA pool at night, elegant evening dress, city lights, romantic atmosphere, classy, photorealistic",
    "MYLARA Mediterranean coast, white bikini, blue water, confident pose, travel influencer style, photorealistic",
    "MYLARA spa resort, towel wrap, relaxed luxury, wellness, soft lighting, intimate but tasteful, photorealistic",
    "MYLARA ocean view balcony, silk robe, morning light, sensual elegance, high-end lifestyle, photorealistic",
    
    # Fitness & Active - Toned & Confident (10)
    "MYLARA luxury gym, sports bra and leggings, toned physique, confident pose, dramatic lighting, fit and healthy, photorealistic",
    "MYLARA yoga studio, elegant athletic wear, flexible pose, peaceful, strong and graceful, photorealistic",
    "MYLARA pilates class, form-fitting activewear, strong pose, studio lighting, athletic beauty, photorealistic",
    "MYLARA outdoor running, sleek sportswear, morning light, determined, healthy lifestyle, photorealistic",
    "MYLARA tennis court, elegant tennis outfit, active pose, competitive, sporty chic, photorealistic",
    "MYLARA dance studio, leotard, graceful pose, artistic lighting, elegant movement, photorealistic",
    "MYLARA swimming pool, athletic swimsuit, streamlined pose, water reflections, competitive swimmer aesthetic, photorealistic",
    "MYLARA home gym, stylish workout clothes, mirror selfie pose, fitness motivation, toned body, photorealistic",
    "MYLARA hiking trail, athletic shorts and top, nature backdrop, adventurous spirit, fit physique, photorealistic",
    "MYLARA boxing gym, sleek training wear, powerful stance, strong and confident, dramatic, photorealistic",
    
    # Evening & Nightlife - Elegant & Alluring (12)
    "MYLARA rooftop bar, cocktail dress, city skyline, evening glamour, sophisticated nightlife, photorealistic",
    "MYLARA exclusive nightclub, elegant party dress, confident pose, nightlife elite, glamorous, photorealistic",
    "MYLARA fine dining restaurant, elegant evening gown, candlelit, romantic atmosphere, high society, photorealistic",
    "MYLARA gala event, designer gown, red carpet, sophisticated, celebrity style, photorealistic",
    "MYLARA casino night, elegant dress, confident pose, luxury lifestyle, high stakes glamour, photorealistic",
    "MYLARA jazz club, sophisticated dress, intimate lighting, cultured elegance, evening out, photorealistic",
    "MYLARA wine bar, elegant blouse, intimate setting, intellectual beauty, classy date night, photorealistic",
    "MYLARA opera house, formal evening wear, cultured, sophisticated, high-end social, photorealistic",
    "MYLARA private party, chic cocktail dress, social butterfly, elegant networking, photorealistic",
    "MYLARA luxury hotel bar, evening attire, confident stance, upscale nightlife, photorealistic",
    "MYLARA moonlit terrace, elegant dress, romantic lighting, sensual but classy, evening portrait, photorealistic",
    "MYLARA after-party, stylish outfit, exclusive venue, VIP lifestyle, glamorous, photorealistic",
    
    # Fashion & Style - High Fashion & Sexy (12)
    "MYLARA fashion photoshoot, high fashion lingerie-inspired dress, studio lighting, editorial, artistic, photorealistic",
    "MYLARA lingerie collection, elegant bodysuit, boudoir style, soft lighting, intimate but tasteful, photorealistic",
    "MYLARA bikini photoshoot, designer swimwear, professional lighting, model pose, fashion editorial, photorealistic",
    "MYLARA street style, fitted dress, confident walk, urban fashion, chic and sexy, photorealistic",
    "MYLARA bodycon dress, night out, city lights, figure-hugging, confident and stylish, photorealistic",
    "MYLARA silk slip dress, bedroom aesthetic, soft morning light, sensual elegance, intimate, photorealistic",
    "MYLARA sheer elegance, tasteful transparency, high fashion, artistic, sophisticated, photorealistic",
    "MYLARA leather and lace, edgy but classy, fashion forward, confident attitude, photorealistic",
    "MYLARA backless evening gown, red carpet, elegant, sophisticated glamour, photorealistic",
    "MYLARA off-shoulder dress, romantic setting, feminine elegance, soft lighting, photorealistic",
    "MYLARA high slit dress, confident pose, legs, fashion model, editorial style, photorealistic",
    "MYLARA corset top, modern fashion, edgy elegance, confident stance, trendy, photorealistic",
    
    # Home & Intimate - Cozy & Sensual (10)
    "MYLARA luxury bedroom, silk pajamas, morning light, intimate but classy, cozy luxury, photorealistic",
    "MYLARA bubble bath, elegant setting, self-care, soft lighting, sensual wellness, photorealistic",
    "MYLARA getting ready, vanity mirror, elegant lingerie, preparation ritual, intimate, photorealistic",
    "MYLARA morning coffee, silk robe, bedhead, casual elegance, relatable luxury, photorealistic",
    "MYLARA reading in bed, comfortable chic, intellectual beauty, cozy atmosphere, photorealistic",
    "MYLARA walk-in closet, choosing outfit, fashion lover, behind the scenes, lifestyle, photorealistic",
    "MYLARA balcony at home, morning routine, natural light, fresh face, authentic beauty, photorealistic",
    "MYLARA skincare routine, bathroom mirror, self-care, glowing skin, wellness, photorealistic",
    "MYLARA home office, elegant loungewear, productive, work from home, sophisticated comfort, photorealistic",
    "MYLARA sunset at home, sheer curtains, golden light, peaceful moment, serene beauty, photorealistic",
    
    # Travel & Luxury - Jetsetter Lifestyle (10)
    "MYLARA private jet, luxury travel, elegant travel wear, exclusive lifestyle, high-end, photorealistic",
    "MYLARA first class flight, comfortable chic, travel influencer, luxury lifestyle, photorealistic",
    "MYLARA penthouse suite, stunning view, elegant dress, successful lifestyle, aspirational, photorealistic",
    "MYLARA luxury hotel, morning after, silk sheets, intimate elegance, five star, photorealistic",
    "MYLARA infinity pool villa, breathtaking view, resort wear, vacation goals, exotic, photorealistic",
    "MYLARA yacht lifestyle, nautical fashion, exclusive party, elite social circle, photorealistic",
    "MYLARA mountain retreat, cozy sweater, fireplace, intimate cabin, winter luxury, photorealistic",
    "MYLARA desert resort, flowing dress, golden hour, bohemian luxury, wanderlust, photorealistic",
    "MYLARA European villa, balcony view, morning coffee, travel dreams, sophisticated, photorealistic",
    "MYLARA tropical paradise, elegant vacation style, beach to bar, versatile fashion, photorealistic",
    
    # Professional & Confident - Power & Beauty (10)
    "MYLARA CEO office, power suit, confident stance, successful businesswoman, executive, photorealistic",
    "MYLARA photoshoot, professional model, studio lighting, portfolio shot, high fashion, photorealistic",
    "MYLARA interview setting, polished professional, media ready, influential woman, photorealistic",
    "MYLARA creative director, artistic setting, vision, creative professional, stylish, photorealistic",
    "MYLARA entrepreneur, modern office, ambitious, startup life, driven and beautiful, photorealistic",
    "MYLARA speaker on stage, confident presenter, influential, thought leader, powerful, photorealistic",
    "MYLARA brand founder, product launch, successful, business owner, accomplished, photorealistic",
    "MYLARA investor meeting, sophisticated power dressing, deal maker, finance elite, photorealistic",
    "MYLARA fashion designer, creative studio, artistic vision, trendsetter, innovative, photorealistic",
    "MYLARA luxury real estate, stunning property, successful broker, high-end market, photorealistic",
    
    # Seasonal & Thematic - All Year Sexy (10)
    "MYLARA summer festival, boho chic, free spirit, outdoor concert, youthful energy, photorealistic",
    "MYLARA winter wonderland, cozy knitwear, ski resort, apres-ski glamour, seasonal, photorealistic",
    "MYLARA spring awakening, floral dress, fresh beauty, renewal, blooming confidence, photorealistic",
    "MYLARA autumn romance, trench coat, falling leaves, sophisticated seasonal, cozy, photorealistic",
    "MYLARA holiday glamour, festive dress, celebration, New Years Eve, party season, photorealistic",
    "MYLARA Valentine's date, romantic dress, love theme, feminine elegance, date night, photorealistic",
    "MYLARA summer solstice, white dress, golden hour, longest day, radiant beauty, photorealistic",
    "MYLARA Halloween elegant, sophisticated costume, creative, thematic but classy, photorealistic",
    "MYLARA birthday celebration, special day, queen for a day, glamorous party, photorealistic",
    "MYLARA New Year new me, resolution, fresh start, goal-oriented, aspirational, photorealistic",
    
    # Lifestyle & Self-Care (4)
    "MYLARA wellness retreat, spa day, self-love, rejuvenated, glowing health, photorealistic",
    "MYLARA confidence portrait, powerful stance, self-assured, empowering, strong woman, photorealistic",
    "MYLARA natural beauty, minimal makeup, authentic, real beauty, confident skin, photorealistic",
    "MYLARA aspirational lifestyle, dream life, goals, motivation, luxury living, photorealistic"
]

def generate_image(prompt, version):
    """Generate single image with error handling - Hyper-realistic quality"""
    # Add quality boosters if not already present
    quality_prompt = prompt
    if "photorealistic" not in prompt.lower():
        quality_prompt += ", photorealistic, 8k, professional photography"
    if "8k" not in prompt.lower() and "high resolution" not in prompt.lower():
        quality_prompt += ", 8k resolution, detailed skin texture"
    
    try:
        output = replicate.run(
            version,
            input={
                "prompt": quality_prompt,
                "negative_prompt": "blurry, low quality, distorted, ugly, cartoon, anime, deformed, painting, drawing, artificial, plastic skin, extra limbs, bad anatomy",
                "num_inference_steps": 35,  # Higher for better quality
                "guidance_scale": 7.5,
                "aspect_ratio": "2:3",  # Portrait orientation for Instagram
                "output_format": "png",
                "output_quality": 100
            }
        )
        url = str(output[0]) if hasattr(output[0], 'url') else str(output)
        return {"success": True, "url": url, "prompt": prompt}
    except Exception as e:
        return {"success": False, "error": str(e), "prompt": prompt}

def main():
    print("="*70)
    print("🎨 MYLARA CHARACTER IMAGE GENERATOR - SEXY BUT CLASSY")
    print("="*70)
    
    # Load model
    print(f"\n📦 Loading model: {MODEL}")
    model = replicate.models.get(MODEL)
    version = model.latest_version
    print(f"✅ Model loaded: {model.owner}/{model.name}")
    
    # Load progress
    progress_file = '/Users/milfred/AlexCorp/AI_Content/generated_images_progress.json'
    os.makedirs(os.path.dirname(progress_file), exist_ok=True)
    
    if os.path.exists(progress_file):
        with open(progress_file) as f:
            progress = json.load(f)
        completed = len([i for i in progress if i.get('success')])
        print(f"📊 Found {completed} previously generated images")
    else:
        progress = []
        completed = 0
    
    # Calculate remaining
    start_idx = len(progress)
    remaining = len(SCENES) - start_idx
    
    print(f"\n🎯 Target: {len(SCENES)} total images")
    print(f"✅ Completed: {completed}")
    print(f"⏳ Remaining: {remaining}")
    print(f"💰 Estimated cost: ${remaining * 0.03:.2f}")
    print(f"⏱️  Estimated time: {remaining * 12 / 60:.1f} minutes")
    print(f"\n⚡ Rate limit: 6 requests/minute (12 second delay)")
    print(f"🎨 Style: Hyper-realistic, Sexy but Classy")
    print("="*70)
    
    # Generate remaining
    for i in range(start_idx, len(SCENES)):
        scene = SCENES[i]
        print(f"\n[{i+1}/{len(SCENES)}] {scene[:60]}...")
        
        result = generate_image(scene, version)
        progress.append(result)
        
        # Save progress after each image
        with open(progress_file, 'w') as f:
            json.dump(progress, f, indent=2)
        
        if result['success']:
            print(f"   ✅ {result['url'][:60]}...")
        else:
            print(f"   ❌ {result['error'][:60]}")
        
        # Rate limit delay (12 seconds = 5 requests/minute, safe buffer)
        if i < len(SCENES) - 1:
            print(f"   ⏳ Waiting 12 seconds...")
            time.sleep(12)
    
    # Summary
    successful = len([i for i in progress if i.get('success')])
    failed = len(progress) - successful
    
    print(f"\n" + "="*70)
    print("✅ BATCH COMPLETE!")
    print("="*70)
    print(f"Total generated: {successful}")
    print(f"Failed: {failed}")
    print(f"Total cost: ~${successful * 0.03:.2f}")
    print(f"\n📁 Progress saved to: {progress_file}")
    print(f"\n🎉 All images are hyper-realistic & sexy-but-classy!")

if __name__ == "__main__":
    main()
