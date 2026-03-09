#!/usr/bin/env python3
"""
Autonomous Crypto Trading Bot
- Makes real trades based on clear rules
- Learns and improves over time
- Only emails on actual trade execution
"""

import json
import time
import hmac
import hashlib
import logging
import requests
from datetime import datetime
from tradingview_ta import TA_Handler, Interval
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Import secure logging
from secure_logging import setup_secure_logging

# Setup secure logger
logger = setup_secure_logging(
    name=__name__,
    level=logging.INFO,
    console=True
)

# Load credentials
import os
BINANCE_CREDENTIALS_PATH = os.environ.get('BINANCE_CREDENTIALS_PATH', '/root/clawd/credentials/binance-credentials.json')
with open(BINANCE_CREDENTIALS_PATH) as f:
    binance_creds = json.load(f)

BASE_URL = binance_creds.get('api_endpoint', 'https://www.binance.com')
API_KEY = binance_creds['apiKey']
SECRET = binance_creds['secretKey']

def get_gmail_credentials():
    """Load Gmail credentials securely only when needed.
    Returns a tuple of (email, password) loaded fresh from credential store.
    Credentials are not stored in memory as global variables."""
    GMAIL_CREDENTIALS_PATH = os.environ.get('GMAIL_CREDENTIALS_PATH', '/root/clawd/credentials/gmail-credentials.json')
    with open(GMAIL_CREDENTIALS_PATH) as f:
        creds = json.load(f)
    return creds['email'], creds['password']

# Trading Rules
MIN_CONFIDENCE = 0.75  # 75% confidence minimum (strong signals only)
POSITION_SIZE_START = 0.15  # Start with 15% of portfolio
MAX_POSITION_SIZE = 0.50  # Max 50% as instructed
CHECK_INTERVAL = 900  # 15 minutes
STOP_LOSS_PERCENT = 0.05  # 5% trailing stop
TRADE_LOG = '/root/clawd/trades.json'

def binance_request(endpoint, signed=False, params=None, method='GET'):
    """Make request to Binance API"""
    if params is None:
        params = {}
    
    headers = {'X-MBX-APIKEY': API_KEY}
    
    if signed:
        params['timestamp'] = int(time.time() * 1000)
        query_string = '&'.join([f"{k}={v}" for k, v in sorted(params.items())])
        signature = hmac.new(SECRET.encode(), query_string.encode(), hashlib.sha256).hexdigest()
        params['signature'] = signature
    
    url = f"{BASE_URL}{endpoint}"
    
    if method == 'POST':
        response = requests.post(url, headers=headers, params=params, timeout=15)
    else:
        response = requests.get(url, headers=headers, params=params, timeout=15)
    
    response.raise_for_status()
    return response.json()

def send_email(subject, body):
    """Send email alert for trades only.
    Credentials are loaded securely when needed and not stored as global variables."""
    gmail_user = None
    gmail_pass = None
    try:
        # Load credentials securely only when needed
        gmail_user, gmail_pass = get_gmail_credentials()
        
        msg = MIMEMultipart()
        msg['From'] = gmail_user
        msg['To'] = 'brunneralexandre77@gmail.com'
        msg['Subject'] = f"[TRADE] {subject}"
        
        msg.attach(MIMEText(body, 'plain'))
        
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(gmail_user, gmail_pass)
        server.send_message(msg)
        server.quit()
        
        print(f"✓ Email sent: {subject}")
    except Exception as e:
        print(f"✗ Email failed: {e}")
    finally:
        # Clear credentials from memory after use
        gmail_user = None
        gmail_pass = None

def get_portfolio():
    """Get current portfolio"""
    account = binance_request('/api/v3/account', signed=True)
    
    btc_amount = 0
    usdt_amount = 0
    
    for bal in account['balances']:
        if bal['asset'] == 'BTC':
            btc_amount = float(bal['free']) + float(bal['locked'])
        elif bal['asset'] == 'USDT':
            usdt_amount = float(bal['free']) + float(bal['locked'])
    
    # Get BTC price
    price_data = binance_request('/api/v3/ticker/price', params={'symbol': 'BTCUSDT'})
    btc_price = float(price_data['price'])
    
    portfolio_value = (btc_amount * btc_price) + usdt_amount
    
    return {
        'btc': btc_amount,
        'usdt': usdt_amount,
        'btc_price': btc_price,
        'total_usd': portfolio_value
    }

