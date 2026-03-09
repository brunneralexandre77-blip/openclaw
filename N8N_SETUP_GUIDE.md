# N8N Post-Call Workflow Setup

## Overview
This workflow connects Vapi.ai (phone calls) to OpenClaw, automatically processing call transcripts and sending notifications.

## What It Does
1. **Receives webhook** from Vapi.ai when a call ends
2. **Extracts** call data and transcript
3. **Screens** transcript for action items (booking, email, etc.)
4. **Saves** to local memory system
5. **Sends** Telegram notification

## Import Steps

### 1. Download Workflow File
- File: `n8n_post_call_workflow.json`
- Location: `/Users/milfred/.openclaw/workspace/`

### 2. Import to N8N
1. Go to https://alexbrunner.app.n8n.cloud
2. Click "Workflows" → "Import from File"
3. Select `n8n_post_call_workflow.json`
4. Click "Import"

### 3. Configure Credentials

#### Telegram Bot Credential
1. Go to Settings → Credentials
2. Click "New Credential"
3. Select "Telegram API"
4. Enter your bot token (from Telegram @BotFather)
5. Save credential
6. Copy the credential ID
7. Update the "Send Telegram Notification" node with this credential ID

### 4. Configure Webhook URL

#### Get Webhook URL
1. Open the imported workflow
2. Click on "Vapi Webhook" node
3. Copy the webhook URL (looks like: `https://alexbrunner.app.n8n.cloud/webhook/vapi-call-completed`)

#### Set Webhook in Vapi.ai
1. Go to Vapi.ai dashboard
2. Go to Settings → Webhooks
3. Add webhook URL: `https://alexbrunner.app.n8n.cloud/webhook/vapi-call-completed`
4. Select events: `call.ended`
5. Save

### 5. Activate Workflow
1. Click "Active" toggle in top right
2. Workflow is now live!

## How It Works

### Trigger
- Vapi.ai sends webhook when call ends
- Contains: call_id, transcript, duration, etc.

### Processing
```
Webhook → Extract Data → Screen Actions → Save Memory + Send Telegram
```

### Action Detection
The workflow detects these action types:
- `booking` - Restaurant/hotel reservations
- `call` - Phone call requests
- `email` - Email tasks
- `schedule` - Calendar/scheduling
- `purchase` - Buying items
- `research` - Look up information
- `create` - Create something new
- `update_config` - Configuration changes

## Test It

### Option 1: Test via N8N
1. Open workflow
2. Click "Execute Workflow"
3. Send test webhook payload

### Option 2: Make a Real Call
1. Use the quick_call.py script
2. End the call
3. Wait for Vapi.ai to send webhook
4. Check Telegram for notification

## Troubleshooting

### Webhook Not Received
- Check Vapi.ai webhook settings
- Verify webhook URL is correct
- Check N8N execution logs

### Telegram Not Sending
- Verify bot token is correct
- Check bot has access to chat
- Test bot directly in Telegram

### Memory Not Saving
- Ensure OpenClaw is running
- Check API endpoint URL
- Verify local memory system is active

## Comparison: Python vs N8N

| Feature | Python + Cron | N8N |
|---------|---------------|-----|
| **Location** | Local Mac | Cloud (n8n.cloud) |
| **Visual** | Code | Drag-and-drop |
| **Monitoring** | Logs | Dashboard |
| **Editing** | Edit code | Click nodes |
| **Reliability** | Cron-based | Webhook-based |
| **Both Active** | ✅ Yes | ✅ Yes (redundant) |

## Recommendation

Run **BOTH** systems:
- **Python workflow**: Local processing, no internet required
- **N8N workflow**: Cloud backup, visual monitoring

This ensures redundancy - if one fails, the other catches it.

## Files

- `n8n_post_call_workflow.json` - N8N workflow
- `post_call_workflow.py` - Python version
- `auto_call_processor.py` - Python cron processor

## Support

If issues:
1. Check N8N execution logs
2. Verify Vapi.ai webhook delivery
3. Test Telegram bot separately
4. Check OpenClaw API status
