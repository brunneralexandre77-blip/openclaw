#!/usr/bin/env python3
"""
Simple Binance Trading Bot - Uses requests directly to avoid library issues
"""

import json
import time
import hmac
import hashlib
import requests
from datetime import datetime
from tradingview_ta import TA_Handler, Interval

# Load config
import os
BINANCE_CREDENTIALS_PATH = os.environ.get('BINANCE_CREDENTIALS_PATH', '/root/clawd/credentials/binance-credentials.json')
with open(BINANCE_CREDENTIALS_PATH) as f:
    creds = json.load(f)

API_KEY = creds['apiKey']
SECRET_KEY = creds['secretKey']
BASE_URL = creds.get('api_endpoint', 'https://www.binance.com')

def binance_request(endpoint, signed=False, params=None):
    """Make request to Binance API"""
    if params is None:
        params = {}
    
    headers = {'X-MBX-APIKEY': API_KEY}
    
    if signed:
        params['timestamp'] = int(time.time() * 1000)
        query_string = '&'.join([f"{k}={v}" for k, v in params.items()])
        signature = hmac.new(SECRET_KEY.encode(), query_string.encode(), hashlib.sha256).hexdigest()
        params['signature'] = signature
    
    url = f"{BASE_URL}{endpoint}"
    response = requests.get(url, headers=headers, params=params, timeout=15)
    response.raise_for_status()
    return response.json()

def get_portfolio():
    """Get account balance"""
    account = binance_request('/api/v3/account', signed=True)
    
    total_usd = 0
    holdings = []
    
    for bal in account['balances']:
        free = float(bal['free'])
        locked = float(bal['locked'])
        total = free + locked
        
        if total > 0:
            asset = bal['asset']
            if asset in ['USDT', 'USDC']:
                usd_value = total
            elif asset == 'BTC':
                price_data = binance_request('/api/v3/ticker/price', params={'symbol': 'BTCUSDT'})
                usd_value = total * float(price_data['price'])
            elif asset == 'ETH':
                price_data = binance_request('/api/v3/ticker/price', params={'symbol': 'ETHUSDT'})
                usd_value = total * float(price_data['price'])
            else:
                try:
                    price_data = binance_request('/api/v3/ticker/price', params={'symbol': f'{asset}USDT'})
                    usd_value = total * float(price_data['price'])
                except:
                    usd_value = 0
            
            total_usd += usd_value
            if usd_value > 0.01:
                holdings.append({
                    'asset': asset,
                    'amount': total,
                    'value_usd': usd_value
                })
    
    return total_usd, holdings

def get_tradingview_signal(symbol):
    """Get TradingView analysis"""
    try:
        tv_symbol = symbol.replace('USDT', 'USD')
        handler = TA_Handler(
            symbol=tv_symbol,
            exchange="BINANCE",
            screener="crypto",
            interval=Interval.INTERVAL_15_MINUTES
        )
        analysis = handler.get_analysis()
        
        rec = analysis.summary['RECOMMENDATION']
        buy = analysis.summary['BUY']
        sell = analysis.summary['SELL']
        rsi = analysis.indicators.get('RSI', 50)
        
        return {
            'recommendation': rec,
            'buy_signals': buy,
            'sell_signals': sell,
            'rsi': rsi,
            'score': buy / (buy + sell + 1)  # Confidence score
        }
    except Exception as e:
        print(f"TradingView error: {e}")
        return None

def main_loop():
    """Main trading loop"""
    print(f"\n{'='*60}")
    print(f"🤖 Binance Trader - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}\n")
    
    # Get portfolio
    portfolio_value, holdings = get_portfolio()
    print(f"Portfolio: ${portfolio_value:,.2f}\n")
    
    for h in holdings:
        print(f"  {h['asset']}: {h['amount']:.8f} (${h['value_usd']:,.2f})")
    
    if portfolio_value < 1900:
        print(f"\n⏸️  Waiting for ~$2,000 to start trading (current: ${portfolio_value:,.2f})")
        return
    
    print(f"\n{'='*60}")
    print("Market Analysis")
    print(f"{'='*60}\n")
    
    # Analyze BTC and ETH
    for symbol in ['BTCUSDT', 'ETHUSDT']:
        print(f"{symbol}:")
        
        # Get current price
        price_data = binance_request('/api/v3/ticker/price', params={'symbol': symbol})
        current_price = float(price_data['price'])
        print(f"  Price: ${current_price:,.2f}")
        
        # Get TradingView analysis
        signal = get_tradingview_signal(symbol)
        if signal:
            print(f"  TradingView: {signal['recommendation']}")
            print(f"  RSI: {signal['rsi']:.1f}")
            print(f"  Buy signals: {signal['buy_signals']}")
            print(f"  Sell signals: {signal['sell_signals']}")
            print(f"  Confidence: {signal['score']*100:.1f}%")
            
            # Trading logic
            if signal['recommendation'] in ['STRONG_BUY', 'BUY'] and signal['buy_signals'] >= 12:
                print(f"  🚀 STRONG BUY SIGNAL - Ready to trade when portfolio >= $2,000")
            elif signal['recommendation'] in ['STRONG_SELL', 'SELL'] and signal['sell_signals'] >= 12:
                print(f"  ⚠️  STRONG SELL SIGNAL - Would convert to USDT")
        
        print()

if __name__ == '__main__':
    print("🤖 Binance Trading Bot Starting...")
    print(f"Monitoring: BTC, ETH")
    print(f"Check interval: Every 15 minutes")
    print(f"Max risk per trade: 50%")
    print(f"Using TradingView for analysis\n")
    
    while True:
        try:
            main_loop()
        except Exception as e:
            print(f"Error: {e}")
        
        print(f"\nNext check in 15 minutes...")
        time.sleep(900)  # 15 minutes
