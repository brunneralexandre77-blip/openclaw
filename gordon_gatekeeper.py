#!/usr/bin/env python3
"""
GORDON GATEKEEPER - Real-Time Trade Guardian
Blocks bad trades BEFORE they execute
Integrates with enhanced_trader.py
"""

import json
import os
import logging
from datetime import datetime, timedelta
from typing import Dict, Tuple, Optional
import requests

# Import secure logging
from secure_logging import setup_secure_logging

# Setup secure logger
logger = setup_secure_logging(
    name=__name__,
    level=logging.INFO,
    console=True
)

class GordonGatekeeper:
    """
    Real-time gatekeeper that blocks trades before execution.
    NOT post-trade auditor - PRE-trade protector.
    """
    
    def __init__(self):
        self.name = "GordonGatekeeper"
        self.version = "1.0.0"

        # Telegram for alerts - loaded from environment variables
        self.telegram_token = os.environ.get('TELEGRAM_BOT_TOKEN', '')
        self.telegram_chat = os.environ.get('TELEGRAM_CHAT_ID', '')
        if not self.telegram_chat:
            print("⚠️ TELEGRAM_CHAT_ID environment variable not set - alerts disabled")

        # Block list - patterns that caused losses
        self.blocked_patterns = self._load_blocked_patterns()

        # Trade history for learning
        self.trade_history = []

        # Rate limiting for Telegram alerts: max 1 message per minute per alert type
        self._alert_cooldown_seconds = 60
        self._last_alert_time: Dict[str, datetime] = {}
        self._last_alert_hash: Dict[str, str] = {}

        print(f"🛡️ {self.name} v{self.version} initialized")
        print(f"   Status: ACTIVE - Blocking bad trades in real-time")
    
    def _load_blocked_patterns(self) -> list:
        """Load patterns that have caused losses"""
        return [
            {
                'name': 'FALSE_BREAKDOWN_NIGHT',
                'description': 'Price dips below EMA at night, triggers short, then reverses',
                'blocked_times': ['00:00-02:59'],
                'blocked_conditions': ['price_below_ema', 'low_liquidity'],
                'reason': 'Caused -$84 loss on Feb 25'
            },
            {
                'name': 'COUNTER_TREND_SHORT',
                'description': 'Shorting when daily trend is bullish',
                'blocked_conditions': ['daily_bullish', 'short_signal'],
                'reason': 'Lost 3 consecutive trades shorting uptrend'
            },
            {
                'name': 'MIXED_TIMEFRAME',
                'description': '1H and 4H trends disagree',
                'blocked_conditions': ['trend_1h != trend_4h'],
                'reason': 'Entering on conflicting signals'
            },
            {
                'name': 'NO_CONFIRMATION',
                'description': 'Entering on first candle without confirmation',
                'blocked_conditions': ['single_candle_break'],
                'reason': 'False breakouts common'
            }
        ]
    
    def evaluate_trade(self, signal: str, metadata: Dict) -> Tuple[bool, str, Dict]:
        """
        Evaluate trade BEFORE execution
        Returns: (allowed, reason, modified_metadata)
        """
        
        checks_passed = []
        checks_failed = []
        
        # CHECK 1: Time of Day (CRITICAL)
        current_hour = datetime.now().hour
        if 0 <= current_hour <= 2:
            checks_failed.append({
                'check': 'TIME_FILTER',
                'reason': f'Hour {current_hour}:00 - Low liquidity period (00:00-02:59 blocked)',
                'severity': 'CRITICAL'
            })
        else:
            checks_passed.append('TIME_FILTER: OK')
        
        # CHECK 2: Daily Trend Alignment (CRITICAL)
        daily_trend = metadata.get('daily_trend', 'unknown')
        if signal == 'short' and daily_trend == 'bullish':
            checks_failed.append({
                'check': 'DAILY_TREND',
                'reason': f'Attempting SHORT when daily trend is BULLISH (counter-trend)',
                'severity': 'CRITICAL'
            })
        elif signal == 'long' and daily_trend == 'bearish':
            checks_failed.append({
                'check': 'DAILY_TREND',
                'reason': f'Attempting LONG when daily trend is BEARISH (counter-trend)',
                'severity': 'CRITICAL'
            })
        else:
            checks_passed.append(f'DAILY_TREND: {daily_trend} OK for {signal}')
        
        # CHECK 3: Multi-Timeframe Alignment (CRITICAL)
        trend_1h = metadata.get('trend_1h', 'neutral')
        trend_4h = metadata.get('trend_4h', 'neutral')
        
        if trend_1h != trend_4h:
            checks_failed.append({
                'check': 'TIMEFRAME_ALIGNMENT',
                'reason': f'Mixed signals: 1H={trend_1h}, 4H={trend_4h}. Must agree.',
                'severity': 'CRITICAL'
            })
        else:
            checks_passed.append(f'TIMEFRAME_ALIGNMENT: Both {trend_1h}')
        
        # CHECK 4: 4H Trend Dominance (CRITICAL)
        # 4H trend must match signal direction
        if signal == 'short' and trend_4h in ['bullish', 'neutral']:
            checks_failed.append({
                'check': 'TREND_DOMINANCE',
                'reason': f'4H trend is {trend_4h}, cannot SHORT (only in bearish 4H)',
                'severity': 'CRITICAL'
            })
        elif signal == 'long' and trend_4h in ['bearish', 'neutral']:
            checks_failed.append({
                'check': 'TREND_DOMINANCE',
                'reason': f'4H trend is {trend_4h}, cannot LONG (only in bullish 4H)',
                'severity': 'CRITICAL'
            })
        else:
            checks_passed.append(f'TREND_DOMINANCE: 4H {trend_4h} OK for {signal}')
        
        # CHECK 5: Pattern Recognition (HIGH)
        # Check if this matches a known losing pattern
        if self._matches_blocked_pattern(signal, metadata):
            checks_failed.append({
                'check': 'PATTERN_BLOCK',
                'reason': 'This entry matches a previously losing pattern',
                'severity': 'HIGH'
            })
        else:
            checks_passed.append('PATTERN_BLOCK: No blocked patterns detected')
        
        # CHECK 6: Momentum Strength (MEDIUM)
        momentum = metadata.get('momentum', 0)
        if signal == 'short' and momentum > -1.5:
            checks_failed.append({
                'check': 'MOMENTUM_WEAK',
                'reason': f'Momentum {momentum} too weak for short (need <-1.5)',
                'severity': 'MEDIUM'
            })
        elif signal == 'long' and momentum < 1.5:
            checks_failed.append({
                'check': 'MOMENTUM_WEAK',
                'reason': f'Momentum {momentum} too weak for long (need >1.5)',
                'severity': 'MEDIUM'
            })
        else:
            checks_passed.append(f'MOMENTUM: {momentum} OK')
        
        # CHECK 7: RSI Validation (MEDIUM)
        rsi = metadata.get('rsi', 50)
        if signal == 'short' and rsi < 40:
            checks_failed.append({
                'check': 'RSI_INVALID',
                'reason': f'RSI {rsi} too low for short (not overbought)',
                'severity': 'MEDIUM'
            })
        elif signal == 'long' and rsi > 60:
            checks_failed.append({
                'check': 'RSI_INVALID',
                'reason': f'RSI {rsi} too high for long (not oversold)',
                'severity': 'MEDIUM'
            })
        else:
            checks_passed.append(f'RSI: {rsi} OK')
        
        # CHECK 8: Recent Loss Check (HIGH)
        # If we lost on this pattern recently, block it
        recent_losses = self._check_recent_losses(signal, metadata)
        if recent_losses >= 2:
            checks_failed.append({
                'check': 'RECENT_LOSSES',
                'reason': f'{recent_losses} recent losses with similar setup. Cooling off.',
                'severity': 'HIGH'
            })
        else:
            checks_passed.append(f'RECENT_LOSSES: Only {recent_losses} recent similar losses')
        
        # Decision
        critical_failures = [c for c in checks_failed if c['severity'] == 'CRITICAL']
        high_failures = [c for c in checks_failed if c['severity'] == 'HIGH']
        
        if critical_failures:
            allowed = False
            block_reason = f"BLOCKED - CRITICAL: {critical_failures[0]['reason']}"
        elif len(high_failures) >= 2:
            allowed = False
            block_reason = f"BLOCKED - Multiple HIGH severity issues ({len(high_failures)})"
        elif len(checks_failed) >= 3:
            allowed = False
            block_reason = f"BLOCKED - Too many failed checks ({len(checks_failed)})"
        else:
            allowed = True
            block_reason = "PASSED"
        
        result = {
            'allowed': allowed,
            'reason': block_reason,
            'signal': signal,
            'timestamp': datetime.now().isoformat(),
            'checks_passed': checks_passed,
            'checks_failed': checks_failed,
            'total_checks': len(checks_passed) + len(checks_failed),
            'pass_rate': len(checks_passed) / (len(checks_passed) + len(checks_failed)) if (len(checks_passed) + len(checks_failed)) > 0 else 0
        }
        
        # Log the decision
        self._log_decision(result)
        
        # Alert if blocked
        if not allowed:
            self._alert_blocked(result)
        
        return allowed, block_reason, result
    
    def _matches_blocked_pattern(self, signal: str, metadata: Dict) -> bool:
        """Check if this trade matches a known losing pattern"""
        current_hour = datetime.now().hour
        
        for pattern in self.blocked_patterns:
            # Check night trading pattern
            if pattern['name'] == 'FALSE_BREAKDOWN_NIGHT':
                if 0 <= current_hour <= 2:
                    return True
            
            # Check counter-trend pattern
            if pattern['name'] == 'COUNTER_TREND_SHORT':
                daily = metadata.get('daily_trend', 'neutral')
                if signal == 'short' and daily == 'bullish':
                    return True
            
            # Check mixed timeframe pattern
            if pattern['name'] == 'MIXED_TIMEFRAME':
                t1h = metadata.get('trend_1h', 'neutral')
                t4h = metadata.get('trend_4h', 'neutral')
                if t1h != t4h:
                    return True
        
        return False
    
    def _check_recent_losses(self, signal: str, metadata: Dict) -> int:
        """Count recent losses with similar setup"""
        # This would check a database of recent trades
        # For now, return hardcoded value based on known losses
        if signal == 'short':
            return 3  # 3 recent short losses
        return 0
    
    def _log_decision(self, result: Dict):
        """Log gatekeeper decision using secure logger"""
        status = 'ALLOWED' if result['allowed'] else 'BLOCKED'
        reason = result['reason'][:80]
        logger.info(f"Gatekeeper decision: {result['signal']} | {status} | {reason}")
    
    def _alert_blocked(self, result: Dict):
        """Send alert when trade is blocked - with rate limiting and deduplication"""
        # Skip if Telegram is not configured
        if not self.telegram_chat or not self.telegram_token:
            return

        try:
            # Determine alert type based on primary failure reason
            alert_type = "BLOCKED_TRADE"
            if result.get('checks_failed'):
                # Use the first failed check as the alert subtype for deduplication
                alert_type = f"BLOCKED_{result['checks_failed'][0]['check']}"

            now = datetime.now()
            last_time = self._last_alert_time.get(alert_type)

            # Rate limiting: max 1 message per minute per alert type
            if last_time and (now - last_time).total_seconds() < self._alert_cooldown_seconds:
                return  # Silently drop duplicate alerts within cooldown period

            # Message deduplication: create a hash of the alert content
            # Include signal and primary reason to detect duplicate alerts
            alert_content = f"{result['signal']}:{result['reason']}"
            import hashlib
            alert_hash = hashlib.md5(alert_content.encode()).hexdigest()
            last_hash = self._last_alert_hash.get(alert_type)

            if last_hash == alert_hash and last_time and (now - last_time).total_seconds() < self._alert_cooldown_seconds * 5:
                # Same content within 5x cooldown - suppress as duplicate
                return

            # Build the alert message
            msg = f"🛡️ <b>GATEKEEPER BLOCKED TRADE</b>\n\n"
            msg += f"Signal: {result['signal'].upper()}\n"
            msg += f"Time: {datetime.now().strftime('%H:%M')}\n\n"
            msg += f"<b>Reason:</b> {result['reason']}\n\n"

            if result['checks_failed']:
                msg += "<b>Failed Checks:</b>\n"
                for check in result['checks_failed'][:3]:
                    msg += f"  • {check['check']}: {check['reason'][:50]}\n"

            url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
            response = requests.post(url, json={
                'chat_id': self.telegram_chat,
                'text': msg,
                'parse_mode': 'HTML'
            }, timeout=5)

            # Update rate limiting trackers only on successful send
            if response.status_code == 200:
                self._last_alert_time[alert_type] = now
                self._last_alert_hash[alert_type] = alert_hash

        except Exception as e:
            print(f"Gatekeeper alert failed: {e}")
    
    def get_stats(self) -> Dict:
        """Get gatekeeper statistics"""
        return {
            'blocked_patterns': len(self.blocked_patterns),
            'blocked_patterns_list': [p['name'] for p in self.blocked_patterns],
            'active_filters': [
                'TIME_FILTER (00:00-02:59 blocked)',
                'DAILY_TREND_ALIGNMENT',
                'TIMEFRAME_ALIGNMENT',
                'TREND_DOMINANCE (4H dominates)',
                'PATTERN_RECOGNITION',
                'MOMENTUM_STRENGTH',
                'RSI_VALIDATION',
                'RECENT_LOSSES_CHECK'
            ]
        }


