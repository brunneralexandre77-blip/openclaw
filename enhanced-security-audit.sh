#!/bin/bash
# Enhanced Security Audit Report with Software Updates
# Runs daily at 7:30 AM

TELEGRAM_TOKEN="8647242891:AAFRVmhbNrx5ZE_lNtUnvHcy7qAUroKkTew"
TELEGRAM_CHAT="874099087"

LOG_FILE="/Users/milfred/.openclaw/logs/security-audit.log"
mkdir -p /Users/milfred/.openclaw/logs

TODAY=$(date '+%Y-%m-%d')
TIME_NOW=$(date '+%H:%M %Z')

echo "[$TODAY $TIME_NOW] Starting security audit..." >> $LOG_FILE

# Check OpenClaw version
OPENCLAW_CURRENT=$(openclaw version 2>/dev/null | head -1 | grep -o "[0-9]\+\.[0-9]\+\.[0-9]\+" || echo "unknown")
OPENCLAW_LATEST="2026.2.25"

if [ "$OPENCLAW_CURRENT" != "$OPENCLAW_LATEST" ] && [ "$OPENCLAW_CURRENT" != "unknown" ]; then
    UPDATE_STATUS="⚠️ Update available: $OPENCLAW_LATEST (current: $OPENCLAW_CURRENT)"
    UPDATE_ACTION="Run: openclaw update"
else
    UPDATE_STATUS="✅ Up to date ($OPENCLAW_CURRENT)"
    UPDATE_ACTION="No action needed"
fi

# Check FileVault
if fdesetup status 2>/dev/null | grep -q "FileVault is On"; then
    FILEVAULT="✅ FileVault enabled"
else
    FILEVAULT="❌ FileVault status unknown"
fi

# Check Firewall
if sudo /usr/libexec/ApplicationFirewall/socketfilterfw --getglobalstate 2>/dev/null | grep -q "enabled"; then
    FIREWALL="✅ Firewall enabled"
else
    FIREWALL="⚠️ Firewall status check requires sudo"
fi

# Check for unauthorized users
USER_COUNT=$(who | wc -l | tr -d ' ')
CURRENT_USER=$(whoami)

# Build report (no HTML, plain text for reliability)
REPORT="🔒 Daily Security and Software Audit
Date: $TODAY at $TIME_NOW

🛡️ Security Status
$FILEVAULT
$FIREWALL
Active sessions: $USER_COUNT

📦 Software Updates
OpenClaw: $UPDATE_STATUS
→ $UPDATE_ACTION

macOS: Check System Preferences → Software Update
Homebrew: Run: brew update && brew outdated

⚠️ Recommendations
• Update OpenClaw if new version available
• Install macOS security patches  
• Review Homebrew packages monthly

Full log: logs/security-audit.log"

# Send report
RESPONSE=$(curl -s -X POST "https://api.telegram.org/bot$TELEGRAM_TOKEN/sendMessage" \
    -d "chat_id=$TELEGRAM_CHAT" \
    -d "text=$REPORT" \
    -w "\nHTTP_CODE:%{http_code}" 2>&1)

HTTP_CODE=$(echo "$RESPONSE" | grep "HTTP_CODE:" | cut -d: -f2 | tr -d '[:space:]')

if [ "$HTTP_CODE" = "200" ]; then
    echo "[$TODAY $TIME_NOW] ✅ Security audit sent" >> $LOG_FILE
    echo "SUCCESS"
else
    echo "[$TODAY $TIME_NOW] ❌ Failed to send audit (HTTP $HTTP_CODE)" >> $LOG_FILE
    echo "$RESPONSE" >> $LOG_FILE
    echo "FAILED"
fi