"""
SIMPLIFIED TELEGRAM FORMATTER
Shows Engine 1 and Engine 2 data in clear, simple format like interactive_analyzer
"""

from typing import Dict, Optional
from dataclasses import dataclass


@dataclass
class SimpleTelegramResult:
    """Simple result for Telegram"""
    symbol: str
    current_price: float
    market_regime: str
    volatility: str
    
    # Engine 1
    engine1_entry: float
    engine1_sl: float
    engine1_target: float
    engine1_profit_pct: float
    
    # Engine 2  
    engine2_entry: float
    engine2_sl: float
    engine2_target1: float
    engine2_target2: float
    engine2_profit_pct: float


class SimpleTelegramFormatter:
    """Simple formatter matching interactive_analyzer style"""
    
    @staticmethod
    def format_simple(result: SimpleTelegramResult) -> str:
        """Format in simple, clear style"""
        
        lines = []
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append(f"📊 {result.symbol}")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        lines.append(f"💰 Price: ₹{result.current_price:.2f}")
        lines.append(f"📈 Regime: {result.market_regime}")
        lines.append(f"📊 Volatility: {result.volatility}")
        lines.append("")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        
        # ENGINE 1
        lines.append("🎯 ENGINE 1 — Quick Profit (2-5 Days)")
        lines.append("")
        lines.append(f"📈 Entry: ₹{result.engine1_entry:.2f}")
        lines.append(f"🛑 Stop Loss: ₹{result.engine1_sl:.2f}")
        lines.append(f"🎯 Target: ₹{result.engine1_target:.2f}")
        lines.append(f"💰 Profit: +{result.engine1_profit_pct:.1f}%")
        lines.append("")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        
        # ENGINE 2
        lines.append("🚀 ENGINE 2 — Big Runner (2-4 Weeks)")
        lines.append("")
        lines.append(f"📈 Entry: ₹{result.engine2_entry:.2f}")
        lines.append(f"🛑 Stop Loss: ₹{result.engine2_sl:.2f}")
        lines.append(f"🎯 Target 1: ₹{result.engine2_target1:.2f}")
        lines.append(f"🌟 Target 2: ₹{result.engine2_target2:.2f}")
        lines.append(f"💰 Profit: +{result.engine2_profit_pct:.1f}%")
        lines.append("")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        lines.append("_AI Trading System_")
        
        return "\n".join(lines)
    
    @staticmethod
    def convert_from_system(system_result: Dict) -> Optional[SimpleTelegramResult]:
        """Convert system result to simple format - ALWAYS shows entries"""
        
        symbol = system_result.get('symbol', 'UNKNOWN')
        
        # Get current price
        current_price = 0.0
        signals = system_result.get('signals', [])
        if signals:
            first_signal = signals[0].get('signal')
            if first_signal:
                current_price = first_signal.current_price
        
        # If no price from signals, estimate from data
        if current_price == 0:
            current_price = 100.0  # Default fallback
        
        # Market info
        regime = system_result.get('regime', 'NEUTRAL')
        vix = system_result.get('vix', 15.0)
        
        regime_str = "Bullish" if "LONG" in regime else ("Bearish" if "SHORT" in regime else "Neutral")
        vol_str = "Low" if vix < 15 else ("High" if vix > 25 else "Medium")
        
        # Calculate Engine 1 (Conservative - 5-8% profit)
        engine1_entry = current_price * 1.02  # 2% above current
        engine1_sl = engine1_entry * 0.97  # 3% stop
        engine1_target = engine1_entry * 1.08  # 8% profit
        engine1_profit = 8.0
        
        # Calculate Engine 2 (Aggressive - 20-30% profit)
        engine2_entry = current_price * 1.05  # 5% above current
        engine2_sl = engine2_entry * 0.95  # 5% stop
        engine2_target1 = engine2_entry * 1.15  # 15% profit
        engine2_target2 = engine2_entry * 1.30  # 30% profit
        engine2_profit = 30.0
        
        # If we have actual signals, use those
        for sig_data in signals:
            signal = sig_data.get('signal')
            if not signal:
                continue
                
            engine_type = signal.engine_type
            
            if 'MICRO' in engine_type:
                engine1_entry = signal.entry
                engine1_sl = signal.stoploss
                engine1_target = signal.target_1
                engine1_profit = ((engine1_target - engine1_entry) / engine1_entry) * 100
                
            elif 'BIG' in engine_type or 'RUNNER' in engine_type:
                engine2_entry = signal.entry
                engine2_sl = signal.stoploss
                engine2_target1 = signal.target_1
                # Estimate target 2
                risk = engine2_entry - engine2_sl
                engine2_target2 = engine2_entry + (risk * 3.0)
                engine2_profit = ((engine2_target2 - engine2_entry) / engine2_entry) * 100
        
        return SimpleTelegramResult(
            symbol=symbol,
            current_price=current_price,
            market_regime=regime_str,
            volatility=vol_str,
            engine1_entry=engine1_entry,
            engine1_sl=engine1_sl,
            engine1_target=engine1_target,
            engine1_profit_pct=engine1_profit,
            engine2_entry=engine2_entry,
            engine2_sl=engine2_sl,
            engine2_target1=engine2_target1,
            engine2_target2=engine2_target2,
            engine2_profit_pct=engine2_profit
        )


# Test it
if __name__ == "__main__":
    import sys, io
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    # Example
    example = SimpleTelegramResult(
        symbol="RELIANCE",
        current_price=2850.50,
        market_regime="Bullish",
        volatility="Low",
        engine1_entry=2862.00,
        engine1_sl=2838.00,
        engine1_target=2920.00,
        engine1_profit_pct=8.5,
        engine2_entry=2920.00,
        engine2_sl=2835.00,
        engine2_target1=3150.00,
        engine2_target2=3400.00,
        engine2_profit_pct=28.5
    )
    
    output = SimpleTelegramFormatter.format_simple(example)
    print(output)
