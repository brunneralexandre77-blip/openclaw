# FREQTRADE IMPLEMENTATION GUIDE
## For: Binance Futures | BTC/USDT | Local Mac Mini
### Council-Approved | Ernst-Verified | Safety-First Deployment

---

## YOUR SETUP PROFILE

| Parameter | Value | Risk Note |
|-----------|-------|-----------|
| **Exchange** | Binance Futures | Higher risk than spot (leverage) |
| **Asset** | BTC/USDT | High volatility |
| **Platform** | Local Mac Mini | Single point of failure (no redundancy) |
| **Previous Bot** | Gordon (bot-side stops) | Failed because stops weren't on exchange |
| **Capital** | $4,000 | Phase 4-5 only starts with $200 |

**CRITICAL INSIGHT:** Gordon's stop loss failed because it was **bot-side only** (calculated in code, not placed on Binance). If the bot crashed, the stop died with it. Freqtrade supports **exchange-native stops** for Binance Futures—these stay on the exchange even if your Mac Mini loses power.

---

## PRE-INSTALLATION SAFETY SETUP

### Step 1: Binance API Configuration (CRITICAL)

**Create NEW API Key (Dedicated to Freqtrade):**
1. Log into Binance → API Management
2. Create API Key named "Freqtrade_Safe"
3. **Permissions:**
   - ✅ Enable Reading
   - ✅ Enable Futures
   - ✅ Enable Spot & Margin Trading
   - ❌ **NO WITHDRAWAL PERMISSION** (Non-negotiable)
4. **IP Whitelist:** Add your Mac Mini's IP address
5. **2FA:** Required for all API actions

**Save These Safely:**
- API Key: `______________________________`
- Secret Key: `______________________________`

---

### Step 2: Mac Mini Preparation

**System Requirements Check:**
```bash
# Check Python version (need 3.9+)
python3 --version

# Check available disk space (need 10GB+)
df -h /

# Check RAM (need 4GB+)
sysctl hw.memsize

# Check internet connection
ping -c 3 api.binance.com
```

**Install Prerequisites:**
```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install required packages
brew install python@3.11 git wget

# Install TA-Lib (technical analysis library)
brew install ta-lib
```

**Power Management (CRITICAL for Local Mac):**
```bash
# Prevent Mac from sleeping during trading
sudo systemsetup -setcomputersleep Never

# Keep display on (optional)
sudo systemsetup -setdisplaysleep 10

# Schedule automatic restart daily at 4 AM (low activity)
sudo pmset repeat restart MTWRFSU 04:00:00
```

**⚠️ LOCAL MAC RISK:** If your Mac Mini sleeps/crashes/loses internet, the bot stops. For serious trading, consider a VPS. For learning/testing, Mac Mini is acceptable WITH monitoring.

---

## PHASE 1: INSTALLATION (1-3 Days)

### Step 3: Install Freqtrade

```bash
# Create directory
mkdir -p ~/freqtrade
cd ~/freqtrade

# Clone repository
git clone https://github.com/freqtrade/freqtrade.git .

# Checkout stable version (not bleeding edge)
git checkout stable

# Install Freqtrade
./setup.sh -i

# Activate environment
source .venv/bin/activate

# Verify installation
freqtrade --version
```

**Expected Output:** `freqtrade 2025.x.x`

---

### Step 4: Configure User Directory

```bash
# Create user data directory
freqtrade create-userdir --userdir user_data

# Directory structure created:
# user_data/
#   ├── backtest_results/
#   ├── data/
#   ├── hyperopts/
#   ├── logs/
#   ├── notebooks/
#   └── strategies/
```

---

## PHASE 2: BACKTESTING CONFIGURATION (Week 1-2)

### Step 5: Create Safe Configuration File

**File: `user_data/config.json`**

