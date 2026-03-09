#!/usr/bin/env python3
"""
Test script for Qwen Image Layered
Quick test to verify installation and functionality
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qwen.image_layered import QwenImageLayered, BackgroundReplacer
from PIL import Image
import argparse


def test_basic_decomposition():
    """Test basic image decomposition"""
    print("=" * 60)
    print("TEST 1: Basic Image Decomposition")
    print("=" * 60)
    
    # Create test directories
    os.makedirs("tests/inputs", exist_ok=True)
    os.makedirs("tests/outputs", exist_ok=True)
    
    # Check for test image
    test_image = "tests/inputs/test_image.jpg"
    
    if not os.path.exists(test_image):
        print(f"⚠️  Test image not found: {test_image}")
        print("Creating a simple test image...")
        
        # Create a simple test image
        img = Image.new('RGB', (512, 512), color='red')
        img.save(test_image)
        print(f"✓ Created test image: {test_image}")
    
    # Initialize processor
    print("\nInitializing Qwen Image Layered...")
    print("(This may take 1-2 minutes on first run - downloading model)")
    
    try:
        processor = QwenImageLayered()
        
        # Decompose image
        print(f"\nDecomposing {test_image}...")
        layers = processor.decompose(
            image_path=test_image,
            num_layers=4,
            resolution=640,
            output_dir="tests/outputs/layers"
        )
        
        print(f"\n✓ Successfully decomposed into {len(layers)} layers!")
        print("\nOutput files:")
        for i in range(len(layers)):
            print(f"  - tests/outputs/layers/layer_{i}.png")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_background_replacement():
    """Test background replacement"""
    print("\n" + "=" * 60)
    print("TEST 2: Background Replacement")
    print("=" * 60)
    
    # Check if we have layers from previous test
    subject_layer = "tests/outputs/layers/layer_1.png"
    
    if not os.path.exists(subject_layer):
        print(f"⚠️  Subject layer not found: {subject_layer}")
        print("Run test 1 first to generate layers")
        return False
    
    # Create a simple background
    background_path = "tests/inputs/background.jpg"
    if not os.path.exists(background_path):
        print("Creating test background...")
        bg = Image.new('RGB', (640, 640), color='blue')
        bg.save(background_path)
        print(f"✓ Created background: {background_path}")
    
    try:
        replacer = BackgroundReplacer()
        
        print(f"\nReplacing background...")
        result = replacer.replace_background(
            subject_layer=subject_layer,
            new_background=background_path,
            output_path="tests/outputs/composite.png"
        )
        
        print(f"✓ Background replacement successful!")
        print(f"  Output: tests/outputs/composite.png")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    parser = argparse.ArgumentParser(description="Test Qwen Image Layered")
    parser.add_argument("--test", choices=["decompose", "replace", "all"], 
                        default="all", help="Which test to run")
    args = parser.parse_args()
    
    print("\n" + "=" * 60)
    print("QWEN IMAGE LAYERED - TEST SUITE")
    print("=" * 60)
    print("\n⚠️  NOTE: First run downloads the model (~18GB)")
    print("This may take 10-30 minutes depending on your connection")
    print("=" * 60 + "\n")
    
    results = []
    
    if args.test in ["decompose", "all"]:
        results.append(("Decomposition", test_basic_decomposition()))
    
    if args.test in ["replace", "all"]:
        results.append(("Background Replacement", test_background_replacement()))
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    for name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{name}: {status}")
    
    all_passed = all(passed for _, passed in results)
    
    if all_passed:
        print("\n✅ All tests passed!")
        print("Qwen Image Layered is ready to use")
    else:
        print("\n⚠️  Some tests failed")
        print("Check the error messages above")
    
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
