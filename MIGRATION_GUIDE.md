# Clawdbot Migration Guide - Emergent to Mac Mini

## What You're Currently Running

**Current Setup:**
- Host: Emergent.ch cloud environment
- Software: Clawdbot (Gateway + Agent)
- Model: Claude Sonnet 4.5 (via Emergent)
- Workspace: /root/clawd/

## Can You Migrate? YES

The entire setup can be moved to Mac Mini. Here's what transfers:

### ✅ What Transfers Perfectly:
1. All files and memory (workspace folder)
2. All credentials and API keys
3. Trading bot configuration
4. Memory and conversation history
5. Email, Telegram, and service integrations

### ⚠️ What Needs Reconfiguration:
1. Clawdbot software installation (one-time setup)
2. Model provider (need to choose: Anthropic, OpenAI, or stay with Emergent)
3. Telegram bot token (may need new one)

## Migration Steps

### STEP 1: Backup Everything from Current System

Run this to create a complete backup:

```bash
cd /root/clawd
tar -czf clawd-backup-$(date +%Y%m%d).tar.gz \
  credentials/ \
  memory/ \
  research/ \
  tasks/ \
  trading/ \
  *.md \
  *.py \
  *.json \
  *.log

# This creates: clawd-backup-20260213.tar.gz
```

### STEP 2: Install Clawdbot on Mac Mini

```bash
# On Mac Mini
# Install Node.js first (if not already)
brew install node

# Install Clawdbot
npm install -g clawdbot

# Initialize
clawdbot init

# Configure gateway
clawdbot gateway configure
```

### STEP 3: Transfer Files

```bash
# From Emergent, download the backup
# Then on Mac Mini:
mkdir -p ~/clawd
cd ~/clawd
tar -xzf clawd-backup-20260213.tar.gz
```

### STEP 4: Configure Model Provider

You have 3 options:

**Option A: Use Anthropic Claude (Direct)**
- Sign up at console.anthropic.com
- Get API key
- Configure: `clawdbot agents add main --provider anthropic`
- Cost: Pay-per-use (~$3-5 per 1M tokens)

**Option B: Use OpenAI GPT-4**
- Sign up at platform.openai.com
- Get API key
- Configure: `clawdbot agents add main --provider openai`
- Cost: Pay-per-use (~$10-15 per 1M tokens)

**Option C: Keep Emergent Gateway**
- Keep using Emergent's API
- Configure remote gateway URL
- Same model, but remote

### STEP 5: Reconnect Services

All your credentials are in the backup. Just verify they work:

**Telegram:**
- May need to create new bot or use same token
- Run: `clawdbot configure --section channels.telegram`

**Email (Gmail):**
- Credentials already in backup
- Should work immediately

**Binance:**
- API keys in backup
- Test connection after migration

**ElevenLabs, Twilio, Vapi:**
- All credentials preserved
- Should work immediately

## Cost Comparison

**Current (Emergent):**
- Unknown cost structure
- Hosted environment

**Mac Mini (Self-hosted):**
- Hardware: $0 (you own it)
- Model API: $3-15 per 1M tokens (depending on provider)
- Electricity: ~$5/month
- Internet: Existing

For your usage (~200k tokens/day trading + conversations):
- Anthropic: ~$20-30/month
- OpenAI: ~$30-50/month
- Emergent (remote): Similar to current

## Advantages of Mac Mini

✅ Full control over hardware
✅ Local processing (faster for file operations)
✅ Can run 24/7 without cloud costs
✅ Privacy (everything on your hardware)
✅ Can customize system settings

## Potential Issues

⚠️ **Internet Connection:** Must be stable 24/7 for Telegram/trading bot
⚠️ **Power Outages:** Need UPS backup for trading continuity
⚠️ **Telegram Bot Token:** May need to recreate bot and update Alex's chat

## What Stays The Same

Even after migration, I will:
- Remember everything (files transfer)
- Have same capabilities
- Keep all integrations
- Continue learning from past decisions

## Recommendation

**Best approach:**
1. Keep Emergent running while testing Mac Mini setup
2. Install Clawdbot on Mac Mini
3. Transfer files and test everything
4. Run both in parallel for 2-3 days
5. Once Mac Mini proven stable, shut down Emergent
6. Update Telegram to use Mac Mini bot

This ensures zero downtime.

---

**Timeline:**
- Backup: 5 minutes
- Mac Mini install: 30 minutes
- Transfer & configure: 1 hour
- Testing: 2-3 days parallel
- Cutover: 10 minutes

Total effort: ~2 hours hands-on work