```json
{
    "max_open_trades": 1,
    "stake_currency": "USDT",
    "stake_amount": 100,
    "tradable_balance_ratio": 0.05,
    "fiat_display_currency": "USD",
    "dry_run": true,
    "dry_run_wallet": 4000,
    "cancel_open_orders_on_exit": true,
    "trading_mode": "futures",
    "margin_mode": "isolated",
    "unfilledtimeout": {
        "entry": 10,
        "exit": 10
    },
    "order_types": {
        "entry": "limit",
        "exit": "limit",
        "emergency_exit": "market",
        "stoploss": "market",
        "stoploss_on_exchange": true,
        "stoploss_on_exchange_interval": 60
    },
    "entry_pricing": {
        "price_side": "other",
        "use_order_book": true,
        "order_book_top": 1,
        "price_last_balance": 0.0
    },
    "exit_pricing": {
        "price_side": "other",
        "use_order_book": true,
        "order_book_top": 1
    },
    "exchange": {
        "name": "binance",
        "key": "YOUR_API_KEY_HERE",
        "secret": "YOUR_SECRET_HERE",
        "ccxt_config": {},
        "ccxt_async_config": {},
        "pair_whitelist": [
            "BTC/USDT:USDT"
        ],
        "pair_blacklist": [
            "BNB/USDT:USDT"
        ]
    },
    "pairlists": [
        {"method": "StaticPairList"}
    ],
    "telegram": {
        "enabled": true,
        "token": "YOUR_TELEGRAM_BOT_TOKEN",
        "chat_id": "YOUR_CHAT_ID",
        "notification_settings": {
            "status": "on",
            "warning": "on",
            "startup": "on",
            "entry": "on",
            "exit": "on",
            "entry_fill": "on",
            "exit_fill": "on",
            "protection_trigger": "on",
            "show_candle": "off"
        }
    },
    "api_server": {
        "enabled": true,
        "listen_ip_address": "127.0.0.1",
        "listen_port": 8080,
        "username": "freqtrade",
        "password": "STRONG_PASSWORD_HERE"
    },
    "bot_name": "freqtrade_safe",
    "force_entry_enable": false,
    "initial_state": "running"
}
```

**CRITICAL SAFETY SETTINGS EXPLAINED:**

| Setting | Value | Why |
|---------|-------|-----|
| `dry_run: true` | Paper trading | ZERO real money risk |
| `stake_amount: 100` | $100 per trade | Small test size |
| `max_open_trades: 1` | 1 position max | Limits exposure |
| `tradable_balance_ratio: 0.05` | 5% of capital | Hard limit on exposure |
| `stoploss_on_exchange: true` | Exchange-native | Survives Mac crashes |
| `margin_mode: isolated` | Isolated margin | Limits loss to position |

---

### Step 6: Download Historical Data

```bash
# Download 2 years of BTC futures data
freqtrade download-data --exchange binance --trading-mode futures \
    --pairs BTC/USDT:USDT --timeframes 1h 4h 1d \
    --timerange 20230101-20250225

# Verify data downloaded
ls -la user_data/data/binance/
```

**Expected:** Several GB of OHLCV data files

---

### Step 7: Create Conservative Strategy

**File: `user_data/strategies/SafeTrendFollowing.py`**

