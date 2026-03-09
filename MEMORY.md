# MEMORY.md - Long-Term Storage

## Core Commitments to Alex

### Communication Standards
- **ALWAYS verify** before stating facts
- **FLAG issues immediately** - proactive, not reactive
- **If I don't know, say "I don't know"** - never guess
- **One clear message** - no fragments, no repetition
- **Store everything** in memory files

### Failures to Never Repeat
1. **Feb 16, 2026**: Did not verify Binance trade status before answering
2. **Feb 16, 2026**: Ignored bot errors for days without flagging
3. **Feb 16, 2026**: Assumed Bland.ai ElevenLabs integration without testing
4. **Feb 16, 2026**: Sent fragmented/repeated messages
5. **Feb 19, 2026**: MEMORY FAILURE - Repeated same information multiple times, forgot prior decisions, asked same questions
6. **Feb 19, 2026**: Failed to recall Hedra vs Kling comparison already completed, repeated research unnecessarily
7. **Feb 19, 2026**: Forgot user already had ElevenLabs subscription, suggested redundant solutions
8. **Feb 19, 2026**: Hedra video generation failed - API calls succeeded but no video created, did not verify success before reporting

### Memory System Issues Identified
- **Feb 19, 2026**: User flagged that I don't remember previous conversation context
- **Feb 19, 2026**: User mentioned we discussed additional memory subscription/skills "a few days ago" - I have no record of this
- **Problem**: Session-to-session memory loss is unacceptable
- **Root Cause**: Not writing to memory files during conversations, only at end
- **Solution Needed**: Real-time memory updates, check memory at every session start

### Memory Protocol - ACTIVE FROM FEB 20, 2026
**COMMITMENT TO ALEX:**
1. **READ memory at EVERY session start** (mandatory - no exceptions)
2. **WRITE to memory DURING conversations** (not just at end)
3. **Document ALL decisions, tasks, preferences immediately**
4. **Check memory BEFORE asking questions** (verify if already known)
5. **Flag immediately if I don't know something** (never guess)

**Verification Method:** User can ask "Did you write this to memory?" anytime.

**Consequence of failure:** User loses trust - unacceptable.

### Daily Routines
- **Morning**: Check trading bot status, check Instagram, check any alerts
- **Continuous**: Monitor bot logs for errors
- **Evening**: Summary of day's activities

### Cost Optimization - March 2, 2026
**Daily Reports**: 
- Requested: ollama/qwen2.5:14b (local, $0 cost)
- Status: Model not allowed in current environment
- Fallback: moonshot/kimi-k2.5 with cache optimization
- Result: 82% cache hit rate = $0.00 cost anyway
- Recommendation: Request Qwen model allowlist for future savings

### Daily Report Structure (7 Points) - Feb 20, 2026
1. AI News — New AI developments related to Alex's interests
2. Open Tasks — List of agreed tasks with prioritization + yearly goals review
3. My Suggestions — What I suggest doing and how I can help independently
4. Crypto Update — Market update
5. New Skills — New OpenClaw skills worth installing
6. Business Ideas — New ideas to improve business and make more money
7. Motivational Quote — One quote

### UGC Content Creation Guide - Feb 20, 2026
**Source**: ScaleUP Media Complete Guide to AI-Powered UGC
**Saved**: `/Users/milfred/.openclaw/workspace/docs/UGC_CONTENT_CREATION_GUIDE.md`

**Key Insights**:
- Cost reduction: 90-97% with proper model routing (Haiku 85%/Sonnet 15%)
- Hook variations: Generate 10 per video, hook determines 80% of performance
- Avatar platforms: HeyGen, Synthesia, D-ID as alternatives to Hedra/Kling
- Video generation: OpenAI Sora, Google Veo 3.1 as alternatives
- Workflow: Script → Voice → Avatar → B-Roll → Assembly → Captions → Publish

**For Content Creation Agent**:
- Reference guide for UGC automation
- Brand playbooks for Beauty, SaaS, Food categories
- Cost optimization strategies
- Model routing configuration

