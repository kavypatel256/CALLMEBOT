"""
UPGRADED INSTITUTIONAL-GRADE MARKET INTELLIGENCE ENGINE
WITH HUMAN PSYCHOLOGY LAYER - INDIAN STOCK VERSION

Adds beginner-friendly outputs, natural language explanations,
and safety features while preserving all core trading logic.

Author: Advanced Trading Systems
Version: 4.0 - Human-Centered Edition
"""

import sys
import os

# Import all components from the new psychology layers
from human_psychology_layer import HumanPsychologyLayer, ClearAction, RiskLevel, SetupQuality, HoldingPeriod
from natural_language_engine import NaturalLanguageEngine
from timeframe_intelligence import TimeframeIntelligence, MarketCondition, TradeSuitability
from safety_layer import SafetyLayer

# We'll import the original engine components
# Since the user provided the full code, we'll have it available for imports
# For now, I'll note that the original classes would be imported from a base module

# Import statement placeholder - in production this would import from the original engine file
# from trading_engine import (
#     IndianMarketIntelligenceEngine, RegimeEngine, TrendEngine,
#     MomentumEngine, MultiTimeframeEngine, IndianStockDataFetcher
# )

import pandas as pd
import numpy as np
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional
from enum import Enum
import warnings
import yfinance as yf
from datetime import datetime, timedelta
import json
warnings.filterwarnings('ignore')


# ============================================================================
# UPGRADED MARKET INTELLIGENCE ENGINE
# ============================================================================

