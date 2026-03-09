#!/usr/bin/env python3
"""
Autonomous Binance Trading Bot
TradingView-powered analysis with aggressive 50% risk strategy
"""

import json
import time
import sys
import logging
from datetime import datetime
from binance.client import Client
from binance.exceptions import BinanceAPIException
from tradingview_ta import TA_Handler, Interval, Exchange
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Import secure logging
from secure_logging import setup_secure_logging

# Setup secure logger
logger = setup_secure_logging(
    name=__name__,
    level=logging.INFO,
    console=True
)

# Configuration
import os
CREDENTIALS_PATH = os.environ.get('BINANCE_CREDENTIALS_PATH', '/root/clawd/credentials/binance-credentials.json')
GMAIL_CREDS_PATH = os.environ.get('GMAIL_CREDENTIALS_PATH', '/root/clawd/credentials/gmail-credentials.json')
REPORT_EMAIL = 'brunneralexandre77@gmail.com'
CHECK_INTERVAL = 900  # 15 minutes in seconds
MAX_RISK_PERCENT = 0.50  # 50% per trade
MAX_LEVERAGE = 3
MIN_CONFIDENCE_SCORE = 0.6  # 60% confidence to trade

# Trading pairs to monitor
MAIN_PAIRS = ['BTCUSDT', 'ETHUSDT']
ALTCOIN_PAIRS = ['BNBUSDT', 'SOLUSDT', 'ADAUSDT', 'XRPUSDT']

