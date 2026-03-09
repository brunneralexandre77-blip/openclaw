#!/usr/bin/env python3
"""
Regression test for fix-002: Remove hardcoded TAAPI API key from enhanced_trader.py

This test verifies:
1. No hardcoded secrets remain in enhanced_trader.py
2. API key is loaded from environment variable TAAPI_API_KEY
3. TAAPI integration functions when key is provided
4. TAAPI integration gracefully handles missing key
"""

import os
import sys
import re
import unittest
from unittest.mock import patch, MagicMock

# Add workspace to path
sys.path.insert(0, '/Users/milfred/.openclaw/workspace')

class TestTaapiSecurityFix(unittest.TestCase):
    """Test that TAAPI API key security vulnerability is fixed"""

    def test_no_hardcoded_taapi_key_in_source(self):
        """Verify no hardcoded JWT or API keys exist in enhanced_trader.py"""
        with open('/Users/milfred/.openclaw/workspace/enhanced_trader.py', 'r') as f:
            content = f.read()

        # Check for JWT pattern (base64-encoded JWT segments)
        jwt_pattern = r'eyJ[a-zA-Z0-9_-]*\.eyJ[a-zA-Z0-9_-]*\.[a-zA-Z0-9_-]*'
        jwt_matches = re.findall(jwt_pattern, content)

        self.assertEqual(len(jwt_matches), 0,
            f"Found hardcoded JWT token(s) in source code: {jwt_matches}")

        # Check for common API key patterns
        api_key_patterns = [
            r'taapi_key\s*=\s*["\'][^"\']{20,}["\']',  # taapi_key = "long_string"
            r'api[_-]?key\s*=\s*["\'][^"\']{20,}["\']',  # api_key = "long_string"
        ]

        for pattern in api_key_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            # Filter out environment variable lookups
            filtered = [m for m in matches if 'os.environ' not in m and 'getenv' not in m]
            self.assertEqual(len(filtered), 0,
                f"Found potential hardcoded API key: {filtered}")

    def test_taapi_key_loaded_from_environment(self):
        """Verify taapi_key is loaded from environment variable"""
        with open('/Users/milfred/.openclaw/workspace/enhanced_trader.py', 'r') as f:
            content = f.read()

        # Check for environment variable loading
        self.assertIn('os.environ.get', content,
            "TAAPI key should be loaded via os.environ.get()")
        self.assertIn('TAAPI_API_KEY', content,
            "Should reference TAAPI_API_KEY environment variable")

    def test_graceful_handling_of_missing_key(self):
        """Verify bot handles missing TAAPI_API_KEY gracefully"""
        # Ensure TAAPI_API_KEY is not set
        env_patch = patch.dict(os.environ, {}, clear=True)

        with env_patch:
            # Mock the Binance client to avoid needing real credentials
            with patch('enhanced_trader.Client'):
                # Import after patching
                from enhanced_trader import EnhancedTradingBot

                # Create bot instance - should not raise
                bot = EnhancedTradingBot('fake_key', 'fake_secret', testnet=True)

                # Verify taapi_key is None when env var not set
                self.assertIsNone(bot.taapi_key,
                    "taapi_key should be None when TAAPI_API_KEY not set")

                # Verify get_taapi_rsi returns None gracefully
                result = bot.get_taapi_rsi('BTCUSDT', '1h')
                self.assertIsNone(result,
                    "get_taapi_rsi should return None when no API key configured")

    def test_taapi_integration_with_valid_key(self):
        """Verify TAAPI integration works when key is provided"""
        test_key = "test_taapi_api_key_12345"
        env_patch = patch.dict(os.environ, {'TAAPI_API_KEY': test_key})

        with env_patch:
            with patch('enhanced_trader.Client'):
                from enhanced_trader import EnhancedTradingBot
                bot = EnhancedTradingBot('fake_key', 'fake_secret', testnet=True)

                # Verify key is loaded from environment
                self.assertEqual(bot.taapi_key, test_key,
                    "taapi_key should be loaded from TAAPI_API_KEY environment variable")

    def test_no_secrets_in_logs(self):
        """Verify no secrets are logged"""
        with open('/Users/milfred/.openclaw/workspace/enhanced_trader.py', 'r') as f:
            content = f.read()

        # Check that API key is not logged
        log_patterns = [
            r'logger\.(info|debug|warning|error)\([^)]*taapi_key',
            r'print\([^)]*taapi_key',
        ]

        for pattern in log_patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            self.assertEqual(len(matches), 0,
                f"Potential secret logging found: {matches}")


class TestTaapiFunctionality(unittest.TestCase):
    """Test that TAAPI functionality still works after security fix"""

    @patch('enhanced_trader.requests.get')
    @patch('enhanced_trader.Client')
    def test_get_taapi_rsi_with_key(self, mock_client, mock_get):
        """Verify get_taapi_rsi works when API key is provided"""
        # Setup mock response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'value': 65.5}
        mock_get.return_value = mock_response

        # Set environment variable
        with patch.dict(os.environ, {'TAAPI_API_KEY': 'test_key_123'}):
            from enhanced_trader import EnhancedTradingBot
            bot = EnhancedTradingBot('fake_key', 'fake_secret', testnet=True)

            # Call the method
            result = bot.get_taapi_rsi('BTCUSDT', '1h')

            # Verify result
            self.assertEqual(result, 65.5)

            # Verify API was called with correct key
            mock_get.assert_called_once()
            call_args = mock_get.call_args
            self.assertIn('params', call_args[1] or call_args.kwargs)
            params = call_args[1].get('params') or call_args.kwargs.get('params')
            self.assertEqual(params['secret'], 'test_key_123')

    @patch('enhanced_trader.Client')
    def test_get_taapi_rsi_without_key(self, mock_client):
        """Verify get_taapi_rsi returns None when no API key"""
        with patch.dict(os.environ, {}, clear=True):
            from enhanced_trader import EnhancedTradingBot
            bot = EnhancedTradingBot('fake_key', 'fake_secret', testnet=True)

            result = bot.get_taapi_rsi('BTCUSDT', '1h')
            self.assertIsNone(result)


def run_tests():
    """Run all regression tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestTaapiSecurityFix))
    suite.addTests(loader.loadTestsFromTestCase(TestTaapiFunctionality))

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Return exit code
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    sys.exit(run_tests())
