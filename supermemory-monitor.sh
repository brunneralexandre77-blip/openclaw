#!/bin/bash
# Supermemory Usage Monitor
# Runs daily to check API usage

LOG_FILE="$HOME/.openclaw/logs/supermemory-usage.log"
ALERT_THRESHOLD=8000  # Alert at 80% of 10,000 limit

# Get current usage (if API available)
# This is a placeholder - actual API call would go here
USAGE_ESTIMATE=$(grep -c "supermemory" "$HOME/.openclaw/workspace/memory/"*.md 2>/dev/null || echo "0")

echo "$(date): Supermemory usage check" >> "$LOG_FILE"
echo "  Estimated calls today: $USAGE_ESTIMATE" >> "$LOG_FILE"

# Send alert if approaching limit
if [ "$USAGE_ESTIMATE" -gt "$ALERT_THRESHOLD" ]; then
    echo "⚠️  ALERT: Supermemory usage at ${USAGE_ESTIMATE}/10000" >> "$LOG_FILE"
    # Could send Telegram notification here
fi
