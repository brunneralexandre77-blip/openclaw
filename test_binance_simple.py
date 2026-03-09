#!/usr/bin/env python3
"""Test different Binance endpoints"""

import json
from binance.client import Client

with open('/root/clawd/credentials/binance-credentials.json', 'r') as f:
    creds = json.load(f)

print("Testing Binance API endpoints...\n")

# Test 1: Regular Binance (might be blocked)
print("1. Testing api.binance.com (default)...")
try:
    client = Client(creds['apiKey'], creds['secretKey'], tld='com')
    account = client.get_account()
    print(f"   ✓ SUCCESS - Account type: {account['accountType']}")
except Exception as e:
    print(f"   ✗ FAILED: {str(e)[:100]}")

# Test 2: Binance.US
print("\n2. Testing api.binance.us...")
try:
    client = Client(creds['apiKey'], creds['secretKey'], tld='us')
    account = client.get_account()
    print(f"   ✓ SUCCESS - Account type: {account['accountType']}")
except Exception as e:
    print(f"   ✗ FAILED: {str(e)[:100]}")

# Test 3: Testnet
print("\n3. Testing testnet.binance.vision...")
try:
    client = Client(creds['apiKey'], creds['secretKey'], testnet=True)
    account = client.get_account()
    print(f"   ✓ SUCCESS - Account type: {account['accountType']}")
except Exception as e:
    print(f"   ✗ FAILED: {str(e)[:100]}")

# Test 4: Just get BTC price (public endpoint, no auth)
print("\n4. Testing public API (no auth)...")
try:
    from binance import Client as PublicClient
    public_client = PublicClient()
    btc_price = public_client.get_symbol_ticker(symbol="BTCUSDT")
    print(f"   ✓ SUCCESS - BTC price: ${float(btc_price['price']):,.2f}")
except Exception as e:
    print(f"   ✗ FAILED: {str(e)[:100]}")