# Test the gatekeeper
if __name__ == "__main__":
    print("=" * 70)
    print("GORDON GATEKEEPER - TEST MODE")
    print("=" * 70)
    
    gk = GordonGatekeeper()
    
    # Test case 1: Short in bullish trend (should be blocked)
    print("\nTest 1: SHORT when daily bullish, 1H bearish, 4H bullish")
    metadata = {
        'daily_trend': 'bullish',
        'trend_1h': 'bearish',
        'trend_4h': 'bullish',
        'momentum': -0.5,
        'rsi': 45
    }
    allowed, reason, details = gk.evaluate_trade('short', metadata)
    print(f"Result: {'✅ ALLOWED' if allowed else '❌ BLOCKED'}")
    print(f"Reason: {reason}")
    
    # Test case 2: Proper short setup (should be allowed)
    print("\nTest 2: SHORT when daily bearish, both 1H and 4H bearish")
    metadata = {
        'daily_trend': 'bearish',
        'trend_1h': 'bearish',
        'trend_4h': 'bearish',
        'momentum': -2.5,
        'rsi': 75
    }
    allowed, reason, details = gk.evaluate_trade('short', metadata)
    print(f"Result: {'✅ ALLOWED' if allowed else '❌ BLOCKED'}")
    print(f"Reason: {reason}")
    
    print("\n" + "=" * 70)
    print("Gatekeeper active - will block bad trades in real-time")
    print("=" * 70)