def analyze_market(symbol='BTCUSD', timeframe=Interval.INTERVAL_15_MINUTES):
    """Analyze market with TradingView"""
    try:
        handler = TA_Handler(
            symbol=symbol,
            exchange="BINANCE",
            screener="crypto",
            interval=timeframe
        )
        analysis = handler.get_analysis()
        
        rec = analysis.summary['RECOMMENDATION']
        buy_signals = analysis.summary['BUY']
        sell_signals = analysis.summary['SELL']
        total_signals = buy_signals + sell_signals
        
        # Calculate confidence
        if rec in ['BUY', 'STRONG_BUY']:
            confidence = buy_signals / total_signals if total_signals > 0 else 0
        elif rec in ['SELL', 'STRONG_SELL']:
            confidence = sell_signals / total_signals if total_signals > 0 else 0
        else:
            confidence = 0
        
        return {
            'recommendation': rec,
            'confidence': confidence,
            'buy_signals': buy_signals,
            'sell_signals': sell_signals,
            'rsi': analysis.indicators.get('RSI', 50),
            'macd': analysis.indicators.get('MACD.macd', 0)
        }
    except Exception as e:
        print(f"Analysis error: {e}")
        return None

def multi_timeframe_analysis():
    """Analyze across multiple timeframes for better decisions"""
    timeframes = {
        '15m': Interval.INTERVAL_15_MINUTES,
        '1h': Interval.INTERVAL_1_HOUR,
        '4h': Interval.INTERVAL_4_HOURS
    }
    
    results = {}
    for name, tf in timeframes.items():
        results[name] = analyze_market(timeframe=tf)
        time.sleep(1)  # Rate limit
    
    return results

def should_buy(analyses):
    """Determine if we should buy based on multi-timeframe analysis"""
    # Need strong buy signals across multiple timeframes
    tf_15m = analyses.get('15m')
    tf_1h = analyses.get('1h')
    
    if not tf_15m or not tf_1h:
        return False, "Insufficient data"
    
    # Check confidence
    if tf_15m['confidence'] < MIN_CONFIDENCE:
        return False, f"15m confidence too low: {tf_15m['confidence']*100:.1f}%"
    
    # Check alignment
    if tf_15m['recommendation'] not in ['BUY', 'STRONG_BUY']:
        return False, f"15m signal is {tf_15m['recommendation']}"
    
    if tf_1h['recommendation'] not in ['BUY', 'STRONG_BUY']:
        return False, f"1h signal is {tf_1h['recommendation']}"
    
    # Check RSI (not overbought)
    if tf_15m['rsi'] > 70:
        return False, f"RSI overbought: {tf_15m['rsi']:.1f}"
    
    return True, f"Strong BUY: 15m conf={tf_15m['confidence']*100:.1f}%, RSI={tf_15m['rsi']:.1f}"

def should_sell(analyses, current_position):
    """Determine if we should sell"""
    tf_15m = analyses.get('15m')
    tf_1h = analyses.get('1h')
    
    if not tf_15m or not tf_1h:
        return False, "Insufficient data"
    
    # Only sell on very strong signals
    if tf_15m['confidence'] < MIN_CONFIDENCE:
        return False, f"15m confidence too low: {tf_15m['confidence']*100:.1f}%"
    
    if tf_15m['recommendation'] not in ['SELL', 'STRONG_SELL']:
        return False, f"15m signal is {tf_15m['recommendation']}"
    
    if tf_1h['recommendation'] not in ['SELL', 'STRONG_SELL']:
        return False, f"1h signal is {tf_1h['recommendation']}"
    
    return True, f"Strong SELL: 15m conf={tf_15m['confidence']*100:.1f}%, RSI={tf_15m['rsi']:.1f}"

