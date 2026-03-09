#!/usr/bin/env python3
"""
Replicate LoRA Training Script for Alex Corp
Automated character consistency training
"""

import os
import sys
import json
import time
import zipfile
from pathlib import Path

# Load credentials
with open('/Users/milfred/.openclaw/credentials/services/replicate-credentials.json') as f:
    creds = json.load(f)

os.environ['REPLICATE_API_TOKEN'] = creds['apiToken']

import replicate

def create_training_zip(image_folder, output_zip):
    """Create zip file from training images"""
    print(f"📦 Creating training zip from {image_folder}...")
    
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for img_path in Path(image_folder).glob('*'):
            if img_path.suffix.lower() in ['.jpg', '.jpeg', '.png']:
                zipf.write(img_path, img_path.name)
                print(f"  Added: {img_path.name}")
    
    print(f"✅ Zip created: {output_zip}")
    return output_zip

def train_lora(zip_path, trigger_word, model_name, steps=1000):
    """Train LoRA model on Replicate"""
    
    print(f"\n🚀 Starting LoRA Training...")
    print(f"  Trigger word: {trigger_word}")
    print(f"  Steps: {steps}")
    print(f"  Estimated cost: ~$1.85")
    print(f"  Estimated time: 20-30 minutes\n")
    
    # Create the training
    training = replicate.trainings.create(
        version="ostris/flux-dev-lora-trainer:9418f6b9f235c41a2c5f3fb0b9279d0ab7b56f6e9",
        input={
            "input_images": open(zip_path, "rb"),
            "trigger_word": trigger_word,
            "steps": steps,
            "learning_rate": 0.0004,
            "batch_size": 1,
            "resolution": "512,768,1024",
            "autocaption": True,
            "autocaption_prefix": f"a photo of {trigger_word}, "
        },
        destination=f"{model_name}"
    )
    
    print(f"✅ Training started!")
    print(f"  Training ID: {training.id}")
    print(f"  Status: {training.status}")
    
    return training

def monitor_training(training_id):
    """Monitor training progress"""
    print("\n⏳ Monitoring training progress...")
    
    while True:
        training = replicate.trainings.get(training_id)
        status = training.status
        
        print(f"Status: {status}")
        
        if status == "succeeded":
            print(f"\n✅ Training complete!")
            print(f"Model: {training.output}")
            return training
        elif status == "failed":
            print(f"\n❌ Training failed!")
            print(f"Error: {training.error}")
            return None
        elif status in ["starting", "processing"]:
            time.sleep(30)
            continue
        else:
            time.sleep(30)

def generate_with_lora(model_owner, model_name, prompt, num_images=4):
    """Generate images using trained LoRA"""
    
    print(f"\n🎨 Generating {num_images} images...")
    print(f"Prompt: {prompt}")
    
    output = replicate.run(
        f"{model_owner}/{model_name}",
        input={
            "prompt": prompt,
            "num_inference_steps": 28,
            "guidance_scale": 7.5,
            "num_images": num_images,
            "output_format": "png"
        }
    )
    
    print(f"✅ Generated {len(output)} images!")
    for i, img_url in enumerate(output, 1):
        print(f"  {i}. {img_url}")
    
    return output

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Replicate LoRA Training")
    parser.add_argument("--images", "-i", required=True, help="Folder with training images")
    parser.add_argument("--trigger", "-t", default="MYLARA", help="Trigger word for character")
    parser.add_argument("--model", "-m", default="alex-lara-character", help="Model name")
    parser.add_argument("--steps", "-s", type=int, default=1000, help="Training steps")
    parser.add_argument("--generate", "-g", help="Generate images after training (prompt)")
    
    args = parser.parse_args()
    
    # Create zip
    zip_path = "/tmp/training_images.zip"
    create_training_zip(args.images, zip_path)
    
    # Train
    training = train_lora(zip_path, args.trigger, args.model, args.steps)
    
    # Monitor
    result = monitor_training(training.id)
    
    if result and args.generate:
        # Generate test images
        generate_with_lora("yourusername", args.model, args.generate)
    
    print("\n✅ Done!")
