#!/usr/bin/env python3
"""
Enhanced Trading Bot with Futures Support
Strategy: Multi-Timeframe Momentum + Funding Rate Arbitrage
Risk: Aggressive but controlled (10% max daily loss)
"""

import json
import time
import logging
import os
import threading
from datetime import datetime, timedelta
from typing import Optional, Dict, List, Tuple
import pandas as pd
import numpy as np

from binance.client import Client
from binance.enums import (
    SIDE_BUY, SIDE_SELL,
    FUTURE_ORDER_TYPE_MARKET, 
    FUTURE_ORDER_TYPE_STOP_MARKET, 
    FUTURE_ORDER_TYPE_TAKE_PROFIT_MARKET,
    FUTURE_ORDER_TYPE_STOP,
    ORDER_TYPE_STOP_LOSS
)
from binance.exceptions import BinanceAPIException
import requests

# Import secure logging
from secure_logging import setup_secure_logging, add_secure_filter_to_existing_logger

# Setup secure logging with sensitive data filtering
logger = setup_secure_logging(
    name=__name__,
    level=logging.INFO,
    log_file='/Users/milfred/.openclaw/workspace/trading_bot.log',
    console=True
)

class EnhancedTradingBot:
    def __init__(self, api_key: str, api_secret: str, testnet: bool = False):
        # Initialize with larger recvWindow to handle timestamp sync issues
        self.client = Client(api_key, api_secret, testnet=testnet)
        self.client.API_URL = 'https://www.binance.com/api'
        
        # Increase recvWindow to 10 seconds (10000ms) for timestamp tolerance
        self.client.RECV_WINDOW = 10000
        
        logger.info(f"Initialized with recvWindow: {self.client.RECV_WINDOW}ms")
        
        # Risk parameters (AGGRESSIVE but controlled)
        self.initial_capital = 4000   # USDT - UPDATED: Full capital deployment $4K (Feb 24)
        self.max_daily_loss = 400     # 10% of capital
        self.max_trade_risk = 200     # 5% per trade ($200)
        self.leverage = 5             # Increased for futures
        self.max_positions = 1        # One position at a time with full capital deployment
        
        # Trading pairs (start with BTC, add ETH later)
        self.symbols = ['BTCUSDT']  # Will add 'ETHUSDT' after Week 1
        self.timeframes = ['15m', '1h', '4h']
        
        # Strategy parameters
        self.atr_period = 14
        self.momentum_period = 20
        self.funding_threshold = 0.01  # 0.01% funding rate threshold
        
        # Tracking
        self.daily_pnl = 0
        self.total_pnl = 0
        self.trades_today = 0
        self.positions = {}
        self.last_reset = datetime.now().date()
        
        # Trailing stop tracking
        self.position_peak_profit = {}  # Track highest profit % for each position
        self.trailing_stop_data = {}    # Store trailing stop info per symbol
        
        # Telegram notifications
        self.telegram_token = None
        self.telegram_chat_id = os.environ.get('TELEGRAM_CHAT_ID')
        if not self.telegram_chat_id:
            logger.warning("⚠ TELEGRAM_CHAT_ID environment variable not set - notifications disabled")
        self._load_telegram_config()
        
        # TAAPI.IO API for enhanced indicators (FREE PLAN)
        self.taapi_key = os.environ.get('TAAPI_API_KEY')
        if not self.taapi_key:
            logger.warning("⚠ TAAPI_API_KEY environment variable not set - TAAPI features disabled")
        self.taapi_cache = {}  # Cache API responses
        self.last_taapi_call = 0
        self.taapi_plan = "FREE"  # Monitoring plan type
        self.taapi_evaluation_log = []  # Track performance for review
        logger.info("✓ TAAPI.IO integration configured (FREE PLAN - Evaluation Mode)")
        logger.info("⚠ FREE PLAN: Limited Binance data - Monitoring for 3 days")
        
    def _load_telegram_config(self):
        """Load Telegram bot token from config"""
        try:
            config_path = os.environ.get('TELEGRAM_CONFIG_PATH', '/Users/milfred/.openclaw/credentials/services/telegram-config.json')
            if os.path.exists(config_path):
                with open(config_path) as f:
                    config = json.load(f)
                    self.telegram_token = config.get('bot_token')
                    logger.info("✓ Telegram notifications configured")
            else:
                logger.warning("⚠ Telegram config not found - notifications disabled")
        except Exception as e:
            logger.error(f"Error loading Telegram config: {e}")
    
    def send_telegram_notification(self, message: str, notification_type: str = "info"):
        """Send notification to Telegram"""
        if not self.telegram_token:
            logger.warning("Telegram not configured, skipping notification")
            return
        
        try:
            # Add emoji based on type
            emoji_map = {
                "trade_open": "🟢",
                "trade_close": "🔴",
                "profit": "💰",
                "loss": "⚠️",
                "alert": "🚨",
                "info": "ℹ️",
                "daily": "📊"
            }
            emoji = emoji_map.get(notification_type, "ℹ️")
            
            full_message = f"{emoji} <b>Trading Bot Alert</b>\n\n{message}"
            
            url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
            payload = {
                "chat_id": self.telegram_chat_id,
                "text": full_message,
                "parse_mode": "HTML"
            }
            
            response = requests.post(url, json=payload, timeout=10)
            if response.status_code == 200:
                logger.info(f"✓ Telegram notification sent: {notification_type}")
            else:
                logger.error(f"Failed to send Telegram notification: {response.text}")
        except Exception as e:
            logger.error(f"Error sending Telegram notification: {e}")
        
    def get_futures_balance(self) -> float:
        """Get available USDT balance in futures account"""
        try:
            account = self.client.futures_account()
            for asset in account['assets']:
                if asset['asset'] == 'USDT':
                    return float(asset['availableBalance'])
            return 0.0
        except Exception as e:
            logger.error(f"Error getting futures balance: {e}")
            return 0.0
    
    def get_taapi_rsi(self, symbol: str = 'BTCUSDT', interval: str = '1h') -> Optional[float]:
        """Get RSI from TAAPI.IO with rate limiting and caching"""
        # Return None if no API key configured
        if not self.taapi_key:
            return None

        try:
            # Rate limiting - max 1 call per minute
            current_time = time.time()
            if current_time - self.last_taapi_call < 60:
                # Use cached value if available
                cache_key = f"{symbol}_{interval}"
                if cache_key in self.taapi_cache:
                    cached_value, cached_time = self.taapi_cache[cache_key]
                    if current_time - cached_time < 300:  # Cache for 5 minutes
                        return cached_value

            url = "https://api.taapi.io/rsi"
            params = {
                'secret': self.taapi_key,
                'exchange': 'binance',
                'symbol': symbol.replace('USDT', '/USDT'),
                'interval': interval
            }
            
            response = requests.get(url, params=params, timeout=10)
            self.last_taapi_call = current_time
            
            if response.status_code == 200:
                data = response.json()
                rsi_value = data.get('value')
                
                # Cache the result
                cache_key = f"{symbol}_{interval}"
                self.taapi_cache[cache_key] = (rsi_value, current_time)
                
                logger.info(f"✓ TAAPI RSI fetched: {rsi_value:.2f}")
                return rsi_value
            else:
                logger.warning(f"TAAPI error: {response.status_code}")
                return None
                
        except Exception as e:
            logger.error(f"Error fetching TAAPI RSI: {e}")
            return None
    
    def get_funding_rate(self, symbol: str) -> float:
        """Get current funding rate for symbol"""
        try:
            funding = self.client.futures_mark_price(symbol=symbol)
            return float(funding['lastFundingRate']) * 100  # Convert to percentage
        except Exception as e:
            logger.error(f"Error getting funding rate for {symbol}: {e}")
            return 0.0
    
    def get_klines(self, symbol: str, interval: str, limit: int = 100) -> pd.DataFrame:
        """Fetch candlestick data"""
        try:
            klines = self.client.futures_klines(
                symbol=symbol,
                interval=interval,
                limit=limit
            )
            
            df = pd.DataFrame(klines, columns=[
                'timestamp', 'open', 'high', 'low', 'close', 'volume',
                'close_time', 'quote_volume', 'trades', 'taker_buy_volume',
                'taker_buy_quote', 'ignore'
            ])
            
            for col in ['open', 'high', 'low', 'close', 'volume']:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            return df
        except Exception as e:
            logger.error(f"Error fetching klines for {symbol}: {e}")
            return pd.DataFrame()
    
    def calculate_atr(self, df: pd.DataFrame, period: int = 14) -> float:
        """Calculate Average True Range"""
        if len(df) < period:
            return 0.0
        
        df = df.copy()
        df['high_low'] = df['high'] - df['low']
        df['high_close'] = abs(df['high'] - df['close'].shift())
        df['low_close'] = abs(df['low'] - df['close'].shift())
        df['true_range'] = df[['high_low', 'high_close', 'low_close']].max(axis=1)
        
        return df['true_range'].rolling(window=period).mean().iloc[-1]
    
    def calculate_ema(self, df: pd.DataFrame, period: int) -> float:
        """Calculate Exponential Moving Average"""
        if len(df) < period:
            return df['close'].iloc[-1] if len(df) > 0 else 0.0
        return df['close'].ewm(span=period, adjust=False).mean().iloc[-1]
    
    def calculate_rsi(self, df: pd.DataFrame, period: int = 14) -> float:
        """Calculate Relative Strength Index"""
        if len(df) < period:
            return 50.0
        
        delta = df['close'].diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        
        return rsi.iloc[-1]
    
    def analyze_trend(self, symbol: str) -> Dict:
        """Multi-timeframe trend analysis"""
        analysis = {}
        
        for tf in self.timeframes:
            df = self.get_klines(symbol, tf, limit=100)
            if df.empty:
                continue
            
            # Calculate indicators
            ema_20 = self.calculate_ema(df, 20)
            ema_50 = self.calculate_ema(df, 50)
            rsi = self.calculate_rsi(df, 14)
            atr = self.calculate_atr(df, 14)
            
            # Trend determination
            current_price = df['close'].iloc[-1]
            trend = 'bullish' if current_price > ema_20 > ema_50 else \
                    'bearish' if current_price < ema_20 < ema_50 else 'neutral'
            
            analysis[tf] = {
                'price': current_price,
                'ema_20': ema_20,
                'ema_50': ema_50,
                'rsi': rsi,
                'atr': atr,
                'trend': trend,
                'momentum': (current_price - df['close'].iloc[-20]) / df['close'].iloc[-20] * 100
            }
        
        return analysis
    
    def generate_signal(self, symbol: str) -> Tuple[str, Dict]:
        """
        Generate trading signal based on:
        1. Multi-timeframe trend alignment
        2. Funding rate arbitrage
        3. Momentum breakout
        
        Returns: (signal, metadata)
        """
        # Get trend analysis
        trend = self.analyze_trend(symbol)
        if not trend:
            return 'hold', {}
        
        # Get funding rate
        funding = self.get_funding_rate(symbol)
        
        # Get TAAPI RSI for enhanced confirmation
        taapi_rsi = self.get_taapi_rsi(symbol, '1h')
        if taapi_rsi:
            logger.info(f"TAAPI RSI: {taapi_rsi:.2f}")
        else:
            logger.info("TAAPI RSI unavailable, using local calculation")
        
        # Extract key levels
        price_15m = trend['15m']['price']
        trend_15m = trend['15m']['trend']
        trend_1h = trend['1h']['trend']
        trend_4h = trend['4h']['trend']
        
        rsi_15m = trend['15m']['rsi']
        momentum_15m = trend['15m']['momentum']
        atr_15m = trend['15m']['atr']
        
        # Calculate breakout levels
        breakout_up = price_15m + (atr_15m * 1.5)
        breakout_down = price_15m - (atr_15m * 1.5)
        
        metadata = {
            'price': price_15m,
            'funding': funding,
            'trend_15m': trend_15m,
            'trend_1h': trend_1h,
            'trend_4h': trend_4h,
            'rsi': rsi_15m,
            'momentum': momentum_15m,
            'breakout_up': breakout_up,
            'breakout_down': breakout_down
        }
        
        # SIGNAL GENERATION LOGIC - AGGRESSIVE STRATEGY
        
        # Long Signal (relaxed conditions)
        if ((trend_4h in ['bullish', 'neutral'] or trend_1h == 'bullish') and 
            (funding < 0 or rsi_15m < 70) and 
            momentum_15m > -1):  # Allow slightly negative momentum
            return 'long', metadata
        
        # Short Signal (relaxed conditions)  
        if ((trend_4h in ['bearish', 'neutral'] or trend_1h == 'bearish') and 
            (funding > 0 or rsi_15m > 30) and 
            momentum_15m < 1):  # Allow slightly positive momentum
            return 'short', metadata
        
        # Breakout Long (momentum play) - relaxed
        if (price_15m > breakout_up and momentum_15m > 0):
            return 'long', metadata
        
        # Breakout Short (momentum play) - relaxed
        if (price_15m < breakout_down and momentum_15m < 0):
            return 'short', metadata
        
        return 'hold', metadata
    
    def get_position(self, symbol: str) -> Optional[Dict]:
        """Get current position for symbol"""
        try:
            positions = self.client.futures_position_information()
            for pos in positions:
                if pos['symbol'] == symbol:
                    amt = float(pos['positionAmt'])
                    if amt != 0:
                        # Handle missing leverage key
                        leverage = float(pos.get('leverage', self.leverage))
                        return {
                            'symbol': symbol,
                            'amount': amt,
                            'entry_price': float(pos['entryPrice']),
                            'leverage': leverage,
                            'unrealized_profit': float(pos['unRealizedProfit']),
                            'side': 'long' if amt > 0 else 'short'
                        }
            return None
        except Exception as e:
            logger.error(f"Error getting position: {e}")
            return None
    
    def calculate_position_size(self, risk_amount: float, stop_distance: float) -> float:
        """Calculate position size based on risk"""
        if stop_distance <= 0:
            return 0
        
        # Position size = Risk Amount / Stop Distance
        position_size = risk_amount / (stop_distance / 100)
        
        # Apply leverage
        position_size = position_size * self.leverage
        
        # FIX: Max 50% of capital per position (NOT 100%)
        max_position = self.initial_capital / 2  # 50% of capital per position ($2K max)
        position_size = min(position_size, max_position)
        
        logger.info(f"Position sizing: Requested=${position_size:.2f}, Max=${max_position:.2f}, Final=${min(position_size, max_position):.2f}")
        
        return position_size
    
    def place_order(self, symbol: str, side: str, quantity: float, 
                    stop_loss: float, take_profit: float) -> bool:
        """Place futures order with stop loss and take profit"""
        try:
            # Set leverage first
            self.client.futures_change_leverage(
                symbol=symbol,
                leverage=int(self.leverage)
            )
            
            # Determine order side
            order_side = SIDE_BUY if side == 'long' else SIDE_SELL
            
            # Place market order
            order = self.client.futures_create_order(
                symbol=symbol,
                side=order_side,
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity
            )
            
            entry_price = float(order['avgPrice']) if 'avgPrice' in order else float(order['price'])
            
            # Place stop loss
            sl_side = SIDE_SELL if side == 'long' else SIDE_BUY
            sl_price = entry_price * (1 - stop_loss/100) if side == 'long' else entry_price * (1 + stop_loss/100)
            
            self.client.futures_create_order(
                symbol=symbol,
                side=sl_side,
                type=FUTURE_ORDER_TYPE_STOP_MARKET,
                stopPrice=round(sl_price, 2),
                closePosition=True
            )
            
            # Place take profit (trailing)
            tp_price = entry_price * (1 + take_profit/100) if side == 'long' else entry_price * (1 - take_profit/100)
            
            self.client.futures_create_order(
                symbol=symbol,
                side=sl_side,
                type=FUTURE_ORDER_TYPE_TAKE_PROFIT_MARKET,
                stopPrice=round(tp_price, 2),
                closePosition=True
            )
            
            logger.info(f"✓ {side.upper()} position opened: {symbol} @ {entry_price}")
            logger.info(f"  Size: {quantity}, Leverage: {self.leverage}x")
            logger.info(f"  Stop: {sl_price:.2f}, Target: {tp_price:.2f}")
            
            # Send Telegram notification
            notif_msg = f"<b>Position Opened</b>\n\n"
            notif_msg += f"Symbol: {symbol}\n"
            notif_msg += f"Side: {side.upper()}\n"
            notif_msg += f"Entry: ${entry_price:,.2f}\n"
            notif_msg += f"Size: {quantity} ({quantity * entry_price:.2f} USDT)\n"
            notif_msg += f"Leverage: {self.leverage}x\n"
            notif_msg += f"Stop Loss: ${sl_price:,.2f}\n"
            notif_msg += f"Take Profit: ${tp_price:,.2f}\n"
            notif_msg += f"Time: {datetime.now().strftime('%H:%M:%S')}"
            self.send_telegram_notification(notif_msg, "trade_open")
            
            return True
            
        except Exception as e:
            logger.error(f"Error placing order: {e}")
            return False
    
    def close_position(self, symbol: str) -> bool:
        """Close existing position"""
        try:
            position = self.get_position(symbol)
            if not position:
                # Clean up tracking even if position already closed
                if symbol in self.position_peak_profit:
                    del self.position_peak_profit[symbol]
                if symbol in self.trailing_stop_data:
                    del self.trailing_stop_data[symbol]
                return True
            
            side = SIDE_SELL if position['side'] == 'long' else SIDE_BUY
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=abs(position['amount']),
                reduceOnly=True
            )
            
            pnl = position['unrealized_profit']
            self.daily_pnl += pnl
            self.total_pnl += pnl
            
            logger.info(f"✓ Position closed: {symbol}")
            logger.info(f"  P&L: ${pnl:.2f}")
            
            # Send Telegram notification
            pnl_emoji = "🟢" if pnl >= 0 else "🔴"
            notif_type = "profit" if pnl >= 0 else "loss"
            notif_msg = f"<b>Position Closed</b> {pnl_emoji}\n\n"
            notif_msg += f"Symbol: {symbol}\n"
            notif_msg += f"Side: {position['side'].upper()}\n"
            notif_msg += f"Entry: ${position['entry_price']:,.2f}\n"
            notif_msg += f"P&L: <b>${pnl:,.2f}</b>\n"
            notif_msg += f"Daily P&L: ${self.daily_pnl:,.2f}\n"
            notif_msg += f"Time: {datetime.now().strftime('%H:%M:%S')}"
            self.send_telegram_notification(notif_msg, notif_type)
            
            # Clean up trailing stop tracking
            if symbol in self.position_peak_profit:
                del self.position_peak_profit[symbol]
            if symbol in self.trailing_stop_data:
                del self.trailing_stop_data[symbol]
            
            return True
            
        except Exception as e:
            logger.error(f"Error closing position: {e}")
            return False
    
    def check_daily_reset(self):
        """Reset daily counters"""
        today = datetime.now().date()
        if today != self.last_reset:
            # Send Telegram daily summary
            pnl_emoji = "🟢" if self.daily_pnl >= 0 else "🔴"
            notif_msg = f"<b>Daily Trading Summary</b> {pnl_emoji}\n\n"
            notif_msg += f"Date: {self.last_reset}\n"
            notif_msg += f"P&L: <b>${self.daily_pnl:,.2f}</b>\n"
            notif_msg += f"Trades: {self.trades_today}\n"
            notif_msg += f"Total P&L: ${self.total_pnl:,.2f}\n"
            notif_msg += f"Account: ${self.get_futures_balance():,.2f} USDT"
            self.send_telegram_notification(notif_msg, "daily")
            
            logger.info(f"📊 Daily Summary: P&L ${self.daily_pnl:.2f}, Trades: {self.trades_today}")
            self.daily_pnl = 0
            self.trades_today = 0
            self.last_reset = today
    
    def run_cycle(self):
        """Main trading cycle"""
        self.check_daily_reset()
        
        # Check daily loss limit
        if self.daily_pnl <= -self.max_daily_loss:
            logger.warning(f"⚠️ Daily loss limit reached: ${self.daily_pnl:.2f}")
            return
        
        # Check max positions
        current_positions = sum(1 for s in self.symbols if self.get_position(s))
        if current_positions >= self.max_positions:
            logger.info(f"Max positions ({self.max_positions}) reached")
            return
        
        # Check available balance
        balance = self.get_futures_balance()
        if balance < 100:  # Minimum $100 to trade
            logger.warning(f"Low balance: ${balance:.2f}")
            return
        
        # Analyze each symbol
        for symbol in self.symbols:
            position = self.get_position(symbol)
            
            if position:
                # Manage existing position
                self.manage_position(position)
            else:
                # Look for new entry
                signal, metadata = self.generate_signal(symbol)
                
                if signal in ['long', 'short']:
                    self.execute_entry(symbol, signal, metadata)
    
    def manage_position(self, position: Dict):
        """Manage existing position - dynamic trailing stops + emergency stop loss"""
        symbol = position['symbol']
        
        # FIX: Correct P&L percentage calculation (accounts for leverage properly)
        position_notional = position['entry_price'] * abs(position['amount'])
        margin_used = position_notional / self.leverage
        pnl_pct = (position['unrealized_profit'] / margin_used) * 100
        
        # EXTENSIVE LOGGING for verification
        current_side = position['side']
        logger.info(f"=" * 60)
        logger.info(f"🔍 MANAGE_POSITION called for {symbol}")
        logger.info(f"   Current position: {current_side.upper()}")
        logger.info(f"   P&L: ${position['unrealized_profit']:.2f} ({pnl_pct:.2f}%)")
        logger.info(f"   Margin used: ${margin_used:.2f}")
        logger.info(f"   Entry: ${position['entry_price']:.2f}")
        logger.info(f"=" * 60)
        
        # Initialize tracking for new positions
        if symbol not in self.position_peak_profit:
            self.position_peak_profit[symbol] = 0.0
            self.trailing_stop_data[symbol] = {
                'stop_pct': None, 
                'activated': False,
                'last_update_time': None,
                'current_stop_price': None
            }
        
        # Update peak profit
        if pnl_pct > self.position_peak_profit[symbol]:
            self.position_peak_profit[symbol] = pnl_pct
            logger.info(f"{symbol}: New peak profit: +{pnl_pct:.2f}%")
        
        # ==========================================
        # EMERGENCY STOP LOSS (For Losing Positions)
        # ==========================================
        MAX_LOSS_PCT = 8.0  # Exit if position loses 8% on margin
        
        logger.info(f"🔍 {symbol}: Checking emergency stop... Current PnL: {pnl_pct:.2f}%, Threshold: -{MAX_LOSS_PCT}%")
        
        if pnl_pct <= -MAX_LOSS_PCT:
            logger.error(f"🚨 {symbol}: EMERGENCY STOP LOSS TRIGGERED! PnL: {pnl_pct:.2f}% exceeds limit of -{MAX_LOSS_PCT}%")
            self.close_position(symbol)
            # Send Telegram alert for emergency exit
            notif_msg = f"🚨 <b>EMERGENCY STOP LOSS</b>\n\n"
            notif_msg += f"Symbol: {symbol}\n"
            notif_msg += f"Side: {position['side'].upper()}\n"
            notif_msg += f"P&L: {pnl_pct:.2f}%\n"
            notif_msg += f"Reason: Max loss limit hit (-{MAX_LOSS_PCT}%)\n"
            notif_msg += f"Time: {datetime.now().strftime('%H:%M:%S')}"
            self.send_telegram_notification(notif_msg, "loss")
            # Reset tracking
            if symbol in self.position_peak_profit:
                del self.position_peak_profit[symbol]
            if symbol in self.trailing_stop_data:
                del self.trailing_stop_data[symbol]
            return  # Exit early after closing
        
        # Early warning at 5% loss
        if pnl_pct <= -5.0 and pnl_pct > -MAX_LOSS_PCT:
            if not hasattr(self, '_loss_warning_sent'):
                self._loss_warning_sent = {}
            if symbol not in self._loss_warning_sent or not self._loss_warning_sent[symbol]:
                logger.warning(f"⚠️ {symbol}: Position losing -{pnl_pct:.2f}% (warning at -5%, stop at -{MAX_LOSS_PCT}%)")
                self._loss_warning_sent[symbol] = True
        elif pnl_pct > -5.0:
            # Reset warning if position recovers
            if hasattr(self, '_loss_warning_sent') and symbol in self._loss_warning_sent:
                self._loss_warning_sent[symbol] = False
        
        # ==========================================
        # SIGNAL REVERSAL DETECTION (Flip Position)
        # ==========================================
        # Check if market conditions have changed significantly
        # If signal flips, close current position and open opposite
        
        current_side = position['side']  # 'long' or 'short'
        
        logger.info(f"🔄 SIGNAL REVERSAL CHECK: Generating new signal...")
        current_signal, reversal_metadata = self.generate_signal(symbol)
        
        logger.info(f"   Current position: {current_side.upper()}")
        logger.info(f"   New signal: {current_signal.upper()}")
        logger.info(f"   Comparison: position='{current_side}' vs signal='{current_signal}'")
        logger.info(f"   Match: {current_signal == current_side}")
        
        if current_signal != 'hold' and current_signal != current_side:
            # Signal has flipped! Market conditions changed
            logger.error(f"🚨 SIGNAL REVERSAL DETECTED - EXECUTING FLIP!")
            logger.error(f"   Current position: {current_side.upper()}")
            logger.error(f"   New signal: {current_signal.upper()}")
            logger.error(f"   Action: CLOSE {current_side.upper()} → OPEN {current_signal.upper()}")
            
            # Log reversal reasons
            trend_1h = reversal_metadata.get('trend_1h', 'unknown')
            trend_4h = reversal_metadata.get('trend_4h', 'unknown')
            momentum = reversal_metadata.get('momentum', 0)
            funding = reversal_metadata.get('funding', 0)
            rsi = reversal_metadata.get('rsi', 50)
            
            logger.info(f"   Reasons: 1H={trend_1h}, 4H={trend_4h}, Momentum={momentum:.2f}%, Funding={funding:.4f}%, RSI={rsi:.1f}")
            
            # Send Telegram notification
            notif_msg = f"🔄 <b>SIGNAL REVERSAL - FLIPPING POSITION</b>\n\n"
            notif_msg += f"Symbol: {symbol}\n"
            notif_msg += f"Current: {current_side.upper()} (P&L: {pnl_pct:.2f}%)\n"
            notif_msg += f"New Signal: {current_signal.upper()}\n"
            notif_msg += f"Reason: Market conditions changed\n"
            notif_msg += f"1H Trend: {trend_1h}\n"
            notif_msg += f"4H Trend: {trend_4h}\n"
            notif_msg += f"Momentum: {momentum:.2f}%\n"
            notif_msg += f"Time: {datetime.now().strftime('%H:%M:%S')}"
            self.send_telegram_notification(notif_msg, "trade_close")
            
            # Close current position
            logger.error(f"   Step 1: Closing {current_side.upper()} position...")
            close_result = self.close_position(symbol)
            logger.error(f"   Step 1: Close result: {close_result}")
            
            # Reset tracking
            if symbol in self.position_peak_profit:
                del self.position_peak_profit[symbol]
                logger.info(f"   Reset peak profit tracking")
            if symbol in self.trailing_stop_data:
                del self.trailing_stop_data[symbol]
                logger.info(f"   Reset trailing stop tracking")
            
            # Open new position in opposite direction
            logger.error(f"   Step 2: Opening {current_signal.upper()} position...")
            time.sleep(1)  # Brief pause to ensure close completes
            entry_result = self.execute_entry(symbol, current_signal, reversal_metadata)
            
            if entry_result:
                logger.error(f"   ✅ POSITION FLIP COMPLETE!")
                logger.error(f"   Old: {current_side.upper()} | New: {current_signal.upper()}")
            else:
                logger.error(f"   ❌ POSITION FLIP FAILED - entry returned None")
            
            logger.info(f"=" * 60)
            return  # Exit early - position flipped
        else:
            logger.info(f"   ✅ No reversal needed. Holding {current_side.upper()} position.")
        
        # ==========================================
        # STEEP MARKET CHANGE DETECTION
        # ==========================================
        # Detect sudden momentum shifts and exit early
        
        # Check for steep adverse move
        STEEP_MOVE_THRESHOLD = 2.0  # 2% move against position in one cycle
        
        if current_side == 'long' and momentum < -STEEP_MOVE_THRESHOLD:
            # Long position but steep drop detected
            logger.warning(f"📉 {symbol}: STEEP DROP detected for LONG position!")
            logger.warning(f"   Momentum: {momentum:.2f}% (threshold: -{STEEP_MOVE_THRESHOLD}%)")
            logger.warning(f"   Exiting to avoid further losses")
            
            notif_msg = f"⚠️ <b>STEEP DROP - EXITING LONG</b>\n\n"
            notif_msg += f"Symbol: {symbol}\n"
            notif_msg += f"P&L: {pnl_pct:.2f}%\n"
            notif_msg += f"Momentum Drop: {momentum:.2f}%\n"
            notif_msg += f"Reason: Steep adverse move detected\n"
            notif_msg += f"Time: {datetime.now().strftime('%H:%M:%S')}"
            self.send_telegram_notification(notif_msg, "trade_close")
            
            self.close_position(symbol)
            if symbol in self.position_peak_profit:
                del self.position_peak_profit[symbol]
            if symbol in self.trailing_stop_data:
                del self.trailing_stop_data[symbol]
            return
            
        elif current_side == 'short' and momentum > STEEP_MOVE_THRESHOLD:
            # Short position but steep rise detected
            logger.warning(f"📈 {symbol}: STEEP RISE detected for SHORT position!")
            logger.warning(f"   Momentum: {momentum:.2f}% (threshold: +{STEEP_MOVE_THRESHOLD}%)")
            logger.warning(f"   Exiting to avoid further losses")
            
            notif_msg = f"⚠️ <b>STEEP RISE - EXITING SHORT</b>\n\n"
            notif_msg += f"Symbol: {symbol}\n"
            notif_msg += f"P&L: {pnl_pct:.2f}%\n"
            notif_msg += f"Momentum Rise: {momentum:.2f}%\n"
            notif_msg += f"Reason: Steep adverse move detected\n"
            notif_msg += f"Time: {datetime.now().strftime('%H:%M:%S')}"
            self.send_telegram_notification(notif_msg, "trade_close")
            
            self.close_position(symbol)
            if symbol in self.position_peak_profit:
                del self.position_peak_profit[symbol]
            if symbol in self.trailing_stop_data:
                del self.trailing_stop_data[symbol]
            return
        
        # ==========================================
        # PROFIT TRAILING STOP (For Winning Positions)
        # ==========================================
        peak = self.position_peak_profit[symbol]
        
        # Minimum 5% profit protection
        MIN_PROFIT_LOCK = 5.0
        
        # Calculate trailing stop based on peak profit
        if peak >= 5.0:
            # Activate trailing stop at minimum 5%
            if not self.trailing_stop_data[symbol]['activated']:
                self.trailing_stop_data[symbol]['activated'] = True
                self.trailing_stop_data[symbol]['stop_pct'] = MIN_PROFIT_LOCK
                logger.info(f"🎯 {symbol}: Trailing stop ACTIVATED at +{MIN_PROFIT_LOCK}% (minimum guaranteed)")
            
            # Dynamic adjustment: trail 0.5-1% below peak
            # At 5% → stop at 5% (0% trail, minimum lock)
            # At 6% → stop at 5.5% (0.5% trail)
            # At 7% → stop at 6.5% (0.5% trail)
            # At 8% → stop at 7.5% (0.5% trail)
            # And so on...
            
            if peak >= 6.0:
                # Dynamic trail: 0.5% below peak
                dynamic_stop = peak - 0.5
                # Ensure we never go below 5%
                new_stop = max(dynamic_stop, MIN_PROFIT_LOCK)
                
                if new_stop > self.trailing_stop_data[symbol]['stop_pct']:
                    self.trailing_stop_data[symbol]['stop_pct'] = new_stop
                    logger.info(f"📈 {symbol}: Trailing stop moved up to +{new_stop:.2f}% (peak: +{peak:.2f}%)")
                    
                    # Update actual stop loss on Binance
                    self.update_trailing_stop_loss(symbol, position, new_stop)
            
            # Check if current PnL hit trailing stop
            if pnl_pct <= self.trailing_stop_data[symbol]['stop_pct']:
                logger.info(f"🛑 {symbol}: Trailing stop hit! PnL: {pnl_pct:.2f}%, Stop: {self.trailing_stop_data[symbol]['stop_pct']:.2f}%")
                self.close_position(symbol)
                # Reset tracking
                del self.position_peak_profit[symbol]
                del self.trailing_stop_data[symbol]
        
        # Time-based exit (if position held > 4 hours with minimal profit)
        # This would need position open time tracking
    
    def update_trailing_stop_loss(self, symbol: str, position: Dict, stop_pct: float):
        """Update stop loss order on Binance to new trailing stop level"""
        try:
            entry_price = position['entry_price']
            side = position['side']
            
            # Calculate new stop price
            if side == 'short':
                new_stop_price = entry_price * (1 + stop_pct / 100)
            else:
                new_stop_price = entry_price * (1 - stop_pct / 100)
            
            # Round to appropriate precision (Binance requires specific precision for BTC)
            new_stop_price = round(new_stop_price, 1)
            
            # Check if we already have a stop order at this price
            open_orders = self.client.futures_get_open_orders(symbol=symbol)
            for order in open_orders:
                if order['type'] in ['STOP_MARKET', 'STOP'] and order['reduceOnly']:
                    existing_stop = float(order.get('stopPrice', 0))
                    # If we already have a stop at this price or better, no need to update
                    if abs(existing_stop - new_stop_price) < 1:
                        logger.info(f"  Stop already at {new_stop_price}, no update needed")
                        return
            
            # Cancel ALL existing stop/take profit orders aggressively
            logger.info(f"  Cancelling existing stop orders...")
            cancelled = 0
            for order in open_orders:
                if order['reduceOnly']:  # All reduce-only orders (stops and take profits)
                    try:
                        self.client.futures_cancel_order(symbol=symbol, orderId=order['orderId'])
                        logger.info(f"    Cancelled {order['type']} at {order.get('stopPrice', 'market')}")
                        cancelled += 1
                        time.sleep(0.1)  # Small delay between cancellations
                    except Exception as cancel_err:
                        logger.warning(f"    Could not cancel order {order['orderId']}: {cancel_err}")
            
            if cancelled > 0:
                logger.info(f"  Cancelled {cancelled} orders, waiting for confirmation...")
                time.sleep(1)  # Wait for Binance to process cancellations
            
            # Verify no stop orders remain
            remaining = self.client.futures_get_open_orders(symbol=symbol)
            stop_orders_remaining = [o for o in remaining if o['reduceOnly'] and o['type'] in ['STOP_MARKET', 'STOP']]
            
            if stop_orders_remaining:
                logger.warning(f"  {len(stop_orders_remaining)} stop orders still exist, cannot update")
                return
            
            # Place new stop loss
            sl_side = SIDE_SELL if side == 'long' else SIDE_BUY
            
            logger.info(f"  Placing new stop at {new_stop_price} (+{stop_pct:.2f}%)...")
            order = self.client.futures_create_order(
                symbol=symbol,
                side=sl_side,
                type=FUTURE_ORDER_TYPE_STOP_MARKET,
                stopPrice=new_stop_price,
                closePosition=True
            )
            
            logger.info(f"✓ Successfully updated stop loss for {symbol} to {new_stop_price} (+{stop_pct:.2f}%)")
            
        except Exception as e:
            logger.error(f"Error updating trailing stop for {symbol}: {e}")
            # Don't raise - let the main loop continue
    
    def execute_entry(self, symbol: str, signal: str, metadata: Dict):
        """Execute trade entry"""
        price = metadata['price']
        
        # Calculate stop distance (2%)
        stop_distance = 2.0
        
        # Calculate position size
        position_size = self.calculate_position_size(self.max_trade_risk, stop_distance)
        
        # Convert to quantity
        quantity = round(position_size / price, 3)
        
        # Minimum order size
        if quantity < 0.001:
            logger.warning(f"Position size too small: {quantity}")
            return
        
        # Execute
        success = self.place_order(
            symbol=symbol,
            side=signal,
            quantity=quantity,
            stop_loss=2.0,  # 2% stop
            take_profit=6.0  # 6% target (3:1 risk/reward)
        )
        
        if success:
            self.trades_today += 1
    
    def run(self):
        """Main loop"""
        logger.info("=" * 60)
        logger.info("🚀 Enhanced Trading Bot Started")
        logger.info(f"Capital: ${self.initial_capital}")
        logger.info(f"Max Daily Loss: ${self.max_daily_loss}")
        logger.info(f"Leverage: {self.leverage}x")
        logger.info(f"Strategy: Momentum + Funding Arbitrage")
        logger.info("🎯 NEW: Dynamic Trailing Stop (Min 5%, trails 0.5% below peak)")
        logger.info("=" * 60)
        
        while True:
            try:
                self.run_cycle()
                time.sleep(300)  # Check every 5 minutes
            except Exception as e:
                logger.error(f"Error in main loop: {e}")
                time.sleep(60)

