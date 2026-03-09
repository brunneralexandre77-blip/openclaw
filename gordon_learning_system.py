"""
Gordon's Learning System - Pattern Recognition & Improvement
Gordon learns from every trade and improves his strategy over time
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)

class GordonMemory:
    """
    Gordon's memory system - stores every trade and learns from patterns
    """
    
    def __init__(self, memory_dir: str = "/Users/milfred/.openclaw/workspace/gordon_memory"):
        self.memory_dir = memory_dir
        os.makedirs(memory_dir, exist_ok=True)
        self.trade_history = []
        self.patterns = {}
        self.lessons_learned = []
        
        # Load existing memory
        self._load_memory()
    
    def _load_memory(self):
        """Load all past trades from memory directory"""
        if not os.path.exists(self.memory_dir):
            return
        
        for filename in os.listdir(self.memory_dir):
            if filename.endswith('.json') and filename.startswith('trade_'):
                filepath = os.path.join(self.memory_dir, filename)
                try:
                    with open(filepath, 'r') as f:
                        trade = json.load(f)
                        self.trade_history.append(trade)
                except Exception as e:
                    logger.error(f"Error loading trade memory: {e}")
        
        logger.info(f"📚 Gordon loaded {len(self.trade_history)} trades from memory")
        self._analyze_patterns()
    
    def record_trade(self, trade_data: Dict):
        """
        Record a complete trade with analysis
        This is called every time a trade closes
        """
        # Generate trade ID
        trade_id = f"gordon_trade_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        trade_data['trade_id'] = trade_id
        trade_data['status'] = 'RECORDED'
        
        # Auto-analyze the trade
        analysis = self._analyze_trade(trade_data)
        trade_data['auto_analysis'] = analysis
        
        # Detect patterns
        patterns = self._detect_patterns(trade_data)
        trade_data['detected_patterns'] = patterns
        
        # Save to file
        filepath = os.path.join(self.memory_dir, f"{trade_id}.json")
        with open(filepath, 'w') as f:
            json.dump(trade_data, f, indent=2)
        
        # Add to memory
        self.trade_history.append(trade_data)
        
        logger.info(f"📝 Gordon recorded trade {trade_id} to memory")
        logger.info(f"   Analysis: {analysis['summary']}")
        
        return trade_id
    
    def _analyze_trade(self, trade: Dict) -> Dict:
        """
        Auto-analyze a trade to extract lessons
        """
        analysis = {
            'summary': '',
            'mistakes': [],
            'what_worked': [],
            'improvements': []
        }
        
        pnl = trade.get('realized_pnl', 0)
        
        if pnl < 0:
            # Losing trade - analyze why
            analysis['summary'] = f"LOSS: ${abs(pnl):.2f} - Analyzing mistakes..."
            
            # Check market conditions
            mc = trade.get('market_conditions', {})
            
            # Mistake 1: Counter-trend in strong trend
            if mc.get('trend_4h') == 'BULLISH' and trade.get('side') == 'SHORT':
                analysis['mistakes'].append("Shorted in bullish trend - fighting the market")
                analysis['improvements'].append("Avoid counter-trend shorts when 4H is bullish")
            
            # Mistake 2: False breakdown
            sa = trade.get('signal_analysis', {})
            if sa.get('signal_failed_reason') == 'FALSE_BREAKDOWN':
                analysis['mistakes'].append("Fell for false breakdown - no confirmation")
                analysis['improvements'].append("Wait for 2-3 candle confirmation below support")
            
            # Mistake 3: Low liquidity time
            hour = int(mc.get('time_of_day', '00:00').split(':')[0])
            if 0 <= hour <= 2:
                analysis['mistakes'].append(f"Traded at {mc.get('time_of_day')} - low liquidity period")
                analysis['improvements'].append("Avoid entries between 00:00-02:00 UTC")
            
        else:
            # Winning trade - analyze what worked
            analysis['summary'] = f"WIN: ${pnl:.2f} - Analyzing success..."
            analysis['what_worked'].append("Signal aligned with trend")
            analysis['what_worked'].append("Entry timing was optimal")
        
        return analysis
    
    def _detect_patterns(self, trade: Dict) -> List[Dict]:
        """
        Detect patterns in this trade vs history
        """
        patterns = []
        
        # Pattern 1: False breakdown at night
        mc = trade.get('market_conditions', {})
        sa = trade.get('signal_analysis', {})
        hour = int(mc.get('time_of_day', '00:00').split(':')[0])
        
        if sa.get('signal_failed_reason') == 'FALSE_BREAKDOWN' and 0 <= hour <= 2:
            patterns.append({
                'name': 'FALSE_BREAKDOWN_NIGHT',
                'description': 'False breakdown during low liquidity night hours',
                'frequency': self._count_similar_pattern('FALSE_BREAKDOWN_NIGHT'),
                'success_rate': self._get_pattern_success_rate('FALSE_BREAKDOWN_NIGHT'),
                'recommendation': 'AVOID - This pattern loses money'
            })
        
        # Pattern 2: Counter-trend in strong trend
        if mc.get('trend_4h') == 'BULLISH' and trade.get('side') == 'SHORT':
            patterns.append({
                'name': 'COUNTER_TREND_BULL',
                'description': 'Shorting in strong bullish trend',
                'frequency': self._count_similar_pattern('COUNTER_TREND_BULL'),
                'success_rate': self._get_pattern_success_rate('COUNTER_TREND_BULL'),
                'recommendation': 'AVOID - Trade with trend, not against it'
            })
        
        return patterns
    
    def _count_similar_pattern(self, pattern_name: str) -> int:
        """Count how many times this pattern appeared"""
        count = 0
        for trade in self.trade_history:
            patterns = trade.get('detected_patterns', [])
            for p in patterns:
                if p.get('name') == pattern_name:
                    count += 1
        return count
    
    def _get_pattern_success_rate(self, pattern_name: str) -> float:
        """Calculate success rate for a pattern"""
        total = 0
        wins = 0
        
        for trade in self.trade_history:
            patterns = trade.get('detected_patterns', [])
            for p in patterns:
                if p.get('name') == pattern_name:
                    total += 1
                    if trade.get('realized_pnl', 0) > 0:
                        wins += 1
        
        if total == 0:
            return 0.0
        return (wins / total) * 100
    
    def should_take_trade(self, signal: str, market_conditions: Dict) -> tuple:
        """
        Check if Gordon should take a trade based on learned patterns
        Returns: (should_trade: bool, reason: str, confidence: float)
        """
        warnings = []
        confidence = 100.0
        
        # Check 1: Pattern recognition
        for trade in self.trade_history[-20:]:  # Look at last 20 trades
            mc = trade.get('market_conditions', {})
            
            # Similar time of day?
            if mc.get('time_of_day', '')[:2] == market_conditions.get('time_of_day', '')[:2]:
                if trade.get('realized_pnl', 0) < -50:  # Similar time, big loss
                    warnings.append(f"Lost ${abs(trade['realized_pnl']):.0f} at similar time before")
                    confidence -= 20
            
            # Similar pattern?
            if trade.get('signal_analysis', {}).get('signal_failed_reason') == 'FALSE_BREAKDOWN':
                if signal == trade.get('side'):  # Same direction
                    warnings.append("False breakdown pattern detected before with this signal")
                    confidence -= 30
        
        # Check 2: Time of day
        hour = int(market_conditions.get('time_of_day', '12:00').split(':')[0])
        if 0 <= hour <= 2:
            # Check if we've lost money at this time before
            night_losses = [t for t in self.trade_history 
                           if int(t.get('market_conditions', {}).get('time_of_day', '12:00').split(':')[0]) in range(0, 3)
                           and t.get('realized_pnl', 0) < 0]
            if len(night_losses) >= 2:
                warnings.append(f"Lost money {len(night_losses)} times trading at night")
                confidence -= 25
        
        # Check 3: Trend alignment
        trend_4h = market_conditions.get('trend_4h', 'NEUTRAL')
        if signal == 'SHORT' and trend_4h == 'BULLISH':
            counter_trend_losses = [t for t in self.trade_history
                                   if t.get('side') == 'SHORT'
                                   and t.get('market_conditions', {}).get('trend_4h') == 'BULLISH'
                                   and t.get('realized_pnl', 0) < 0]
            if len(counter_trend_losses) >= 2:
                warnings.append(f"Lost ${sum(abs(t['realized_pnl']) for t in counter_trend_losses):.0f} counter-trend shorting")
                confidence -= 35
        
        # Decision
        if confidence < 50:
            return False, f"LOW CONFIDENCE ({confidence:.0f}%): " + "; ".join(warnings), confidence
        elif warnings:
            return True, f"CAUTION ({confidence:.0f}%): " + "; ".join(warnings), confidence
        else:
            return True, f"PROCEED ({confidence:.0f}%): No red flags from history", confidence
    
    def get_improvement_suggestions(self) -> List[str]:
        """
        Get list of improvements based on all trades
        """
        suggestions = []
        
        # Analyze all losing trades
        losses = [t for t in self.trade_history if t.get('realized_pnl', 0) < 0]
        
        if not losses:
            return ["No losses yet - keep trading to build data"]
        
        # Find common mistakes
        mistake_counts = {}
        for trade in losses:
            analysis = trade.get('auto_analysis', {})
            for mistake in analysis.get('mistakes', []):
                mistake_counts[mistake] = mistake_counts.get(mistake, 0) + 1
        
        # Sort by frequency
        sorted_mistakes = sorted(mistake_counts.items(), key=lambda x: x[1], reverse=True)
        
        for mistake, count in sorted_mistakes[:5]:
            suggestions.append(f"Fix: {mistake} (happened {count} times)")
        
        # Pattern-based suggestions
        false_breakdowns = len([t for t in losses 
                               if t.get('signal_analysis', {}).get('signal_failed_reason') == 'FALSE_BREAKDOWN'])
        if false_breakdowns >= 2:
            suggestions.append(f"CRITICAL: {false_breakdowns} false breakdowns - Add confirmation delay")
        
        night_losses = len([t for t in losses
                          if int(t.get('market_conditions', {}).get('time_of_day', '12:00').split(':')[0]) in range(0, 3)])
        if night_losses >= 2:
            suggestions.append(f"CRITICAL: {night_losses} night trading losses - Avoid 00:00-02:00 UTC")
        
        return suggestions
    
    def generate_lesson_summary(self) -> str:
        """
        Generate a summary of what Gordon has learned
        """
        if not self.trade_history:
            return "Gordon has no trade history yet."
        
        total_trades = len(self.trade_history)
        wins = len([t for t in self.trade_history if t.get('realized_pnl', 0) > 0])
        losses = total_trades - wins
        win_rate = (wins / total_trades) * 100 if total_trades > 0 else 0
        
        total_pnl = sum(t.get('realized_pnl', 0) for t in self.trade_history)
        
        summary = f"📚 GORDON'S LEARNING SUMMARY\n"
        summary += f"=" * 50 + "\n\n"
        summary += f"Total Trades: {total_trades}\n"
        summary += f"Wins: {wins} | Losses: {losses}\n"
        summary += f"Win Rate: {win_rate:.1f}%\n"
        summary += f"Total P&L: ${total_pnl:+.2f}\n\n"
        
        # Top mistakes
        suggestions = self.get_improvement_suggestions()
        if suggestions:
            summary += "🎯 TOP IMPROVEMENTS NEEDED:\n"
            for i, suggestion in enumerate(suggestions[:5], 1):
                summary += f"{i}. {suggestion}\n"
        
        return summary


# Integration with EnhancedTradingBot
def integrate_learning_system(bot):
    """
    Add learning system to Gordon
    """
    bot.memory = GordonMemory()
    
    # Wrap the execute_entry method to check memory first
    original_execute = bot.execute_entry
    
    def smart_execute(symbol, signal, metadata):
        # Check if we should take this trade
        market_conditions = {
            'time_of_day': datetime.now().strftime('%H:%M'),
            'trend_1h': metadata.get('trend_1h', 'unknown'),
            'trend_4h': metadata.get('trend_4h', 'unknown'),
            'price': metadata.get('price', 0)
        }
        
        should_trade, reason, confidence = bot.memory.should_take_trade(signal, market_conditions)
        
        logger.info(f"🧠 Gordon's Analysis: {reason}")
        
        if not should_trade:
            logger.warning(f"🚫 Gordon SKIP TRADE: {reason}")
            return None
        
        # Proceed with trade
        result = original_execute(symbol, signal, metadata)
        
        # Record the trade when it closes (this would need to be hooked into close_position)
        
        return result
    
    bot.execute_entry = smart_execute
    
    # Hook into close_position to record trades
    original_close = bot.close_position
    
    def smart_close(symbol):
        # Get position before closing
        position = bot.get_position(symbol)
        
        # Close it
        result = original_close(symbol)
        
        # Record to memory
        if position:
            trade_record = {
                'timestamp': datetime.now().isoformat(),
                'symbol': symbol,
                'side': position['side'],
                'entry_price': position['entry_price'],
                'exit_price': None,  # Would need to get from order
                'position_size_btc': abs(position['amount']),
                'realized_pnl': position['unrealized_profit'],  # Approximate
                'market_conditions': {
                    'time_of_day': datetime.now().strftime('%H:%M')
                }
            }
            bot.memory.record_trade(trade_record)
        
        return result
    
    bot.close_position = smart_close
    
    logger.info("✅ Gordon's learning system integrated")


if __name__ == "__main__":
    # Test the memory system
    memory = GordonMemory()
    
    print(memory.generate_lesson_summary())
    
    # Test should_take_trade
    test_conditions = {
        'time_of_day': '00:15',
        'trend_1h': 'BEARISH',
        'trend_4h': 'BULLISH',
        'price': 64000
    }
    
    result = memory.should_take_trade('SHORT', test_conditions)
    print(f"\n🧠 Should take short at 00:15? {result}")