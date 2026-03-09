#!/usr/bin/env python3
"""
Enhanced Gordon Trading Bot with API Integration
Uses: Finnhub (price data) + TAAPI.IO (200+ indicators)
"""

import json
import requests
from datetime import datetime

class GordonAPIClient:
    """Client for Finnhub + TAAPI APIs"""
    
    def __init__(self):
        # Load API keys
        self.finnhub_key = "d6e2n4hr01qmepi1ilrgd6e2n4hr01qmepi1ils0"
        self.taapi_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJjbHVlIjoiNjk5YzJiZjhlZTAzMzMxMWE0YTMzNTA1IiwiaWF0IjoxNzcxODQyNjA1LCJleHAiOjMzMjc2MzA2NjA1fQ.0eEKLvIogvWLZkeElxyjKGuXCws7P7Fpw4Khe_57C_c"
        
    def get_rsi(self, symbol='BTCUSDT', interval='1h'):
        """Get RSI from TAAPI"""
        try:
            url = "https://api.taapi.io/rsi"
            params = {
                'secret': self.taapi_key,
                'exchange': 'binance',
                'symbol': symbol.replace('USDT', '/USDT'),
                'interval': interval
            }
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                return response.json().get('value')
            return None
        except Exception as e:
            print(f"Error getting RSI: {e}")
            return None
    
    def get_macd(self, symbol='BTCUSDT', interval='1h'):
        """Get MACD from TAAPI"""
        try:
            url = "https://api.taapi.io/macd"
            params = {
                'secret': self.taapi_key,
                'exchange': 'binance',
                'symbol': symbol.replace('USDT', '/USDT'),
                'interval': interval
            }
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    'macd': data.get('valueMACD'),
                    'signal': data.get('valueMACDSignal'),
                    'histogram': data.get('valueMACDHist')
                }
            return None
        except Exception as e:
            print(f"Error getting MACD: {e}")
            return None
    
    def get_bollinger_bands(self, symbol='BTCUSDT', interval='1h'):
        """Get Bollinger Bands from TAAPI"""
        try:
            url = "https://api.taapi.io/bbands"
            params = {
                'secret': self.taapi_key,
                'exchange': 'binance',
                'symbol': symbol.replace('USDT', '/USDT'),
                'interval': interval
            }
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    'upper': data.get('valueUpperBand'),
                    'middle': data.get('valueMiddleBand'),
                    'lower': data.get('valueLowerBand')
                }
            return None
        except Exception as e:
            print(f"Error getting BBands: {e}")
            return None
    
    def get_ema(self, symbol='BTCUSDT', interval='1h', period=20):
        """Get EMA from TAAPI"""
        try:
            url = "https://api.taapi.io/ema"
            params = {
                'secret': self.taapi_key,
                'exchange': 'binance',
                'symbol': symbol.replace('USDT', '/USDT'),
                'interval': interval,
                'period': period
            }
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                return response.json().get('value')
            return None
        except Exception as e:
            print(f"Error getting EMA: {e}")
            return None
    
    def get_atr(self, symbol='BTCUSDT', interval='1h', period=14):
        """Get ATR from TAAPI"""
        try:
            url = "https://api.taapi.io/atr"
            params = {
                'secret': self.taapi_key,
                'exchange': 'binance',
                'symbol': symbol.replace('USDT', '/USDT'),
                'interval': interval,
                'period': period
            }
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                return response.json().get('value')
            return None
        except Exception as e:
            print(f"Error getting ATR: {e}")
            return None
    
    def get_price(self, symbol='BINANCE:BTCUSDT'):
        """Get current price from Finnhub"""
        try:
            url = "https://finnhub.io/api/v1/quote"
            params = {
                'symbol': symbol,
                'token': self.finnhub_key
            }
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    'price': data.get('c'),
                    'change': data.get('d'),
                    'change_percent': data.get('dp'),
                    'high': data.get('h'),
                    'low': data.get('l'),
                    'open': data.get('o'),
                    'previous_close': data.get('pc')
                }
            return None
        except Exception as e:
            print(f"Error getting price: {e}")
            return None
    
    def get_all_indicators(self, symbol='BTCUSDT'):
        """Get all indicators at once"""
        print(f"Fetching indicators for {symbol}...")
        
        indicators = {
            'rsi': self.get_rsi(symbol),
            'macd': self.get_macd(symbol),
            'bbands': self.get_bollinger_bands(symbol),
            'ema20': self.get_ema(symbol, period=20),
            'ema50': self.get_ema(symbol, period=50),
            'atr': self.get_atr(symbol),
            'price': self.get_price(f"BINANCE:{symbol}")
        }
        
        return indicators
    
    def analyze_signal(self, indicators, current_price):
        """Generate trading signal from indicators"""
        signals = []
        
        # RSI Analysis
        rsi = indicators.get('rsi')
        if rsi:
            if rsi < 30:
                signals.append(('RSI', 'oversold', 'bullish'))
            elif rsi > 70:
                signals.append(('RSI', 'overbought', 'bearish'))
            else:
                signals.append(('RSI', 'neutral', 'neutral'))
        
        # MACD Analysis
        macd = indicators.get('macd')
        if macd and macd.get('macd') is not None and macd.get('signal') is not None:
            if macd['macd'] > macd['signal'] and macd.get('histogram', 0) > 0:
                signals.append(('MACD', 'bullish_crossover', 'bullish'))
            elif macd['macd'] < macd['signal'] and macd.get('histogram', 0) < 0:
                signals.append(('MACD', 'bearish_crossover', 'bearish'))
            else:
                signals.append(('MACD', 'neutral', 'neutral'))
        
        # Bollinger Bands Analysis
        bbands = indicators.get('bbands')
        if bbands and current_price:
            lower = bbands.get('lower')
            upper = bbands.get('upper')
            if lower and upper:
                if current_price < lower:
                    signals.append(('BBands', 'below_lower', 'bullish'))
                elif current_price > upper:
                    signals.append(('BBands', 'above_upper', 'bearish'))
                else:
                    signals.append(('BBands', 'inside', 'neutral'))
        
        # EMA Analysis
        ema20 = indicators.get('ema20')
        ema50 = indicators.get('ema50')
        if ema20 and ema50 and current_price:
            if current_price > ema20 > ema50:
                signals.append(('EMA', 'bullish_trend', 'bullish'))
            elif current_price < ema20 < ema50:
                signals.append(('EMA', 'bearish_trend', 'bearish'))
            else:
                signals.append(('EMA', 'mixed', 'neutral'))
        
        # Count signals
        bullish_count = sum(1 for s in signals if s[2] == 'bullish')
        bearish_count = sum(1 for s in signals if s[2] == 'bearish')
        
        # Determine overall signal
        if bullish_count >= 3:
            overall = 'strong_long'
        elif bullish_count >= 2:
            overall = 'long'
        elif bearish_count >= 3:
            overall = 'strong_short'
        elif bearish_count >= 2:
            overall = 'short'
        else:
            overall = 'neutral'
        
        return {
            'overall': overall,
            'signals': signals,
            'bullish_count': bullish_count,
            'bearish_count': bearish_count,
            'total': len(signals)
        }


