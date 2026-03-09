#!/usr/bin/env python3
"""
Regression test for secure logging configuration.
Verifies that sensitive data is properly redacted from logs.
"""

import unittest
import logging
import io
from secure_logging import SensitiveDataFilter, setup_secure_logging


class TestSecureLogging(unittest.TestCase):
    """Test cases for secure logging functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.filter = SensitiveDataFilter()
    
    def test_api_key_redaction(self):
        """Test that API keys are redacted from log messages."""
        test_cases = [
            (
                "API Key: abc123def4567890123456789012345678901234567890123456789012345678",
                "***API_KEY_REDACTED***"
            ),
            (
                'Config: {"apiKey": "secret1234567890123456789012345678901234567890123456789012345678"}',
                "***API_KEY_REDACTED***"
            ),
        ]
        
        for original, expected_mask in test_cases:
            record = logging.LogRecord(
                name="test", level=logging.INFO, pathname="", lineno=0,
                msg=original, args=(), exc_info=None
            )
            self.filter.filter(record)
            self.assertIn(expected_mask, record.msg or "")
    
    def test_binance_secret_redaction(self):
        """Test that Binance API secrets are redacted."""
        secret = "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2"
        original = f"Binance secretKey: {secret}"
        
        record = logging.LogRecord(
            name="test", level=logging.INFO, pathname="", lineno=0,
            msg=original, args=(), exc_info=None
        )
        self.filter.filter(record)
        
        self.assertNotIn(secret, record.msg or "")
        self.assertIn("SECRET_REDACTED", record.msg or "")
    
    def test_telegram_token_redaction(self):
        """Test that Telegram bot tokens are redacted."""
        token = "123456789:ABCdefGHIjklMNOpqrsTUVwxyz1234567890"
        original = f"Telegram token: {token}"
        
        record = logging.LogRecord(
            name="test", level=logging.INFO, pathname="", lineno=0,
            msg=original, args=(), exc_info=None
        )
        self.filter.filter(record)
        
        self.assertNotIn(token, record.msg or "")
        self.assertIn("TOKEN_REDACTED", record.msg or "")
    
    def test_email_redaction(self):
        """Test that email addresses are redacted."""
        email = "user@example.com"
        original = f"Email {email} sent a request"
        
        record = logging.LogRecord(
            name="test", level=logging.INFO, pathname="", lineno=0,
            msg=original, args=(), exc_info=None
        )
        self.filter.filter(record)
        
        self.assertNotIn(email, record.msg or "")
        self.assertIn("EMAIL_REDACTED", record.msg or "")
    
    def test_password_redaction(self):
        """Test that passwords are redacted."""
        password = "mySuperSecretPassword123!"
        original = f"password: {password}"
        
        record = logging.LogRecord(
            name="test", level=logging.INFO, pathname="", lineno=0,
            msg=original, args=(), exc_info=None
        )
        self.filter.filter(record)
        
        self.assertNotIn(password, record.msg or "")
        self.assertIn("PASSWORD_REDACTED", record.msg or "")
    
    def test_wallet_address_redaction(self):
        """Test that crypto wallet addresses are redacted."""
        wallet = "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb"
        original = f"Wallet: {wallet}"
        
        record = logging.LogRecord(
            name="test", level=logging.INFO, pathname="", lineno=0,
            msg=original, args=(), exc_info=None
        )
        self.filter.filter(record)
        
        self.assertNotIn(wallet, record.msg or "")
        self.assertIn("WALLET_REDACTED", record.msg or "")
    
    def test_url_token_redaction(self):
        """Test that tokens in URLs are redacted."""
        url = "https://api.example.com?token=secret123&user=normal"
        original = f"Request to {url}"
        
        record = logging.LogRecord(
            name="test", level=logging.INFO, pathname="", lineno=0,
            msg=original, args=(), exc_info=None
        )
        self.filter.filter(record)
        
        self.assertNotIn("token=secret123", record.msg or "")
        self.assertIn("token=***REDACTED***", record.msg or "")
        # Non-sensitive params should remain
        self.assertIn("user=normal", record.msg or "")
    
    def test_normal_message_unchanged(self):
        """Test that normal messages without sensitive data are not modified."""
        original = "Normal trading message: BTC price is $50000"
        
        record = logging.LogRecord(
            name="test", level=logging.INFO, pathname="", lineno=0,
            msg=original, args=(), exc_info=None
        )
        self.filter.filter(record)
        
        self.assertEqual(record.msg, original)
    
    def test_logger_setup(self):
        """Test that setup_secure_logging creates a properly configured logger."""
        logger = setup_secure_logging(
            name="test_secure_logger",
            level=logging.DEBUG,
            console=False  # Don't output to console during test
        )
        
        # Check logger has the filter
        filter_names = [f.name for f in logger.filters]
        self.assertTrue(any("SensitiveDataFilter" in str(type(f)) for f in logger.filters))


class TestTradingBotLogging(unittest.TestCase):
    """Test that trading bots use secure logging."""
    
    def test_enhanced_trader_imports_secure_logging(self):
        """Verify enhanced_trader.py imports secure_logging."""
        with open('/Users/milfred/.openclaw/workspace/enhanced_trader.py', 'r') as f:
            content = f.read()
        
        self.assertIn('from secure_logging import', content)
        self.assertIn('setup_secure_logging', content)
    
    def test_gordon_gatekeeper_imports_secure_logging(self):
        """Verify gordon_gatekeeper.py imports secure_logging."""
        with open('/Users/milfred/.openclaw/workspace/gordon_gatekeeper.py', 'r') as f:
            content = f.read()
        
        self.assertIn('from secure_logging import', content)
        self.assertIn('setup_secure_logging', content)
    
    def test_autonomous_trader_imports_secure_logging(self):
        """Verify autonomous_trader.py imports secure_logging."""
        with open('/Users/milfred/.openclaw/workspace/autonomous_trader.py', 'r') as f:
            content = f.read()
        
        self.assertIn('from secure_logging import', content)
        self.assertIn('setup_secure_logging', content)
    
    def test_binance_trader_imports_secure_logging(self):
        """Verify binance_trader.py imports secure_logging."""
        with open('/Users/milfred/.openclaw/workspace/binance_trader.py', 'r') as f:
            content = f.read()
        
        self.assertIn('from secure_logging import', content)
        self.assertIn('setup_secure_logging', content)
    
    def test_gordon_signal_logic_imports_secure_logging(self):
        """Verify gordon_signal_logic_v2.py imports secure_logging."""
        with open('/Users/milfred/.openclaw/workspace/gordon_signal_logic_v2.py', 'r') as f:
            content = f.read()
        
        self.assertIn('from secure_logging import', content)
        self.assertIn('setup_secure_logging', content)


def run_tests():
    """Run all tests and return results."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestSecureLogging))
    suite.addTests(loader.loadTestsFromTestCase(TestTradingBotLogging))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
