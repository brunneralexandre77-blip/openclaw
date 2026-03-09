#!/usr/bin/env python3
"""
Regression test for fix-004: Remove hardcoded Gmail credentials from autonomous_trader.py

This test verifies:
1. GMAIL_USER and GMAIL_PASS are not stored as module-level global variables
2. Credentials are loaded securely from credential store only when needed
3. No plaintext password storage in memory
"""

import ast
import sys

def test_no_global_gmail_credentials():
    """Test that GMAIL_USER and GMAIL_PASS are not global variables"""
    with open('autonomous_trader.py', 'r') as f:
        tree = ast.parse(f.read())
    
    # Find all module-level assignments
    global_vars = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    global_vars.append(target.id)
    
    # Check that GMAIL_USER and GMAIL_PASS are NOT in global vars
    assert 'GMAIL_USER' not in global_vars, \
        "SECURITY VULNERABILITY: GMAIL_USER is stored as a global variable"
    assert 'GMAIL_PASS' not in global_vars, \
        "SECURITY VULNERABILITY: GMAIL_PASS is stored as a global variable"
    
    print("✓ PASS: No global GMAIL_USER or GMAIL_PASS variables found")

def test_secure_credential_function_exists():
    """Test that get_gmail_credentials() function exists"""
    with open('autonomous_trader.py', 'r') as f:
        tree = ast.parse(f.read())
    
    function_names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            function_names.append(node.name)
    
    assert 'get_gmail_credentials' in function_names, \
        "Missing get_gmail_credentials() function for secure credential loading"
    
    print("✓ PASS: get_gmail_credentials() function exists")

def test_send_email_uses_secure_loading():
    """Test that send_email function loads credentials securely"""
    with open('autonomous_trader.py', 'r') as f:
        content = f.read()
    
    # Check that send_email calls get_gmail_credentials
    assert 'get_gmail_credentials()' in content, \
        "send_email should call get_gmail_credentials() to load credentials"
    
    # Check that credentials are cleared after use (in finally block)
    assert 'gmail_user = None' in content and 'gmail_pass = None' in content, \
        "Credentials should be cleared from memory after use"
    
    print("✓ PASS: send_email uses secure credential loading and clears credentials after use")

def test_no_hardcoded_gmail_json_loading_at_module_level():
    """Test that gmail-credentials.json is not loaded at module level"""
    with open('autonomous_trader.py', 'r') as f:
        content = f.read()
    
    # The file should NOT have gmail-credentials.json loading at module level
    # (outside of a function)
    lines = content.split('\n')
    in_function = False
    indent_level = 0
    
    for i, line in enumerate(lines):
        stripped = line.lstrip()
        if stripped.startswith('def '):
            in_function = True
            indent_level = len(line) - len(stripped)
        elif stripped and not stripped.startswith('#'):
            current_indent = len(line) - len(stripped)
            if current_indent <= indent_level and in_function:
                in_function = False
        
        # Check for gmail-credentials.json at module level
        if 'gmail-credentials.json' in line and not in_function:
            assert False, \
                f"SECURITY VULNERABILITY: gmail-credentials.json loaded at module level (line {i+1})"
    
    print("✓ PASS: gmail-credentials.json is not loaded at module level")

if __name__ == '__main__':
    print("="*60)
    print("Running fix-004 regression tests")
    print("="*60)
    
    try:
        test_no_global_gmail_credentials()
        test_secure_credential_function_exists()
        test_send_email_uses_secure_loading()
        test_no_hardcoded_gmail_json_loading_at_module_level()
        
        print("="*60)
        print("✓ ALL TESTS PASSED - Vulnerability fix-004 verified")
        print("="*60)
        sys.exit(0)
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        sys.exit(1)