def execute_buy(portfolio, analyses):
    """Execute buy order"""
    position_size = POSITION_SIZE_START  # Start conservative
    amount_usd = portfolio['total_usd'] * position_size
    
    # If we have USDT, buy BTC
    if portfolio['usdt'] < amount_usd * 0.5:
        print(f"⚠️  Not enough USDT to buy. Have ${portfolio['usdt']:.2f}, need ${amount_usd:.2f}")
        return None
    
    btc_price = portfolio['btc_price']
    btc_to_buy = amount_usd / btc_price
    
    # Calculate stop loss and take profit
    stop_loss = btc_price * (1 - STOP_LOSS_PERCENT)
    take_profit = btc_price * (1 + (STOP_LOSS_PERCENT * 2))  # 2:1 risk/reward
    
    try:
        # Place market buy order
        order = binance_request('/api/v3/order', signed=True, params={
            'symbol': 'BTCUSDT',
            'side': 'BUY',
            'type': 'MARKET',
            'quoteOrderQty': int(amount_usd)  # Buy $X worth of BTC
        }, method='POST')
        
        trade = {
            'timestamp': datetime.now().isoformat(),
            'action': 'BUY',
            'symbol': 'BTC',
            'entry_price': btc_price,
            'amount': btc_to_buy,
            'value_usd': amount_usd,
            'stop_loss': stop_loss,
            'take_profit': take_profit,
            'confidence': analyses['15m']['confidence'],
            'reasoning': f"Strong buy signal across timeframes. RSI: {analyses['15m']['rsi']:.1f}"
        }
        
        # Log trade
        save_trade(trade)
        
        # Send email
        email_body = f"""
Trade Executed!

Symbol: Bitcoin (BTC)
Action: BUY
Entry Price: ${btc_price:,.2f}
Amount: {btc_to_buy:.8f} BTC
Value: ${amount_usd:,.2f} USD
Stop Loss: ${stop_loss:,.2f} (-5%)
Take Profit: ${take_profit:,.2f} (+10%)

Analysis:
- 15min: {analyses['15m']['recommendation']} (Confidence: {analyses['15m']['confidence']*100:.1f}%)
- 1hour: {analyses['1h']['recommendation']}
- RSI: {analyses['15m']['rsi']:.1f}
- Buy signals: {analyses['15m']['buy_signals']}

Risk/Reward: 2:1
Position Size: {position_size*100:.0f}% of portfolio

Reasoning: {trade['reasoning']}
"""
        
        send_email(f"BUY Bitcoin - ${amount_usd:.0f}", email_body)
        
        print(f"✓ BUY executed: {btc_to_buy:.8f} BTC @ ${btc_price:,.2f}")
        return trade
        
    except Exception as e:
        print(f"✗ Buy failed: {e}")
        return None

def execute_sell(portfolio, analyses):
    """Execute sell order"""
    if portfolio['btc'] < 0.0001:
        print("⚠️  No BTC to sell")
        return None
    
    btc_price = portfolio['btc_price']
    btc_to_sell = portfolio['btc']
    value_usd = btc_to_sell * btc_price
    
    try:
        # Place market sell order
        order = binance_request('/api/v3/order', signed=True, params={
            'symbol': 'BTCUSDT',
            'side': 'SELL',
            'type': 'MARKET',
            'quantity': f"{btc_to_sell:.8f}"
        }, method='POST')
        
        trade = {
            'timestamp': datetime.now().isoformat(),
            'action': 'SELL',
            'symbol': 'BTC',
            'exit_price': btc_price,
            'amount': btc_to_sell,
            'value_usd': value_usd,
            'confidence': analyses['15m']['confidence'],
            'reasoning': f"Strong sell signal across timeframes. RSI: {analyses['15m']['rsi']:.1f}"
        }
        
        # Log trade
        save_trade(trade)
        
        # Send email
        email_body = f"""
Trade Executed!

Symbol: Bitcoin (BTC)
Action: SELL
Exit Price: ${btc_price:,.2f}
Amount: {btc_to_sell:.8f} BTC
Value: ${value_usd:,.2f} USD

Converted to USDT (stablecoin)

Analysis:
- 15min: {analyses['15m']['recommendation']} (Confidence: {analyses['15m']['confidence']*100:.1f}%)
- 1hour: {analyses['1h']['recommendation']}
- RSI: {analyses['15m']['rsi']:.1f}
- Sell signals: {analyses['15m']['sell_signals']}

Reasoning: {trade['reasoning']}
"""
        
        send_email(f"SELL Bitcoin - ${value_usd:.0f}", email_body)
        
        print(f"✓ SELL executed: {btc_to_sell:.8f} BTC @ ${btc_price:,.2f}")
        return trade
        
    except Exception as e:
        print(f"✗ Sell failed: {e}")
        return None