if __name__ == "__main__":
    # Test the API client
    print("=" * 60)
    print("🧪 Testing Gordon API Client")
    print("=" * 60)
    
    client = GordonAPIClient()
    
    # Get all indicators
    print("\n📊 Fetching indicators for BTCUSDT...")
    indicators = client.get_all_indicators('BTCUSDT')
    
    print("\n✅ Results:")
    print(f"RSI: {indicators.get('rsi', 'N/A')}")
    
    macd = indicators.get('macd')
    if macd:
        print(f"MACD: {macd.get('macd', 'N/A'):.4f} (Signal: {macd.get('signal', 'N/A'):.4f})")
    
    bbands = indicators.get('bbands')
    if bbands:
        print(f"Bollinger: Upper={bbands.get('upper', 'N/A'):.2f}, Lower={bbands.get('lower', 'N/A'):.2f}")
    
    print(f"EMA20: {indicators.get('ema20', 'N/A')}")
    print(f"EMA50: {indicators.get('ema50', 'N/A')}")
    print(f"ATR: {indicators.get('atr', 'N/A')}")
    
    price_data = indicators.get('price')
    if price_data:
        current_price = price_data.get('price')
        print(f"\n💰 Current Price: ${current_price:,.2f}")
        print(f"24h Change: {price_data.get('change_percent', 'N/A'):.2f}%")
        
        # Analyze signal
        print("\n🔍 Analyzing signals...")
        analysis = client.analyze_signal(indicators, current_price)
        
        print(f"\nOverall Signal: {analysis['overall'].upper()}")
        print(f"Bullish signals: {analysis['bullish_count']}/{analysis['total']}")
        print(f"Bearish signals: {analysis['bearish_count']}/{analysis['total']}")
        
        print("\n📋 Detailed Signals:")
        for indicator, condition, direction in analysis['signals']:
            emoji = "🟢" if direction == 'bullish' else "🔴" if direction == 'bearish' else "⚪"
            print(f"  {emoji} {indicator}: {condition}")
    
    print("\n" + "=" * 60)
    print("✅ API Client Test Complete!")
    print("=" * 60)
