#!/usr/bin/env python3
"""
Regression test for fix-005: Verify Gmail credentials are not stored as instance variables
"""

import sys
import os
import json
from unittest.mock import patch, mock_open, MagicMock

# Mock the required modules before importing binance_trader
sys.modules['binance'] = MagicMock()
sys.modules['binance.client'] = MagicMock()
sys.modules['binance.exceptions'] = MagicMock()
sys.modules['tradingview_ta'] = MagicMock()

# Create mock Client
mock_client_class = MagicMock()
sys.modules['binance.client'].Client = mock_client_class
sys.modules['binance.exceptions'].BinanceAPIException = Exception

# Create mock TA_Handler
mock_handler = MagicMock()
sys.modules['tradingview_ta'].TA_Handler = mock_handler
sys.modules['tradingview_ta'].Interval = MagicMock()
sys.modules['tradingview_ta'].Exchange = MagicMock()

# Test 1: Verify no gmail_user or gmail_pass instance variables
print("Test 1: Checking that gmail credentials are NOT stored as instance variables...")

# Import after patching
import importlib
import binance_trader as bt

# Patch the credential loading to avoid file access
with patch.object(bt.BinanceTrader, 'load_credentials', lambda self: None):
    trader = bt.BinanceTrader()
    trader.client = MagicMock()

# Check that gmail_user and gmail_pass are NOT instance variables
has_gmail_user = hasattr(trader, 'gmail_user')
has_gmail_pass = hasattr(trader, 'gmail_pass')

if has_gmail_user:
    print("FAIL: gmail_user is still stored as instance variable")
    sys.exit(1)
else:
    print("PASS: gmail_user is NOT stored as instance variable")

if has_gmail_pass:
    print("FAIL: gmail_pass is still stored as instance variable")
    sys.exit(1)
else:
    print("PASS: gmail_pass is NOT stored as instance variable")

# Test 2: Verify get_gmail_credentials method exists and works
print("\nTest 2: Checking that get_gmail_credentials method exists and loads credentials on-demand...")

# Check method exists
if not hasattr(trader, 'get_gmail_credentials'):
    print("FAIL: get_gmail_credentials method does not exist")
    sys.exit(1)
else:
    print("PASS: get_gmail_credentials method exists")

# Mock the file read for Gmail credentials
with patch('builtins.open', mock_open(read_data=json.dumps({
    'email': 'test@gmail.com',
    'password': 'test_password'
}))) as mock_file:
    # Call the method
    user, password = trader.get_gmail_credentials()
    
    if user == 'test@gmail.com' and password == 'test_password':
        print("PASS: get_gmail_credentials returns credentials correctly")
    else:
        print(f"FAIL: get_gmail_credentials returned unexpected values: {user}, {password}")
        sys.exit(1)

# Test 3: Verify credentials are loaded fresh each time (not cached)
print("\nTest 3: Checking that credentials are loaded fresh each time...")

call_count = [0]
def side_effect(*args, **kwargs):
    call_count[0] += 1
    return mock_open(read_data=json.dumps({
        'email': f'test{call_count[0]}@gmail.com',
        'password': f'password{call_count[0]}'
    }))(*args, **kwargs)

with patch('builtins.open', side_effect):
    user1, pass1 = trader.get_gmail_credentials()
    user2, pass2 = trader.get_gmail_credentials()
    
    if call_count[0] == 2:
        print("PASS: Credentials are loaded fresh each time (file opened twice)")
    else:
        print(f"FAIL: Expected 2 file opens, got {call_count[0]}")
        sys.exit(1)

# Test 4: Verify send_email_report uses on-demand credential loading
print("\nTest 4: Checking that send_email_report loads credentials on-demand...")

with patch('builtins.open', mock_open(read_data=json.dumps({
    'email': 'sender@gmail.com',
    'password': 'sender_pass'
}))) as mock_file:
    with patch('smtplib.SMTP') as mock_smtp:
        mock_server = MagicMock()
        mock_smtp.return_value = mock_server
        
        # Call send_email_report
        trader.send_email_report("Test Subject", "Test Body")
        
        # Verify SMTP login was called with the credentials
        if mock_server.login.called:
            call_args = mock_server.login.call_args
            if call_args[0][0] == 'sender@gmail.com' and call_args[0][1] == 'sender_pass':
                print("PASS: send_email_report loads and uses credentials correctly")
            else:
                print(f"FAIL: Unexpected login credentials: {call_args}")
                sys.exit(1)
        else:
            print("FAIL: SMTP login was not called")
            sys.exit(1)

print("\n" + "="*60)
print("All regression tests PASSED!")
print("Vulnerability fix-005 is verified:")
print("- Gmail credentials are NOT stored as instance variables")
print("- Credentials are loaded securely on-demand via get_gmail_credentials()")
print("- No plaintext password storage in object memory")
print("="*60)
