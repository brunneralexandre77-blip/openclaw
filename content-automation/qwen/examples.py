#!/usr/bin/env python3
"""
Qwen Image Layered - Usage Examples
How to use the module for MYLARA content automation
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from qwen.image_layered import QwenImageLayered, BackgroundReplacer

# =============================================================================
# EXAMPLE 1: Basic Image Decomposition
# =============================================================================
def example_basic_decomposition():
    """
    Decompose a single image into layers
    """
    print("=" * 60)
    print("EXAMPLE 1: Basic Image Decomposition")
    print("=" * 60)
    
    # Initialize processor
    processor = QwenImageLayered()
    
    # Decompose image
    layers = processor.decompose(
        image_path="inputs/mylara_product.jpg",
        num_layers=4,              # Extract 4 layers
        resolution=640,            # 640px resolution
        output_dir="outputs/layers"
    )
    
    print(f"✓ Decomposed into {len(layers)} layers")
    print("  Layer 0: Background")
    print("  Layer 1: Subject (MYLARA)")
    print("  Layer 2: Details")
    print("  Layer 3: Effects/Lighting")


# =============================================================================
# EXAMPLE 2: Batch Processing for Carousel
# =============================================================================
def example_batch_carousel():
    """
    Process multiple images for carousel generation
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 2: Batch Processing for Carousel")
    print("=" * 60)
    
    processor = QwenImageLayered()
    
    # List of images to process
    images = [
        "inputs/product_1.jpg",
        "inputs/product_2.jpg",
        "inputs/product_3.jpg"
    ]
    
    # Process all images
    results = processor.decompose_batch(
        image_paths=images,
        num_layers=4,
        output_base_dir="outputs/carousel"
    )
    
    print(f"✓ Processed {len(results)} images")
    print("  Each image decomposed into 4 layers")
    print("  Ready for carousel assembly")


# =============================================================================
# EXAMPLE 3: Background Replacement
# =============================================================================
def example_background_replacement():
    """
    Replace background of decomposed image
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 3: Background Replacement")
    print("=" * 60)
    
    replacer = BackgroundReplacer()
    
    # Replace background
    result = replacer.replace_background(
        subject_layer="outputs/layers/layer_1.png",  # Subject layer
        new_background="backgrounds/beach_sunset.jpg",  # New background
        output_path="outputs/mylara_on_beach.png",
        position=(100, 50),  # Position subject
        scale=1.2            # Scale subject 120%
    )
    
    print("✓ Background replaced")
    print("  MYLARA product now on beach background")


# =============================================================================
# EXAMPLE 4: Carousel Variation Generation
# =============================================================================
def example_carousel_variations():
    """
    Generate multiple carousel variations from one image
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 4: Carousel Variation Generation")
    print("=" * 60)
    
    processor = QwenImageLayered()
    replacer = BackgroundReplacer()
    
    # Step 1: Decompose original image
    print("\nStep 1: Decomposing original image...")
    layers = processor.decompose(
        image_path="inputs/mylara_hero.jpg",
        num_layers=4,
        output_dir="outputs/variations/layers"
    )
    
    # Step 2: Create variations with different backgrounds
    backgrounds = [
        "backgrounds/luxury_apartment.jpg",
        "backgrounds/modern_office.jpg",
        "backgrounds/cozy_home.jpg",
        "backgrounds/beach_resort.jpg",
        "backgrounds/city_rooftop.jpg"
    ]
    
    print("\nStep 2: Creating variations...")
    for i, bg_path in enumerate(backgrounds):
        output_path = f"outputs/variations/carousel_slide_{i+1}.png"
        replacer.replace_background(
            subject_layer="outputs/variations/layers/layer_1.png",
            new_background=bg_path,
            output_path=output_path
        )
        print(f"  ✓ Created variation {i+1}")
    
    print(f"\n✓ Generated {len(backgrounds)} carousel variations")
    print("  From 1 image → 5 different scenes")
    print("  Cost: ~$0.50 total vs $350 per image traditional")


# =============================================================================
# EXAMPLE 5: UGC Video Production
# =============================================================================
def example_ugc_video_prep():
    """
    Prepare layers for UGC video production
    """
    print("\n" + "=" * 60)
    print("EXAMPLE 5: UGC Video Production Prep")
    print("=" * 60)
    
    processor = QwenImageLayered()
    
    # Decompose MYLARA avatar image
    print("\nDecomposing MYLARA avatar...")
    layers = processor.decompose(
        image_path="inputs/mylara_avatar.png",
        num_layers=3,
        output_dir="outputs/ugc/layers"
    )
    
    print("\n✓ Avatar decomposed:")
    print("  - Background (can be replaced with video)")
    print("  - MYLARA avatar (subject)")
    print("  - Details/effects")
    
    print("\nNext steps:")
    print("  1. Use background layer with video scenes")
    print("  2. Keep MYLARA avatar consistent")
    print("  3. Generate lip-sync with Hedra")
    print("  4. Composite for final video")


# =============================================================================
# MAIN
# =============================================================================
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Qwen Image Layered Examples")
    parser.add_argument("--example", type=int, choices=[1, 2, 3, 4, 5],
                        help="Which example to run (1-5)")
    
    args = parser.parse_args()
    
    examples = {
        1: example_basic_decomposition,
        2: example_batch_carousel,
        3: example_background_replacement,
        4: example_carousel_variations,
        5: example_ugc_video_prep
    }
    
    if args.example:
        examples[args.example]()
    else:
        print("Qwen Image Layered - Usage Examples")
        print("=" * 60)
        print("\nAvailable examples:")
        print("  1. Basic Image Decomposition")
        print("  2. Batch Processing for Carousel")
        print("  3. Background Replacement")
        print("  4. Carousel Variation Generation")
        print("  5. UGC Video Production Prep")
        print("\nRun with: python examples.py --example 1")