class BinanceTrader:
    def __init__(self):
        self.client = None
        self.portfolio_value = 0
        self.positions = {}
        self.trades_today = []
        self.load_credentials()
        
    def load_credentials(self):
        """Load Binance credentials only"""
        try:
            with open(CREDENTIALS_PATH, 'r') as f:
                binance_creds = json.load(f)
            self.client = Client(binance_creds['apiKey'], binance_creds['secretKey'])
            print("✓ Binance API connected")
            
        except Exception as e:
            print(f"✗ Credential loading failed: {e}")
            sys.exit(1)
    
    def get_gmail_credentials(self):
        """Load Gmail credentials securely on-demand"""
        try:
            with open(GMAIL_CREDS_PATH, 'r') as f:
                gmail_creds = json.load(f)
            return gmail_creds['email'], gmail_creds['password']
        except Exception as e:
            print(f"✗ Gmail credential loading failed: {e}")
            return None, None
    
    def send_email_report(self, subject, body):
        """Send email report via Gmail"""
        try:
            # Load credentials on-demand, don't store in memory
            gmail_user, gmail_pass = self.get_gmail_credentials()
            if not gmail_user or not gmail_pass:
                print(f"✗ Email send failed: Could not load credentials")
                return
            
            msg = MIMEMultipart()
            msg['From'] = gmail_user
            msg['To'] = REPORT_EMAIL
            msg['Subject'] = f"[Binance Bot] {subject}"
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(gmail_user, gmail_pass)
            server.send_message(msg)
            server.quit()
            print(f"✓ Email sent: {subject}")
            
        except Exception as e:
            print(f"✗ Email send failed: {e}")
    
    def get_portfolio_value(self):
        """Calculate total portfolio value in USDT"""
        try:
            account = self.client.get_account()
            total_usdt = 0
            balances_detail = []
            
            for balance in account['balances']:
                free = float(balance['free'])
                locked = float(balance['locked'])
                total = free + locked
                
                if total > 0.00001:  # Ignore dust
                    asset = balance['asset']
                    
                    if asset == 'USDT':
                        total_usdt += total
                        balances_detail.append(f"{asset}: ${total:.2f}")
                    else:
                        # Convert to USDT
                        try:
                            ticker = f"{asset}USDT"
                            price = float(self.client.get_symbol_ticker(symbol=ticker)['price'])
                            usdt_value = total * price
                            total_usdt += usdt_value
                            balances_detail.append(f"{asset}: {total:.6f} (${usdt_value:.2f})")
                        except:
                            pass  # Skip if pair doesn't exist
            
            self.portfolio_value = total_usdt
            return total_usdt, balances_detail
            
        except Exception as e:
            print(f"✗ Portfolio value calculation failed: {e}")
            return 0, []
    
    def analyze_with_tradingview(self, symbol):
        """Get TradingView technical analysis for a symbol"""
        try:
            # Clean symbol for TradingView (remove USDT suffix)
            tv_symbol = symbol.replace('USDT', 'USD')
            if symbol.startswith('BTC'):
                tv_symbol = 'BTCUSD'
            elif symbol.startswith('ETH'):
                tv_symbol = 'ETHUSD'
            
            handler = TA_Handler(
                symbol=tv_symbol,
                exchange="BINANCE",
                screener="crypto",
                interval=Interval.INTERVAL_15_MINUTES
            )
            
            analysis = handler.get_analysis()
            
            # Calculate confidence score
            summary = analysis.summary
            buy_signals = summary['BUY']
            sell_signals = summary['SELL']
            neutral_signals = summary['NEUTRAL']
            total_signals = buy_signals + sell_signals + neutral_signals
            
            if total_signals == 0:
                return None
            
            buy_ratio = buy_signals / total_signals
            sell_ratio = sell_signals / total_signals
            
            # Recommendation
            recommendation = analysis.summary['RECOMMENDATION']
            
            # Oscillators and Moving Averages
            oscillators = analysis.oscillators['RECOMMENDATION']
            moving_averages = analysis.moving_averages['RECOMMENDATION']
            
            result = {
                'symbol': symbol,
                'recommendation': recommendation,
                'buy_signals': buy_signals,
                'sell_signals': sell_signals,
                'neutral_signals': neutral_signals,
                'buy_ratio': buy_ratio,
                'sell_ratio': sell_ratio,
                'oscillators': oscillators,
                'moving_averages': moving_averages,
                'confidence_score': max(buy_ratio, sell_ratio) if recommendation != 'NEUTRAL' else 0,
                'indicators': analysis.indicators
            }
            
            return result
            
        except Exception as e:
            print(f"✗ TradingView analysis failed for {symbol}: {e}")
            return None
    
    def get_current_price(self, symbol):
        """Get current market price"""
        try:
            ticker = self.client.get_symbol_ticker(symbol=symbol)
            return float(ticker['price'])
        except Exception as e:
            print(f"✗ Price fetch failed for {symbol}: {e}")
            return None
    
    def calculate_position_size(self, confidence_score):
        """Calculate position size based on confidence and risk tolerance"""
        # Base risk: 50% of portfolio
        base_risk = self.portfolio_value * MAX_RISK_PERCENT
        
        # Scale by confidence (60%-100% confidence → 60%-100% of risk)
        if confidence_score < MIN_CONFIDENCE_SCORE:
            return 0
        
        confidence_multiplier = (confidence_score - MIN_CONFIDENCE_SCORE) / (1.0 - MIN_CONFIDENCE_SCORE)
        position_size = base_risk * (0.6 + 0.4 * confidence_multiplier)
        
        return position_size
    
    def execute_trade(self, symbol, side, amount_usdt, analysis):
        """Execute a trade on Binance"""
        try:
            price = self.get_current_price(symbol)
            if not price:
                return False
            
            # Calculate quantity
            quantity = amount_usdt / price
            
            # Get symbol info for precision
            info = self.client.get_symbol_info(symbol)
            
            # Find LOT_SIZE filter
            lot_size_filter = next((f for f in info['filters'] if f['filterType'] == 'LOT_SIZE'), None)
            if lot_size_filter:
                step_size = float(lot_size_filter['stepSize'])
                precision = len(str(step_size).rstrip('0').split('.')[-1])
                quantity = round(quantity - (quantity % step_size), precision)
            
            # Minimum notional check
            min_notional = 10  # Binance minimum is usually $10
            if quantity * price < min_notional:
                print(f"⚠ Trade size too small for {symbol}: ${quantity * price:.2f} < ${min_notional}")
                return False
            
            print(f"\n{'='*60}")
            print(f"EXECUTING {side.upper()} ORDER")
            print(f"Symbol: {symbol}")
            print(f"Quantity: {quantity}")
            print(f"Price: ${price:.2f}")
            print(f"Total: ${quantity * price:.2f}")
            print(f"TradingView Recommendation: {analysis['recommendation']}")
            print(f"Confidence: {analysis['confidence_score']*100:.1f}%")
            print(f"{'='*60}\n")
            
            # Execute market order
            if side == 'BUY':
                order = self.client.order_market_buy(symbol=symbol, quantity=quantity)
            else:
                order = self.client.order_market_sell(symbol=symbol, quantity=quantity)
            
            # Log trade
            trade_log = {
                'timestamp': datetime.now().isoformat(),
                'symbol': symbol,
                'side': side,
                'quantity': quantity,
                'price': price,
                'total_usdt': quantity * price,
                'order_id': order['orderId'],
                'analysis': {
                    'recommendation': analysis['recommendation'],
                    'confidence': analysis['confidence_score'],
                    'buy_signals': analysis['buy_signals'],
                    'sell_signals': analysis['sell_signals']
                }
            }
            self.trades_today.append(trade_log)
            
            # Send email notification
            email_body = f"""
Trade Executed Successfully

Symbol: {symbol}
Side: {side}
Quantity: {quantity}
Price: ${price:.2f}
Total: ${quantity * price:.2f}

TradingView Analysis:
- Recommendation: {analysis['recommendation']}
- Confidence: {analysis['confidence_score']*100:.1f}%
- Buy Signals: {analysis['buy_signals']}
- Sell Signals: {analysis['sell_signals']}
- Oscillators: {analysis['oscillators']}
- Moving Averages: {analysis['moving_averages']}

Order ID: {order['orderId']}
Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}
            """
            self.send_email_report(f"{side} {symbol} @ ${price:.2f}", email_body)
            
            return True
            
        except BinanceAPIException as e:
            print(f"✗ Binance API error: {e}")
            self.send_email_report(f"TRADE FAILED: {symbol}", f"Error: {e}")
            return False
        except Exception as e:
            print(f"✗ Trade execution failed: {e}")
            self.send_email_report(f"TRADE FAILED: {symbol}", f"Error: {e}")
            return False
    
    def check_trading_opportunities(self):
        """Check all pairs for trading opportunities"""
        print(f"\n{'='*60}")
        print(f"MARKET SCAN - {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}")
        print(f"{'='*60}\n")
        
        opportunities = []
        
        # Analyze main pairs (BTC, ETH)
        for symbol in MAIN_PAIRS:
            print(f"Analyzing {symbol}...")
            analysis = self.analyze_with_tradingview(symbol)
            
            if analysis:
                print(f"  Recommendation: {analysis['recommendation']}")
                print(f"  Confidence: {analysis['confidence_score']*100:.1f}%")
                print(f"  Buy signals: {analysis['buy_signals']}, Sell signals: {analysis['sell_signals']}")
                
                if analysis['confidence_score'] >= MIN_CONFIDENCE_SCORE:
                    opportunities.append(analysis)
        
        # Analyze altcoins (only with very strong signals)
        for symbol in ALTCOIN_PAIRS:
            print(f"Analyzing {symbol}...")
            analysis = self.analyze_with_tradingview(symbol)
            
            if analysis:
                print(f"  Recommendation: {analysis['recommendation']}")
                print(f"  Confidence: {analysis['confidence_score']*100:.1f}%")
                
                # Higher threshold for altcoins (75%)
                if analysis['confidence_score'] >= 0.75:
                    opportunities.append(analysis)
        
        return opportunities
    
    def trading_loop(self):
        """Main trading loop"""
        print("\n" + "="*60)
        print("BINANCE AUTONOMOUS TRADING BOT STARTED")
        print("="*60)
        print(f"Risk per trade: {MAX_RISK_PERCENT*100}%")
        print(f"Max leverage: {MAX_LEVERAGE}x")
        print(f"Check interval: {CHECK_INTERVAL//60} minutes")
        print(f"Min confidence: {MIN_CONFIDENCE_SCORE*100}%")
        print("="*60 + "\n")
        
        # Send startup email
        portfolio_value, balances = self.get_portfolio_value()
        startup_body = f"""
Bot Started Successfully

Portfolio Value: ${portfolio_value:.2f}
Target: $2,000

Holdings:
{chr(10).join(balances)}

Configuration:
- Risk per trade: {MAX_RISK_PERCENT*100}%
- Max leverage: {MAX_LEVERAGE}x
- Check interval: {CHECK_INTERVAL//60} minutes
- Min confidence: {MIN_CONFIDENCE_SCORE*100}%

Monitoring: {', '.join(MAIN_PAIRS + ALTCOIN_PAIRS)}

The bot is now actively monitoring markets every 15 minutes.
        """
        self.send_email_report("Trading Bot Started", startup_body)
        
        cycle_count = 0
        
        while True:
            try:
                cycle_count += 1
                
                # Update portfolio value
                portfolio_value, balances = self.get_portfolio_value()
                print(f"\nPortfolio Value: ${portfolio_value:.2f}")
                
                # Check for opportunities
                opportunities = self.check_trading_opportunities()
                
                if opportunities:
                    print(f"\n✓ Found {len(opportunities)} trading opportunities")
                    
                    # Sort by confidence
                    opportunities.sort(key=lambda x: x['confidence_score'], reverse=True)
                    
                    for opp in opportunities:
                        symbol = opp['symbol']
                        recommendation = opp['recommendation']
                        
                        # Determine action
                        if recommendation in ['STRONG_BUY', 'BUY']:
                            position_size = self.calculate_position_size(opp['confidence_score'])
                            if position_size > 10:  # Minimum $10
                                self.execute_trade(symbol, 'BUY', position_size, opp)
                        
                        elif recommendation in ['STRONG_SELL', 'SELL']:
                            # Check if we have this asset to sell
                            asset = symbol.replace('USDT', '')
                            try:
                                balance = self.client.get_asset_balance(asset=asset)
                                amount = float(balance['free'])
                                if amount > 0:
                                    price = self.get_current_price(symbol)
                                    if price and amount * price > 10:
                                        self.execute_trade(symbol, 'SELL', amount * price, opp)
                            except:
                                pass
                
                else:
                    print("\n⚠ No strong trading signals detected")
                
                # Every 4 cycles (1 hour), send status report
                if cycle_count % 4 == 0:
                    status_body = f"""
Hourly Status Report

Portfolio Value: ${portfolio_value:.2f}
Trades Today: {len(self.trades_today)}

Holdings:
{chr(10).join(balances)}

Recent Trade Summary:
{chr(10).join([f"{t['timestamp'][:19]}: {t['side']} {t['symbol']} @ ${t['price']:.2f}" for t in self.trades_today[-5:]])}

Bot Status: Active and monitoring
Next check: {CHECK_INTERVAL//60} minutes
                    """
                    self.send_email_report("Hourly Status", status_body)
                
                # Wait for next cycle
                print(f"\n⏰ Next check in {CHECK_INTERVAL//60} minutes...")
                time.sleep(CHECK_INTERVAL)
                
            except KeyboardInterrupt:
                print("\n\n⚠ Bot stopped by user")
                self.send_email_report("Bot Stopped", "Trading bot stopped by user interrupt")
                break
            except Exception as e:
                print(f"\n✗ Error in trading loop: {e}")
                self.send_email_report("Bot Error", f"Error occurred: {e}\n\nBot will retry in {CHECK_INTERVAL//60} minutes")
                time.sleep(CHECK_INTERVAL)

if __name__ == '__main__':
    trader = BinanceTrader()
    trader.trading_loop()
