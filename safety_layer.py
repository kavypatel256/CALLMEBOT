"""
Safety Layer - Protects users from dangerous trades
Implements trade blocking logic and generates disclaimers
"""

from typing import Dict, Tuple, Optional


class SafetyLayer:
    """Evaluates trade safety and provides protective guidance"""
    
    STANDARD_DISCLAIMER = (
        "This analysis is for educational purposes only and does not constitute financial advice. "
        "Trading in stocks involves substantial risk of loss. Past performance does not guarantee "
        "future results. Always consult with a SEBI-registered financial advisor before making "
        "investment decisions. Only trade with capital you can afford to lose."
    )
    
    def should_block_trade(self, confidence: float, risk_level: str,
                          volatility: float, market_condition: str,
                          setup_quality: str) -> bool:
        """
        Determine if trade should be blocked for safety
        
        Args:
            confidence: Confidence score (0-100)
            risk_level: LOW/MEDIUM/HIGH
            volatility: Volatility score (0-100)
            market_condition: Market state
            setup_quality: Setup quality
        
        Returns:
            True if trade should be blocked
        """
        # Block very low confidence
        if confidence < 40:
            return True
        
        # Block high risk + low confidence combo
        if risk_level == "HIGH" and confidence < 65:
            return True
        
        # Block extreme volatility
        if volatility > 85:
            return True
        
        # Block choppy markets
        if market_condition == "CHOPPY":
            return True
        
        # Block weak setups
        if setup_quality == "WEAK":
            return True
        
        # Block high risk + volatile combination
        if risk_level == "HIGH" and volatility > 70:
            return True
        
        return False
    
    def generate_block_reason(self, confidence: float, risk_level: str,
                             volatility: float, market_condition: str,
                             setup_quality: str) -> Optional[str]:
        """
        Generate explanation for why trade is blocked
        
        Args:
            Same as should_block_trade
        
        Returns:
            Reason string or None if not blocked
        """
        if confidence < 40:
            return (f"Confidence too low ({confidence:.0f}%). "
                   f"Market signals are unclear. Wait for better setup.")
        
        if risk_level == "HIGH" and confidence < 65:
            return (f"High risk combined with moderate confidence ({confidence:.0f}%). "
                   f"This setup has unfavorable risk/reward. Better opportunities will come.")
        
        if volatility > 85:
            return (f"Extreme volatility detected ({volatility:.0f}%). "
                   f"Price swings are too unpredictable for safe trading. "
                   f"Wait for market to stabilize.")
        
        if market_condition == "CHOPPY":
            return ("Market is choppy with no clear direction. "
                   "Trading in these conditions often leads to losses. "
                   "Patience is your best strategy.")
        
        if setup_quality == "WEAK":
            return ("Trade setup quality is weak. "
                   "Multiple indicators are not aligned. "
                   "Wait for stronger confirmation signals.")
        
        if risk_level == "HIGH" and volatility > 70:
            return ("High risk environment with elevated volatility. "
                   "This combination significantly increases loss potential. "
                   "Skip this trade and preserve capital.")
        
        return None
    
    def assess_overall_safety(self, confidence: float, risk_level: str,
                             beginner_friendly: bool, setup_quality: str) -> str:
        """
        Generate overall safety status message
        
        Args:
            confidence: Confidence score
            risk_level: Risk assessment
            beginner_friendly: Is beginner safe
            setup_quality: Setup quality
        
        Returns:
            Safety status string
        """
        if risk_level == "HIGH" or not beginner_friendly:
            if confidence > 75:
                return ("ADVANCED TRADERS ONLY - High confidence but elevated risk. "
                       "Requires experience with risk management.")
            else:
                return ("CAUTION ADVISED - Elevated risk with moderate confidence. "
                       "Suitable only for experienced traders with strict stop losses.")
        
        elif risk_level == "MEDIUM":
            if beginner_friendly and confidence >= 70:
                return ("MODERATE SAFETY - Suitable for learning with small position sizes. "
                       "Follow stop loss strictly.")
            else:
                return ("PROCEED WITH CAUTION - Medium risk. "
                       "Use reduced position size and tight risk controls.")
        
        else:  # LOW risk
            if setup_quality in ["STRONG", "EXCELLENT"] and confidence >= 75:
                return ("BEGINNER FRIENDLY - Low risk, high confidence setup. "
                       "Good opportunity for learning with proper position sizing.")
            else:
                return ("RELATIVELY SAFE - Low risk environment. "
                       "Suitable for cautious entry with stop loss protection.")
    
    def create_safety_package(self, confidence: float, risk_level: str,
                             volatility: float, market_condition: str,
                             setup_quality: str, beginner_friendly: bool) -> Dict:
        """
        Create complete safety assessment package
        
        Returns:
            Dict with trade_allowed, block_reason, disclaimer, safety_status
        """
        blocked = self.should_block_trade(
            confidence, risk_level, volatility, market_condition, setup_quality
        )
        
        block_reason = None
        if blocked:
            block_reason = self.generate_block_reason(
                confidence, risk_level, volatility, market_condition, setup_quality
            )
        
        safety_status = self.assess_overall_safety(
            confidence, risk_level, beginner_friendly, setup_quality
        )
        
        return {
            'trade_allowed': not blocked,
            'block_trade_reason': block_reason,
            'disclaimer': self.STANDARD_DISCLAIMER,
            'beginner_safety_status': safety_status
        }
