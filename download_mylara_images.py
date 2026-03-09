#!/usr/bin/env python3
"""
Download MYLARA images from Replicate to local organized folders
"""
import os
import json
import urllib.request
from pathlib import Path
from datetime import datetime

# Create organized folder structure
base_path = Path("/Users/milfred/AlexCorp/AI_Content")
folders = {
    "images": base_path / "Generated_Images",
    "images_beach": base_path / "Generated_Images" / "01_Beach_Pool",
    "images_lingerie": base_path / "Generated_Images" / "02_Lingerie_Boudoir", 
    "images_fashion": base_path / "Generated_Images" / "03_Fashion_Style",
    "images_fitness": base_path / "Generated_Images" / "04_Fitness_Active",
    "images_nightlife": base_path / "Generated_Images" / "05_Nightlife_Evening",
    "images_home": base_path / "Generated_Images" / "06_Home_Intimate",
    "images_travel": base_path / "Generated_Images" / "07_Travel_Luxury",
    "images_failed": base_path / "Generated_Images" / "99_Failed",
    "videos": base_path / "Generated_Videos",
    "training": base_path / "Training_Images",
    "prompts": base_path / "Prompts",
}

for folder in folders.values():
    folder.mkdir(parents=True, exist_ok=True)

# Load generated images
with open('/Users/milfred/AlexCorp/AI_Content/generated_images_progress.json') as f:
    data = json.load(f)

successful = [i for i in data if i.get('success')]
failed = [i for i in data if not i.get('success')]

print("="*70)
print("📥 DOWNLOADING MYLARA IMAGES TO LOCAL FOLDERS")
print("="*70)
print(f"\n✅ Successful images: {len(successful)}")
print(f"❌ Failed images: {len(failed)}")
print(f"\n📁 Base folder: {folders['images']}")

# Categorize and download
categories = {
    'beach': folders['images_beach'],
    'bikini': folders['images_beach'],
    'pool': folders['images_beach'],
    'lingerie': folders['images_lingerie'],
    'boudoir': folders['images_lingerie'],
    'bedroom': folders['images_lingerie'],
    'fashion': folders['images_fashion'],
    'dress': folders['images_fashion'],
    'gym': folders['images_fitness'],
    'fitness': folders['images_fitness'],
    'workout': folders['images_fitness'],
    'yoga': folders['images_fitness'],
    'nightclub': folders['images_nightlife'],
    'evening': folders['images_nightlife'],
    'bar': folders['images_nightlife'],
    'party': folders['images_nightlife'],
    'home': folders['images_home'],
    'shower': folders['images_home'],
    'bath': folders['images_home'],
    'travel': folders['images_travel'],
    'hotel': folders['images_travel'],
    'yacht': folders['images_travel'],
}

downloaded = []
failed_downloads = []

for idx, img in enumerate(successful, 1):
    url = img['url']
    prompt = img['prompt'].lower()
    
    # Determine category
    dest_folder = folders['images']  # default
    for keyword, folder in categories.items():
        if keyword in prompt:
            dest_folder = folder
            break
    
    # Download
    try:
        filename = f"MYLARA_{idx:03d}_{datetime.now().strftime('%Y%m%d')}.png"
        filepath = dest_folder / filename
        
        print(f"\n[{idx}/{len(successful)}] Downloading...")
        print(f"   From: {url[:60]}...")
        print(f"   To: {filepath}")
        
        urllib.request.urlretrieve(url, filepath)
        downloaded.append({'url': url, 'local': str(filepath), 'prompt': img['prompt']})
        print(f"   ✅ Saved!")
        
    except Exception as e:
        print(f"   ❌ Failed: {e}")
        failed_downloads.append({'url': url, 'error': str(e)})

# Save download manifest
manifest = {
    'download_date': datetime.now().isoformat(),
    'total_images': len(successful),
    'downloaded': len(downloaded),
    'failed': len(failed_downloads),
    'images': downloaded
}

with open(folders['images'] / 'download_manifest.json', 'w') as f:
    json.dump(manifest, f, indent=2)

print(f"\n" + "="*70)
print("✅ DOWNLOAD COMPLETE!")
print("="*70)
print(f"\n📊 Summary:")
print(f"   Downloaded: {len(downloaded)} images")
print(f"   Failed: {len(failed_downloads)} downloads")
print(f"\n📁 Folder Structure:")
for name, folder in folders.items():
    if folder.exists():
        count = len(list(folder.glob('*.png')))
        if count > 0 or name != 'images':
            print(f"   {folder.relative_to(base_path)}: {count} images")

print(f"\n💾 Manifest saved: {folders['images'] / 'download_manifest.json'}")
