#!/bin/bash
# Freqtrade Health Check
# Replaces Gordon health check

TELEGRAM_TOKEN="8647240891:AAFRVmhbNrx5ZE_lNtUnvHcy7qAUroKkTew"
TELEGRAM_CHAT="874099087"

LOG_FILE="/Users/milfred/.openclaw/logs/freqtrade-health.log"
mkdir -p /Users/milfred/.openclaw/logs

DATE=$(date '+%Y-%m-%d %H:%M')

# Check if Freqtrade is running
PID=$(pgrep -f "freqtrade trade")

if [ -n "$PID" ]; then
    echo "[$DATE] ✅ Freqtrade running (PID: $PID)" >> $LOG_FILE
    
    # Check if log file is being updated
    if [ -f "/Users/milfred/freqtrade/user_data/logs/freqtrade_live.log" ]; then
        LOG_AGE=$(stat -f %m "/Users/milfred/freqtrade/user_data/logs/freqtrade_live.log" 2>/dev/null)
        CURRENT_TIME=$(date +%s)
        AGE_DIFF=$((CURRENT_TIME - LOG_AGE))
        
        if [ $AGE_DIFF -gt 900 ]; then  # 15 minutes
            echo "[$DATE] ⚠️ Freqtrade log stale (${AGE_DIFF}s)" >> $LOG_FILE
            curl -s -X POST "https://api.telegram.org/bot$TELEGRAM_TOKEN/sendMessage" \
                -d "chat_id=$TELEGRAM_CHAT" \
                -d "text=⚠️ Freqtrade Alert: No log activity for 15+ minutes. PID: $PID" > /dev/null 2>&1
        fi
    fi
else
    echo "[$DATE] 🚨 Freqtrade NOT RUNNING" >> $LOG_FILE
    curl -s -X POST "https://api.telegram.org/bot$TELEGRAM_TOKEN/sendMessage" \
        -d "chat_id=$TELEGRAM_CHAT" \
        -d "text=🚨 URGENT: Freqtrade is NOT RUNNING! Check immediately." > /dev/null 2>&1
fi
