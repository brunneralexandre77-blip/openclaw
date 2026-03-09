#!/usr/bin/env python3
"""
HEDRA LARA AUTOMATION SCRIPT
Fully automated TikTok video generation for Lara
"""

import requests
import json
import os
import time
from pathlib import Path

# Load credentials
CREDS_PATH = os.path.expanduser('~/.openclaw/credentials/services/hedra-credentials.json')
with open(CREDS_PATH, 'r') as f:
    creds = json.load(f)

API_KEY = creds['api_key']
BASE_URL = creds['base_url']

class HedraClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.headers = {"X-API-Key": api_key}
    
    def upload_image(self, image_path):
        """Upload Lara image"""
        url = f"{BASE_URL}/web-app/public/assets"
        
        with open(image_path, "rb") as f:
            files = {"file": (os.path.basename(image_path), f, "image/jpeg")}
            data = {"type": "image"}
            response = requests.post(url, headers=self.headers, files=files, data=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Image uploaded: {result['id']}")
            return result['id']
        else:
            raise Exception(f"Image upload failed: {response.text}")
    
    def upload_audio(self, audio_path):
        """Upload ElevenLabs voice"""
        url = f"{BASE_URL}/web-app/public/assets"
        
        with open(audio_path, "rb") as f:
            files = {"file": (os.path.basename(audio_path), f, "audio/mpeg")}
            data = {"type": "audio"}
            response = requests.post(url, headers=self.headers, files=files, data=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Audio uploaded: {result['id']}")
            return result['id']
        else:
            raise Exception(f"Audio upload failed: {response.text}")
    
    def create_video(self, image_id, audio_id, prompt, duration_sec=10, resolution="540p"):
        """Generate lip-sync video"""
        url = f"{BASE_URL}/web-app/public/generations"
        headers = {**self.headers, "Content-Type": "application/json"}
        
        data = {
            "type": "video",
            "ai_model_id": "d1dd37a3-e39a-4854-a298-6510289f9cf2",  # Character-3
            "resolution": resolution,
            "aspect_ratio": "9:16",
            "text_prompt": prompt,
            "audio_id": audio_id,
            "reference_image_ids": [image_id],
            "duration_ms": duration_sec * 1000,
            "enhance_prompt": False
        }
        
        response = requests.post(url, headers=headers, json=data)
        
        if response.status_code in [200, 201]:
            result = response.json()
            print(f"✅ Video generation started: {result['id']}")
            return result['id']
        else:
            raise Exception(f"Video creation failed: {response.text}")
    
    def get_generation_status(self, generation_id):
        """Check video status"""
        url = f"{BASE_URL}/web-app/public/generations/{generation_id}"
        response = requests.get(url, headers=self.headers)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"Status check failed: {response.text}")
    
    def wait_for_video(self, generation_id, poll_interval=5):
        """Poll until video is ready"""
        print(f"⏳ Waiting for video (checking every {poll_interval}s)...")
        
        while True:
            status = self.get_generation_status(generation_id)
            
            current_status = status.get('status', 'unknown')
            progress = status.get('progress', 0)
            
            print(f"   Status: {current_status} | Progress: {progress}%", end='\r')
            
            if current_status == 'complete':
                print()  # New line after progress
                video_url = status['asset']['url']
                credit_cost = status.get('credit_cost', 'unknown')
                print(f"✅ Video complete! Credits used: {credit_cost}")
                return video_url
            
            elif current_status == 'failed':
                print()
                error = status.get('error_message', 'Unknown error')
                raise Exception(f"Video generation failed: {error}")
            
            time.sleep(poll_interval)
    
    def download_video(self, video_url, output_path):
        """Download video file"""
        print(f"📥 Downloading video...")
        response = requests.get(video_url, stream=True)
        
        if response.status_code == 200:
            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            print(f"✅ Video saved: {output_path}")
            return output_path
        else:
            raise Exception(f"Download failed: {response.status_code}")

def generate_lara_video(
    image_path,
    audio_path,
    prompt="A beautiful woman presenting luxury beauty cream to camera",
    duration_sec=10,
    output_path=None,
    resolution="540p"
):
    """
    Complete automation: Generate Lara talking video
    
    Args:
        image_path: Path to Lara portrait image
        audio_path: Path to ElevenLabs voice (MP3/WAV)
        prompt: Description of video content
        duration_sec: Video length (2-30 seconds)
        output_path: Where to save video (auto-generated if None)
        resolution: "540p" or "720p" (Basic plan = 720p max)
    
    Returns:
        Path to downloaded video file
    """
    client = HedraClient(API_KEY)
    
    print("=" * 60)
    print("🎬 HEDRA LARA VIDEO GENERATION")
    print("=" * 60)
    print()
    
    # Step 1: Upload image
    print("Step 1: Uploading Lara image...")
    image_id = client.upload_image(image_path)
    
    # Step 2: Upload audio
    print("\nStep 2: Uploading voice audio...")
    audio_id = client.upload_audio(audio_path)
    
    # Step 3: Generate video
    print(f"\nStep 3: Generating video ({duration_sec}s)...")
    generation_id = client.create_video(
        image_id=image_id,
        audio_id=audio_id,
        prompt=prompt,
        duration_sec=duration_sec,
        resolution=resolution
    )
    
    # Step 4: Wait for completion
    print()
    video_url = client.wait_for_video(generation_id)
    
    # Step 5: Download
    print()
    if output_path is None:
        timestamp = int(time.time())
        output_path = f"lara_video_{timestamp}.mp4"
    
    client.download_video(video_url, output_path)
    
    print()
    print("=" * 60)
    print("✅ COMPLETE!")
    print("=" * 60)
    print(f"📁 Video saved: {output_path}")
    print(f"🔗 URL: {video_url}")
    
    return output_path

# Example usage
if __name__ == "__main__":
    # Example - replace with your actual files
    # generate_lara_video(
    #     image_path="/path/to/lara.jpg",
    #     audio_path="/path/to/elevenlabs_voice.mp3",
    #     prompt="A beautiful woman presenting luxury beauty cream",
    #     duration_sec=10,
    #     resolution="540p"
    # )
    
    print("Hedra Lara Automation Script Ready!")
    print()
    print("To use:")
    print("  from hedra_lara import generate_lara_video")
    print()
    print("  video = generate_lara_video(")
    print("      image_path='lara.jpg',")
    print("      audio_path='voice.mp3',")
    print("      prompt='A woman talking to camera',")
    print("      duration_sec=10")
    print("  )")
