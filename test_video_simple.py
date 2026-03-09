#!/usr/bin/env python3
"""
Generate test videos with correct parameters
"""
import os
import json
import time

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

# Test with one image first
TEST_IMAGE = "https://replicate.delivery/xezq/GUyezQ6GyLzySi1q3VNyXruIBpuj8yliOFi9fOeuTGwCflgYB/out-0.png"

print("="*70)
print("🎬 TESTING VIDEO GENERATION")
print("="*70)

print(f"\n🖼️ Input image: {TEST_IMAGE[:60]}...")
print(f"\nTrying Luma Ray (better quality)...")

try:
    output = replicate.run(
        "luma/ray",
        input={
            "prompt": "elegant woman on beach, gentle movement, ocean breeze, cinematic",
            "image": TEST_IMAGE,
            "aspect_ratio": "9:16"
        }
    )
    
    print(f"\n✅✅✅ SUCCESS! Video generated!")
    print(f"\n🎬 Video URL: {output}")
    
    with open('/tmp/video_test_result.json', 'w') as f:
        json.dump({
            'model': 'luma/ray',
            'video': str(output),
            'image': TEST_IMAGE,
            'cost': '~$0.40'
        }, f, indent=2)
        
except Exception as e:
    print(f"\n❌ Luma Ray failed: {e}")
    print("\nTrying alternative...")
    
    # Try with minimal params
    try:
        output = replicate.run(
            "stability-ai/stable-video-diffusion",
            input={
                "image": TEST_IMAGE
            }
        )
        print(f"\n✅ Stable Video worked!")
        print(f"🎬 {output}")
    except Exception as e2:
        print(f"\n❌ Also failed: {e2}")
        print("\n⚠️  Video generation may need different API setup")