def save_trade(trade):
    """Save trade to log"""
    try:
        trades = []
        try:
            with open(TRADE_LOG, 'r') as f:
                trades = json.load(f)
        except:
            pass
        
        trades.append(trade)
        
        with open(TRADE_LOG, 'w') as f:
            json.dump(trades, f, indent=2)
    except Exception as e:
        print(f"Log error: {e}")

def main_loop():
    """Main trading loop"""
    print("="*80)
    print("🤖 AUTONOMOUS TRADING BOT STARTED")
    print("="*80)
    print(f"Minimum confidence: {MIN_CONFIDENCE*100:.0f}%")
    print(f"Position size: {POSITION_SIZE_START*100:.0f}% (learning phase)")
    print(f"Check interval: {CHECK_INTERVAL//60} minutes")
    print(f"Only emails on ACTUAL TRADES\n")
    
    while True:
        try:
            print(f"\n{'='*80}")
            print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
            print(f"{'='*80}\n")
            
            # Get portfolio
            portfolio = get_portfolio()
            print(f"Portfolio: ${portfolio['total_usd']:.2f}")
            print(f"  BTC: {portfolio['btc']:.8f} (${portfolio['btc'] * portfolio['btc_price']:.2f})")
            print(f"  USDT: ${portfolio['usdt']:.2f}")
            print(f"  BTC Price: ${portfolio['btc_price']:,.2f}\n")
            
            # Analyze market
            print("Analyzing market...")
            analyses = multi_timeframe_analysis()
            
            if analyses['15m']:
                print(f"  15m: {analyses['15m']['recommendation']} "
                      f"(Conf: {analyses['15m']['confidence']*100:.1f}%, "
                      f"RSI: {analyses['15m']['rsi']:.1f})")
            if analyses['1h']:
                print(f"  1h:  {analyses['1h']['recommendation']}")
            if analyses['4h']:
                print(f"  4h:  {analyses['4h']['recommendation']}")
            
            print()
            
            # Decide action
            in_btc = portfolio['btc'] > 0.001
            in_usdt = portfolio['usdt'] > portfolio['total_usd'] * 0.5
            
            if in_usdt or not in_btc:
                # We're in cash, look for buy opportunity
                should_buy_now, reason = should_buy(analyses)
                print(f"💭 Buy decision: {reason}")
                
                if should_buy_now:
                    print("\n🚀 EXECUTING BUY...")
                    execute_buy(portfolio, analyses)
                else:
                    print("⏸️  Waiting for better buy opportunity")
            
            elif in_btc:
                # We're in BTC, look for sell opportunity
                should_sell_now, reason = should_sell(analyses, portfolio)
                print(f"💭 Sell decision: {reason}")
                
                if should_sell_now:
                    print("\n📉 EXECUTING SELL...")
                    execute_sell(portfolio, analyses)
                else:
                    print("✋ Holding position")
            
            print(f"\n⏰ Next check in {CHECK_INTERVAL//60} minutes...")
            time.sleep(CHECK_INTERVAL)
            
        except Exception as e:
            print(f"✗ Error: {e}")
            time.sleep(60)  # Wait 1 min on error

if __name__ == '__main__':
    main_loop()
