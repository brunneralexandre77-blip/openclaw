#!/usr/bin/env python3
"""
Quick proxy setup for Binance API access
Uses free proxy services to route through allowed regions
"""

import requests
import json

print("=== Setting up proxy for Binance ===\n")

# Test with free Swiss proxy list
print("Fetching free European proxies...")

try:
    # Try to get working proxies from proxy list
    response = requests.get('https://www.proxy-list.download/api/v1/get?type=https&country=CH,DE,AT', timeout=10)
    proxies_text = response.text.strip()
    proxy_list = [p for p in proxies_text.split('\n') if p]
    
    print(f"Found {len(proxy_list)} European proxies")
    
    if proxy_list:
        # Test first few
        print("\nTesting proxies...")
        for i, proxy in enumerate(proxy_list[:5], 1):
            try:
                proxy_dict = {
                    'http': f'http://{proxy}',
                    'https': f'http://{proxy}'
                }
                print(f"{i}. Testing {proxy}...", end=' ')
                test = requests.get('https://api.binance.com/api/v3/ping', 
                                   proxies=proxy_dict, timeout=5)
                if test.status_code == 200:
                    print("✓ WORKS!")
                    # Save working proxy
                    with open('credentials/binance-proxy.json', 'w') as f:
                        json.dump({'proxy': proxy, 'type': 'https'}, f, indent=2)
                    print(f"\n✓ Saved working proxy: {proxy}")
                    break
                else:
                    print(f"✗ Status {test.status_code}")
            except Exception as e:
                print(f"✗ {str(e)[:30]}")
    else:
        print("No proxies found")
        
except Exception as e:
    print(f"Error: {e}")

