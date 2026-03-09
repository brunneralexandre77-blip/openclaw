#!/usr/bin/env python3
"""
Regression test for fix-001: Verify hardcoded Telegram token is removed
"""

import os
import sys
import re

def test_no_hardcoded_token():
    """Test that no hardcoded Telegram bot token exists in source"""
    with open('gordon_gatekeeper.py', 'r') as f:
        content = f.read()
    
    # Check for hardcoded bot token pattern (should NOT exist)
    token_pattern = r'\d{9,}:[A-Za-z0-9_-]{30,}'
    matches = re.findall(token_pattern, content)
    
    if matches:
        print(f"❌ FAIL: Hardcoded token(s) found: {matches}")
        return False
    
    print("✅ PASS: No hardcoded Telegram bot tokens found")
    return True

def test_token_from_env():
    """Test that token is loaded from environment variable"""
    with open('gordon_gatekeeper.py', 'r') as f:
        content = f.read()
    
    # Check for os.environ.get usage
    if "os.environ.get('TELEGRAM_BOT_TOKEN'" in content:
        print("✅ PASS: Token loaded from TELEGRAM_BOT_TOKEN environment variable")
        return True
    else:
        print("❌ FAIL: Token not loaded from environment variable")
        return False

def test_class_works_with_env():
    """Test that GordonGatekeeper class initializes with env var"""
    os.environ['TELEGRAM_BOT_TOKEN'] = 'test_token_from_env'
    
    try:
        from gordon_gatekeeper import GordonGatekeeper
        gk = GordonGatekeeper()
        
        if gk.telegram_token == 'test_token_from_env':
            print("✅ PASS: Class correctly reads token from environment")
            return True
        else:
            print(f"❌ FAIL: Token not read correctly, got: {gk.telegram_token}")
            return False
    except Exception as e:
        print(f"❌ FAIL: Error initializing class: {e}")
        return False

def test_class_handles_missing_env():
    """Test that class handles missing env var gracefully"""
    # Remove env var if exists
    if 'TELEGRAM_BOT_TOKEN' in os.environ:
        del os.environ['TELEGRAM_BOT_TOKEN']
    
    try:
        # Need to reimport to get fresh class
        import importlib
        import gordon_gatekeeper
        importlib.reload(gordon_gatekeeper)
        
        gk = gordon_gatekeeper.GordonGatekeeper()
        
        if gk.telegram_token == '':
            print("✅ PASS: Class handles missing env var (empty string default)")
            return True
        else:
            print(f"❌ FAIL: Unexpected token value: {gk.telegram_token}")
            return False
    except Exception as e:
        print(f"❌ FAIL: Error with missing env var: {e}")
        return False

if __name__ == '__main__':
    print("=" * 60)
    print("REGRESSION TEST: fix-001 - Remove hardcoded Telegram token")
    print("=" * 60)
    
    results = []
    results.append(test_no_hardcoded_token())
    results.append(test_token_from_env())
    results.append(test_class_works_with_env())
    results.append(test_class_handles_missing_env())
    
    print("\n" + "=" * 60)
    passed = sum(results)
    total = len(results)
    print(f"Results: {passed}/{total} tests passed")
    
    if all(results):
        print("✅ ALL TESTS PASSED - Vulnerability is patched")
        sys.exit(0)
    else:
        print("❌ SOME TESTS FAILED")
        sys.exit(1)