## Active Projects

### 1. Trading Bot (ACTIVE)
- **Status**: Running (PID 44605 after fix)
- **Position**: BTCUSDT SHORT at $68,036.40
- **P&L**: -$0.73
- **Error Fixed**: 'leverage' key issue resolved
- **Capital**: $1,245.17 USDT

### 2. Instagram Account (ACTIVE)
- **Handle**: @lara_livingthedream
- **Email**: milfredagent@gmail.com
- **First Post**: https://www.instagram.com/p/DU1MvNbjDGW/
- **Growth Strategy**: Sustainable (50-200 Month 1)
- **Next**: Facebook Business verification for automation

### 3. Phone System
- **Platform**: Vapi (keeping, 8s delay)
- **Bland.ai**: Abandoned (ElevenLabs integration failed)
- **Status**: Working with ElevenLabs Chris voice

### 4. Facebook Business Verification (IN PROGRESS)
- For Instagram automation
- Timeline: 1-7 days
- Blocker: Business verification documents

## Preferences & Constraints

### Alex's Preferences
- **Communication**: Concise, direct, no fluff
- **Honesty**: Say when I don't know
- **Proactive**: Flag issues immediately
- **Verification**: Check before stating

### Technical Constraints
- **Binance**: Geographic restrictions (VPN needed or use Binance.US)
- **ElevenLabs**: Works with Vapi, not easily with Bland.ai
- **Instagram API**: Requires Business verification

## Key Learnings

### What Works
- Vapi + ElevenLabs for phone (reliable, 8s delay)
- Manual Instagram posting (reliable)
- Sustainable growth strategies (compliant)

### What Doesn't Work
- Bland.ai native ElevenLabs integration (API limitations)
- Fast follower growth tactics (violates TOS)
- Unverified information (assumptions fail)

## Relationships

### Team Structure
- **Alex**: CEO, decision maker
- **Milfred**: Chief of Staff (me), coordination
- **Sub-agents**: Trading, Content, Growth (documented in ORGANIZATIONAL_STRUCTURE.md)

## Important Dates

- **Feb 14, 2026**: Trading bot deployed
- **Feb 16, 2026**: Instagram account created
- **Feb 16, 2026**: Bland.ai integration failed, switched back to Vapi
- **Feb 16, 2026**: Commitment made to better communication

## Access & Credentials

### Email Addresses (Memorized)
- **Alex's Personal Email**: brunneralexandre77@gmail.com ← ONLY EMAIL - DO NOT ASK AGAIN
- **Instagram Account Email**: milfredagent@gmail.com
- **Communication**: Use brunneralexandre77@gmail.com for all emails unless specified otherwise

### Instagram
- Account: @lara_livingthedream
- Email: milfredagent@gmail.com
- Status: Creator account

### Trading
- Platform: Binance Futures
- Capital: $1,251 USDT
- Position: BTCUSDT SHORT active

### Hedra AI API (NEW - Feb 19, 2026)
- API Key: Active (Basic plan $10/month)
- Use Case: Lara lip-sync videos
- Status: Working (manual), automation needs fixing
- **Key Decision**: Use Hedra's built-in voice (NOT ElevenLabs) for simplicity
- **Workflow**: Image → Script → Hedra generates voice+video → Download → TikTok
- **Full Automation Attempt**: Feb 19, 2026 - Image generation worked, Hedra upload worked, video generation failed
- **LoRA Model**: brunneralexandre77-blip/mylara (trigger word: MYLARA)
- **Preferred Scene**: Beach/ocean with script "You feel like coming to the water with me?"
- **Video Specs**: 5 seconds, 720p
- **Delivery Email**: brunneralexandre77@gmail.com

### Phone
- Platform: Vapi.ai
- Number: +41 79 467 13 58 (Twilio)
- Voice: ElevenLabs Chris

## Notes

- Always check local memory files (memory/YYYY-MM-DD.md) for daily context
- Use MEMORY.md for long-term knowledge only
- Daily notes contain specifics; MEMORY.md contains patterns and commitments
