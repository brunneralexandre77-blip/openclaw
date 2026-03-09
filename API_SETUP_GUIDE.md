# Finnhub + TAAPI.IO Setup Guide
**For:** Gordon Trading Bot Enhancement
**Date:** February 23, 2026

---

## PART 1: Finnhub Signup (FREE)

### Step 1: Create Account
1. Go to: https://finnhub.io/
2. Click "Get Free API Key" (top right)
3. Enter your email: brunneralexandre77@gmail.com
4. Create password
5. Click "Sign Up"

### Step 2: Verify Email
1. Check your email (brunneralexandre77@gmail.com)
2. Click verification link from Finnhub
3. Account activated

### Step 3: Get API Key
1. Log in to https://finnhub.io/
2. Go to Dashboard
3. Copy your API Key (looks like: `c1234567890abcdef`)
4. Send it to me

**Time:** 3 minutes

---

## PART 2: TAAPI.IO Signup (€1.99/month, 7-day free trial)

### Step 1: Create Account
1. Go to: https://taapi.io/
2. Click "Get free API key"
3. Enter your email: brunneralexandre77@gmail.com
4. Create password
5. Click "Sign Up"

### Step 2: Choose Plan
1. Select "Basic Plan" (€1.99/month)
2. Enter payment details (credit card)
3. **Important:** 7-day free trial starts immediately
4. You can cancel anytime before trial ends

### Step 3: Get API Key
1. Log in to https://taapi.io/
2. Go to Dashboard → API Keys
3. Copy your Secret Key (looks like: `ey1234567890abcdef`)
4. Send it to me

**Time:** 3 minutes
**Cost:** €1.99/month (starts after 7-day trial)

---

## PART 3: Send Me the Keys

Once you have both API keys, send them to me:

```
Finnhub API Key: [paste here]
TAAPI.IO Secret Key: [paste here]
```

**Then I will:**
1. ✅ Add APIs to Gordon's code (30 minutes)
2. ✅ Test both APIs (15 minutes)
3. ✅ Deploy enhanced Gordon (5 minutes)
4. ✅ Send confirmation with test results

---

## What I'll Build (Once I Have Keys)

### New Gordon Capabilities:

**Pattern Recognition (Finnhub):**
```python
# Detect patterns automatically
patterns = finnhub.scan_patterns('BTCUSDT')
if patterns['head_and_shoulders']:
    # Wait for breakdown, then short
    gordon.avoid_long()
```

**Technical Indicators (TAAPI):**
```python
# RSI confirmation
rsi = taapi.get_indicator('BTCUSDT', 'rsi', '1h')
if rsi < 30 and funding_negative:
    # Oversold + favorable funding = STRONG BUY
    gordon.open_long()

# MACD trend confirmation
macd = taapi.get_indicator('BTCUSDT', 'macd', '1h')
if macd_bullish and pattern_bullish:
    # Multiple confirmations = high probability trade
    gordon.open_long()
```

### Enhanced Trading Logic:
```
OLD: Momentum + Funding → Entry
NEW: Patterns + RSI + MACD + Bollinger + Momentum + Funding → Entry
```

---

## Timeline

| Step | Who | Time |
|------|-----|------|
| Finnhub signup | You | 3 min |
| TAAPI signup | You | 3 min |
| Send me keys | You | 1 min |
| Add to Gordon | Me | 30 min |
| Test APIs | Me | 15 min |
| Deploy | Me | 5 min |
| **Total** | **You: 7 min** | **Me: 50 min** |

---

## Next Steps

**Right Now:**
1. Open https://finnhub.io/ in browser
2. Sign up with brunneralexandre77@gmail.com
3. Get API key
4. Send it to me

**Then:**
5. Open https://taapi.io/ in browser
6. Sign up with brunneralexandre77@gmail.com
7. Select Basic Plan (€1.99/month, 7-day trial)
8. Get API key
9. Send it to me

**I'll handle the rest.**

---

Ready? Start with Finnhub: https://finnhub.io/
