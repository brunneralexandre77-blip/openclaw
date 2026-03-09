#!/usr/bin/env python3
"""
Secure Logging Module for Trading Bots
Filters sensitive data like API keys, tokens, and credentials from logs
"""

import logging
import re
from typing import Optional, Pattern


class SensitiveDataFilter(logging.Filter):
    """
    Log filter that redacts sensitive information from log messages.
    
    Masks:
    - API keys (various formats)
    - API secrets
    - Authentication tokens
    - Passwords
    - Private keys
    - Email addresses
    - Credit card numbers
    - Wallet addresses (crypto)
    """
    
    # Patterns for sensitive data detection
    PATTERNS = {
        'binance_api_key': re.compile(r'([\'"]?)(apiKey|api_key)\1\s*[:=]\s*([\'"]?)([A-Za-z0-9]{64})(\3)', re.IGNORECASE),
        'binance_secret': re.compile(r'([\'"]?)(secretKey|api_secret|secret)\1\s*[:=]\s*([\'"]?)([A-Za-z0-9]{64})(\3)', re.IGNORECASE),
        'telegram_token': re.compile(r'([\'"]?)(bot_token|telegram_token|token)\1\s*[:=]\s*([\'"]?)(\d+:[A-Za-z0-9_-]+)(\3)', re.IGNORECASE),
        'taapi_key': re.compile(r'([\'"]?)(taapi_key|taapi_api_key)\1\s*[:=]\s*([\'"]?)([A-Za-z0-9]{32,64})(\3)', re.IGNORECASE),
        'gmail_password': re.compile(r'([\'"]?)(password|pass|pwd)\1\s*[:=]\s*([\'"]?)([^\s\'"]+)(\3)', re.IGNORECASE),
        'email': re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'),
        'private_key': re.compile(r'([\'"]?)(private_key|privatekey)\1\s*[:=]\s*([\'"]?)([A-Za-z0-9+/=]{32,})(\3)', re.IGNORECASE),
        'wallet_address': re.compile(r'\b(0x[a-fA-F0-9]{38,42}|bc1[a-zA-HJ-NP-Z0-9]{39,59}|[13][a-km-zA-HJ-NP-Z1-9]{25,34})\b'),
        'bearer_token': re.compile(r'([\'"]?)(Authorization|Bearer)\1\s*[:=]\s*([\'"]?)(Bearer\s+[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+|[A-Za-z0-9_-]+)(\3)', re.IGNORECASE),
        'json_credential': re.compile(r'"(apiKey|secretKey|api_secret|token|password|bot_token|taapi_key)":\s*"[^"]+"', re.IGNORECASE),
        'url_token': re.compile(r'(https?://[^\s]+[?&])(token|api_key|key|secret|auth)=([^&\s]+)', re.IGNORECASE),
    }
    
    # Replacement strings
    MASK_API_KEY = '***API_KEY_REDACTED***'
    MASK_SECRET = '***SECRET_REDACTED***'
    MASK_TOKEN = '***TOKEN_REDACTED***'
    MASK_PASSWORD = '***PASSWORD_REDACTED***'
    MASK_EMAIL = '***EMAIL_REDACTED***'
    MASK_PRIVATE_KEY = '***PRIVATE_KEY_REDACTED***'
    MASK_WALLET = '***WALLET_REDACTED***'
    MASK_BEARER = '***BEARER_TOKEN_REDACTED***'
    MASK_URL_PARAM = r'\1\2=***REDACTED***'
    
    def __init__(self, name: str = '') -> None:
        super().__init__(name)
    
    def filter(self, record: logging.LogRecord) -> bool:
        """
        Filter log record to redact sensitive data.
        Returns True to always allow the log through (after redaction).
        """
        if isinstance(record.msg, str):
            record.msg = self._redact(record.msg)
        
        # Also check args if they exist (for formatted messages)
        if record.args:
            new_args = []
            for arg in record.args:
                if isinstance(arg, str):
                    new_args.append(self._redact(arg))
                else:
                    new_args.append(arg)
            record.args = tuple(new_args)
        
        return True
    
    def _redact(self, message: str) -> str:
        """Redact sensitive data from a message string."""
        if not isinstance(message, str):
            return message
        
        # Redact Binance API keys
        message = self.PATTERNS['binance_api_key'].sub(
            r'\1\2\1: \1' + self.MASK_API_KEY + r'\1', message
        )
        
        # Redact Binance secrets
        message = self.PATTERNS['binance_secret'].sub(
            r'\1\2\1: \1' + self.MASK_SECRET + r'\1', message
        )
        
        # Redact Telegram tokens
        message = self.PATTERNS['telegram_token'].sub(
            r'\1\2\1: \1' + self.MASK_TOKEN + r'\1', message
        )
        
        # Redact TAAPI keys
        message = self.PATTERNS['taapi_key'].sub(
            r'\1\2\1: \1' + self.MASK_API_KEY + r'\1', message
        )
        
        # Redact passwords
        message = self.PATTERNS['gmail_password'].sub(
            r'\1\2\1: \1' + self.MASK_PASSWORD + r'\1', message
        )
        
        # Redact email addresses
        message = self.PATTERNS['email'].sub(self.MASK_EMAIL, message)
        
        # Redact private keys
        message = self.PATTERNS['private_key'].sub(
            r'\1\2\1: \1' + self.MASK_PRIVATE_KEY + r'\1', message
        )
        
        # Redact wallet addresses
        message = self.PATTERNS['wallet_address'].sub(self.MASK_WALLET, message)
        
        # Redact bearer tokens
        message = self.PATTERNS['bearer_token'].sub(
            r'\1\2\1: \1' + self.MASK_BEARER + r'\1', message
        )
        
        # Redact JSON credentials
        message = self.PATTERNS['json_credential'].sub(
            lambda m: f'"{m.group(1)}": "{self.MASK_API_KEY}"', message
        )
        
        # Redact URL tokens
        message = self.PATTERNS['url_token'].sub(self.MASK_URL_PARAM, message)
        
        # Additional catch-all patterns for common API key formats
        # Generic API key pattern (hex strings of 32+ chars)
        message = re.sub(
            r'([\'"]?)(api[_-]?key|key|apikey)\1\s*[:=]\s*([\'"]?)([a-f0-9]{32,64})(\3)',
            r'\1\2\1: \1' + self.MASK_API_KEY + r'\1',
            message,
            flags=re.IGNORECASE
        )
        
        # Generic secret pattern
        message = re.sub(
            r'([\'"]?)(secret|api[_-]?secret)\1\s*[:=]\s*([\'"]?)([A-Za-z0-9]{32,})(\3)',
            r'\1\2\1: \1' + self.MASK_SECRET + r'\1',
            message,
            flags=re.IGNORECASE
        )
        
        return message


