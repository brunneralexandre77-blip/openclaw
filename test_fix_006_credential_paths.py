#!/usr/bin/env python3
"""
Regression test for fix-006: Verify credential paths are configurable via environment variables
"""

import os
import sys
import tempfile
import json

def test_binance_trader_env_var():
    """Test that binance_trader.py uses environment variable for credential path"""
    # Set custom path via environment variable
    custom_path = '/tmp/test_binance_creds.json'
    os.environ['BINANCE_CREDENTIALS_PATH'] = custom_path
    os.environ['GMAIL_CREDENTIALS_PATH'] = '/tmp/test_gmail_creds.json'
    
    # Create test credential files
    test_creds = {'apiKey': 'test_key', 'secretKey': 'test_secret'}
    with open(custom_path, 'w') as f:
        json.dump(test_creds, f)
    
    # Read the file and check for environment variable usage
    with open('binance_trader.py', 'r') as f:
        content = f.read()
    
    # Verify os.environ.get is used
    assert 'os.environ.get' in content, "binance_trader.py should use os.environ.get for credential paths"
    assert "BINANCE_CREDENTIALS_PATH" in content, "binance_trader.py should reference BINANCE_CREDENTIALS_PATH env var"
    assert "GMAIL_CREDENTIALS_PATH" in content, "binance_trader.py should reference GMAIL_CREDENTIALS_PATH env var"
    
    # Verify no hardcoded paths remain (except in default values)
    lines = content.split('\n')
    for line in lines:
        if '/root/clawd/credentials/' in line and 'os.environ.get' not in line:
            # Check if it's just a default value in the get() call
            if 'get(' not in line:
                assert False, f"Found hardcoded path without environment variable: {line}"
    
    print("✓ binance_trader.py uses environment variables correctly")
    return True

def test_simple_trader_env_var():
    """Test that simple_trader.py uses environment variable for credential path"""
    custom_path = '/tmp/test_simple_creds.json'
    os.environ['BINANCE_CREDENTIALS_PATH'] = custom_path
    
    test_creds = {'apiKey': 'test_key', 'secretKey': 'test_secret'}
    with open(custom_path, 'w') as f:
        json.dump(test_creds, f)
    
    with open('simple_trader.py', 'r') as f:
        content = f.read()
    
    assert 'os.environ.get' in content, "simple_trader.py should use os.environ.get for credential path"
    assert "BINANCE_CREDENTIALS_PATH" in content, "simple_trader.py should reference BINANCE_CREDENTIALS_PATH env var"
    
    lines = content.split('\n')
    for line in lines:
        if '/root/clawd/credentials/' in line and 'os.environ.get' not in line:
            if 'get(' not in line:
                assert False, f"Found hardcoded path without environment variable: {line}"
    
    print("✓ simple_trader.py uses environment variables correctly")
    return True

def test_autonomous_trader_env_var():
    """Test that autonomous_trader.py uses environment variables for credential paths"""
    custom_path = '/tmp/test_auto_creds.json'
    os.environ['BINANCE_CREDENTIALS_PATH'] = custom_path
    os.environ['GMAIL_CREDENTIALS_PATH'] = '/tmp/test_auto_gmail.json'
    
    test_creds = {'apiKey': 'test_key', 'secretKey': 'test_secret'}
    with open(custom_path, 'w') as f:
        json.dump(test_creds, f)
    
    with open('autonomous_trader.py', 'r') as f:
        content = f.read()
    
    assert 'os.environ.get' in content, "autonomous_trader.py should use os.environ.get for credential paths"
    assert "BINANCE_CREDENTIALS_PATH" in content, "autonomous_trader.py should reference BINANCE_CREDENTIALS_PATH env var"
    assert "GMAIL_CREDENTIALS_PATH" in content, "autonomous_trader.py should reference GMAIL_CREDENTIALS_PATH env var"
    
    lines = content.split('\n')
    for line in lines:
        if '/root/clawd/credentials/' in line and 'os.environ.get' not in line:
            if 'get(' not in line:
                assert False, f"Found hardcoded path without environment variable: {line}"
    
    print("✓ autonomous_trader.py uses environment variables correctly")
    return True

def test_enhanced_trader_env_var():
    """Test that enhanced_trader.py uses environment variable for credential path"""
    custom_path = '/tmp/test_enhanced_creds.json'
    os.environ['BINANCE_CREDENTIALS_PATH'] = custom_path
    
    test_creds = {'apiKey': 'test_key', 'secretKey': 'test_secret'}
    with open(custom_path, 'w') as f:
        json.dump(test_creds, f)
    
    with open('enhanced_trader.py', 'r') as f:
        content = f.read()
    
    assert 'os.environ.get' in content, "enhanced_trader.py should use os.environ.get for credential path"
    assert "BINANCE_CREDENTIALS_PATH" in content, "enhanced_trader.py should reference BINANCE_CREDENTIALS_PATH env var"
    
    # Check for hardcoded paths (except in default values)
    lines = content.split('\n')
    for line in lines:
        if '/Users/milfred/.openclaw/credentials/' in line and 'os.environ.get' not in line:
            if 'get(' not in line:
                assert False, f"Found hardcoded path without environment variable: {line}"
    
    print("✓ enhanced_trader.py uses environment variables correctly")
    return True

def test_backward_compatibility():
    """Test that default paths are provided for backward compatibility"""
    
    files = ['binance_trader.py', 'simple_trader.py', 'autonomous_trader.py', 'enhanced_trader.py']
    
    for filepath in files:
        with open(filepath, 'r') as f:
            content = f.read()
        
        # Check that default values are provided
        assert "os.environ.get('BINANCE_CREDENTIALS_PATH'" in content or \
               "os.environ.get('GMAIL_CREDENTIALS_PATH'" in content, \
               f"{filepath} should use os.environ.get with default values"
        
        # Verify the default paths are sensible
        if 'binance' in filepath.lower() or 'simple' in filepath.lower() or 'autonomous' in filepath.lower():
            assert '/root/clawd/credentials/binance-credentials.json' in content or \
                   '/root/clawd/credentials/gmail-credentials.json' in content, \
                   f"{filepath} should have sensible default paths"
        elif 'enhanced' in filepath.lower():
            assert '/Users/milfred/.openclaw/credentials/services/binance-credentials.json' in content, \
                   f"{filepath} should have sensible default path"
    
    print("✓ All files have sensible default paths for backward compatibility")
    return True

def main():
    """Run all regression tests"""
    print("="*60)
    print("Running fix-006 regression tests: Credential path environment variables")
    print("="*60)
    
    tests = [
        test_binance_trader_env_var,
        test_simple_trader_env_var,
        test_autonomous_trader_env_var,
        test_enhanced_trader_env_var,
        test_backward_compatibility,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            if test():
                passed += 1
        except AssertionError as e:
            print(f"✗ {test.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} ERROR: {e}")
            failed += 1
    
    print("="*60)
    print(f"Results: {passed} passed, {failed} failed")
    print("="*60)
    
    # Cleanup
    for f in ['/tmp/test_binance_creds.json', '/tmp/test_simple_creds.json', 
              '/tmp/test_auto_creds.json', '/tmp/test_auto_gmail.json', 
              '/tmp/test_enhanced_creds.json']:
        if os.path.exists(f):
            os.remove(f)
    
    return failed == 0

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
