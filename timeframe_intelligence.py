"""
Timeframe Intelligence - Organizes analysis by timeframe
Groups multi-timeframe signals and assesses trading suitability
"""

from typing import Dict
from enum import Enum


class MarketCondition(Enum):
    """Market behavioral state"""
    TRENDING = "TRENDING"
    RANGEBOUND = "RANGEBOUND"
    VOLATILE = "VOLATILE"
    CHOPPY = "CHOPPY"


class TradeSuitability(Enum):
    """Trader experience level suitability"""
    BEGINNER = "BEGINNER"
    INTERMEDIATE = "INTERMEDIATE"
    ADVANCED = "ADVANCED"
    AVOID = "AVOID"


class TimeframeIntelligence:
    """Classifies market conditions and suitability per timeframe"""
    
    def classify_market_condition(self, regime: str, volatility: float,
                                  trend_strength: float) -> MarketCondition:
        """
        Determine market condition for a timeframe
        
        Args:
            regime: Market regime (STRONG_UPTREND, RANGE_BOUND, etc.)
            volatility: Volatility score (0-100)
            trend_strength: Trend strength (0-100)
        
        Returns:
            Market condition enum
        """
        if volatility > 70:
            return MarketCondition.VOLATILE
        
        if "TREND" in regime.upper() and trend_strength > 60:
            return MarketCondition.TRENDING
        
        if "RANGE" in regime.upper() or "COMPRESSION" in regime.upper():
            return MarketCondition.RANGEBOUND
        
        if trend_strength < 40 and volatility > 40:
            return MarketCondition.CHOPPY
        
        # Default based on trend strength
        if trend_strength > 50:
            return MarketCondition.TRENDING
        else:
            return MarketCondition.RANGEBOUND
    
    def assess_trade_suitability(self, risk_level: str, confidence: float,
                                market_condition: str, setup_quality: str) -> TradeSuitability:
        """
        Assess which trader level should take this trade
        
        Args:
            risk_level: LOW/MEDIUM/HIGH
            confidence: Confidence score (0-100)
            market_condition: TRENDING/RANGEBOUND/VOLATILE/CHOPPY
            setup_quality: WEAK/FAIR/STRONG/EXCELLENT
        
        Returns:
            Trade suitability enum
        """
        # AVOID conditions
        if risk_level == "HIGH" and confidence < 60:
            return TradeSuitability.AVOID
        
        if market_condition == "CHOPPY":
            return TradeSuitability.AVOID
        
        if setup_quality == "WEAK":
            return TradeSuitability.AVOID
        
        # BEGINNER suitable
        if (risk_level == "LOW" and confidence >= 70 and 
            market_condition == "TRENDING" and setup_quality in ["STRONG", "EXCELLENT"]):
            return TradeSuitability.BEGINNER
        
        # INTERMEDIATE suitable
        if risk_level in ["LOW", "MEDIUM"] and confidence >= 60:
            if market_condition in ["TRENDING", "RANGEBOUND"] and setup_quality in ["FAIR", "STRONG", "EXCELLENT"]:
                return TradeSuitability.INTERMEDIATE
        
        # ADVANCED only
        if risk_level == "HIGH" or market_condition == "VOLATILE":
            return TradeSuitability.ADVANCED
        
        # Default to intermediate for moderate setups
        if confidence >= 55 and setup_quality != "WEAK":
            return TradeSuitability.INTERMEDIATE
        
        return TradeSuitability.AVOID
    
    def create_timeframe_output(self, timeframe_label: str, 
                               enriched_data: Dict,
                               raw_technical: Dict) -> Dict:
        """
        Create complete timeframe output structure
        
        Args:
            timeframe_label: e.g., "15m", "1d", "1w"
            enriched_data: Human psychology enriched data
            raw_technical: Original technical indicators
        
        Returns:
            Complete timeframe dict matching required format
        """
        # Extract market condition
        market_condition = self.classify_market_condition(
            raw_technical.get('regime', 'Unknown'),
            raw_technical.get('volatility', 50),
            raw_technical.get('trend_strength', 50)
        )
        
        # Assess suitability
        trade_suitability = self.assess_trade_suitability(
            enriched_data.get('risk_level', 'MEDIUM'),
            enriched_data.get('confidence_percent', 50),
            market_condition.value,
            enriched_data.get('setup_quality', 'FAIR')
        )
        
        return {
            'timeframe_label': timeframe_label,
            'market_condition': market_condition.value,
            'trade_suitability': trade_suitability.value,
            **enriched_data  # Include all enriched psychology data
        }
