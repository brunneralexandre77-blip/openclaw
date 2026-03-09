#!/usr/bin/env python3
"""
Trading Bot Monitor for Alex Corp
Monitors the futures trading bot and sends alerts
"""

import json
import time
from datetime import datetime
from pathlib import Path

class TradingMonitor:
    def __init__(self):
        self.log_file = Path('/tmp/trader_monitor.log')
        self.alert_threshold = -10  # USD
        
    def check_bot_status(self):
        """Check if trading bot is running"""
        import subprocess
        result = subprocess.run(
            ['pgrep', '-f', 'enhanced_trader.py'],
            capture_output=True
        )
        return result.returncode == 0
    
    def get_position_info(self):
        """Get current trading position"""
        try:
            from binance.client import Client
            
            with open('/Users/milfred/.openclaw/credentials/services/binance-credentials.json') as f:
                creds = json.load(f)
            
            client = Client(creds['apiKey'], creds['secretKey'])
            positions = client.futures_position_information(symbol='BTCUSDT')
            
            for pos in positions:
                if float(pos['positionAmt']) != 0:
                    return {
                        'symbol': pos['symbol'],
                        'amount': pos['positionAmt'],
                        'entry_price': pos['entryPrice'],
                        'pnl': pos['unRealizedProfit'],
                        'leverage': pos['leverage']
                    }
            return None
        except Exception as e:
            return {'error': str(e)}
    
    def send_alert(self, message):
        """Send Telegram alert"""
        print(f"🚨 ALERT: {message}")
        # Telegram integration would go here
        
    def monitor_loop(self):
        """Main monitoring loop"""
        print(f"🔍 Starting Trading Monitor at {datetime.now()}")
        
        while True:
            # Check bot status
            if not self.check_bot_status():
                self.send_alert("Trading bot is NOT running!")
            
            # Check position
            position = self.get_position_info()
            if position and 'pnl' in position:
                pnl = float(position['pnl'])
                if pnl < self.alert_threshold:
                    self.send_alert(f"High loss: ${pnl:.2f}")
            
            # Log status
            with open(self.log_file, 'a') as f:
                f.write(f"{datetime.now()}: Check complete\n")
            
            # Wait 5 minutes
            time.sleep(300)

if __name__ == "__main__":
    monitor = TradingMonitor()
    try:
        monitor.monitor_loop()
    except KeyboardInterrupt:
        print("\n👋 Monitor stopped")
