"""
Qwen Image Layered Package
Image decomposition and background replacement for content automation
"""

from .image_layered import QwenImageLayered, BackgroundReplacer, decompose_image, replace_background_quick

__version__ = "1.0.0"
__all__ = [
    "QwenImageLayered",
    "BackgroundReplacer", 
    "decompose_image",
    "replace_background_quick"
]
