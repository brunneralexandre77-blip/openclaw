"""
Qwen Image Layered - Image Decomposition Module
Decomposes images into multiple RGBA layers for editing and compositing
"""

import torch
from diffusers import QwenImageLayeredPipeline
from PIL import Image
import os
from typing import List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class QwenImageLayered:
    """
    Wrapper for Qwen Image Layered model
    Decomposes images into multiple RGBA layers
    """
    
    def __init__(self, model_id: str = "Qwen/Qwen-Image-Layered", device: str = None):
        """
        Initialize the Qwen Image Layered pipeline
        
        Args:
            model_id: HuggingFace model ID
            device: 'cuda' or 'cpu' (auto-detected if None)
        """
        self.model_id = model_id
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.pipeline = None
        
        logger.info(f"Initializing QwenImageLayered on {self.device}")
        self._load_model()
    
    def _load_model(self):
        """Load the Qwen Image Layered model"""
        try:
            self.pipeline = QwenImageLayeredPipeline.from_pretrained(
                self.model_id,
                torch_dtype=torch.bfloat16 if self.device == "cuda" else torch.float32
            )
            self.pipeline = self.pipeline.to(self.device)
            logger.info(f"✓ Model loaded successfully on {self.device}")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    def decompose(
        self,
        image_path: str,
        num_layers: int = 4,
        resolution: int = 640,
        output_dir: str = None,
        seed: int = 777
    ) -> List[Image.Image]:
        """
        Decompose an image into multiple RGBA layers
        
        Args:
            image_path: Path to input image
            num_layers: Number of layers to extract (2-8)
            resolution: Output resolution (640 or 1024)
            output_dir: Directory to save layers (optional)
            seed: Random seed for reproducibility
            
        Returns:
            List of PIL Image objects (RGBA layers)
        """
        logger.info(f"Decomposing {image_path} into {num_layers} layers...")
        
        # Load input image
        image = Image.open(image_path).convert("RGBA")
        
        # Prepare inputs
        inputs = {
            "image": image,
            "generator": torch.Generator(device=self.device).manual_seed(seed),
            "true_cfg_scale": 4.0,
            "negative_prompt": " ",
            "num_inference_steps": 50,
            "num_images_per_prompt": 1,
            "layers": num_layers,
            "resolution": resolution,
            "cfg_normalize": True,
            "use_en_prompt": True,
        }
        
        # Generate layers
        with torch.inference_mode():
            output = self.pipeline(**inputs)
        
        # Extract layers
        layers = output.images[0]
        
        logger.info(f"✓ Decomposed into {len(layers)} layers")
        
        # Save if output directory specified
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
            for i, layer in enumerate(layers):
                output_path = os.path.join(output_dir, f"layer_{i}.png")
                layer.save(output_path)
                logger.info(f"  Saved: {output_path}")
        
        return layers
    
    def decompose_batch(
        self,
        image_paths: List[str],
        num_layers: int = 4,
        resolution: int = 640,
        output_base_dir: str = "outputs",
        seed: int = 777
    ) -> dict:
        """
        Decompose multiple images in batch
        
        Args:
            image_paths: List of image file paths
            num_layers: Number of layers per image
            resolution: Output resolution
            output_base_dir: Base directory for outputs
            seed: Random seed
            
        Returns:
            Dictionary mapping image paths to layer lists
        """
        results = {}
        
        for image_path in image_paths:
            try:
                # Create output directory for this image
                image_name = os.path.splitext(os.path.basename(image_path))[0]
                output_dir = os.path.join(output_base_dir, image_name)
                
                # Decompose
                layers = self.decompose(
                    image_path=image_path,
                    num_layers=num_layers,
                    resolution=resolution,
                    output_dir=output_dir,
                    seed=seed
                )
                
                results[image_path] = layers
                
            except Exception as e:
                logger.error(f"Failed to process {image_path}: {e}")
                results[image_path] = None
        
        return results


class BackgroundReplacer:
    """
    Replace backgrounds using decomposed layers
    """
    
    @staticmethod
    def replace_background(
        subject_layer: str or Image.Image,
        new_background: str or Image.Image,
        output_path: str = None,
        position: tuple = (0, 0),
        scale: float = 1.0
    ) -> Image.Image:
        """
        Replace background of a subject layer
        
        Args:
            subject_layer: Subject layer (file path or PIL Image)
            new_background: New background (file path or PIL Image)
            output_path: Where to save result (optional)
            position: (x, y) position to place subject
            scale: Scale factor for subject
            
        Returns:
            Composited PIL Image
        """
        # Load images
        if isinstance(subject_layer, str):
            subject = Image.open(subject_layer).convert("RGBA")
        else:
            subject = subject_layer.convert("RGBA")
            
        if isinstance(new_background, str):
            background = Image.open(new_background).convert("RGBA")
        else:
            background = new_background.convert("RGBA")
        
        # Resize background to match subject if needed
        if background.size != subject.size:
            background = background.resize(subject.size, Image.Resampling.LANCZOS)
        
        # Scale subject if needed
        if scale != 1.0:
            new_size = (int(subject.width * scale), int(subject.height * scale))
            subject = subject.resize(new_size, Image.Resampling.LANCZOS)
        
        # Composite: background + subject
        result = Image.alpha_composite(background, subject)
        
        # Save if path provided
        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            result.save(output_path)
            logger.info(f"✓ Saved composited image: {output_path}")
        
        return result


# Convenience functions for quick use
def decompose_image(
    image_path: str,
    num_layers: int = 4,
    output_dir: str = None
) -> List[Image.Image]:
    """
    Quick function to decompose an image
    
    Example:
        layers = decompose_image("photo.jpg", num_layers=4, output_dir="layers")
    """
    processor = QwenImageLayered()
    return processor.decompose(image_path, num_layers=num_layers, output_dir=output_dir)


def replace_background_quick(
    subject_path: str,
    background_path: str,
    output_path: str
) -> Image.Image:
    """
    Quick function to replace background
    
    Example:
        result = replace_background_quick("subject.png", "beach.jpg", "output.png")
    """
    replacer = BackgroundReplacer()
    return replacer.replace_background(subject_path, background_path, output_path)


if __name__ == "__main__":
    # Test the module
    print("Qwen Image Layered Module")
    print("=" * 50)
    print("\nUsage:")
    print("  from qwen.image_layered import QwenImageLayered")
    print("  processor = QwenImageLayered()")
    print("  layers = processor.decompose('image.jpg', num_layers=4)")
    print("\nFor batch processing:")
    print("  results = processor.decompose_batch(['img1.jpg', 'img2.jpg'])")
