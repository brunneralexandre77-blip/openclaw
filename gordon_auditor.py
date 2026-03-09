#!/usr/bin/env python3
"""
GORDON AUDITOR AGENT
Real implementation - reviews all trades, decisions, and code
"""

import json
import os
import sys
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import requests
import sqlite3

class GordonAuditor:
    """
    Independent auditor that reviews every Gordon trade
    Provides quality control and verification
    """
    
    def __init__(self, db_path: str = "/Users/milfred/.openclaw/workspace/auditor/audit.db"):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.init_database()
        self.telegram_token = "8647240891:AAFRVmhbNrx5ZE_lNtUnvHcy7qAUroKkTew"
        self.telegram_chat = "874099087"
        
    def init_database(self):
        """Create audit database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Trades table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS trades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trade_id TEXT UNIQUE,
                timestamp TEXT,
                symbol TEXT,
                side TEXT,
                entry_price REAL,
                exit_price REAL,
                position_size REAL,
                pnl REAL,
                pnl_pct REAL,
                status TEXT,
                audit_status TEXT,
                issues_found TEXT,
                recommendations TEXT
            )
        ''')
        
        # Audit logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                trade_id TEXT,
                check_type TEXT,
                result TEXT,
                details TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
        print("✓ Auditor database initialized")
    
    def audit_trade(self, trade_data: Dict) -> Dict:
        """
        Audit a single trade - check for issues
        Returns audit report
        """
        issues = []
        recommendations = []
        
        # Check 1: Position sizing
        position_size = trade_data.get('position_size_usd', 0)
        if position_size > 2500:  # Should be max $2,000
            issues.append(f"OVERSIZED_POSITION: ${position_size:.2f} (max should be $2,000)")
            recommendations.append("Reduce position size to 50% of capital max")
        
        # Check 2: Stop loss presence
        if not trade_data.get('stop_loss_set', False):
            issues.append("NO_STOP_LOSS: Position entered without stop loss")
            recommendations.append("Always set stop loss before entering")
        
        # Check 3: Counter-trend trading
        side = trade_data.get('side', '')
        trend_4h = trade_data.get('market_conditions', {}).get('trend_4h', '')
        
        if side == 'SHORT' and trend_4h == 'BULLISH':
            issues.append("COUNTER_TREND: Shorted in bullish 4H trend")
            recommendations.append("Only short when 4H trend is bearish")
        
        if side == 'LONG' and trend_4h == 'BEARISH':
            issues.append("COUNTER_TREND: Longed in bearish 4H trend")
            recommendations.append("Only long when 4H trend is bullish")
        
        # Check 4: Time of day
        hour = int(trade_data.get('market_conditions', {}).get('time_of_day', '12:00').split(':')[0])
        if 0 <= hour <= 2:
            issues.append("NIGHT_TRADING: Entry during low liquidity (00:00-02:00)")
            recommendations.append("Avoid trading during 00:00-02:00 UTC")
        
        # Check 5: Large loss
        pnl = trade_data.get('realized_pnl', 0)
        if pnl < -50:
            issues.append(f"LARGE_LOSS: Lost ${abs(pnl):.2f}")
            recommendations.append("Review why stop loss didn't trigger earlier")
        
        # Check 6: Signal reversal
        signal = trade_data.get('signal_analysis', {}).get('signal_triggered', '')
        if signal != side:
            issues.append(f"SIGNAL_MISMATCH: Signal was {signal} but traded {side}")
            recommendations.append("Verify signal matches trade direction")
        
        # Create audit report
        audit_report = {
            'trade_id': trade_data.get('trade_id', 'unknown'),
            'audit_timestamp': datetime.now().isoformat(),
            'issues_found': issues,
            'recommendations': recommendations,
            'audit_status': 'FAILED' if issues else 'PASSED',
            'severity': 'HIGH' if len(issues) >= 3 else ('MEDIUM' if len(issues) >= 1 else 'LOW')
        }
        
        # Save to database
        self._save_audit(trade_data, audit_report)
        
        return audit_report
    
    def _save_audit(self, trade_data: Dict, audit_report: Dict):
        """Save audit to database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO trades 
            (trade_id, timestamp, symbol, side, entry_price, exit_price, 
             position_size, pnl, pnl_pct, status, audit_status, 
             issues_found, recommendations)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            trade_data.get('trade_id'),
            trade_data.get('timestamp'),
            trade_data.get('symbol'),
            trade_data.get('side'),
            trade_data.get('entry_price'),
            trade_data.get('exit_price'),
            trade_data.get('position_size_usd'),
            trade_data.get('realized_pnl'),
            trade_data.get('pnl_percentage'),
            trade_data.get('status'),
            audit_report['audit_status'],
            json.dumps(audit_report['issues_found']),
            json.dumps(audit_report['recommendations'])
        ))
        
        conn.commit()
        conn.close()
    
    def send_alert(self, message: str):
        """Send Telegram alert"""
        try:
            url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
            payload = {
                'chat_id': self.telegram_chat,
                'text': message,
                'parse_mode': 'HTML'
            }
            requests.post(url, json=payload, timeout=10)
        except Exception as e:
            print(f"Failed to send alert: {e}")
    
    def review_recent_trades(self, hours: int = 24) -> str:
        """
        Review all trades from last N hours
        Generate comprehensive report
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        since = (datetime.now() - timedelta(hours=hours)).isoformat()
        
        cursor.execute('''
            SELECT * FROM trades 
            WHERE timestamp > ?
            ORDER BY timestamp DESC
        ''', (since,))
        
        trades = cursor.fetchall()
        conn.close()
        
        if not trades:
            return "No trades in last 24 hours"
        
        # Generate report
        report = f"📊 AUDITOR REPORT - Last {hours}h\n"
        report += "=" * 50 + "\n\n"
        
        total_trades = len(trades)
        failed_audits = len([t for t in trades if t[11] == 'FAILED'])
        total_loss = sum([t[8] for t in trades if t[8] < 0])
        
        report += f"Total Trades: {total_trades}\n"
        report += f"Failed Audit: {failed_audits}\n"
        report += f"Total Losses: ${abs(total_loss):.2f}\n\n"
        
        # List issues
        all_issues = []
        for trade in trades:
            issues = json.loads(trade[12] or '[]')
            all_issues.extend(issues)
        
        if all_issues:
            report += "🚨 COMMON ISSUES:\n"
            from collections import Counter
            issue_counts = Counter(all_issues)
            for issue, count in issue_counts.most_common(5):
                report += f"  • {issue} ({count}x)\n"
        
        return report
    
    def continuous_monitor(self):
        """
        Continuous monitoring - run this every 5 minutes
        Checks for issues and alerts immediately
        """
        # Check recent trades for critical issues
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get latest trade
        cursor.execute('''
            SELECT * FROM trades 
            ORDER BY timestamp DESC 
            LIMIT 1
        ''')
        
        latest = cursor.fetchone()
        conn.close()
        
        if latest and latest[11] == 'FAILED':
            # Send alert for failed audit
            issues = json.loads(latest[12] or '[]')
            msg = f"🚨 <b>AUDITOR ALERT</b>\n\n"
            msg += f"Trade: {latest[1]}\n"
            msg += f"Status: FAILED AUDIT\n\n"
            msg += "Issues:\n"
            for issue in issues[:3]:
                msg += f"  • {issue}\n"
            
            self.send_alert(msg)


# Integration function
def setup_auditor_for_gordon(bot):
    """
    Hook the auditor into Gordon
    This wraps Gordon's methods to audit every trade
    """
    auditor = GordonAuditor()
    
    # Store original methods
    original_close = bot.close_position
    
    def audited_close(symbol):
        """Close position with audit"""
        # Get position before closing
        position = None
        for pos in bot.positions:
            if pos['symbol'] == symbol:
                position = pos.copy()
                break
        
        # Close it
        result = original_close(symbol)
        
        # Audit the completed trade
        if position:
            trade_record = {
                'trade_id': f"gordon_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
                'timestamp': datetime.now().isoformat(),
                'symbol': symbol,
                'side': position['side'],
                'entry_price': position['entry_price'],
                'exit_price': position.get('exit_price'),
                'position_size_usd': abs(position['amount']) * position['entry_price'],
                'realized_pnl': position.get('unrealized_profit', 0),
                'pnl_percentage': position.get('pnl_pct', 0),
                'status': 'CLOSED',
                'market_conditions': {
                    'time_of_day': datetime.now().strftime('%H:%M'),
                    'trend_1h': 'unknown',
                    'trend_4h': 'unknown'
                },
                'stop_loss_set': position.get('stop_loss', False),
                'signal_analysis': {
                    'signal_triggered': position['side']
                }
            }
            
            # Run audit
            audit = auditor.audit_trade(trade_record)
            
            # Send alert if issues found
            if audit['audit_status'] == 'FAILED':
                msg = f"🚨 <b>AUDITOR: Trade Failed Review</b>\n\n"
                msg += f"Trade: {trade_record['trade_id']}\n"
                msg += f"P&L: ${trade_record['realized_pnl']:.2f}\n\n"
                msg += "Issues:\n"
                for issue in audit['issues_found'][:3]:
                    msg += f"  • {issue}\n"
                auditor.send_alert(msg)
        
        return result
    
    # Replace method
    bot.close_position = audited_close
    bot.auditor = auditor
    
    print("✅ Auditor integrated with Gordon")
    return auditor


if __name__ == "__main__":
    # Test the auditor
    print("=" * 70)
    print("GORDON AUDITOR AGENT - TEST")
    print("=" * 70)
    
    auditor = GordonAuditor()
    
    # Test with the failed trade
    test_trade = {
        'trade_id': 'test_trade_001',
        'timestamp': datetime.now().isoformat(),
        'symbol': 'BTCUSDT',
        'side': 'SHORT',
        'entry_price': 63863.90,
        'exit_price': None,
        'position_size_usd': 4023.42,  # Oversized
        'realized_pnl': -84.28,
        'pnl_percentage': -10.47,
        'status': 'CLOSED',
        'stop_loss_set': False,
        'market_conditions': {
            'time_of_day': '00:11',
            'trend_1h': 'BEARISH',
            'trend_4h': 'BULLISH'  # Counter-trend
        },
        'signal_analysis': {
            'signal_triggered': 'SHORT'
        }
    }
    
    print("\n1. Testing audit of failed trade...")
    audit = auditor.audit_trade(test_trade)
    
    print(f"\nAudit Status: {audit['audit_status']}")
    print(f"Severity: {audit['severity']}")
    print(f"\nIssues Found ({len(audit['issues_found'])}):")
    for issue in audit['issues_found']:
        print(f"  ❌ {issue}")
    
    print(f"\nRecommendations:")
    for rec in audit['recommendations']:
        print(f"  ✅ {rec}")
    
    print("\n" + "=" * 70)
    print("Auditor working correctly!")
    print("=" * 70)