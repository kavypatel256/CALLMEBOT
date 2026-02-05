"""
Human Psychology Layer - Translates technical signals to beginner-friendly outputs
Maps trading signals to clear actions, risk levels, and emotional safety metrics
"""

from typing import Dict, Tuple
from enum import Enum


class ClearAction(Enum):
    """Clear trading action for users"""
    BUY = "BUY"
    SELL = "SELL"
    WAIT = "WAIT"
    DO_NOT_TRADE = "DO NOT TRADE"


class RiskLevel(Enum):
    """Risk assessment levels"""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class SetupQuality(Enum):
    """Trade setup quality ratings"""
    WEAK = "WEAK"
    FAIR = "FAIR"
    STRONG = "STRONG"
    EXCELLENT = "EXCELLENT"


class HoldingPeriod(Enum):
    """Trading timeframe categories"""
    SCALP = "SCALP"
    INTRADAY = "INTRADAY"
    SWING = "SWING"
    POSITION = "POSITION"


class HumanPsychologyLayer:
    """Transforms technical trading signals into human-centered outputs"""
    
    def __init__(self, default_capital: float = 10000.0):
        """
        Initialize human psychology layer
        
        Args:
            default_capital: Default capital in rupees for loss calculations
        """
        self.default_capital = default_capital
    
    def determine_clear_action(self, action: str, confidence: float, 
                               risk_level: str) -> ClearAction:
        """
        Map technical action to clear user action
        
        Args:
            action: Technical action (BUY/SELL/HOLD)
            confidence: Confidence score (0-100)
            risk_level: Risk assessment (LOW/MEDIUM/HIGH)
        
        Returns:
            Clear action enum
        """
        if action == "HOLD" or confidence < 40:
            return ClearAction.WAIT
        
        if risk_level == "HIGH" or confidence < 55:
            return ClearAction.DO_NOT_TRADE
        
        if action == "BUY":
            return ClearAction.BUY
        elif action == "SELL":
            return ClearAction.SELL
        else:
            return ClearAction.WAIT
    
    def calculate_risk_level(self, confidence: float, volatility_score: float,
                            quality: str) -> RiskLevel:
        """
        Calculate overall risk level
        
        Args:
            confidence: Confidence score (0-100)
            volatility_score: Market volatility (0-100)
            quality: Trade quality (Excellent/Good/Fair/Poor)
        
        Returns:
            Risk level enum
        """
        risk_score = 0
        
        # Lower confidence = higher risk
        if confidence < 50:
            risk_score += 40
        elif confidence < 70:
            risk_score += 20
        else:
            risk_score += 0
        
        # Higher volatility = higher risk
        if volatility_score > 70:
            risk_score += 30
        elif volatility_score > 40:
            risk_score += 15
        
        # Quality assessment
        if quality in ["Poor", "Fair"]:
            risk_score += 30
        elif quality == "Good":
            risk_score += 10
        
        if risk_score >= 60:
            return RiskLevel.HIGH
        elif risk_score >= 30:
            return RiskLevel.MEDIUM
        else:
            return RiskLevel.LOW
    
    def assess_setup_quality(self, confidence: float, trend_strength: float,
                            mtf_alignment: float) -> SetupQuality:
        """
        Assess overall trade setup quality
        
        Args:
            confidence: Overall confidence (0-100)
            trend_strength: Trend strength score (0-100)
            mtf_alignment: Multi-timeframe alignment score (0-100)
        
        Returns:
            Setup quality enum
        """
        combined_score = (confidence * 0.4 + trend_strength * 0.3 + 
                         mtf_alignment * 0.3)
        
        if combined_score >= 80:
            return SetupQuality.EXCELLENT
        elif combined_score >= 65:
            return SetupQuality.STRONG
        elif combined_score >= 50:
            return SetupQuality.FAIR
        else:
            return SetupQuality.WEAK
    
    def is_beginner_friendly(self, risk_level: RiskLevel, confidence: float,
                            volatility: float) -> bool:
        """
        Determine if trade is suitable for beginners
        
        Args:
            risk_level: Calculated risk level
            confidence: Confidence score (0-100)
            volatility: Volatility score (0-100)
        
        Returns:
            True if beginner-friendly
        """
        if risk_level == RiskLevel.HIGH:
            return False
        
        if confidence < 65:
            return False
        
        if volatility > 60:
            return False
        
        return True
    
    def calculate_worst_case_loss(self, current_price: float, stop_loss: float,
                                  capital: float = None) -> Dict[str, float]:
        """
        Calculate worst-case loss estimate
        
        Args:
            current_price: Current stock price
            stop_loss: Stop loss price
            capital: Trading capital (uses default if None)
        
        Returns:
            Dict with loss amount and percentage
        """
        if capital is None:
            capital = self.default_capital
        
        # Calculate loss per share
        loss_per_share = abs(current_price - stop_loss)
        
        # Calculate number of shares with available capital
        num_shares = int(capital / current_price)
        
        # Total loss
        total_loss = loss_per_share * num_shares
        loss_percentage = (loss_per_share / current_price) * 100
        
        return {
            'loss_amount': round(total_loss, 2),
            'loss_percentage': round(loss_percentage, 2),
            'num_shares': num_shares,
            'loss_per_share': round(loss_per_share, 2)
        }
    
    def determine_holding_period(self, expected_holding_time: str) -> HoldingPeriod:
        """
        Map holding time to category
        
        Args:
            expected_holding_time: Time description (e.g., "3-7 days")
        
        Returns:
            Holding period enum
        """
        time_lower = expected_holding_time.lower()
        
        if "minute" in time_lower or "hour" in time_lower and "day" not in time_lower:
            return HoldingPeriod.SCALP
        elif "1 day" in time_lower or "intraday" in time_lower:
            return HoldingPeriod.INTRADAY
        elif "day" in time_lower and ("3" in time_lower or "7" in time_lower or "10" in time_lower):
            return HoldingPeriod.SWING
        else:
            return HoldingPeriod.POSITION
    
    def enrich_trade_setup(self, trade_setup, current_price: float,
                          trend_strength: float, mtf_alignment: float,
                          volatility: float, regime: str) -> Dict:
        """
        Enrich trade setup with human psychology metrics
        
        Args:
            trade_setup: TradeSetup dataclass from original engine
            current_price: Current stock price
            trend_strength: Trend strength score
            mtf_alignment: MTF alignment score
            volatility: Volatility score
            regime: Market regime
        
        Returns:
            Enriched dict with all human-centered metrics
        """
        # Calculate risk level
        risk_level = self.calculate_risk_level(
            trade_setup.confidence,
            volatility,
            "Good" if trade_setup.confidence > 60 else "Fair"
        )
        
        # Determine clear action
        clear_action = self.determine_clear_action(
            trade_setup.action,
            trade_setup.confidence,
            risk_level.value
        )
        
        # Assess setup quality
        setup_quality = self.assess_setup_quality(
            trade_setup.confidence,
            trend_strength,
            mtf_alignment
        )
        
        # Check beginner friendliness
        beginner_friendly = self.is_beginner_friendly(
            risk_level,
            trade_setup.confidence,
            volatility
        )
        
        # Calculate worst case loss
        worst_case = self.calculate_worst_case_loss(
            current_price,
            trade_setup.stop_loss
        )
        
        # Determine holding period
        holding_period = self.determine_holding_period(
            trade_setup.expected_holding_time
        )
        
        return {
            'clear_action': clear_action.value,
            'risk_level': risk_level.value,
            'setup_quality': setup_quality.value,
            'beginner_friendly': beginner_friendly,
            'holding_period_label': holding_period.value,
            'confidence_percent': round(trade_setup.confidence, 1),
            'worst_case_loss_estimate': f"₹{worst_case['loss_amount']:.2f} ({worst_case['loss_percentage']:.1f}%)",
            'worst_case_details': worst_case
        }
