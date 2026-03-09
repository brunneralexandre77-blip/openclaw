#!/usr/bin/env python3
"""
Setup NordVPN SOCKS5 proxy for Binance API access
Alternative to full VPN connection when running in containerized environment
"""

import requests
import json

print("=== Setting up NordVPN SOCKS5 Proxy ===\n")

# NordVPN provides SOCKS5 proxies that don't require kernel permissions
# Format: socks-proxy.nordvpn.com:1080
# Auth: NordVPN credentials

proxy_config = {
    "host": "ch.socks.nordvpn.com",  # Swiss SOCKS5 proxy
    "port": 1080,
    "username": "e9f2ab94a4c1b33f99afb539ea088ffdc708f5f743f7e2f16113c3276ed35167",  # Token
    "password": ""  # Leave empty for token-based auth
}

# Alternative regional proxies
proxies_available = {
    "Switzerland": "ch.socks.nordvpn.com:1080",
    "Germany": "de.socks.nordvpn.com:1080",
    "Netherlands": "nl.socks.nordvpn.com:1080"
}

print("Available NordVPN SOCKS5 Proxies:")
for country, proxy in proxies_available.items():
    print(f"  {country}: {proxy}")

print("\n" + "="*50)
print("Testing Swiss proxy with Binance API...")
print("="*50 + "\n")

# Test with requests library
proxy_url = f"socks5://{proxy_config['username']}@{proxy_config['host']}:{proxy_config['port']}"
proxies = {
    'http': proxy_url,
    'https': proxy_url
}

try:
    print(f"1. Testing basic ping...")
    response = requests.get('https://api.binance.com/api/v3/ping', 
                          proxies=proxies, timeout=10)
    if response.status_code == 200:
        print("   ✓ SUCCESS! Binance API accessible via NordVPN proxy")
        
        # Save proxy configuration
        with open('/root/clawd/credentials/nordvpn-proxy.json', 'w') as f:
            json.dump({
                'host': proxy_config['host'],
                'port': proxy_config['port'],
                'token': proxy_config['username'],
                'url': proxy_url,
                'note': 'NordVPN SOCKS5 proxy for Binance API access'
            }, f, indent=2)
        
        print("\n   ✓ Proxy config saved to credentials/nordvpn-proxy.json")
    else:
        print(f"   ✗ Failed: HTTP {response.status_code}")
        print(f"   Response: {response.text[:200]}")
        
except Exception as e:
    print(f"   ✗ Error: {e}")
    print("\n   Note: May need to install PySocks:")
    print("   pip install pysocks")
    
print("\n" + "="*50)
