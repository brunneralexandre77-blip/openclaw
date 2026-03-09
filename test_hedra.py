#!/usr/bin/env python3
"""
Quick test of Hedra API
Generates a test video with Lara
"""

import sys
sys.path.insert(0, '~/.openclaw/workspace')

from hedra_lara import generate_lara_video

# Test generation
print("🧪 TESTING HEDRA LARA AUTOMATION")
print("=" * 60)
print()
print("This will generate a Lara video using:")
print("  - Image: /tmp/lara_reference.jpg")
print("  - Audio: ElevenLabs voice (you need to provide)")
print()
print("To run full test, provide:")
print("  1. Lara image path")
print("  2. ElevenLabs audio path")
print()

# Check if files exist
import os
lara_image = "/tmp/lara_reference.jpg"

if os.path.exists(lara_image):
    print(f"✅ Found Lara image: {lara_image}")
else:
    print(f"❌ Lara image not found: {lara_image}")
    print("   Generate one first with Flux/Midjourney")
    
print()
print("Next steps:")
print("1. Generate ElevenLabs voice for Lara")
print("2. Save voice as MP3")
print("3. Run: python3 hedra_lara.py")
print()
print("Or import in Python:")
print("  from hedra_lara import generate_lara_video")
print("  video = generate_lara_video('lara.jpg', 'voice.mp3')")