class HumanCenteredIntelligenceEngine:
    """
    Enhanced trading intelligence engine with human psychology layers
    Wraps the original engine and adds beginner-friendly outputs
    """
    
    def __init__(self, default_capital: float = 10000.0):
        """
        Initialize the upgraded engine with psychology layers
        
        Args:
            default_capital: Default trading capital in rupees for loss calculations
        """
        # Initialize psychology layers
        self.psychology_layer = HumanPsychologyLayer(default_capital)
        self.narrative_engine = NaturalLanguageEngine()
        self.timeframe_intel = TimeframeIntelligence()
        self.safety_layer = SafetyLayer()
        
        # Note: In production, we would initialize the original engine here
        # self.core_engine = IndianMarketIntelligenceEngine()
        
    def analyze_with_psychology(self, symbol: str, 
                                original_report: Dict) -> Dict:
        """
        Enhance original analysis with human psychology layers
        
        Args:
            symbol: Stock symbol
            original_report: Report from original engine
        
        Returns:
            Human-centered JSON output matching strict requirements
        """
        # Extract core data from original report
        fusion = original_report.get('fusion_result', {})
        strategies = original_report.get('strategies', {})
        engine_details = original_report.get('engine_details', {})
        current_price = original_report.get('current_price', 0)
        
        # Get trend and momentum info
        trend_result = engine_details.get('trend')
        momentum_result = engine_details.get('momentum')
        regime_result = engine_details.get('regime')
        mtf_result = engine_details.get('mtf')
        
        # Calculate volatility score (derive from regime or use default)
        regime_signals = regime_result.signals if regime_result else {}
        volatility_score = self._estimate_volatility(regime_signals)
        
        # Process each strategy mode as a "timeframe" equivalent
        # In production, you'd have actual multi-timeframe data
        timeframes_output = {}
        
        for strategy_name, trade_setup in strategies.items():
            # Map strategy to timeframe label
            timeframe_label = self._map_strategy_to_timeframe(strategy_name)
            
            # Enrich with psychology layer
            enriched = self.psychology_layer.enrich_trade_setup(
                trade_setup=trade_setup,
                current_price=current_price,
                trend_strength=trend_result.strength if trend_result else 50,
                mtf_alignment=mtf_result.score if mtf_result else 50,
                volatility=volatility_score,
                regime=regime_signals.get('primary_regime', 'Unknown')
            )
            
            # Generate narratives
            narratives = self.narrative_engine.generate_full_narrative(
                action=trade_setup.action,
                trend=trend_result.direction.value if trend_result else "Neutral",
                confidence=trade_setup.confidence,
                regime=regime_signals.get('primary_regime', 'Unknown'),
                momentum=momentum_result.momentum_phase if momentum_result else "Unknown",
                stop_loss=trade_setup.stop_loss,
                worst_case_loss=enriched['worst_case_loss_estimate'],
                holding_period=enriched['holding_period_label'],
                risk_level=enriched['risk_level'],
                beginner_friendly=enriched['beginner_friendly']
            )
            
            # Combine enriched data with narratives
            timeframe_data = {
                **enriched,
                **narratives,
                'entry_zone': f"₹{trade_setup.entry_zone[0]:.2f} - ₹{trade_setup.entry_zone[1]:.2f}",
                'stop_loss': f"₹{trade_setup.stop_loss:.2f}",
                'targets': [f"₹{price:.2f}" for price in trade_setup.targets.values()],
                'market_regime': regime_signals.get('primary_regime', 'Unknown'),
                'trend': trend_result.direction.value if trend_result else "Neutral",
                'momentum': momentum_result.momentum_phase if momentum_result else "Unknown",
                'volatility': f"{volatility_score:.1f}%",
                'raw_indicators': {
                    'rsi': momentum_result.rsi_value if momentum_result else None,
                    'macd_signal': momentum_result.macd_signal if momentum_result else None,
                    'trend_strength': trend_result.strength if trend_result else None,
                    'ema_alignment': mtf_result.signals.get('alignment_type') if mtf_result else None
                }
            }
            
            # Add timeframe intelligence
            market_condition = self.timeframe_intel.classify_market_condition(
                regime_signals.get('primary_regime', 'Unknown'),
                volatility_score,
                trend_result.strength if trend_result else 50
            )
            
            trade_suitability = self.timeframe_intel.assess_trade_suitability(
                enriched['risk_level'],
                enriched['confidence_percent'],
                market_condition.value,
                enriched['setup_quality']
            )
            
            timeframe_data['market_condition'] = market_condition.value
            timeframe_data['trade_suitability'] = trade_suitability.value
            
            timeframes_output[timeframe_label] = timeframe_data
        
        # Determine overall recommended action (use balanced strategy as primary)
        balanced_setup = strategies.get('balanced')
        if balanced_setup:
            primary_enriched = self.psychology_layer.enrich_trade_setup(
                trade_setup=balanced_setup,
                current_price=current_price,
                trend_strength=trend_result.strength if trend_result else 50,
                mtf_alignment=mtf_result.score if mtf_result else 50,
                volatility=volatility_score,
                regime=regime_signals.get('primary_regime', 'Unknown')
            )
            overall_action = primary_enriched['clear_action']
            overall_confidence = primary_enriched['confidence_percent']
            overall_risk = primary_enriched['risk_level']
        else:
            overall_action = "WAIT"
            overall_confidence = 50
            overall_risk = "MEDIUM"
        
        # Generate safety assessment
        safety_package = self.safety_layer.create_safety_package(
            confidence=overall_confidence,
            risk_level=overall_risk,
            volatility=volatility_score,
            market_condition=market_condition.value if 'market_condition' in locals() else "RANGEBOUND",
            setup_quality=primary_enriched.get('setup_quality', 'FAIR') if balanced_setup else 'FAIR',
            beginner_friendly=primary_enriched.get('beginner_friendly', False) if balanced_setup else False
        )
        
        # Compile final output matching strict JSON format
        output = {
            'symbol': symbol,
            'overall_market_state': regime_signals.get('primary_regime', 'Unknown'),
            'overall_risk_environment': overall_risk,
            'recommended_action': overall_action,
            'confidence_percent': round(overall_confidence, 1),
            'beginner_safety_status': safety_package['beginner_safety_status'],
            'trade_allowed': safety_package['trade_allowed'],
            'block_trade_reason': safety_package['block_trade_reason'],
            'timeframes': timeframes_output,
            'disclaimer': safety_package['disclaimer']
        }
        
        return output
    
    def _estimate_volatility(self, regime_signals: Dict) -> float:
        """Estimate volatility score from regime signals"""
        regime = regime_signals.get('primary_regime', '')
        regime_scores = regime_signals.get('regime_scores', {})
        
        high_vol_score = regime_scores.get('HIGH_VOLATILITY', 0)
        low_vol_score = regime_scores.get('LOW_VOLATILITY', 0)
        
        if high_vol_score > low_vol_score:
            return min(high_vol_score, 100)
        else:
            return max(100 - low_vol_score, 20)
    
    def _map_strategy_to_timeframe(self, strategy_name: str) -> str:
        """Map strategy mode to timeframe label"""
        mapping = {
            'conservative': '1w',  # Weekly for conservative
            'balanced': '1d',      # Daily for balanced
            'aggressive': '15m'    # Intraday for aggressive
        }
        return mapping.get(strategy_name, '1d')
    
    def get_json_output(self, symbol: str, original_report: Dict) -> str:
        """
        Get strict JSON string output
        
        Args:
            symbol: Stock symbol
            original_report: Original engine report
        
        Returns:
            JSON string matching required format
        """
        analysis = self.analyze_with_psychology(symbol, original_report)
        return json.dumps(analysis, indent=2, ensure_ascii=False)
    
    def print_human_friendly_report(self, analysis: Dict):
        """Print beginner-friendly analysis report"""
        print(f"\n{'='*80}")
        print(f"📊 BEGINNER-FRIENDLY TRADING ANALYSIS: {analysis['symbol']}")
        print(f"{'='*80}\n")
        
        # Safety Status (FIRST - Risk-first prioritization)
        print(f"🛡️  SAFETY STATUS")
        print(f"   {analysis['beginner_safety_status']}\n")
        
        if not analysis['trade_allowed']:
            print(f"⛔ TRADE BLOCKED")
            print(f"   Reason: {analysis['block_trade_reason']}\n")
        
        # Overall recommendations
        print(f"📈 RECOMMENDED ACTION: {analysis['recommended_action']}")
        print(f"💯 Confidence: {analysis['confidence_percent']}%")
        print(f"⚠️  Risk Level: {analysis['overall_risk_environment']}\n")
        
        # Timeframe analysis
        for tf_label, tf_data in analysis['timeframes'].items():
            print(f"\n{'─'*80}")
            print(f"⏱️  TIMEFRAME: {tf_label.upper()}")
            print(f"{'─'*80}")
            
            # Risk-first fields
            print(f"Risk Level: {tf_data['risk_level']}")
            print(f"Action: {tf_data['clear_action']}")
            print(f"Confidence: {tf_data['confidence_percent']}%")
            print(f"Worst Case Loss: {tf_data['worst_case_loss_estimate']}")
            print(f"Holding Period: {tf_data['holding_period_label']}\n")
            
            # Quality and suitability
            print(f"Setup Quality: {tf_data['setup_quality']}")
            print(f"Market Condition: {tf_data['market_condition']}")
            print(f"Suitable For: {tf_data['trade_suitability']}")
            print(f"Beginner Friendly: {'✅ Yes' if tf_data['beginner_friendly'] else '❌ No'}\n")
            
            # Natural language guidance
            print(f"💡 WHY THIS TRADE:")
            print(f"   {tf_data['why_this_trade_summary']}\n")
            
            print(f"⚠️  IF TRADE GOES WRONG:")
            print(f"   {tf_data['what_if_wrong_message']}\n")
            
            print(f"⏳ PATIENCE GUIDANCE:")
            print(f"   {tf_data['patience_guidance']}\n")
            
            print(f"🧠 EMOTIONAL SAFETY:")
            print(f"   {tf_data['emotional_safety_message']}\n")
            
            # Technical details (AFTER human-centered info)
            print(f"📊 TECHNICAL DETAILS:")
            print(f"   Entry: {tf_data['entry_zone']}")
            print(f"   Stop Loss: {tf_data['stop_loss']}")
            print(f"   Targets: {', '.join(tf_data['targets'])}")
            print(f"   Trend: {tf_data['trend']}")
            print(f"   Momentum: {tf_data['momentum']}")
        
        # Disclaimer
        print(f"\n{'='*80}")
        print(f"⚖️  DISCLAIMER")
        print(f"{'='*80}")
        print(f"{analysis['disclaimer']}")
        print(f"{'='*80}\n")


# ============================================================================
# CONVENIENCE FUNCTION FOR INTEGRATION
# ============================================================================

def upgrade_existing_report(symbol: str, original_report: Dict, 
                           default_capital: float = 10000.0) -> Dict:
    """
    Convenience function to upgrade an existing report
    
    Args:
        symbol: Stock symbol
        original_report: Report from original IndianMarketIntelligenceEngine
        default_capital: Trading capital for loss calculations
    
    Returns:
        Human-centered analysis dict
    """
    engine = HumanCenteredIntelligenceEngine(default_capital)
    return engine.analyze_with_psychology(symbol, original_report)


# ============================================================================
# EXAMPLE USAGE
# ============================================================================

if __name__ == "__main__":
    print("Human-Centered Trading Intelligence Engine - v4.0")
    print("This module enhances trading analysis with beginner-friendly outputs.")
    print("\nTo use:")
    print("1. Run original engine: report = original_engine.analyze_stock('RELIANCE')")
    print("2. Upgrade report: analysis = upgrade_existing_report('RELIANCE', report)")
    print("3. Print friendly: HumanCenteredIntelligenceEngine().print_human_friendly_report(analysis)")
