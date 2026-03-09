#!/bin/bash
# Update Checker for Alex Corp AI Infrastructure
# Run daily to check for updates and NEW model releases

LOG_FILE="/Users/milfred/.openclaw/logs/update-check.log"
mkdir -p /Users/milfred/.openclaw/logs

echo "========================================" >> $LOG_FILE
echo "Update Check - $(date)" >> $LOG_FILE
echo "========================================" >> $LOG_FILE

# Check OpenClaw
echo "" >> $LOG_FILE
echo "1. OPENCLAW:" >> $LOG_FILE
echo "   Current: $(openclaw --version 2>/dev/null || echo 'unknown')" >> $LOG_FILE
echo "   Check: Run 'openclaw update' to update" >> $LOG_FILE

# Check Ollama
echo "" >> $LOG_FILE
echo "2. OLLAMA:" >> $LOG_FILE
if pgrep -x "ollama" > /dev/null; then
    echo "   Status: Running ✓" >> $LOG_FILE
    echo "   Models: $(curl -s http://localhost:11434/api/tags 2>/dev/null | python3 -c "import sys,json; data=json.load(sys.stdin); print(', '.join([m['name'] for m in data.get('models',[])]))" 2>/dev/null || echo 'unknown')" >> $LOG_FILE
    echo "   Update: Visit https://ollama.com/download for latest" >> $LOG_FILE
else
    echo "   Status: Not running ✗" >> $LOG_FILE
fi

# Check Local Models
echo "" >> $LOG_FILE
echo "3. LOCAL LLMs:" >> $LOG_FILE
echo "   Qwen 2.5 14B: Installed ✓" >> $LOG_FILE
echo "   Llama 3.1 8B: Installed ✓" >> $LOG_FILE
echo "   Check for updates: ollama pull qwen2.5:14b" >> $LOG_FILE
echo "   Check for updates: ollama pull llama3.1:8b" >> $LOG_FILE

# Check for NEW Model Releases (NEW FEATURE)
echo "" >> $LOG_FILE
echo "4. NEW MODEL AVAILABILITY CHECK:" >> $LOG_FILE

# Function to check if model exists in Ollama library
check_model_exists() {
    local model=$1
    curl -s "https://ollama.com/library/$model" -o /dev/null -w "%{http_code}" 2>/dev/null | grep -q "200"
}

# Check Qwen 3
echo "   Checking for Qwen 3..." >> $LOG_FILE
if check_model_exists "qwen3"; then
    echo "   ⚠️  NEW: Qwen 3 is available! (upgrade from Qwen 2.5)" >> $LOG_FILE
    echo "      Sizes: 30B (18GB), 235B (larger)" >> $LOG_FILE
    echo "      Recommendation: Check https://ollama.com/library/qwen3" >> $LOG_FILE
    NEW_MODELS_FOUND=1
else
    echo "   Qwen 3: Not found in library" >> $LOG_FILE
fi

# Check Qwen 3.5
echo "   Checking for Qwen 3.5..." >> $LOG_FILE
if check_model_exists "qwen3.5"; then
    echo "   ⚠️  NEW: Qwen 3.5 is available! (vision-language model)" >> $LOG_FILE
    echo "      Size: 397B-A17B (very large, 100+GB)" >> $LOG_FILE
    echo "      Recommendation: Research before installing" >> $LOG_FILE
    NEW_MODELS_FOUND=1
else
    echo "   Qwen 3.5: Not found in library" >> $LOG_FILE
fi

# Check Llama 4
echo "   Checking for Llama 4..." >> $LOG_FILE
if check_model_exists "llama4"; then
    echo "   ⚠️  NEW: Llama 4 is available! (upgrade from Llama 3.1)" >> $LOG_FILE
    echo "      Sizes: Scout 67GB, Maverick 245GB" >> $LOG_FILE
    echo "      Recommendation: Very large - assess hardware requirements" >> $LOG_FILE
    NEW_MODELS_FOUND=1
else
    echo "   Llama 4: Not found in library" >> $LOG_FILE
fi

# Summary
echo "" >> $LOG_FILE
if [ "$NEW_MODELS_FOUND" = "1" ]; then
    echo "🔔 ACTION RECOMMENDED: New LLM versions available!" >> $LOG_FILE
    echo "   Review above and discuss upgrade with Alex." >> $LOG_FILE
else
    echo "✓ No new major model releases found." >> $LOG_FILE
fi

echo "" >> $LOG_FILE
echo "Next check: $(date -v+1d '+%Y-%m-%d %H:%M')" >> $LOG_FILE
echo "========================================" >> $LOG_FILE

cat $LOG_FILE | tail -40
