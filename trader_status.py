#!/usr/bin/env python3
"""
Trading Bot Quick Status Check
Run this anytime to see current P&L and positions
"""

import json
from binance.client import Client
from datetime import datetime

def get_status():
    with open('/Users/milfred/.openclaw/credentials/services/binance-credentials.json') as f:
        creds = json.load(f)
    
    client = Client(creds['apiKey'], creds['secretKey'])
    client.API_URL = 'https://www.binance.com/api'
    
    print("=" * 60)
    print("📊 TRADING BOT STATUS")
    print("=" * 60)
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Futures balance
    try:
        account = client.futures_account()
        for asset in account['assets']:
            if asset['asset'] == 'USDT':
                wallet = float(asset['walletBalance'])
                available = float(asset['availableBalance'])
                unrealized = float(asset['unrealizedProfit'])
                
                print("💰 FUTURES ACCOUNT")
                print(f"  Wallet Balance: ${wallet:,.2f}")
                print(f"  Available: ${available:,.2f}")
                print(f"  Unrealized P&L: ${unrealized:,.2f}")
                print(f"  Total Equity: ${wallet + unrealized:,.2f}")
                print()
    except Exception as e:
        print(f"❌ Error reading futures: {e}")
        print()
    
    # Positions
    try:
        positions = client.futures_position_information()
        active = [p for p in positions if float(p['positionAmt']) != 0]
        
        if active:
            print("📈 ACTIVE POSITIONS")
            for pos in active:
                symbol = pos['symbol']
                amt = float(pos['positionAmt'])
                side = "LONG 📈" if amt > 0 else "SHORT 📉"
                entry = float(pos['entryPrice'])
                mark = float(pos['markPrice'])
                pnl = float(pos['unRealizedProfit'])
                
                print(f"  {symbol}: {side}")
                print(f"    Size: {abs(amt)} contracts")
                print(f"    Entry: ${entry:,.2f}")
                print(f"    Mark: ${mark:,.2f}")
                print(f"    P&L: ${pnl:,.2f}")
                print()
        else:
            print("📭 No active positions")
            print()
    except Exception as e:
        print(f"❌ Error reading positions: {e}")
        print()
    
    # Funding rates
    try:
        print("💵 FUNDING RATES (Next Payment)")
        for symbol in ['BTCUSDT', 'ETHUSDT']:
            funding = client.futures_mark_price(symbol=symbol)
            rate = float(funding['lastFundingRate']) * 100
            print(f"  {symbol}: {rate:+.4f}% {'(Longs pay)' if rate > 0 else '(Shorts pay)'}")
        print()
    except:
        pass
    
    print("=" * 60)

if __name__ == "__main__":
    get_status()
