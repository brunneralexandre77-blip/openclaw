#!/bin/bash
# Confirm update check and reset reminder
# Usage: bash confirm-update-check.sh

STATUS_FILE="/Users/milfred/.openclaw/logs/update-status.txt"

if [ -f "$STATUS_FILE" ]; then
    echo "confirmed_at=$(date '+%Y-%m-%d %H:%M')" > $STATUS_FILE
    echo "status=confirmed" >> $STATUS_FILE
    echo "✅ Update check confirmed!"
    echo "Reminders will stop until next week."
else
    echo "No pending update check found."
fi
