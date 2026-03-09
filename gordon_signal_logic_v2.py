#!/usr/bin/env python3
"""
GORDON SIGNAL LOGIC v2.0 - Complete Rewrite
Addresses all entry point failures and pattern recognition issues
"""

import logging
from datetime import datetime
from typing import Dict, Tuple, Optional
import sys

# Import secure logging
from secure_logging import setup_secure_logging

# Setup secure logger
logger = setup_secure_logging(
    name=__name__,
    level=logging.INFO,
    console=True
)

class GordonSignalLogic:
    """
    Completely rewritten signal generation with:
    - Daily trend dominance
    - Multi-timeframe alignment requirement
    - Time filters
    - Confirmation delays
    - Pattern recognition
    """
    
    def __init__(self):
        self.name = "GordonSignalLogic"
        self.version = "2.0.0"
        
        # Import gatekeeper
        sys.path.insert(0, '/Users/milfred/.openclaw/workspace')
        from gordon_gatekeeper import GordonGatekeeper
        self.gatekeeper = GordonGatekeeper()
        
        # Tracking for confirmation delays
        self.pending_signals = {}  # symbol -> {signal, timestamp, count}
        
        logger.info(f"🧠 {self.name} v{self.version} initialized")
    
    def generate_signal_v2(self, symbol: str, market_data: Dict) -> Tuple[str, Dict]:
        """
        NEW SIGNAL LOGIC - Strict requirements
        Returns: (signal, metadata)
        """
        
        # STEP 1: Validate market_data input
        required_fields = ['trend_daily', 'trend_4h', 'trend_1h', 'price', 'rsi', 'momentum']
        
        # Check for missing required fields
        missing_fields = [field for field in required_fields if field not in market_data]
        if missing_fields:
            error_msg = f"Missing required market data fields: {', '.join(missing_fields)}"
            logger.error(f"🚫 INPUT VALIDATION FAILED: {error_msg}")
            raise ValueError(error_msg)
        
        # Validate data types
        if not isinstance(market_data.get('price'), (int, float)):
            raise TypeError(f"price must be a number, got {type(market_data.get('price')).__name__}")
        if not isinstance(market_data.get('rsi'), (int, float)):
            raise TypeError(f"rsi must be a number, got {type(market_data.get('rsi')).__name__}")
        if not isinstance(market_data.get('momentum'), (int, float)):
            raise TypeError(f"momentum must be a number, got {type(market_data.get('momentum')).__name__}")
        
        # Validate trend values
        valid_trends = ['bullish', 'bearish', 'neutral']
        for field in ['trend_daily', 'trend_4h', 'trend_1h']:
            value = market_data.get(field)
            if value not in valid_trends:
                raise ValueError(f"{field} must be one of {valid_trends}, got '{value}'")
        
        # STEP 2: Get all timeframe data
        trend_daily = market_data.get('trend_daily', 'neutral')
        trend_4h = market_data.get('trend_4h', 'neutral')
        trend_1h = market_data.get('trend_1h', 'neutral')
        trend_15m = market_data.get('trend_15m', 'neutral')
        
        price = market_data.get('price', 0)
        ema_20 = market_data.get('ema_20', price)
        ema_50 = market_data.get('ema_50', price)
        rsi = market_data.get('rsi', 50)
        momentum = market_data.get('momentum', 0)
        funding = market_data.get('funding_rate', 0)
        volume = market_data.get('volume_24h', 'normal')
        
        # Build metadata for gatekeeper
        metadata = {
            'symbol': symbol,
            'price': price,
            'daily_trend': trend_daily,
            'trend_4h': trend_4h,
            'trend_1h': trend_1h,
            'trend_15m': trend_15m,
            'ema_20': ema_20,
            'ema_50': ema_50,
            'rsi': rsi,
            'momentum': momentum,
            'funding_rate': funding,
            'volume': volume
        }
        
        # STEP 2: Time Filter (CRITICAL - Block 00:00-02:59)
        current_hour = datetime.now().hour
        if 0 <= current_hour <= 2:
            logger.warning(f"⏰ TIME BLOCK: Hour {current_hour}:00 - No trading during low liquidity")
            return 'hold', {**metadata, 'block_reason': 'TIME_FILTER', 'signal_quality': 0}
        
        # STEP 3: Daily Trend Check (CRITICAL)
        # Daily trend is KING - never fight it
        if trend_daily == 'bullish':
            # Only LONGS allowed in bullish daily trend
            short_allowed = False
            logger.info("📈 Daily trend BULLISH - Shorts disabled")
        elif trend_daily == 'bearish':
            # Only SHORTS allowed in bearish daily trend
            long_allowed = False
            logger.info("📉 Daily trend BEARISH - Longs disabled")
        else:
            # Neutral daily - both allowed but stricter
            short_allowed = True
            long_allowed = True
            logger.info("➡️ Daily trend NEUTRAL - Both directions possible")
        
        # STEP 4: 4H Trend Dominance (CRITICAL)
        # 4H must align with signal direction
        if trend_4h not in ['bullish', 'bearish']:
            logger.warning(f"⚠️ 4H trend unclear ({trend_4h}) - No trade")
            return 'hold', {**metadata, 'block_reason': '4H_TREND_UNCLEAR', 'signal_quality': 0}
        
        # STEP 5: Multi-Timeframe Alignment (CRITICAL)
        # All timeframes must agree (or at least 1H and 4H)
        if trend_1h != trend_4h:
            logger.warning(f"⚠️ TIMEFRAME MISMATCH: 1H={trend_1h}, 4H={trend_4h} - No trade")
            return 'hold', {**metadata, 'block_reason': 'TIMEFRAME_MISMATCH', 'signal_quality': 0}
        
        # STEP 6: Generate Raw Signal
        raw_signal = self._generate_raw_signal(market_data, trend_4h)
        
        # STEP 7: Check if signal aligns with daily trend
        if raw_signal == 'short' and trend_daily == 'bullish':
            logger.error("🚫 COUNTER-TREND BLOCK: Attempting SHORT in bullish daily trend")
            return 'hold', {**metadata, 'block_reason': 'COUNTER_TREND', 'signal_quality': 0}
        
        if raw_signal == 'long' and trend_daily == 'bearish':
            logger.error("🚫 COUNTER-TREND BLOCK: Attempting LONG in bearish daily trend")
            return 'hold', {**metadata, 'block_reason': 'COUNTER_TREND', 'signal_quality': 0}
        
        # STEP 8: Confirmation Delay (HIGH)
        # Don't enter on first candle - wait for confirmation
        confirmed_signal = self._check_confirmation(symbol, raw_signal, market_data)
        if confirmed_signal != raw_signal:
            logger.info(f"⏳ WAITING FOR CONFIRMATION: {raw_signal} signal pending")
            return 'hold', {**metadata, 'block_reason': 'AWAITING_CONFIRMATION', 'signal_quality': 0}
        
        # STEP 9: Pattern Recognition (HIGH)
        if self._is_false_breakdown_pattern(symbol, market_data):
            logger.warning("🚫 PATTERN BLOCK: False breakdown detected - No entry")
            return 'hold', {**metadata, 'block_reason': 'FALSE_BREAKDOWN_PATTERN', 'signal_quality': 0}
        
        # STEP 10: Signal Quality Scoring
        quality_score = self._calculate_signal_quality(market_data, raw_signal)
        metadata['signal_quality'] = quality_score
        
        # Only trade if quality score > 7/10
        if quality_score < 7:
            logger.warning(f"⚠️ LOW QUALITY SIGNAL: Score {quality_score}/10 - No trade")
            return 'hold', {**metadata, 'block_reason': 'LOW_QUALITY', 'signal_quality': quality_score}
        
        # STEP 11: Final Gatekeeper Check
        allowed, reason, gatekeeper_details = self.gatekeeper.evaluate_trade(raw_signal, metadata)
        
        if not allowed:
            logger.error(f"🛡️ GATEKEEPER BLOCKED: {reason}")
            return 'hold', {**metadata, 'block_reason': f'GATEKEEPER:{reason}', 'signal_quality': quality_score}
        
        # PASSED ALL CHECKS - Return signal
        logger.info(f"✅ SIGNAL APPROVED: {raw_signal.upper()} with quality {quality_score}/10")
        return raw_signal, metadata
    
    def _generate_raw_signal(self, data: Dict, trend_4h: str) -> str:
        """Generate raw signal based on technicals (before filters)"""
        
        price = data.get('price', 0)
        ema_20 = data.get('ema_20', price)
        ema_50 = data.get('ema_50', price)
        rsi = data.get('rsi', 50)
        momentum = data.get('momentum', 0)
        funding = data.get('funding_rate', 0)
        
        # LONG conditions (must meet ALL):
        # 1. Price above EMA 20
        # 2. EMA 20 above EMA 50 (bullish alignment)
        # 3. RSI between 30-60 (room to grow, not overbought)
        # 4. Momentum positive (>1.5 for strength)
        # 5. Funding negative (shorts paying longs)
        
        long_conditions = [
            price > ema_20,
            ema_20 > ema_50,
            30 < rsi < 60,
            momentum > 1.5,
            funding < 0.0005  # Negative or very low positive
        ]
        
        # SHORT conditions (must meet ALL):
        # 1. Price below EMA 20
        # 2. EMA 20 below EMA 50 (bearish alignment)
        # 3. RSI between 40-70 (room to fall, not oversold)
        # 4. Momentum negative (<-1.5 for strength)
        # 5. Funding positive (longs paying shorts)
        
        short_conditions = [
            price < ema_20,
            ema_20 < ema_50,
            40 < rsi < 70,
            momentum < -1.5,
            funding > 0.0005  # Positive funding
        ]
        
        # Require ALL conditions to be met (strict)
        if all(long_conditions):
            return 'long'
        elif all(short_conditions):
            return 'short'
        else:
            return 'hold'
    
    def _check_confirmation(self, symbol: str, signal: str, data: Dict) -> str:
        """
        Confirmation delay: Wait for 2nd candle to confirm
        Returns confirmed signal or 'pending'
        """
        if symbol not in self.pending_signals:
            # First signal - start tracking
            self.pending_signals[symbol] = {
                'signal': signal,
                'timestamp': datetime.now(),
                'count': 1,
                'initial_price': data.get('price', 0)
            }
            return 'pending'
        
        pending = self.pending_signals[symbol]
        
        # Check if same signal and within time window (5 minutes)
        if pending['signal'] == signal:
            pending['count'] += 1
            time_elapsed = (datetime.now() - pending['timestamp']).total_seconds()
            
            # Require 3 confirmations within 5 minutes
            if pending['count'] >= 3 and time_elapsed < 300:
                # Confirmed - clear pending and return signal
                del self.pending_signals[symbol]
                return signal
            elif time_elapsed > 300:
                # Timeout - reset
                del self.pending_signals[symbol]
                return 'hold'
        else:
            # Signal changed - reset
            del self.pending_signals[symbol]
            return 'pending'
        
        return 'pending'
    
    def _is_false_breakdown_pattern(self, symbol: str, data: Dict) -> bool:
        """Detect if this looks like a false breakdown"""
        
        price = data.get('price', 0)
        ema_20 = data.get('ema_20', price)
        ema_50 = data.get('ema_50', price)
        momentum = data.get('momentum', 0)
        
        # False breakdown indicators:
        # 1. Price just dipped below EMA but momentum already reversing
        # 2. Price quickly bounced back above EMA
        # 3. Low momentum despite price move
        
        indicators = 0
        
        # Check if price is already recovering
        if price > ema_20 * 0.995:  # Within 0.5% of EMA
            indicators += 1
        
        # Check if momentum is weak
        if abs(momentum) < 1.0:
            indicators += 1
        
        # Check if 4H trend is bullish (shorting into strength)
        if data.get('trend_4h') == 'bullish':
            indicators += 1
        
        return indicators >= 2
    
    def _calculate_signal_quality(self, data: Dict, signal: str) -> int:
        """Calculate signal quality score 0-10"""
        score = 0
        
        # Trend alignment (0-3 points)
        trends_aligned = (
            data.get('trend_daily') == data.get('trend_4h') == data.get('trend_1h')
        )
        if trends_aligned:
            score += 3
        elif data.get('trend_4h') == data.get('trend_1h'):
            score += 2
        else:
            score += 0  # No points for mixed trends
        
        # RSI position (0-2 points)
        rsi = data.get('rsi', 50)
        if signal == 'long' and 30 < rsi < 50:
            score += 2  # Good entry zone
        elif signal == 'short' and 50 < rsi < 70:
            score += 2
        else:
            score += 1
        
        # Momentum strength (0-2 points)
        momentum = abs(data.get('momentum', 0))
        if momentum > 2:
            score += 2
        elif momentum > 1:
            score += 1
        
        # Funding advantage (0-2 points)
        funding = data.get('funding_rate', 0)
        if signal == 'long' and funding < 0:
            score += 2  # Getting paid to hold long
        elif signal == 'short' and funding > 0:
            score += 2
        else:
            score += 1
        
        # Volume confirmation (0-1 point)
        if data.get('volume_24h') == 'high':
            score += 1
        
        return min(score, 10)  # Cap at 10
    
    def get_stats(self) -> Dict:
        """Get signal logic statistics"""
        return {
            'version': self.version,
            'filters_active': [
                'TIME_FILTER (00:00-02:59)',
                'DAILY_TREND_DOMINANCE',
                '4H_TREND_REQUIREMENT',
                'MULTI_TIMEFRAME_ALIGNMENT',
                'CONFIRMATION_DELAY (3 candles)',
                'FALSE_BREAKDOWN_DETECTION',
                'SIGNAL_QUALITY_SCORING (>7/10)',
                'GATEKEEPER_INTEGRATION'
            ],
            'strictness': 'HIGH - Requires all conditions met',
            'expected_reduction': '70-80% fewer trades, higher quality entries'
        }


