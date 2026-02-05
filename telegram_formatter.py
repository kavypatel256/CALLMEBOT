"""
TELEGRAM FORMATTER
Custom formatter for Telegram bot output with rich emoji formatting

Formats analysis results to match user's desired output:
- Market regime and volatility indicators
- Two engine display (Quick Profit & Big Runner)
- Probabilities and trade status
- Next likely trigger

Author: AI Trading System
Version: 1.0
"""

from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class TelegramAnalysisResult:
    """Structured result for Telegram formatting"""
    symbol: str
    current_price: float
    market_regime: str  # "Bullish", "Neutral", "Bearish"
    volatility: str  # "Low", "Medium", "High"
    vix: float
    
    # Engine 1 - Quick Profit
    engine1_status: str  # "Waiting", "Active", "No Setup"
    engine1_entry: Optional[float] = None
    engine1_sl: Optional[float] = None
    engine1_target: Optional[float] = None
    engine1_probability: Optional[float] = None
    engine1_reason: Optional[str] = None
    
    # Engine 2 - Big Runner
    engine2_status: str = "Waiting"
    engine2_entry: Optional[float] = None
    engine2_sl: Optional[float] = None
    engine2_target1: Optional[float] = None
    engine2_target2: Optional[float] = None
    engine2_probability: Optional[float] = None
    engine2_reason: Optional[str] = None
    
    # Overall
    has_any_trade: bool = False
    next_trigger: Optional[str] = None  # "Engine 1", "Engine 2", None