if __name__ == "__main__":
    # Load credentials
    import os
    BINANCE_CREDENTIALS_PATH = os.environ.get('BINANCE_CREDENTIALS_PATH', '/Users/milfred/.openclaw/credentials/services/binance-credentials.json')
    with open(BINANCE_CREDENTIALS_PATH) as f:
        creds = json.load(f)
    
    bot = EnhancedTradingBot(creds['apiKey'], creds['secretKey'])
    
    # Start Telegram command handler in separate thread
    try:
        from gordon_commands import GordonCommandHandler
        token = bot.telegram_token
        if token:
            handler = GordonCommandHandler(token, bot)
            command_thread = threading.Thread(target=handler.run, daemon=True)
            command_thread.start()
            logger.info("✓ Gordon command handler started")
            # Send test message to confirm commands working
            try:
                handler.send_message(bot.telegram_chat_id, "🤖 Gordon is online! Type /help for commands.")
                logger.info("✓ Command handler test message sent")
            except Exception as e:
                logger.warning(f"⚠ Could not send test message: {e}")
        else:
            logger.warning("⚠ No Telegram token, command handler disabled")
    except Exception as e:
        logger.error(f"Failed to start command handler: {e}")
        import traceback
        logger.error(traceback.format_exc())
    
    bot.run()
