#!/usr/bin/env python3
"""Test Binance connection and portfolio status"""

import json
from binance.client import Client
from tradingview_ta import TA_Handler, Interval

# Load credentials
with open('/root/clawd/credentials/binance-credentials.json', 'r') as f:
    creds = json.load(f)

client = Client(creds['apiKey'], creds['secretKey'])

print("="*60)
print("BINANCE CONNECTION TEST")
print("="*60)

# Test API connection
try:
    account = client.get_account()
    print("✓ API connection successful")
    print(f"  Account type: {account['accountType']}")
    print(f"  Can trade: {account['canTrade']}")
    print(f"  Can withdraw: {account['canWithdraw']}")
except Exception as e:
    print(f"✗ API connection failed: {e}")
    exit(1)

# Get portfolio
print("\n" + "="*60)
print("PORTFOLIO SUMMARY")
print("="*60)

total_usdt = 0
holdings = []

for balance in account['balances']:
    free = float(balance['free'])
    locked = float(balance['locked'])
    total = free + locked
    
    if total > 0.00001:
        asset = balance['asset']
        
        if asset == 'USDT':
            total_usdt += total
            holdings.append((asset, total, total, 'USDT'))
        else:
            try:
                ticker = f"{asset}USDT"
                price = float(client.get_symbol_ticker(symbol=ticker)['price'])
                usdt_value = total * price
                total_usdt += usdt_value
                holdings.append((asset, total, usdt_value, ticker))
            except:
                holdings.append((asset, total, 0, 'N/A'))

holdings.sort(key=lambda x: x[2], reverse=True)

for asset, amount, value, ticker in holdings:
    if value == 0:
        print(f"{asset:8s}: {amount:>15.6f} (conversion unavailable)")
    elif ticker == 'USDT':
        print(f"{asset:8s}: {amount:>15.2f} USDT")
    else:
        print(f"{asset:8s}: {amount:>15.6f} = ${value:>12.2f}")

print(f"\n{'TOTAL':8s}: ${total_usdt:>12.2f} USDT")

# Test TradingView analysis
print("\n" + "="*60)
print("TRADINGVIEW TEST - BTCUSD")
print("="*60)

try:
    handler = TA_Handler(
        symbol="BTCUSD",
        exchange="BINANCE",
        screener="crypto",
        interval=Interval.INTERVAL_15_MINUTES
    )
    analysis = handler.get_analysis()
    
    print(f"Overall: {analysis.summary['RECOMMENDATION']}")
    print(f"Buy signals: {analysis.summary['BUY']}")
    print(f"Sell signals: {analysis.summary['SELL']}")
    print(f"Neutral signals: {analysis.summary['NEUTRAL']}")
    print(f"Oscillators: {analysis.oscillators['RECOMMENDATION']}")
    print(f"Moving Averages: {analysis.moving_averages['RECOMMENDATION']}")
    
    print("\nKey Indicators:")
    indicators = analysis.indicators
    if 'RSI' in indicators:
        print(f"  RSI: {indicators['RSI']:.2f}")
    if 'MACD.macd' in indicators:
        print(f"  MACD: {indicators['MACD.macd']:.6f}")
    if 'EMA50' in indicators:
        print(f"  EMA50: {indicators['EMA50']:.2f}")
    
    print("✓ TradingView analysis working")
    
except Exception as e:
    print(f"✗ TradingView test failed: {e}")

print("\n" + "="*60)
print("ALL TESTS COMPLETED")
print("="*60)
print("\nReady to start autonomous trading!")
print("Run: python3 /root/clawd/binance_trader.py")
