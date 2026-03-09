#!/usr/bin/env python3
"""
Generate 2-3 test videos from existing MYLARA images
Handles rate limits
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

# Select 3 best images for video conversion
IMAGES_FOR_VIDEO = [
    {
        "url": "https://replicate.delivery/xezq/GUyezQ6GyLzySi1q3VNyXruIBpuj8yliOFi9fOeuTGwCflgYB/out-0.png",
        "scene": "beach sunset",
        "prompt": "elegant woman walking on beach, ocean waves, sunset glow, gentle breeze, cinematic"
    },
    {
        "url": "https://replicate.delivery/xezq/proY5IVu0gblGh9yJINbjIvveDiwCxu8lrlIVDirPmEfgJIWA/out-0.png",
        "scene": "fashion photoshoot",
        "prompt": "fashion model subtle movement, professional studio lighting, elegant pose, slow motion"
    },
    {
        "url": "https://replicate.delivery/xezq/cHakB4tgICJEIJt0y69Tmm1C7rPxBsTTb7vtMqOsYKDKYCiF/out-0.png",
        "scene": "evening glamour",
        "prompt": "sophisticated woman at evening event, confident stance, city lights, glamorous atmosphere"
    }
]

print("="*70)
print("🎬 GENERATING 3 TEST VIDEOS")
print("="*70)

videos = []

for i, img_data in enumerate(IMAGES_FOR_VIDEO, 1):
    print(f"\n[{i}/3] Creating video: {img_data['scene']}")
    print(f"     Using: {img_data['url'][:60]}...")
    
    try:
        # Use Stable Video Diffusion (cheaper, faster)
        output = replicate.run(
            "stability-ai/stable-video-diffusion:3f0457e4619daac51203dedb472816fd4af51f3149fa7a9e0b5ffcf1b8172438",
            input={
                "image": img_data['url'],
                "frames_per_second": 6,
                "motion_bucket_id": 127,
                "cond_aug": 0.02,
                "decoding_t": 14,
                "seed": 42
            }
        )
        
        video_url = str(output)
        videos.append({
            'scene': img_data['scene'],
            'image': img_data['url'],
            'video': video_url,
            'prompt': img_data['prompt'],
            'cost': '~$0.08'
        })
        
        print(f"     ✅ Video created!")
        print(f"     🎬 {video_url[:70]}...")
        
        # Save progress
        with open('/tmp/video_progress.json', 'w') as f:
            json.dump(videos, f, indent=2)
        
    except Exception as e:
        print(f"     ❌ Error: {str(e)[:60]}")
        videos.append({
            'scene': img_data['scene'],
            'error': str(e),
            'status': 'failed'
        })
    
    # Rate limit - wait 12 seconds between videos
    if i < 3:
        print(f"     ⏳ Waiting 12 seconds for rate limit...")
        time.sleep(12)

print(f"\n" + "="*70)
print("✅ VIDEO GENERATION COMPLETE!")
print("="*70)

successful = [v for v in videos if 'video' in v]
print(f"\n🎬 Generated: {len(successful)}/3 videos")
print(f"💰 Cost: ~${len(successful) * 0.08:.2f}")

for v in successful:
    print(f"\n📹 {v['scene'].upper()}")
    print(f"   Video: {v['video']}")
    print(f"   From: {v['image'][:60]}...")

print(f"\n💾 Saved to: /tmp/video_progress.json")
