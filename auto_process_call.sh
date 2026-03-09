#!/bin/bash
# Post-Call Auto-Processor
# This script runs automatically after each Vapi.ai call to process the transcript

CALL_ID=$1

if [ -z "$CALL_ID" ]; then
    echo "Usage: ./auto_process_call.sh <call_id>"
    exit 1
fi

echo "🔄 Auto-processing call: $CALL_ID"
echo "Time: $(date)"

# Wait a few seconds for call to fully complete
sleep 5

# Run the post-call workflow
python3 /Users/milfred/.openclaw/workspace/post_call_workflow.py "$CALL_ID"

# Log completion
echo "✅ Post-call processing complete for $CALL_ID" >> /Users/milfred/.openclaw/workspace/call_processing.log

echo "✅ Done!"
