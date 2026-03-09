#!/bin/bash
# Show Ollama Models Script
# Run this to see all available AI models on your Mac

echo "=============================================="
echo "🧠 OLLAMA MODELS ON YOUR MAC"
echo "=============================================="
echo ""

# Check if Ollama API is running
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "✅ Ollama is running on port 11434"
    echo ""
    
    # Show models
    curl -s http://localhost:11434/api/tags | python3 -c "
import json,sys
data=json.load(sys.stdin)
print('📦 Available Models:')
print('=' * 50)
for m in data.get('models',[]):
    name = m['name']
    size_gb = m.get('size', 0) / 1e9
    params = m.get('details',{}).get('parameter_size','N/A')
    family = m.get('details',{}).get('family','N/A')
    
    print(f'\n  🎯 {name}')
    print(f'     Size: {size_gb:.1f} GB')
    print(f'     Parameters: {params}')
    print(f'     Family: {family}')
"
    echo ""
    echo "💡 Usage:"
    echo "  - Qwen 2.5 14B: Good for complex tasks, reasoning"
    echo "  - Llama 3.1 8B: Good for embeddings, simple tasks"
    echo ""
    echo "🚀 To use in Python:"
    echo '  curl http://localhost:11434/api/generate -d "{\"model\":\"qwen2.5:14b\",\"prompt\":\"Hello\"}"'
    
else
    echo "❌ Ollama is not running"
    echo ""
    echo "To start Ollama:"
    echo "  1. Open Applications folder"
    echo "  2. Double-click Ollama.app"
    echo "  3. Wait for it to start (menu bar icon)"
fi

echo ""
echo "=============================================="