#!/bin/bash
# Update check with confirmation tracking
# Usage: bash check-updates-with-confirm.sh

LOG_FILE="/Users/milfred/.openclaw/logs/update-check.log"
STATUS_FILE="/Users/milfred/.openclaw/logs/update-status.txt"
mkdir -p /Users/milfred/.openclaw/logs

echo "========================================" >> $LOG_FILE
echo "Update Check - $(date)" >> $LOG_FILE
echo "========================================" >> $LOG_FILE

# Check OpenClaw
echo "" >> $LOG_FILE
echo "1. OPENCLAW:" >> $LOG_FILE
echo "   Current: $(openclaw --version 2>/dev/null || echo 'unknown')" >> $LOG_FILE

# Check Ollama
echo "" >> $LOG_FILE
echo "2. OLLAMA:" >> $LOG_FILE
if pgrep -x "ollama" > /dev/null; then
    echo "   Status: Running ✓" >> $LOG_FILE
    echo "   Models: $(curl -s http://localhost:11434/api/tags 2>/dev/null | python3 -c "import sys,json; data=json.load(sys.stdin); print(', '.join([m['name'] for m in data.get('models',[])]))" 2>/dev/null || echo 'unknown')" >> $LOG_FILE
else
    echo "   Status: Not running ✗" >> $LOG_FILE
fi

# Update status file for tracking
echo "last_check=$(date '+%Y-%m-%d %H:%M')" > $STATUS_FILE
echo "status=pending_confirmation" >> $STATUS_FILE

cat $LOG_FILE | tail -25

echo ""
echo "✅ Update check complete!"
echo "⏳ Waiting for your confirmation..."
echo "Reply: 'updates checked' to confirm"
