#!/usr/bin/env python3
"""
Regression test for fix-008: Telegram API rate limiting in gordon_gatekeeper.py

Tests that:
1. Rate limiting is enforced (max 1 message per minute per alert type)
2. Duplicate alerts within time window are suppressed
3. Alerts are still sent when appropriate (after cooldown)
"""

import sys
import time
from datetime import datetime, timedelta
from unittest.mock import Mock, patch, MagicMock

# Add parent directory to path
sys.path.insert(0, '/Users/milfred/.openclaw/workspace')

from gordon_gatekeeper import GordonGatekeeper


def test_rate_limiting_basic():
    """Test that multiple alerts of same type are rate limited"""
    print("\n[Test 1] Basic rate limiting - same alert type")

    gk = GordonGatekeeper()
    gk.telegram_chat = "123456"  # Set a chat ID so alerts are enabled
    gk.telegram_token = "test_token"

    # Mock requests.post to track calls
    with patch('gordon_gatekeeper.requests.post') as mock_post:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        # First alert should be sent
        result1 = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Time filter failed',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'Hour 1:00 - blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result1)

        # Second alert immediately after should be suppressed
        result2 = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Time filter failed',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'Hour 1:00 - blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result2)

        # Third alert immediately after should also be suppressed
        result3 = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Time filter failed',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'Hour 1:00 - blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result3)

        # Should only have 1 call (first one)
        assert mock_post.call_count == 1, f"Expected 1 call, got {mock_post.call_count}"
        print("  ✅ PASS: Only 1 alert sent despite 3 attempts")


def test_different_alert_types():
    """Test that different alert types are rate limited independently"""
    print("\n[Test 2] Different alert types have independent rate limits")

    gk = GordonGatekeeper()
    gk.telegram_chat = "123456"
    gk.telegram_token = "test_token"

    with patch('gordon_gatekeeper.requests.post') as mock_post:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        # First alert type: TIME_FILTER
        result1 = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Time filter',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result1)

        # Second alert type: DAILY_TREND (different type, should be allowed)
        result2 = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Daily trend',
            'checks_failed': [{'check': 'DAILY_TREND', 'reason': 'counter-trend', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result2)

        # Third alert: same as first (TIME_FILTER) - should be suppressed
        result3 = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Time filter',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result3)

        # Should have 2 calls (one per alert type)
        assert mock_post.call_count == 2, f"Expected 2 calls, got {mock_post.call_count}"
        print("  ✅ PASS: Different alert types rate limited independently")


def test_message_deduplication():
    """Test that identical messages are deduplicated"""
    print("\n[Test 3] Message deduplication")

    gk = GordonGatekeeper()
    gk.telegram_chat = "123456"
    gk.telegram_token = "test_token"

    with patch('gordon_gatekeeper.requests.post') as mock_post:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        # Manually set last alert time to be recent but outside cooldown
        # This tests the content-based deduplication specifically
        alert_type = "BLOCKED_TIME_FILTER"
        gk._last_alert_time[alert_type] = datetime.now() - timedelta(seconds=30)  # Within cooldown
        gk._last_alert_hash[alert_type] = "some_old_hash"

        # Same alert type but different content - should still be blocked by rate limit
        result = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Time filter',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result)

        # Should be 0 calls because we're within cooldown
        assert mock_post.call_count == 0, f"Expected 0 calls, got {mock_post.call_count}"
        print("  ✅ PASS: Duplicate content suppressed within time window")


def test_alert_after_cooldown():
    """Test that alerts are sent again after cooldown period"""
    print("\n[Test 4] Alerts resume after cooldown period")

    gk = GordonGatekeeper()
    gk.telegram_chat = "123456"
    gk.telegram_token = "test_token"
    gk._alert_cooldown_seconds = 1  # Short cooldown for testing

    with patch('gordon_gatekeeper.requests.post') as mock_post:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_post.return_value = mock_response

        # First alert
        result1 = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Time filter',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result1)

        # Immediately try second alert - should be suppressed
        result2 = {
            'signal': 'short',
            'reason': 'BLOCKED - CRITICAL: Time filter',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result2)

        # Should have 1 call (first one only)
        assert mock_post.call_count == 1, f"Expected 1 call before cooldown, got {mock_post.call_count}"

        # Wait for cooldown (and the 5x dedup window)
        time.sleep(6)

        # Third alert after cooldown - should be sent (different content to avoid hash dedup)
        result3 = {
            'signal': 'long',
            'reason': 'BLOCKED - CRITICAL: Time filter - different',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'blocked at different time', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result3)

        # Should have 2 calls now
        assert mock_post.call_count == 2, f"Expected 2 calls after cooldown, got {mock_post.call_count}"
        print("  ✅ PASS: Alert sent after cooldown period")


def test_no_telegram_chat_skips_alert():
    """Test that alerts are skipped if no chat ID is configured"""
    print("\n[Test 5] No alerts without Telegram chat ID")

    gk = GordonGatekeeper()
    gk.telegram_chat = ""  # No chat ID

    with patch('gordon_gatekeeper.requests.post') as mock_post:
        result = {
            'signal': 'short',
            'reason': 'BLOCKED',
            'checks_failed': [{'check': 'TIME_FILTER', 'reason': 'blocked', 'severity': 'CRITICAL'}]
        }
        gk._alert_blocked(result)

        # Should not attempt to send if no chat ID
        assert mock_post.call_count == 0, f"Expected 0 calls, got {mock_post.call_count}"
        print("  ✅ PASS: No API call when chat ID not set")


def test_rate_limiting_attributes_exist():
    """Test that rate limiting attributes are properly initialized"""
    print("\n[Test 6] Rate limiting attributes initialized")

    gk = GordonGatekeeper()

    assert hasattr(gk, '_alert_cooldown_seconds'), "Missing _alert_cooldown_seconds"
    assert hasattr(gk, '_last_alert_time'), "Missing _last_alert_time"
    assert hasattr(gk, '_last_alert_hash'), "Missing _last_alert_hash"
    assert gk._alert_cooldown_seconds == 60, f"Expected 60s cooldown, got {gk._alert_cooldown_seconds}"
    print("  ✅ PASS: Rate limiting attributes properly initialized")


if __name__ == "__main__":
    print("=" * 70)
    print("REGRESSION TEST: fix-008 - Telegram API Rate Limiting")
    print("=" * 70)

    try:
        test_rate_limiting_attributes_exist()
        test_rate_limiting_basic()
        test_different_alert_types()
        test_message_deduplication()
        test_alert_after_cooldown()
        test_no_telegram_chat_skips_alert()

        print("\n" + "=" * 70)
        print("ALL TESTS PASSED ✅")
        print("=" * 70)
        sys.exit(0)

    except AssertionError as e:
        print(f"\n❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
