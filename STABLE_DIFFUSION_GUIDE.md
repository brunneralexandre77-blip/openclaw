# Stable Diffusion Setup Guide - Alex Corp AI Persona

## 🚀 Current Status
Installation in progress... (~20-30 minutes total)

## 📍 Installation Location
`/Users/milfred/stable-diffusion/stable-diffusion-webui/`

## 🎨 STEP-BY-STEP: Creating Your AI Persona

### Step 1: Start Stable Diffusion (After installation completes)
```bash
cd /Users/milfred/stable-diffusion/stable-diffusion-webui
./webui.sh --precision full --no-half
```

Access at: http://localhost:7860

### Step 2: Download Required Extensions
1. Open web interface
2. Go to **Extensions** tab
3. Click **Available** sub-tab
4. Search and install:
   - **ControlNet** (for poses)
   - **IP-Adapter** (for face consistency)
   - **After Detailer** (for face detail improvement)

### Step 3: Download Models

**Base Model (Photorealistic):**
- Model: **Realistic Vision V6.0** or **EpicRealism**
- Place in: `models/Stable-diffusion/`
- Download from: civitai.com

**IP-Adapter Models (for consistency):**
- **ip-adapter-plus-face_sd15.bin**
- **ip-adapter_sd15.bin**
- Place in: `extensions/sd-webui-controlnet/models/`

### Step 4: Create Base Face

**Prompt Template:**
```
portrait of a beautiful woman, (detailed face:1.2), (realistic skin texture:1.1), 
professional photography, soft lighting, 8k uhd, dslr, high quality, film grain

Negative prompt:
painting, drawing, illustration, cartoon, anime, 3d render, cgi, unrealistic, 
duplicate, blurry, low quality, distorted face

Steps: 30
Sampler: DPM++ 2M Karras
CFG Scale: 7
Size: 512x768
```

### Step 5: Use IP-Adapter for Consistency

1. Go to **ControlNet** section
2. Upload your base face image
3. Enable **IP-Adapter**
4. Select model: **ip-adapter-plus-face_sd15**
5. Set weight: 0.8-1.0
6. Generate with new prompts - same face guaranteed!

### Step 6: Control Poses with ControlNet

1. Enable **ControlNet**
2. Upload pose reference image (or use OpenPose)
3. Select **OpenPose** or **Canny** preprocessor
4. Generate - same face, new pose!

## 🎯 WORKFLOW EXAMPLE

### Creating 10 Different Images (Same Person):

**Image 1: Beach**
```
Prompt: woman at beach, sunset, bikini, (detailed face:1.2), sandy beach, ocean background
IP-Adapter: base_face.png (weight: 1.0)
```

**Image 2: Gym**
```
Prompt: woman at gym, workout clothes, fitness equipment, (detailed face:1.2)
IP-Adapter: base_face.png (weight: 1.0)
ControlNet: pose_image.png (gym pose)
```

**Image 3: Casual Coffee**
```
Prompt: woman at coffee shop, casual outfit, holding coffee cup, (detailed face:1.2)
IP-Adapter: base_face.png (weight: 1.0)
```

## ⚙️ OPTIMIZED SETTINGS FOR MAC MINI

**webui-user.sh modifications:**
```bash
export COMMANDLINE_ARGS="--precision full --no-half --skip-torch-cuda-test --upcast-sampling"
```

**For faster generation (lower quality):**
- Steps: 20-25
- Sampler: Euler a (faster)
- Size: 512x768 (portrait)

**For best quality (slower):**
- Steps: 40-50
- Sampler: DPM++ 2M Karras
- Size: 768x1024
- Enable Hires.fix

## 💡 PRO TIPS

1. **Save your base face** - This is your "seed" image
2. **Vary the weight** - 0.8 = some variation, 1.0 = exact same face
3. **Use After Detailer** - Auto-improves face details
4. **Batch generation** - Create 10-20 images at once
5. **Organize by theme** - Beach, gym, casual, professional, etc.

## 🔧 TROUBLESHOOTING

**"Out of memory" error:**
- Reduce image size to 512x768
- Close other applications
- Use --medvram flag

**Slow generation:**
- Normal on Mac Mini (1-3 minutes per image)
- Use Euler sampler for faster results
- Batch process overnight

**Face not consistent:**
- Increase IP-Adapter weight to 1.0
- Use ip-adapter-plus-face (better than base)
- Ensure base face is high quality

## 📊 EXPECTED RESULTS

**On Mac Mini M4:**
- 512x768 image: ~1-2 minutes
- 768x1024 image: ~2-4 minutes
- Batch of 10 images: ~15-30 minutes

**Quality:**
- 90-95% photorealistic
- Consistent face across all images
- Professional enough for social media

## 🎬 NEXT STEPS AFTER PHOTOS

1. Subscribe to **HeyGen** ($29/mo) for video
2. Use generated photos as base for HeyGen avatars
3. Create talking head videos
4. Post to social media with #AIGenerated tag

## 📞 SUPPORT

If issues:
1. Check Automatic1111 documentation
2. Check IP-Adapter GitHub issues
3. Restart with ./webui.sh --precision full --no-half

---

**Status:** Installation in progress...
**ETA:** ~20 minutes remaining
