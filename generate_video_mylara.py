#!/usr/bin/env python3
"""
Generate video from MYLARA image using Stable Video Diffusion
Scene: Beach with waves, looking at camera, subtle movement
"""
import os
import json

with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)
os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate
from pathlib import Path
from datetime import datetime
import urllib.request

print("="*70)
print("🎬 GENERATING VIDEO - MYLARA AT BEACH")
print("="*70)
print("\nScene: Beach with waves, subtle movement, looking at camera")
print("Model: Stable Video Diffusion (image-to-video)")
print("="*70)

# Use one of the successful beach images
# Using the first original beach image
image_path = "/Users/milfred/AlexCorp/AI_Content/Generated_Images/12_Original_Filter_More/MYLARA_ORIGINAL_01_20260216_134604.png"

# Alternative: use a URL from the successful images
# Let's use the URL from the progress file or a beach image URL

print("\n🎨 Creating video from beach image...")
print("Prompt: MYLARA at beach, gentle movement, ocean waves, wind in hair, looking at camera, cinematic")

try:
    # Use Stable Video Diffusion
    output = replicate.run(
        "stability-ai/stable-video-diffusion:3f0457e4619daac51203dedb472816fd4af51f3149fa7a9e0b5ffcf1b8172438",
        input={
            "image": open(image_path, "rb"),
            "frames_per_second": 6,
            "motion_bucket_id": 127,  # Medium motion
            "cond_aug": 0.02,
            "decoding_t": 14,
            "seed": 42
        }
    )
    
    # Download video
    video_url = str(output)
    
    dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Videos")
    dest_folder.mkdir(parents=True, exist_ok=True)
    
    filename = f"MYLARA_VIDEO_BEACH_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
    filepath = dest_folder / filename
    
    print(f"\n📥 Downloading video...")
    print(f"   From: {video_url[:60]}...")
    print(f"   To: {filepath}")
    
    urllib.request.urlretrieve(video_url, filepath)
    
    # Save info
    video_info = {
        'success': True,
        'video_url': video_url,
        'local_path': str(filepath),
        'source_image': image_path,
        'prompt': 'MYLARA at beach, gentle movement, ocean waves, wind in hair, looking at camera',
        'model': 'Stable Video Diffusion',
        'fps': 6,
        'duration': '4 seconds',
        'cost': '~$0.05'
    }
    
    with open(dest_folder / 'video_info.json', 'w') as f:
        json.dump(video_info, f, indent=2)
    
    print(f"\n✅✅✅ VIDEO GENERATED! ✅✅✅")
    print(f"\n📹 File: {filename}")
    print(f"📁 Location: {filepath}")
    print(f"⏱️  Duration: ~4 seconds")
    print(f"🎬 FPS: 6")
    print(f"💰 Cost: ~$0.05")
    print(f"\n🎨 Scene: Beach with waves, subtle movement")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    
    # Save error info
    error_info = {
        'success': False,
        'error': str(e),
        'source_image': image_path,
        'timestamp': datetime.now().isoformat()
    }
    
    dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Videos")
    dest_folder.mkdir(parents=True, exist_ok=True)
    
    with open(dest_folder / 'video_error.json', 'w') as f:
        json.dump(error_info, f, indent=2)
