"""
Natural Language Engine - Generates beginner-friendly explanations
Converts technical trading data into simple, calm, confidence-building English
"""

from typing import Dict, Optional


class NaturalLanguageEngine:
    """Generates natural language explanations for trading signals"""
    
    def generate_why_summary(self, action: str, trend: str, confidence: float,
                            regime: str, momentum: str) -> str:
        """
        Generate 1-2 sentence trade rationale in simple English
        
        Args:
            action: Trading action (BUY/SELL/WAIT)
            trend: Trend description
            confidence: Confidence score
            regime: Market regime
            momentum: Momentum state
        
        Returns:
            Simple explanation string
        """
        if action == "BUY":
            if "Bullish" in trend and confidence > 70:
                return f"The stock is in a strong upward trend with {confidence:.0f}% confidence. Multiple indicators suggest buying opportunity."
            elif "Bullish" in trend:
                return f"The stock shows upward movement but with moderate {confidence:.0f}% confidence. Entry could be considered with caution."
            else:
                return f"Mixed signals detected. The trend is not clearly bullish, so waiting is safer."
        
        elif action == "SELL":
            if "Bearish" in trend and confidence > 70:
                return f"The stock is in a downward trend with {confidence:.0f}% confidence. Selling or avoiding is recommended."
            elif "Bearish" in trend:
                return f"The stock shows downward pressure with {confidence:.0f}% confidence. Consider reducing position."
            else:
                return f"Mixed signals present. The market isn't clearly bearish, so waiting might be prudent."
        
        else:  # WAIT/HOLD
            if "Neutral" in trend:
                return f"The stock is moving sideways without clear direction. Better opportunities may emerge soon."
            else:
                return f"Conflicting signals detected. It's safer to wait for clearer market direction before trading."
    
    def generate_what_if_wrong(self, action: str, stop_loss: float,
                               worst_case_loss: str) -> str:
        """
        Explain exit strategy if trade goes wrong
        
        Args:
            action: Trading action
            stop_loss: Stop loss price
            worst_case_loss: Loss estimate string
        
        Returns:
            Explanation of what happens if wrong
        """
        if action in ["BUY", "SELL"]:
            return (f"If the price moves against you and hits ₹{stop_loss:.2f}, "
                   f"exit immediately. Your maximum loss will be {worst_case_loss}. "
                   f"This protects your capital from larger losses.")
        else:
            return ("Since this is not a recommended trade, you avoid any loss by not entering. "
                   "Patience protects your capital.")
    
    def generate_patience_guidance(self, action: str, holding_period: str,
                                   confidence: float) -> str:
        """
        Advise when to skip the trade
        
        Args:
            action: Trading action
            holding_period: Expected holding time
            confidence: Confidence score
        
        Returns:
            Patience advice string
        """
        if action == "WAIT" or action == "DO NOT TRADE":
            return "Skip this trade entirely. Wait for a clearer setup with higher confidence."
        
        if confidence < 60:
            return ("This trade has moderate confidence. If price doesn't move in your favor "
                   "within the first 2 hours, consider exiting to preserve capital.")
        
        if "SCALP" in holding_period or "INTRADAY" in holding_period:
            return ("This is a short-term trade. If price doesn't move within 30-60 minutes, "
                   "the setup may have failed. Consider exiting.")
        elif "SWING" in holding_period:
            return ("This is a swing trade. Give it 1-2 days to develop. "
                   "If no movement, reassess or exit.")
        else:
            return ("This is a position trade. Allow several days for the trade to develop. "
                   "Check daily but avoid impulsive exits.")
    
    def generate_emotional_safety(self, risk_level: str, beginner_friendly: bool,
                                  confidence: float) -> str:
        """
        Generate emotionally supportive safety message
        
        Args:
            risk_level: LOW/MEDIUM/HIGH
            beginner_friendly: Is it beginner safe
            confidence: Confidence score
        
        Returns:
            Calm, supportive safety message
        """
        if risk_level == "HIGH":
            return ("⚠️ This is a high-risk setup. If you're a beginner, it's best to skip this trade. "
                   "If experienced, use reduced position size (max 0.5% of capital).")
        
        elif risk_level == "MEDIUM":
            if beginner_friendly:
                return ("This is a medium-risk setup suitable for learning. If you're a beginner, "
                       "use small position size (max 1% of capital) to manage risk while gaining experience.")
            else:
                return ("This is a medium-risk setup. Beginners should reduce position size or wait for "
                       "better opportunities. Intermediate traders can proceed with 1-2% of capital.")
        
        else:  # LOW risk
            if confidence > 75:
                return ("✅ This is a low-risk, high-confidence setup. Good opportunity for beginners "
                       "to enter with proper position sizing (1-2% of capital).")
            else:
                return ("This is a relatively low-risk setup. Suitable for beginners with 1% position size. "
                       "Always use the stop loss to protect your capital.")
    
    def generate_full_narrative(self, action: str, trend: str, confidence: float,
                               regime: str, momentum: str, stop_loss: float,
                               worst_case_loss: str, holding_period: str,
                               risk_level: str, beginner_friendly: bool) -> Dict[str, str]:
        """
        Generate complete natural language package
        
        Returns:
            Dict with all narrative components
        """
        return {
            'why_this_trade_summary': self.generate_why_summary(
                action, trend, confidence, regime, momentum
            ),
            'what_if_wrong_message': self.generate_what_if_wrong(
                action, stop_loss, worst_case_loss
            ),
            'patience_guidance': self.generate_patience_guidance(
                action, holding_period, confidence
            ),
            'emotional_safety_message': self.generate_emotional_safety(
                risk_level, beginner_friendly, confidence
            )
        }
