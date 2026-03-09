#!/usr/bin/env python3
"""
Generate video from MYLARA image using Stable Video Diffusion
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

# Find a beach image to use
image_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Images")
beach_images = list(image_folder.glob("**/MYLARA_*01*.png"))[:1]

if not beach_images:
    print("❌ No beach images found")
    exit(1)

image_path = beach_images[0]
print(f"\n🖼️ Using image: {image_path.name}")

print("\n🎨 Creating video...")
print("Scene: Beach, subtle movement, wind in hair, looking at camera")

try:
    # Try with correct parameter name
    output = replicate.run(
        "stability-ai/stable-video-diffusion:3f0457e4619daac51203dedb472816fd4af51f3149fa7a9e0b5ffcf1b8172438",
        input={
            "input_image": open(image_path, "rb"),  # Try input_image
            "frames_per_second": 6,
            "motion_bucket_id": 127,
            "cond_aug": 0.02,
            "seed": 42
        }
    )
    
    video_url = str(output)
    
    dest_folder = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Videos")
    dest_folder.mkdir(parents=True, exist_ok=True)
    
    filename = f"MYLARA_VIDEO_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
    filepath = dest_folder / filename
    
    print(f"\n📥 Downloading...")
    urllib.request.urlretrieve(video_url, filepath)
    
    print(f"\n✅ VIDEO GENERATED!")
    print(f"📹 {filename}")
    print(f"⏱️  ~4 seconds")
    print(f"💰 ~$0.05")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\nTrying alternative approach...")
    
    # Alternative: Try uploading image to URL first
    try:
        # Use an image URL from previous generations
        # Get URL from the progress file
        progress_file = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Images/12_Original_Filter_More/original_filter_progress.json")
        if progress_file.exists():
            with open(progress_file) as f:
                data = json.load(f)
            if data and data[0].get('success'):
                image_url = data[0]['url']
                print(f"Using URL: {image_url[:60]}...")
                
                output = replicate.run(
                    "stability-ai/stable-video-diffusion:3f0457e4619daac51203dedb472816fd4af51f3149fa7a9e0b5ffcf1b8172438",
                    input={
                        "image": image_url,
                        "frames_per_second": 6,
                        "motion_bucket_id": 127,
                        "seed": 42
                    }
                )
                
                video_url = str(output)
                filepath = Path("/Users/milfred/AlexCorp/AI_Content/Generated_Videos") / f"MYLARA_VIDEO_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
                filepath.parent.mkdir(parents=True, exist_ok=True)
                urllib.request.urlretrieve(video_url, filepath)
                
                print(f"\n✅ VIDEO GENERATED!")
                print(f"📹 {filepath.name}")
                
    except Exception as e2:
        print(f"❌ Alternative also failed: {e2}")
