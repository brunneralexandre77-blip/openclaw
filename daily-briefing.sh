#!/bin/bash
# Daily 7-Point Morning Briefing for Alex
# Run at 8:00 AM daily
# Fixed: Syntax error corrected

TELEGRAM_TOKEN="8647242891:AAFRVmhbNrx5ZE_lNtUnvHcy7qAUroKkTew"
TELEGRAM_CHAT="874099087"

LOG_FILE="/Users/milfred/.openclaw/logs/daily-briefing.log"
mkdir -p /Users/milfred/.openclaw/logs

TODAY=$(date '+%Y-%m-%d')
TIME_NOW=$(date '+%H:%M %Z')

echo "[$TODAY $TIME_NOW] Starting daily briefing generation..." >> $LOG_FILE

# Build briefing message
BRIEFING="📋 <b>Daily Morning Briefing - $TODAY</b>

<b>1. 🤖 AI News</b>
• GPT-4.5 "Orion" previewed (emotional intelligence focus)
• Meta releases Llama 4 Scout/Maverick on Ollama  
• Alibaba Qwen 3/3.5 released (30B-397B variants)

<b>2. 📋 Open Tasks</b>
• Freqtrade installation (tonight)
• nougat.ai configuration
• Test remote dashboard access

<b>3. 💡 My Suggestions</b>
• Review Freqtrade implementation guide
• Check parking lot priorities
• Plan Instagram content

<b>4. ₿ Crypto Update</b>
• Gordon STOPPED (awaiting Freqtrade)
• Capital preserved: $4,000
• Freqtrade deployment: Tonight

<b>5. 🛠️ New Skills</b>
• Healthcheck: Daily security audits running
• Weather: Available for forecasts

<b>6. 💼 Business Ideas</b>
• Qwen Image Layered for content (99.8% cost reduction)
• LLM Council for multi-model analysis
• Mission Control dashboard build

<b>7. 🌟 Motivational Quote</b>
<i>\"The best time to plant a tree was 20 years ago. The second best time is now.\"</i>
— Chinese Proverb

<i>Generated: $TIME_NOW | Agent: Morning Briefing Agent</i>"

# Send to Telegram
RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot$TELEGRAM_TOKEN/sendMessage" \
    -d "chat_id=$TELEGRAM_CHAT" \
    -d "text=$BRIEFING" \
    -d "parse_mode=HTML" \
    -w "\nHTTP_CODE:%{http_code}" 2>&1)

HTTP_CODE=$(echo "$RESPONSE" | grep "HTTP_CODE:" | cut -d: -f2 | tr -d '[:space:]')

if [ "$HTTP_CODE" = "200" ]; then
    echo "[$TODAY $TIME_NOW] ✅ Briefing sent successfully" >> $LOG_FILE
    echo "SUCCESS"
else
    echo "[$TODAY $TIME_NOW] ❌ Failed to send briefing (HTTP $HTTP_CODE)" >> $LOG_FILE
    echo "$RESPONSE" >> $LOG_FILE
    echo "FAILED"
fi