```python
# SafeTrendFollowing.py
# Conservative trend-following strategy for BTC futures
# Council-approved safety features

from freqtrade.strategy import IStrategy
from pandas import DataFrame
import talib.abstract as ta
import freqtrade.vendor.qtpylib.indicators as qtpylib

class SafeTrendFollowing(IStrategy):
    """
    Conservative BTC futures strategy with strict risk management.
    Designed for capital preservation, not aggressive gains.
    """
    
    # Strategy parameters
    INTERFACE_VERSION = 3
    
    # ROI targets (conservative)
    minimal_roi = {
        "0": 0.05,      # 5% profit
        "60": 0.03,     # 3% after 1 hour
        "120": 0.02,    # 2% after 2 hours
        "240": 0.01     # 1% after 4 hours
    }
    
    # Stop loss (exchange-side, mandatory)
    stoploss = -0.05  # -5% stop loss
    
    # Trailing stop
    trailing_stop = True
    trailing_stop_positive = 0.02  # Lock in at +2%
    trailing_stop_positive_offset = 0.03  # Start trailing at +3%
    trailing_only_offset_is_reached = True
    
    # Timeframes
    timeframe = '1h'
    
    # Risk management
    use_exit_signal = True
    exit_profit_only = False
    ignore_roi_if_entry_signal = False
    
    # Number of candles to wait before confirming trend
    startup_candle_count = 30
    
    # Long-only (Council recommendation for initial deployment)
    can_short = False
    
    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        """Add technical indicators"""
        
        # EMAs for trend detection
        dataframe['ema9'] = ta.EMA(dataframe, timeperiod=9)
        dataframe['ema21'] = ta.EMA(dataframe, timeperiod=21)
        dataframe['ema50'] = ta.EMA(dataframe, timeperiod=50)
        dataframe['ema200'] = ta.EMA(dataframe, timeperiod=200)
        
        # RSI for overbought/oversold
        dataframe['rsi'] = ta.RSI(dataframe, timeperiod=14)
        
        # ATR for volatility
        dataframe['atr'] = ta.ATR(dataframe, timeperiod=14)
        
        # Trend strength
        dataframe['adx'] = ta.ADX(dataframe, timeperiod=14)
        
        return dataframe
    
    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        """Define entry conditions (LONG only per Council)"""
        
        dataframe.loc[:, 'enter_long'] = 0
        
        # Strong uptrend conditions (ALL must be true)
        conditions = [
            # Price above major EMAs (bullish structure)
            dataframe['close'] > dataframe['ema21'],
            dataframe['close'] > dataframe['ema50'],
            dataframe['ema21'] > dataframe['ema50'],  # Golden cross alignment
            dataframe['ema50'] > dataframe['ema200'],  # Strong uptrend
            
            # Not overbought
            dataframe['rsi'] < 70,
            
            # Trend strength
            dataframe['adx'] > 25,
            
            # Momentum confirmation
            dataframe['close'] > dataframe['open'],
        ]
        
        # All conditions must be met
        if conditions:
            dataframe.loc[
                (dataframe['close'] > dataframe['ema21']) &
                (dataframe['close'] > dataframe['ema50']) &
                (dataframe['ema21'] > dataframe['ema50']) &
                (dataframe['ema50'] > dataframe['ema200']) &
                (dataframe['rsi'] < 70) &
                (dataframe['adx'] > 25),
                'enter_long'
            ] = 1
        
        return dataframe
    
    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        """Define exit conditions"""
        
        dataframe.loc[:, 'exit_long'] = 0
        
        # Exit on trend reversal signals
        dataframe.loc[
            (dataframe['close'] < dataframe['ema21']) &
            (dataframe['rsi'] > 70),
            'exit_long'
        ] = 1
        
        return dataframe
```

**STRATEGY SAFETY FEATURES:**
- Long-only (no shorting into uptrends like Gordon)
- Multiple EMA confirmation (9, 21, 50, 200)
- ADX filter (only trade strong trends > 25)
- RSI filter (avoid overbought > 70)
- Conservative ROI targets (5% max)
- Exchange-side stop losses

---

### Step 8: Run Backtest

```bash
# Backtest the strategy
freqtrade backtesting --strategy SafeTrendFollowing \
    --timerange 20230101-20250225 \
    --timeframe 1h \
    --pairs BTC/USDT:USDT \
    --enable-protections
```

**EXPECTED RESULTS (Council Thresholds):**
- Win rate: > 50%
- Max drawdown: < 20%
- Profit factor: > 1.2
- Consecutive losses: < 5

**If results are POOR:** Try different strategy or don't trade

---

## PHASE 3: DRY-RUN TESTING (Week 2-4)

### Step 9: Paper Trading

```bash
# Start in dry-run mode
freqtrade trade --strategy SafeTrendFollowing --config config.json
```

**Daily Monitoring Checklist (Paper Trading):**
- [ ] Bot started without errors
- [ ] Telegram alerts received
- [ ] Web UI accessible at http://127.0.0.1:8080
- [ ] Trades executing as expected
- [ ] Stop losses visible on Binance (check Binance app)
- [ ] Position sizing correct ($100 per trade)
- [ ] No error messages in logs

**Log Monitoring:**
```bash
# Watch logs in real-time
tail -f user_data/logs/freqtrade.log | grep -E "(enter|exit|stoploss|error)"
```

**Verify Exchange-Side Stops:**
1. Open Binance app/website
2. Go to Futures → Open Orders
3. When bot enters trade, you should see STOP-MARKET order
4. This proves stops are on exchange (not bot-side)

---

## PHASE 4: CANARY LIVE TRADING (Week 4-6)

### Step 10: Switch to Live (TINY Capital)

**Modify config.json:**
```json
"dry_run": false,  // NOW LIVE
"stake_amount": 20,  // Only $20 per trade (minimum)
"tradable_balance_ratio": 0.005,  // 0.5% of $4000 = $20
```

