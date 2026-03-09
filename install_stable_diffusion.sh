#!/bin/bash
# Install Stable Diffusion on Mac Mini for Alex Corp
# Optimized for photorealistic AI persona generation

echo "=============================================="
echo "🎨 Installing Stable Diffusion for AI Persona"
echo "=============================================="

# Create directory
mkdir -p /Users/milfred/stable-diffusion
cd /Users/milfred/stable-diffusion

# Clone Automatic1111 (easiest interface)
echo "📥 Downloading Stable Diffusion WebUI..."
git clone https://github.com/AUTOMATIC1111/stable-diffusion-webui.git

cd stable-diffusion-webui

# Install dependencies
echo "📦 Installing dependencies..."
brew install cmake protobuf rust python@3.10 git wget

# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate

# Install requirements
pip install -r requirements.txt

# Install IP-Adapter extension for consistency
echo "🔧 Installing IP-Adapter for face consistency..."
cd extensions
git clone https://github.com/Mikubill/sd-webui-controlnet.git
git clone https://github.com/civitai/sd_civitai_extension.git

cd ..

# Download Realistic Vision model (best for photorealism)
echo "📥 Downloading photorealistic model..."
mkdir -p models/Stable-diffusion
cd models/Stable-diffusion

# Download Realistic Vision V6.0
wget "https://civitai.com/api/download/models/130072" -O realisticVisionV60B1_v51VAE.safetensors

cd ../..

echo "=============================================="
echo "✅ Installation Complete!"
echo "=============================================="
echo ""
echo "To start:"
echo "  cd /Users/milfred/stable-diffusion/stable-diffusion-webui"
echo "  ./webui.sh --precision full --no-half"
echo ""
echo "Access at: http://localhost:7860"
echo ""
echo "Next steps:"
echo "1. Generate base face image"
echo "2. Use IP-Adapter to maintain consistency"
echo "3. Use ControlNet for poses"
echo ""