class TelegramFormatter:
    """
    Formats trading analysis for Telegram with rich emojis
    """
    
    @staticmethod
    def format_analysis(result: TelegramAnalysisResult) -> str:
        """
        Format complete analysis for Telegram
        
        Args:
            result: Analysis result data
        
        Returns:
            Formatted Telegram message with emojis
        """
        lines = []
        
        # Header
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append(f"📊 **ANALYZING: {result.symbol}**")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        
        # Market context
        regime_emoji = TelegramFormatter._get_regime_emoji(result.market_regime)
        volatility_emoji = TelegramFormatter._get_volatility_emoji(result.volatility)
        
        lines.append(f"{regime_emoji} **Market Regime:** {result.market_regime}")
        lines.append(f"{volatility_emoji} **Volatility:** {result.volatility} (VIX: {result.vix:.1f})")
        lines.append("")
        
        # Current price
        lines.append(f"💰 **Current Price:** ₹{result.current_price:.2f}")
        
        # Trade status
        if result.has_any_trade:
            lines.append(f"✅ **Trade Status:** Active Setups Found")
        else:
            lines.append(f"❌ **Trade Status:** No Trade Yet")
        
        lines.append("")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        
        # Engine 1 - Quick Profit
        lines.append("🧠 **ENGINE 1 — Quick Profit (2–5 Days)**")
        lines.append("")
        
        status_emoji = TelegramFormatter._get_status_emoji(result.engine1_status)
        lines.append(f"{status_emoji} **Status:** {result.engine1_status}")
        
        if result.engine1_entry:
            lines.append(f"📈 **Entry:** ₹{result.engine1_entry:.2f}")
            lines.append(f"🛑 **SL:** ₹{result.engine1_sl:.2f}")
            lines.append(f"🎯 **Target:** ₹{result.engine1_target:.2f}")
            lines.append(f"🤖 **Probability (If Triggered):** {result.engine1_probability:.0f}%")
            lines.append(f"💡 **Reason:** {result.engine1_reason}")
        else:
            lines.append("⏸️ No setup detected")
        
        lines.append("")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        lines.append("")
        
        # Engine 2 - Big Runner
        lines.append("🚀 **ENGINE 2 — Big Runner (2–4 Weeks)**")
        lines.append("")
        
        status_emoji = TelegramFormatter._get_status_emoji(result.engine2_status)
        lines.append(f"{status_emoji} **Status:** {result.engine2_status}")
        
        if result.engine2_entry:
            lines.append(f"📈 **Entry:** ₹{result.engine2_entry:.2f}")
            lines.append(f"🛑 **SL:** ₹{result.engine2_sl:.2f}")
            lines.append(f"🎯 **Target 1:** ₹{result.engine2_target1:.2f}")
            lines.append(f"🌟 **Target 2:** ₹{result.engine2_target2:.2f}")
            lines.append(f"🤖 **Probability (If Triggered):** {result.engine2_probability:.0f}%")
            lines.append(f"💡 **Reason:** {result.engine2_reason}")
        else:
            lines.append("⏸️ No setup detected")
        
        lines.append("")
        lines.append("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
        
        # Next trigger
        if result.next_trigger:
            lines.append("")
            lines.append(f"⏳ **Next Likely Trigger:** {result.next_trigger}")
        
        lines.append("")
        lines.append("_Powered by AI Trading System_ ⚡")
        
        return "\n".join(lines)
    
    @staticmethod
    def _get_regime_emoji(regime: str) -> str:
        """Get emoji for market regime"""
        regime_lower = regime.lower()
        if 'bull' in regime_lower or 'long' in regime_lower:
            return "📈"
        elif 'bear' in regime_lower or 'short' in regime_lower:
            return "📉"
        else:
            return "⚖️"
    
    @staticmethod
    def _get_volatility_emoji(volatility: str) -> str:
        """Get emoji for volatility level"""
        volatility_lower = volatility.lower()
        if 'low' in volatility_lower:
            return "🟢"
        elif 'high' in volatility_lower:
            return "🔴"
        else:
            return "🟡"
    
    @staticmethod
    def _get_status_emoji(status: str) -> str:
        """Get emoji for setup status"""
        status_lower = status.lower()
        if 'active' in status_lower:
            return "✅"
        elif 'waiting' in status_lower:
            return "⏳"
        else:
            return "⏸️"
    
    @staticmethod
    def convert_system_result(system_result: Dict) -> Optional[TelegramAnalysisResult]:
        """
        Convert AI trading system result to Telegram format
        
        Args:
            system_result: Raw result from TradingSystemOrchestrator.analyze_stock()
        
        Returns:
            TelegramAnalysisResult or None if error
        """
        if system_result.get('status') not in ['SUCCESS', 'NO_TRADE', 'NOT_ELIGIBLE']:
            return None
        
        symbol = system_result.get('symbol', 'UNKNOWN')
        
        # Get current price (from signals or default)
        current_price = 0.0
        if system_result.get('signals'):
            first_signal = system_result['signals'][0]
            current_price = first_signal.get('current_price', 0.0)
        
        # Market regime
        regime_raw = system_result.get('regime', 'NEUTRAL')
        market_regime = TelegramFormatter._format_regime(regime_raw)
        
        # Volatility from VIX
        vix = system_result.get('vix', 15.0)
        volatility = TelegramFormatter._vix_to_volatility(vix)
        
        # Initialize engine statuses
        engine1_status = "No Setup"
        engine1_entry = None
        engine1_sl = None
        engine1_target = None
        engine1_probability = None
        engine1_reason = None
        
        engine2_status = "No Setup"
        engine2_entry = None
        engine2_sl = None
        engine2_target1 = None
        engine2_target2 = None
        engine2_probability = None
        engine2_reason = None
        
        has_any_trade = False
        
        # Process signals
        signals = system_result.get('signals', [])
        for signal_data in signals:
            signal = signal_data.get('signal')
            if not signal:
                continue
            
            engine_type = signal.engine_type
            
            if 'MICRO' in engine_type:
                # Engine 1
                engine1_status = "Waiting"
                engine1_entry = signal.entry
                engine1_sl = signal.stoploss
                engine1_target = signal.target_1
                engine1_probability = signal.ai_probability
                engine1_reason = f"{signal.setup_type} + {signal.trend_strength.lower()} trend"
                has_any_trade = True
                
            elif 'BIG' in engine_type or 'RUNNER' in engine_type:
                # Engine 2
                engine2_status = "Waiting"
                engine2_entry = signal.entry
                engine2_sl = signal.stoploss
                engine2_target1 = signal.target_1
                # Estimate target 2 (2x risk from entry)
                risk = engine2_entry - engine2_sl
                engine2_target2 = engine2_entry + (risk * 3.0)  # Conservative 3R for T2
                engine2_probability = signal.ai_probability
                engine2_reason = f"{signal.setup_type} + volume confirmation"
                has_any_trade = True
        
        # Determine next trigger
        next_trigger = None
        if engine1_entry and engine2_entry:
            # Compare distance to current price
            if current_price > 0:
                dist1 = abs(engine1_entry - current_price) / current_price
                dist2 = abs(engine2_entry - current_price) / current_price
                next_trigger = "Engine 1" if dist1 < dist2 else "Engine 2"
            else:
                next_trigger = "Engine 1"  # Default to Engine 1
        elif engine1_entry:
            next_trigger = "Engine 1"
        elif engine2_entry:
            next_trigger = "Engine 2"
        
        return TelegramAnalysisResult(
            symbol=symbol,
            current_price=current_price,
            market_regime=market_regime,
            volatility=volatility,
            vix=vix,
            engine1_status=engine1_status,
            engine1_entry=engine1_entry,
            engine1_sl=engine1_sl,
            engine1_target=engine1_target,
            engine1_probability=engine1_probability,
            engine1_reason=engine1_reason,
            engine2_status=engine2_status,
            engine2_entry=engine2_entry,
            engine2_sl=engine2_sl,
            engine2_target1=engine2_target1,
            engine2_target2=engine2_target2,
            engine2_probability=engine2_probability,
            engine2_reason=engine2_reason,
            has_any_trade=has_any_trade,
            next_trigger=next_trigger
        )
    
    @staticmethod
    def _format_regime(regime_raw: str) -> str:
        """Format regime string"""
        if 'LONG' in regime_raw.upper():
            return "Bullish"
        elif 'SHORT' in regime_raw.upper():
            return "Bearish"
        else:
            return "Neutral"
    
    @staticmethod
    def _vix_to_volatility(vix: float) -> str:
        """Convert VIX to volatility level"""
        if vix < 15:
            return "Low"
        elif vix < 25:
            return "Medium"
        else:
            return "High"


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

if __name__ == "__main__":
    print("Telegram Formatter - v1.0")
    print("=" * 70)
    
    # Example result
    example = TelegramAnalysisResult(
        symbol="RELIANCE",
        current_price=1437.10,
        market_regime="Neutral",
        volatility="Low",
        vix=13.5,
        engine1_status="Waiting",
        engine1_entry=1449.24,
        engine1_sl=1427.51,
        engine1_target=1466.64,
        engine1_probability=72,
        engine1_reason="EMA200 reclaim + RSI stabilization",
        engine2_status="Waiting",
        engine2_entry=1500.28,
        engine2_sl=1425.27,
        engine2_target1=1725.32,
        engine2_target2=2025.38,
        engine2_probability=68,
        engine2_reason="EMA crossover + structural breakout",
        has_any_trade=True,
        next_trigger="Engine 1"
    )
    
    output = TelegramFormatter.format_analysis(example)
    print("\n📱 TELEGRAM OUTPUT:")
    print(output)
