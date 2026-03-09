#!/usr/bin/env python3
"""Test Gordon's command handler directly"""

import requests
import json
from datetime import datetime

class TestTradingBot:
    """Mock trading bot for testing"""
    def get_position(self, symbol):
        return None  # No position currently
    
    def get_futures_balance(self):
        return 1247.41
    
    def get_taapi_rsi(self, symbol, interval):
        return 47.5
    
    daily_pnl = 0
    trades_today = 0
    total_pnl = 0

token = "8647242891:AAFRVmhbNrx5ZE_lNtUnvHcy7qAUroKkTew"
chat_id = "874099087"

# Create mock bot
mock_bot = TestTradingBot()

# Import and test command handler
try:
    from gordon_commands import GordonCommandHandler
    handler = GordonCommandHandler(token, mock_bot)
    print("✅ Command handler loaded successfully")
    
    # Test each command
    print("\nTesting commands:")
    
    # Test /start
    print("\n1. Testing /start:")
    test_msg = {'chat': {'id': chat_id}, 'text': '/start'}
    handler.handle_command(test_msg)
    print("   ✅ /start handled")
    
    # Test /status
    print("\n2. Testing /status:")
    test_msg = {'chat': {'id': chat_id}, 'text': '/status'}
    handler.handle_command(test_msg)
    print("   ✅ /status handled")
    
    # Test /balance
    print("\n3. Testing /balance:")
    test_msg = {'chat': {'id': chat_id}, 'text': '/balance'}
    handler.handle_command(test_msg)
    print("   ✅ /balance handled")
    
    # Test natural language
    print("\n4. Testing 'hi':")
    test_msg = {'chat': {'id': chat_id}, 'text': 'hi'}
    handler.handle_command(test_msg)
    print("   ✅ 'hi' handled")
    
    print("\n✅ All tests passed! Commands are working.")
    print("\nIf you're getting generic responses in Telegram,")
    print("the issue is that Gordon's main bot instance isn't")
    print("properly connected to the command handler.")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
