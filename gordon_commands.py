#!/usr/bin/env python3
"""
Gordon Telegram Command Handler
Handles incoming messages from Telegram and responds with trading data
"""

import json
import requests
import threading
import time
from datetime import datetime

class GordonCommandHandler:
    def __init__(self, bot_token, trading_bot):
        self.token = bot_token
        self.trading_bot = trading_bot
        self.last_update_id = 0
        self.running = True
        
    def get_updates(self):
        """Get new messages from Telegram"""
        try:
            url = f"https://api.telegram.org/bot{self.token}/getUpdates"
            params = {
                'offset': self.last_update_id + 1,
                'limit': 10
            }
            response = requests.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get('ok'):
                    return data.get('result', [])
            return []
        except Exception as e:
            print(f"Error getting updates: {e}")
            return []
    
    def send_message(self, chat_id, text):
        """Send message to Telegram"""
        try:
            url = f"https://api.telegram.org/bot{self.token}/sendMessage"
            payload = {
                'chat_id': chat_id,
                'text': text,
                'parse_mode': 'HTML'
            }
            requests.post(url, json=payload, timeout=10)
        except Exception as e:
            print(f"Error sending message: {e}")
    
    def handle_command(self, message):
        """Process incoming command"""
        chat_id = message['chat']['id']
        text = message.get('text', '').lower()
        
        if text.startswith('/start'):
            self.cmd_start(chat_id)
        elif text.startswith('/status'):
            self.cmd_status(chat_id)
        elif text.startswith('/balance'):
            self.cmd_balance(chat_id)
        elif text.startswith('/trades'):
            self.cmd_trades(chat_id)
        elif text.startswith('/help'):
            self.cmd_help(chat_id)
        else:
            # Natural language response
            self.cmd_chat(chat_id, message.get('text', ''))
    
    def cmd_start(self, chat_id):
        """Handle /start command"""
        msg = """🤖 <b>Gordon Agent Bot</b>

Hello! I'm Gordon, your dedicated trading agent.

<b>What I do:</b>
• Monitor markets 24/7
• Execute trades automatically
• Send real-time alerts
• Manage risk

<b>Commands:</b>
/status - Current positions
/balance - Account balance
/trades - Today's trades
/help - Show all commands

I'm now active and trading with $1,247 USDT at 5x leverage.

Let's make money! 📈"""
        self.send_message(chat_id, msg)
    
    def cmd_status(self, chat_id):
        """Handle /status command"""
        try:
            # Get position info
            position = self.trading_bot.get_position('BTCUSDT')
            balance = self.trading_bot.get_futures_balance()
            
            if position:
                msg = f"""📊 <b>Current Position</b>

Symbol: {position['symbol']}
Side: {position['side'].upper()}
Entry: ${position['entry_price']:,.2f}
Size: {abs(position['amount'])} BTC
P&L: ${position['unrealized_profit']:,.2f}
Leverage: {position['leverage']}x

💰 Available: ${balance:,.2f} USDT"""
            else:
                msg = f"""📊 <b>No Active Positions</b>

Gordon is scanning for opportunities...

💰 Available: ${balance:,.2f} USDT
📈 Strategy: Momentum + Funding Arbitrage
⏱ Check interval: 5 minutes"""
            
            self.send_message(chat_id, msg)
        except Exception as e:
            self.send_message(chat_id, f"❌ Error getting status: {str(e)}")
    
    def cmd_balance(self, chat_id):
        """Handle /balance command"""
        try:
            balance = self.trading_bot.get_futures_balance()
            msg = f"""💰 <b>Account Balance</b>

Futures Wallet: ${balance:,.2f} USDT
Initial Capital: $1,247
Daily P&L: ${self.trading_bot.daily_pnl:,.2f}
Total P&L: ${self.trading_bot.total_pnl:,.2f}

Risk Settings:
• Max Daily Loss: $124 (10%)
• Per Trade Risk: $62 (5%)
• Leverage: 5x"""
            self.send_message(chat_id, msg)
        except Exception as e:
            self.send_message(chat_id, f"❌ Error getting balance: {str(e)}")
    
    def cmd_trades(self, chat_id):
        """Handle /trades command"""
        msg = f"""📈 <b>Trading Activity</b>

Today's Trades: {self.trading_bot.trades_today}
Daily P&L: ${self.trading_bot.daily_pnl:,.2f}
Strategy: Aggressive Momentum + Funding

Last Update: {datetime.now().strftime('%H:%M:%S')}

Gordon is actively scanning BTCUSDT for entry signals..."""
        self.send_message(chat_id, msg)
    
    def cmd_help(self, chat_id):
        """Handle /help command"""
        msg = """🤖 <b>Gordon Commands</b>

<b>Account:</b>
/status - Current position status
/balance - Account balance & P&L
/trades - Today's trading activity

<b>Information:</b>
/help - Show this menu
/start - Welcome message

<b>How it works:</b>
I monitor BTCUSDT 24/7 using:
• Multi-timeframe momentum analysis
• Funding rate arbitrage
• Aggressive entry signals
• Dynamic trailing stops

You'll receive automatic alerts when:
✅ Positions are opened/closed
⚠️ Stop losses are triggered
📊 Daily summary at midnight

Questions? Just send me a message!"""
        self.send_message(chat_id, msg)
    
    def cmd_chat(self, chat_id, text):
        """Handle natural language messages"""
        text_lower = text.lower()
        
        # Trade/Position related questions
        if any(word in text_lower for word in ['trade', 'position', 'placed', 'open', 'active']):
            # Check if there's a position and respond accordingly
            try:
                position = self.trading_bot.get_position('BTCUSDT')
                if position:
                    msg = f"""📊 <b>Current Position</b>

Yes! I have an active position:

Symbol: {position['symbol']}
Side: {position['side'].upper()}
Entry: ${position['entry_price']:,.2f}
Size: {abs(position['amount'])} BTC
P&L: ${position['unrealized_profit']:,.2f}
Leverage: {position['leverage']}x

Use /status for more details!"""
                else:
                    msg = """📊 <b>No Active Positions</b>

No trades currently open.

I'm scanning BTCUSDT for entry signals...

Use /status to check anytime!"""
                self.send_message(chat_id, msg)
                return
            except:
                pass
        
        # Simple keyword responses
        responses = {
            'hello': "Hello Alex! 👋 Gordon here, ready to trade!",
            'hi': "Hi Alex! 📈 Ready to make some money? I'm monitoring the markets 24/7.",
            'how are you': "I'm operational and monitoring the markets! All systems green. 🟢",
            'are you live': "Yes! I'm live and trading with $1,247 USDT at 5x leverage. 🟢",
            'what are you doing': "I'm scanning BTCUSDT for trading opportunities using momentum + funding arbitrage strategy. Looking for the next entry!",
            'how much money': f"Current balance: ${self.trading_bot.get_futures_balance():,.2f} USDT",
            'balance': f"Current balance: ${self.trading_bot.get_futures_balance():,.2f} USDT. Use /balance for full details!",
            'stop': "⚠️ To stop trading, check /status to see positions first, then let me know if you want to close them.",
            'status': "Use /status command to see current positions and P&L!",
            'help': "Use /help to see all available commands!",
            'profit': f"Today's P&L: ${self.trading_bot.daily_pnl:,.2f}. Use /balance for full details!",
            'pnl': f"Today's P&L: ${self.trading_bot.daily_pnl:,.2f}. Use /balance for full details!",
            'working': "Yes! I'm working and monitoring BTCUSDT every 5 minutes. 🟢",
            'bot': "I'm Gordon, your AI trading agent! I trade BTC futures automatically using technical analysis.",
        }
        
        for key, response in responses.items():
            if key in text_lower:
                self.send_message(chat_id, response)
                return
        
        # If asking a question but we don't understand
        if '?' in text or any(word in text_lower for word in ['what', 'how', 'when', 'where', 'why', 'which', 'do you', 'is there', 'are you']):
            msg = """🤖 I didn't fully understand that question.

<b>Quick answers:</b>
• Do I have a trade open? → Type: /status
• What's my balance? → Type: /balance  
• What are my settings? → Type: /help
• Is there profit? → Type: /balance

Or just ask me using simple words like:
- "do you have a position"
- "what is my balance" 
- "show status"

What would you like to know?"""
            self.send_message(chat_id, msg)
            return
        
        # Default response
        default_msg = """🤖 I'm Gordon, your trading agent!

<b>I understand natural language:</b>
• Ask about trades/positions
• Ask about balance/money
• Ask what I'm doing
• Or use commands: /status /balance /help

<b>Current Status:</b>
🟢 Trading actively
💰 $1,247 capital deployed
📈 5x leverage on BTCUSDT

What would you like to know?"""
        self.send_message(chat_id, default_msg)
    
    def run(self):
        """Main loop to check for messages"""
        print("Gordon command handler started...")
        while self.running:
            try:
                updates = self.get_updates()
                for update in updates:
                    self.last_update_id = update['update_id']
                    if 'message' in update:
                        self.handle_command(update['message'])
                time.sleep(2)  # Check every 2 seconds
            except Exception as e:
                print(f"Error in command handler: {e}")
                time.sleep(5)

if __name__ == "__main__":
    # This will be imported and used by enhanced_trader.py
    pass