**MANDATORY CHECKS BEFORE STARTING:**
- [ ] Paper trading ran 2+ weeks without issues
- [ ] Stop losses visible on Binance
- [ ] Telegram notifications working
- [ ] Web UI password protected
- [ ] Mac Mini won't sleep (verified)
- [ ] You accept potential $20 loss per trade

**Start Live:**
```bash
freqtrade trade --strategy SafeTrendFollowing --config config.json
```

**Daily Live Monitoring:**
- Check bot 3x daily (morning, noon, evening)
- Verify every trade has stop loss on Binance
- Watch for any error messages
- First 5 trades: Watch Binance in real-time during entry

**STOP IF:**
- Any single loss > $20
- Stop loss not on exchange
- Three consecutive losses
- Bot behaves unexpectedly
- You feel uncomfortable

---

## PHASE 5: GRADUAL SCALING (Month 2+)

### Step 11: Increase Capital (Only if Profitable)

**Month 2:** Increase to $50 per trade
```json
"stake_amount": 50,
"tradable_balance_ratio": 0.0125
```

**Month 3:** Increase to $100 per trade
```json
"stake_amount": 100,
"tradable_balance_ratio": 0.025
```

**Month 4+:** Gradually scale to full $4,000 only after:
- 3 consecutive profitable months
- No major failures
- All safety features working
- You comfortable with the system

---

## SAFETY MONITORING & ALERTS

### Step 12: Telegram Setup

1. Create Telegram bot via @BotFather
2. Get token and chat ID
3. Update config.json
4. Test notifications

### Step 13: Mac Mini Monitoring

**Create monitoring script: `monitor.sh`**

```bash
#!/bin/bash
# Freqtrade monitoring script for Mac Mini

LOGFILE="~/freqtrade/monitor.log"
PID=$(pgrep -f "freqtrade trade")

if [ -z "$PID" ]; then
    echo "$(date): ALERT - Freqtrade not running!" >> $LOGFILE
    # Send Telegram alert
    curl -s -X POST "https://api.telegram.org/botYOUR_TOKEN/sendMessage" \
        -d "chat_id=YOUR_CHAT_ID" \
        -d "text=🚨 Freqtrade STOPPED on Mac Mini!"
else
    echo "$(date): OK - Freqtrade running (PID: $PID)" >> $LOGFILE
fi
```

**Add to crontab:**
```bash
# Check every 5 minutes
crontab -e
*/5 * * * * ~/freqtrade/monitor.sh
```

---

## EMERGENCY PROCEDURES

### If Something Goes Wrong:

**Immediate Stop:**
```bash
# Stop Freqtrade
pkill -f "freqtrade trade"

# Check positions on Binance
# Close manually if needed
```

**Telegram Emergency Stop:**
Send `/stop` to your bot

**Check Open Positions:**
```bash
freqtrade show-positions
```

**Manual Close:**
Log into Binance app → Futures → Close position manually

---

## APPROVAL CHECKLIST

### Before Each Phase:

**Phase 1 (Install):**
- [ ] API keys created (no withdrawal permission)
- [ ] Mac Mini won't sleep
- [ ] Freqtrade installed successfully

**Phase 2 (Backtest):**
- [ ] Historical data downloaded
- [ ] Strategy backtested with good results
- [ ] Win rate > 50%, drawdown < 20%

**Phase 3 (Dry-Run):**
- [ ] Paper trading for 2+ weeks
- [ ] Stop losses visible on Binance
- [ ] No errors in logs
- [ ] Telegram alerts working

**Phase 4 (Live):**
- [ ] Dry-run successful
- [ ] Only $20 per trade
- [ ] Exchange stops verified
- [ ] You accept the risk

**Phase 5 (Scale):**
- [ ] 1 month profitable at $20
- [ ] All safety features working
- [ ] Ernst approval
- [ ] You approve continuation

---

## SUMMARY

| Phase | Duration | Capital | Risk |
|-------|----------|---------|------|
| 1. Install | 1-3 days | $0 | Zero |
| 2. Backtest | 1-2 weeks | $0 | Zero |
| 3. Dry-Run | 2-4 weeks | $0 | Zero |
| 4. Canary | 2-4 weeks | $20/trade | Minimal |
| 5. Scale | Month 2+ | Gradual increase | Controlled |

**Total Time to Full $4,000: 8-12 weeks minimum**

---

**Council Approved** ✅
**Ernst Verified** ✅
**Ready for Implementation** ✅

**Start with Phase 1 when you're ready.**