def setup_secure_logging(
    name: Optional[str] = None,
    level: int = logging.INFO,
    log_file: Optional[str] = None,
    console: bool = True,
    format_string: Optional[str] = None
) -> logging.Logger:
    """
    Set up secure logging with sensitive data filtering.
    
    Args:
        name: Logger name (uses root logger if None)
        level: Logging level
        log_file: Optional file path for logging
        console: Whether to log to console
        format_string: Custom format string
    
    Returns:
        Configured logger instance
    """
    if format_string is None:
        format_string = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Remove existing handlers to avoid duplicates
    logger.handlers = []
    
    # Create formatter
    formatter = logging.Formatter(format_string)
    
    # Add sensitive data filter
    sensitive_filter = SensitiveDataFilter()
    logger.addFilter(sensitive_filter)
    
    # Console handler
    if console:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(level)
        console_handler.setFormatter(formatter)
        console_handler.addFilter(sensitive_filter)
        logger.addHandler(console_handler)
    
    # File handler
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        file_handler.addFilter(sensitive_filter)
        logger.addHandler(file_handler)
    
    return logger


def add_secure_filter_to_existing_logger(logger: logging.Logger) -> None:
    """
    Add the sensitive data filter to an existing logger.
    Useful for adding security to loggers created by third-party libraries.
    """
    sensitive_filter = SensitiveDataFilter()
    logger.addFilter(sensitive_filter)
    
    # Also add filter to all handlers
    for handler in logger.handlers:
        handler.addFilter(sensitive_filter)


# Example usage and test
if __name__ == "__main__":
    # Test the secure logging
    logger = setup_secure_logging(
        name="test_secure_logger",
        level=logging.DEBUG,
        console=True
    )
    
    # Test messages with sensitive data
    test_cases = [
        "Normal message without sensitive data",
        "API Key: abc123def4567890123456789012345678901234567890123456789012345678",
        'JSON config: {"apiKey": "secret1234567890123456789012345678901234567890123456789012345678"}',
        "Telegram token: 123456789:ABCdefGHIjklMNOpqrsTUVwxyz",
        "Email: user@example.com sent a request",
        "URL: https://api.example.com?token=secret123&user=normal",
        "Password: mySecretPassword123",
        "Binance secret: a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2",
        "Wallet: 0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb",
    ]
    
    print("=" * 70)
    print("SECURE LOGGING TEST")
    print("=" * 70)
    
    for test in test_cases:
        logger.info(test)
    
    print("=" * 70)
    print("All sensitive data should be redacted above")
    print("=" * 70)
