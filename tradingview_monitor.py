#!/usr/bin/env python3
"""
TradingView Market Monitor
Works independently of Binance API - provides trading signals via email
"""

import json
import time
from datetime import datetime
from tradingview_ta import TA_Handler, Interval
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Configuration
GMAIL_CREDS_PATH = '/root/clawd/credentials/gmail-credentials.json'
REPORT_EMAIL = 'brunneralexandre77@gmail.com'
CHECK_INTERVAL = 900  # 15 minutes
MIN_CONFIDENCE = 0.60  # 60% confidence threshold

# Symbols to monitor
SYMBOLS = {
    'BTCUSD': 'Bitcoin',
    'ETHUSD': 'Ethereum',
    'BNBUSD': 'Binance Coin',
    'SOLUSD': 'Solana',
    'ADAUSD': 'Cardano',
    'XRPUSD': 'Ripple'
}

class TradingViewMonitor:
    def __init__(self):
        self.gmail_user = None
        self.gmail_pass = None
        self.last_signals = {}
        self.load_gmail()
    
    def load_gmail(self):
        """Load Gmail credentials"""
        try:
            with open(GMAIL_CREDS_PATH, 'r') as f:
                gmail_creds = json.load(f)
            self.gmail_user = gmail_creds['email']
            self.gmail_pass = gmail_creds['password']
            print("✓ Gmail configured")
        except Exception as e:
            print(f"✗ Gmail loading failed: {e}")
    
    def send_email(self, subject, body):
        """Send email alert"""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.gmail_user
            msg['To'] = REPORT_EMAIL
            msg['Subject'] = f"[TradingView] {subject}"
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(self.gmail_user, self.gmail_pass)
            server.send_message(msg)
            server.quit()
            
            print(f"✓ Email sent: {subject}")
        except Exception as e:
            print(f"✗ Email failed: {e}")
    
    def analyze_symbol(self, symbol, name):
        """Analyze a symbol with TradingView"""
        max_retries = 3
        for attempt in range(max_retries):
            try:
                # Add delay to avoid rate limiting
                if attempt > 0:
                    time.sleep(10 * attempt)
                
                handler = TA_Handler(
                    symbol=symbol,
                    exchange="BINANCE",
                    screener="crypto",
                    interval=Interval.INTERVAL_15_MINUTES,
                    timeout=30
                )
                
                analysis = handler.get_analysis()
                summary = analysis.summary
                
                buy_signals = summary['BUY']
                sell_signals = summary['SELL']
                neutral_signals = summary['NEUTRAL']
                total = buy_signals + sell_signals + neutral_signals
                
                if total == 0:
                    return None
                
                buy_ratio = buy_signals / total
                sell_ratio = sell_signals / total
                recommendation = summary['RECOMMENDATION']
                confidence = max(buy_ratio, sell_ratio) if recommendation != 'NEUTRAL' else 0
                
                result = {
                    'symbol': symbol,
                    'name': name,
                    'recommendation': recommendation,
                    'buy_signals': buy_signals,
                    'sell_signals': sell_signals,
                    'neutral_signals': neutral_signals,
                    'confidence': confidence,
                    'oscillators': analysis.oscillators['RECOMMENDATION'],
                    'moving_averages': analysis.moving_averages['RECOMMENDATION']
                }
                
                # Get key indicators
                indicators = analysis.indicators
                result['rsi'] = indicators.get('RSI', 0)
                result['macd'] = indicators.get('MACD.macd', 0)
                
                return result
                
            except Exception as e:
                if "429" in str(e) and attempt < max_retries - 1:
                    print(f"⚠ Rate limited on {symbol}, retrying in {10 * (attempt + 1)}s...")
                    continue
                else:
                    print(f"✗ Analysis failed for {symbol}: {e}")
                    return None
        
        return None
    
    def format_signal_report(self, signals):
        """Format signals into readable report"""
        if not signals:
            return "No strong signals detected."
        
        report = []
        
        for sig in signals:
            confidence_pct = sig['confidence'] * 100
            
            if sig['recommendation'] in ['STRONG_BUY', 'BUY']:
                emoji = "🟢 BUY"
                action = "Consider BUYING"
            elif sig['recommendation'] in ['STRONG_SELL', 'SELL']:
                emoji = "🔴 SELL"
                action = "Consider SELLING"
            else:
                emoji = "⚪ NEUTRAL"
                action = "Hold/Wait"
            
            report.append(f"""
{emoji} {sig['name']} ({sig['symbol']})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Action: {action}
Recommendation: {sig['recommendation']}
Confidence: {confidence_pct:.1f}%

Signals:
  Buy: {sig['buy_signals']}
  Sell: {sig['sell_signals']}
  Neutral: {sig['neutral_signals']}

Technical:
  Oscillators: {sig['oscillators']}
  Moving Averages: {sig['moving_averages']}
  RSI: {sig['rsi']:.2f}
  MACD: {sig['macd']:.6f}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            """)
        
        return '\n'.join(report)
    
    def check_markets(self):
        """Check all markets for signals"""
        print(f"\n{'='*60}")
        print(f"TRADINGVIEW SCAN - {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
        print(f"{'='*60}\n")
        
        all_analyses = []
        strong_signals = []
        
        for symbol, name in SYMBOLS.items():
            print(f"Analyzing {name} ({symbol})...")
            time.sleep(5)  # Delay between symbols
            analysis = self.analyze_symbol(symbol, name)
            
            if analysis:
                all_analyses.append(analysis)
                
                print(f"  {analysis['recommendation']:15s} Confidence: {analysis['confidence']*100:5.1f}%")
                
                # Check for actionable signals
                if analysis['confidence'] >= MIN_CONFIDENCE:
                    if symbol in ['BTCUSD', 'ETHUSD']:
                        if analysis['recommendation'] in ['STRONG_BUY', 'BUY', 'STRONG_SELL', 'SELL']:
                            strong_signals.append(analysis)
                    elif analysis['confidence'] >= 0.75:
                        if analysis['recommendation'] in ['STRONG_BUY', 'BUY', 'STRONG_SELL', 'SELL']:
                            strong_signals.append(analysis)
        
        return all_analyses, strong_signals
    
    def monitor_loop(self):
        """Main monitoring loop"""
        print("\n" + "="*60)
        print("TRADINGVIEW MARKET MONITOR STARTED")
        print("="*60)
        print(f"Monitoring: {', '.join(SYMBOLS.keys())}")
        print(f"Check interval: {CHECK_INTERVAL//60} minutes")
        print(f"Min confidence: {MIN_CONFIDENCE*100}%")
        print(f"Email alerts: {REPORT_EMAIL}")
        print("="*60 + "\n")
        
        # Send startup email
        startup_msg = f"""
TradingView Market Monitor Started

Monitoring crypto markets every 15 minutes using TradingView technical analysis.

Monitored assets: {', '.join([f"{v} ({k})" for k, v in SYMBOLS.items()])}

Signal thresholds:
- BTC/ETH: 60% confidence minimum
- Altcoins: 75% confidence minimum
- Signals: BUY, STRONG_BUY, SELL, STRONG_SELL

You'll receive emails when:
1. Strong trading signals are detected
2. Hourly status updates (every 4 cycles)

This works independently of Binance API and provides actionable trading signals.

Monitor is now active.
        """
        self.send_email("Monitor Started", startup_msg)
        
        cycle_count = 0
        
        while True:
            try:
                cycle_count += 1
                
                # Scan markets
                all_analyses, strong_signals = self.check_markets()
                
                # If strong signals found, send alert
                if strong_signals:
                    print(f"\n🚨 FOUND {len(strong_signals)} STRONG SIGNAL(S)")
                    
                    signal_report = self.format_signal_report(strong_signals)
                    
                    alert_body = f"""
TRADING SIGNALS DETECTED

{signal_report}

Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}

These signals meet your confidence thresholds.
Review and execute manually on Binance if you agree.

Note: This is TradingView technical analysis. Always verify before trading.
                    """
                    
                    self.send_email(f"{len(strong_signals)} Trading Signal(s)", alert_body)
                
                # Hourly summary (every 4 cycles)
                if cycle_count % 4 == 0:
                    summary_lines = []
                    
                    for analysis in sorted(all_analyses, key=lambda x: x['confidence'], reverse=True):
                        conf_pct = analysis['confidence'] * 100
                        summary_lines.append(
                            f"{analysis['name']:12s} | {analysis['recommendation']:15s} | {conf_pct:5.1f}%"
                        )
                    
                    summary_body = f"""
Hourly Market Summary

{'Asset':<12s} | {'Recommendation':<15s} | Confidence
{'-'*50}
{chr(10).join(summary_lines)}

Strong signals this hour: {len(strong_signals)}
Next check: {CHECK_INTERVAL//60} minutes

Monitor status: Active
                    """
                    self.send_email("Hourly Summary", summary_body)
                
                # Wait for next cycle
                print(f"\n⏰ Next check in {CHECK_INTERVAL//60} minutes...")
                time.sleep(CHECK_INTERVAL)
                
            except KeyboardInterrupt:
                print("\n\n⚠ Monitor stopped by user")
                self.send_email("Monitor Stopped", "TradingView monitor stopped by user")
                break
            except Exception as e:
                print(f"\n✗ Error: {e}")
                time.sleep(CHECK_INTERVAL)

if __name__ == '__main__':
    monitor = TradingViewMonitor()
    monitor.monitor_loop()