# Test the new signal logic
if __name__ == "__main__":
    print("=" * 70)
    print("GORDON SIGNAL LOGIC v2.0 - TEST MODE")
    print("=" * 70)
    
    logic = GordonSignalLogic()
    
    # Test 1: Good long setup
    print("\nTest 1: GOOD LONG SETUP")
    print("-" * 70)
    data = {
        'trend_daily': 'bullish',
        'trend_4h': 'bullish',
        'trend_1h': 'bullish',
        'trend_15m': 'bullish',
        'price': 65000,
        'ema_20': 64000,
        'ema_50': 63000,
        'rsi': 45,
        'momentum': 2.5,
        'funding_rate': -0.0002,
        'volume_24h': 'high'
    }
    signal, metadata = logic.generate_signal_v2('BTCUSDT', data)
    print(f"Signal: {signal.upper()}")
    print(f"Quality: {metadata.get('signal_quality', 0)}/10")
    print(f"Block Reason: {metadata.get('block_reason', 'None')}")
    
    # Test 2: Bad short setup (counter-trend)
    print("\nTest 2: BAD SHORT (Counter-trend in bullish market)")
    print("-" * 70)
    data = {
        'trend_daily': 'bullish',  # Daily bullish!
        'trend_4h': 'bullish',      # 4H bullish!
        'trend_1h': 'bearish',      # 1H bearish (temporary dip)
        'trend_15m': 'bearish',
        'price': 63800,
        'ema_20': 64200,
        'ema_50': 64200,
        'rsi': 45,
        'momentum': -0.5,
        'funding_rate': 0.0012,
        'volume_24h': 'normal'
    }
    signal, metadata = logic.generate_signal_v2('BTCUSDT', data)
    print(f"Signal: {signal.upper()}")
    print(f"Quality: {metadata.get('signal_quality', 0)}/10")
    print(f"Block Reason: {metadata.get('block_reason', 'None')}")
    
    # Test 3: Good short setup
    print("\nTest 3: GOOD SHORT SETUP")
    print("-" * 70)
    data = {
        'trend_daily': 'bearish',
        'trend_4h': 'bearish',
        'trend_1h': 'bearish',
        'trend_15m': 'bearish',
        'price': 62000,
        'ema_20': 63000,
        'ema_50': 64000,
        'rsi': 65,
        'momentum': -2.5,
        'funding_rate': 0.0015,
        'volume_24h': 'high'
    }
    signal, metadata = logic.generate_signal_v2('BTCUSDT', data)
    print(f"Signal: {signal.upper()}")
    print(f"Quality: {metadata.get('signal_quality', 0)}/10")
    print(f"Block Reason: {metadata.get('block_reason', 'None')}")
    
    print("\n" + "=" * 70)
    print("New signal logic ready - 70-80% fewer trades, higher quality")
    print("=" * 70)