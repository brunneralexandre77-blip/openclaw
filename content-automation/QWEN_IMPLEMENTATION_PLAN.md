# Qwen Image Layered - Implementation Plan
## For Alex - February 24, 2026

---

## 📋 OVERVIEW

**Qwen Image Layered** is a diffusion model that decomposes images into multiple RGBA layers, enabling professional compositing and editing.

**Use Cases:**
- TikTok/Instagram carousel automation (#14)
- UGC video production (#17)
- Dynamic content generation
- Background replacement for MYLARA

---

## ✅ PREREQUISITES (Already Installed)

- [x] Python 3.9+
- [x] diffusers library
- [x] transformers library
- [x] torch library
- [x] CUDA support (if available)

---

## 🎯 IMPLEMENTATION PHASES

### Phase 1: Basic Setup & Testing (Today)
- [ ] Create qwen_image_layered.py module
- [ ] Test with sample MYLARA images
- [ ] Verify layer decomposition works
- [ ] Document output format

### Phase 2: Integration with Content Pipeline (This Week)
- [ ] Integrate with carousel generation workflow
- [ ] Create background replacement script
- [ ] Batch processing capability
- [ ] Error handling and logging

### Phase 3: Advanced Features (Next Week)
- [ ] Automated layer selection
- [ ] Integration with Hedra for video
- [ ] Quality scoring system
- [ ] API endpoint for Mission Control

---

## 📁 PROJECT STRUCTURE

```
/content-automation/
├── qwen/
│   ├── __init__.py
│   ├── image_layered.py          # Main decomposition module
│   ├── background_replace.py     # Background replacement
│   ├── batch_processor.py        # Batch processing
│   └── utils.py                  # Helper functions
├── inputs/                       # Input images
├── outputs/                      # Decomposed layers
│   ├── layer_0_background.png
│   ├── layer_1_subject.png
│   ├── layer_2_details.png
│   └── layer_3_effects.png
└── tests/                        # Test images and scripts
```

---

## 🔧 TECHNICAL SPECIFICATIONS

### Model Details:
- **Model:** Qwen/Qwen-Image-Layered
- **Source:** Hugging Face
- **Input:** RGB image (PNG/JPG)
- **Output:** Multiple RGBA layers (PNG with transparency)
- **Resolution:** 640px or 1024px
- **Layers:** 2-8 layers (configurable)

### Hardware Requirements:
- **Minimum:** CPU (slow but works)
- **Recommended:** NVIDIA GPU with 8GB+ VRAM
- **Optimal:** CUDA-enabled GPU

---

## 💻 CODE STRUCTURE

### Basic Usage:
```python
from qwen.image_layered import QwenImageLayered

# Initialize
processor = QwenImageLayered()

# Decompose image
layers = processor.decompose(
    image_path="input/mylara_photo.jpg",
    num_layers=4,
    resolution=640
)

# Save layers
for i, layer in enumerate(layers):
    layer.save(f"outputs/layer_{i}.png")
```

### Background Replacement:
```python
from qwen.background_replace import BackgroundReplacer

replacer = BackgroundReplacer()
result = replacer.replace_background(
    subject_image="layers/layer_1_subject.png",
    new_background="backgrounds/beach.jpg",
    output_path="outputs/composite.png"
)
```

---

## 🎨 USE CASES FOR MYLARA

### 1. Carousel Generation
**Workflow:**
1. Start with MYLARA product image
2. Decompose into layers (product, background, text space)
3. Generate 5-6 variations:
   - Different backgrounds
   - Different compositions
   - Same product, different context
4. Assemble into carousel

**Value:** 1 image → 6 carousel slides automatically

### 2. UGC Video Production
**Workflow:**
1. Generate MYLARA avatar image
2. Decompose into layers (avatar, background)
3. Replace background with video scenes
4. Create lip-sync video with Hedra
5. Composite layers for final output

**Value:** Reuse same avatar across unlimited scenes

### 3. Ad Creative Variations
**Workflow:**
1. Decompose hero image
2. Create 100 variations:
   - Different backgrounds
   - Different color schemes
   - Different compositions
3. A/B test all variations

**Value:** $0.50 per variation vs $350 traditional

---

## 📊 SUCCESS METRICS

- [ ] Successfully decompose MYLARA images
- [ ] Generate 10+ carousel variations
- [ ] Process batch of 50 images
- [ ] Integrate with existing pipeline
- [ ] Quality acceptable for publishing

---

## ⚠️ RISKS & MITIGATION

| Risk | Mitigation |
|------|------------|
| Slow on CPU | Use GPU, batch overnight |
| Quality issues | Manual review pipeline |
| Layer misalignment | Post-processing alignment |
| Memory limits | Process in smaller batches |

---

## 🚀 NEXT STEPS

1. **Today:** Create basic module and test
2. **Tomorrow:** Integrate with carousel workflow
3. **This Week:** Batch processing and automation
4. **Next Week:** Advanced features and API

---

## 💰 EXPECTED ROI

**Traditional:** $350 per creative × 100 = $35,000
**With Qwen Layered:** $0.50 per creative × 100 = $50
**Savings:** 99.8% cost reduction

**Time:** 
- Traditional: 2-3 hours per creative
- Automated: 2-3 minutes per creative
- Speed improvement: 60x faster

---

*Implementation Plan - Qwen Image Layered - Feb 24, 2026*