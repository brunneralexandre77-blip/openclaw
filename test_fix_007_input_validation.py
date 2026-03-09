#!/usr/bin/env python3
"""
Regression test for fix-007: Input validation for market data in gordon_signal_logic_v2.py
Tests that missing or malformed data raises appropriate errors.
"""

import sys
import unittest

sys.path.insert(0, '/Users/milfred/.openclaw/workspace')
from gordon_signal_logic_v2 import GordonSignalLogic


class TestInputValidation(unittest.TestCase):
    """Test input validation for generate_signal_v2"""
    
    def setUp(self):
        self.logic = GordonSignalLogic()
        self.valid_data = {
            'trend_daily': 'bullish',
            'trend_4h': 'bullish',
            'trend_1h': 'bullish',
            'price': 65000,
            'rsi': 45,
            'momentum': 2.5
        }
    
    def test_valid_data_works(self):
        """Test that valid market data is processed correctly"""
        signal, metadata = self.logic.generate_signal_v2('BTCUSDT', self.valid_data)
        self.assertIn(signal, ['long', 'short', 'hold'])
        self.assertIsInstance(metadata, dict)
    
    def test_missing_trend_daily_raises_error(self):
        """Test that missing trend_daily raises ValueError"""
        invalid_data = {k: v for k, v in self.valid_data.items() if k != 'trend_daily'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('trend_daily', str(context.exception))
    
    def test_missing_trend_4h_raises_error(self):
        """Test that missing trend_4h raises ValueError"""
        invalid_data = {k: v for k, v in self.valid_data.items() if k != 'trend_4h'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('trend_4h', str(context.exception))
    
    def test_missing_trend_1h_raises_error(self):
        """Test that missing trend_1h raises ValueError"""
        invalid_data = {k: v for k, v in self.valid_data.items() if k != 'trend_1h'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('trend_1h', str(context.exception))
    
    def test_missing_price_raises_error(self):
        """Test that missing price raises ValueError"""
        invalid_data = {k: v for k, v in self.valid_data.items() if k != 'price'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('price', str(context.exception))
    
    def test_missing_rsi_raises_error(self):
        """Test that missing rsi raises ValueError"""
        invalid_data = {k: v for k, v in self.valid_data.items() if k != 'rsi'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('rsi', str(context.exception))
    
    def test_missing_momentum_raises_error(self):
        """Test that missing momentum raises ValueError"""
        invalid_data = {k: v for k, v in self.valid_data.items() if k != 'momentum'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('momentum', str(context.exception))
    
    def test_invalid_price_type_raises_error(self):
        """Test that non-numeric price raises TypeError"""
        invalid_data = {**self.valid_data, 'price': 'invalid'}
        with self.assertRaises(TypeError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('price', str(context.exception))
    
    def test_invalid_rsi_type_raises_error(self):
        """Test that non-numeric rsi raises TypeError"""
        invalid_data = {**self.valid_data, 'rsi': 'invalid'}
        with self.assertRaises(TypeError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('rsi', str(context.exception))
    
    def test_invalid_momentum_type_raises_error(self):
        """Test that non-numeric momentum raises TypeError"""
        invalid_data = {**self.valid_data, 'momentum': 'invalid'}
        with self.assertRaises(TypeError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('momentum', str(context.exception))
    
    def test_invalid_trend_daily_value_raises_error(self):
        """Test that invalid trend_daily value raises ValueError"""
        invalid_data = {**self.valid_data, 'trend_daily': 'upward'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('trend_daily', str(context.exception))
    
    def test_invalid_trend_4h_value_raises_error(self):
        """Test that invalid trend_4h value raises ValueError"""
        invalid_data = {**self.valid_data, 'trend_4h': 'downward'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('trend_4h', str(context.exception))
    
    def test_invalid_trend_1h_value_raises_error(self):
        """Test that invalid trend_1h value raises ValueError"""
        invalid_data = {**self.valid_data, 'trend_1h': 'sideways'}
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        self.assertIn('trend_1h', str(context.exception))
    
    def test_multiple_missing_fields_reported(self):
        """Test that all missing fields are reported in error message"""
        invalid_data = {'price': 65000}  # Missing most fields
        with self.assertRaises(ValueError) as context:
            self.logic.generate_signal_v2('BTCUSDT', invalid_data)
        error_msg = str(context.exception)
        self.assertIn('trend_daily', error_msg)
        self.assertIn('trend_4h', error_msg)
        self.assertIn('trend_1h', error_msg)
        self.assertIn('rsi', error_msg)
        self.assertIn('momentum', error_msg)


if __name__ == '__main__':
    print("=" * 70)
    print("REGRESSION TEST: fix-007 - Input Validation for Market Data")
    print("=" * 70)
    unittest.main(verbosity=2)
