"""
COMPLETE WORKING DEMO - Human Psychology Upgrade
This file demonstrates the upgrade with mock data (no live API calls needed)
"""

from dataclasses import dataclass
from typing import Dict, Tuple
from enum import Enum


# Mock original engine classes
class TrendDirection(Enum):
    STRONG_BULLISH = "Strong Bullish"
    BULLISH = "Bullish"
    NEUTRAL = "Neutral"
    BEARISH = "Bearish"
    STRONG_BEARISH = "Strong Bearish"


class RiskGrade(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class TradeQuality(Enum):
    EXCELLENT = "Excellent"
    GOOD = "Good"
    FAIR = "Fair"
    POOR = "Poor"


@dataclass
class EngineResult:
    score: float
    confidence: float
    signals: Dict
    explanation: str


@dataclass
class TrendResult(EngineResult):
    direction: TrendDirection
    strength: float
    phase: str
    exhaustion_risk: str


@dataclass
class MomentumResult(EngineResult):
    rsi_value: float
    macd_signal: str
    momentum_phase: str
    divergence: str = None


@dataclass
class TradeSetup:
    action: str
    entry_zone: Tuple[float, float]
    stop_loss: float
    targets: Dict[str, float]
    expected_holding_time: str
    risk_reward: float
    confidence: float
    explanation: str
    position_size_pct: float


def create_mock_report(symbol: str = "RELIANCE") -> Dict:
    """Create a mock original report for demonstration"""
    
    # Mock trend result
    trend_result = TrendResult(
        score=78.0,
        confidence=82.0,
        signals={
            'ema_21': 2480.50,
            'ema_50': 2420.30,
            'ema_200': 2350.20,
            'slope': 35.2,
            'structure': "HH/HL (Bullish)"
        },
        explanation="Strong Bullish trend with 78% strength. Currently in Mid phase (50%). Exhaustion risk: Low.",
        direction=TrendDirection.STRONG_BULLISH,
        strength=78.0,
        phase="Mid (50%)",
        exhaustion_risk="Low"
    )
    
    # Mock momentum result
    momentum_result = MomentumResult(
        score=72.0,
        confidence=75.0,
        signals={
            'rsi': 62.5,
            'macd': 15.20,
            'macd_signal': 12.80,
            'histogram': 2.40,
            'roc': 3.5
        },
        explanation="RSI at 62.5 (Bullish Range). MACD Bullish and Strengthening. Momentum phase: Expansion (Accelerating).",
        rsi_value=62.5,
        macd_signal="Bullish and Strengthening",
        momentum_phase="Expansion (Accelerating)",
        divergence=None
    )
    
    # Mock regime result
    regime_result = EngineResult(
        score=85.0,
        confidence=85.0,
        signals={
            'primary_regime': 'STRONG_UPTREND',
            'secondary_regimes': [],
            'regime_scores': {
                'STRONG_UPTREND': 85,
                'WEAK_UPTREND': 45,
                'STRONG_DOWNTREND': 10,
                'RANGE_BOUND': 20,
                'HIGH_VOLATILITY': 35,
                'LOW_VOLATILITY': 40
            }
        },
        explanation="Price making consistent higher highs and higher lows with strong momentum and volume confirmation."
    )
    
    # Mock MTF result
    mtf_result = EngineResult(
        score=80.0,
        confidence=85.0,
        signals={
            'htf_bias': {'trend': 'Bullish', 'strength': 80, 'momentum': 'Bullish', 'rsi': 58.5},
            'mtf_bias': {'trend': 'Bullish', 'strength': 75, 'momentum': 'Bullish', 'rsi': 62.5},
            'ltf_bias': {'trend': 'Bullish', 'strength': 70, 'momentum': 'Bullish', 'rsi': 65.2},
            'alignment_type': 'Strong Alignment'
        },
        explanation="Strong Alignment (80%). HTF: Bullish trend, MTF: Bullish structure, LTF: Bullish momentum. All timeframes aligned for high-confidence directional trade."
    )
    
    # Mock fusion result
    fusion_result = {
        'bias': 'BULLISH',
        'confidence': 78.5,
        'risk_grade': RiskGrade.MEDIUM,
        'quality': TradeQuality.GOOD,
        'total_score': 78.5,
        'weights': {'trend': 0.30, 'momentum': 0.25, 'mtf': 0.20, 'regime': 0.25}
    }
    
    # Mock trade setups (3 strategies)
    current_price = 2500.00
    
    conservative_setup = TradeSetup(
        action="BUY",
        entry_zone=(2425.00, 2475.00),
        stop_loss=2350.00,
        targets={
            'T1 (50%)': 2575.00,
            'T2 (30%)': 2650.00,
            'T3 (20%)': 2725.00
        },
        expected_holding_time="10-20 days",
        risk_reward=2.5,
        confidence=70.0,
        explanation="Conservative approach waiting for confirmed bullish structure with deep pullback entry. Wide stop protects capital.",
        position_size_pct=1.0
    )
    
    balanced_setup = TradeSetup(
        action="BUY",
        entry_zone=(2462.50, 2500.00),
        stop_loss=2375.00,
        targets={
            'T1 (40%)': 2600.00,
            'T2 (40%)': 2700.00,
            'T3 (20%)': 2800.00
        },
        expected_holding_time="7-14 days",
        risk_reward=2.8,
        confidence=78.5,
        explanation="Balanced risk/reward approach with moderate pullback entry on bullish setup. Standard stops with measured targets.",
        position_size_pct=1.5
    )
    
    aggressive_setup = TradeSetup(
        action="BUY",
        entry_zone=(2487.50, 2512.50),
        stop_loss=2425.00,
        targets={
            'T1 (25%)': 2625.00,
            'T2 (35%)': 2750.00,
            'T3 (40%)': 2950.00
        },
        expected_holding_time="3-7 days",
        risk_reward=3.2,
        confidence=62.8,
        explanation="Aggressive early entry on bullish momentum with tight stops and extended targets. Higher risk, higher reward potential.",
        position_size_pct=2.5
    )
    
    # Compile mock report
    return {
        'symbol': symbol,
        'stock_info': {
            'name': 'Reliance Industries Ltd.',
            'symbol': f'{symbol}.NS',
            'sector': 'Oil & Gas',
            'industry': 'Refineries',
            'exchange': 'NSE'
        },
        'current_price': current_price,
        'market_summary': {
            'regime': 'STRONG_UPTREND',
            'trend': 'Strong Bullish',
            'momentum': 'Expansion (Accelerating)',
            'mtf_alignment': 'Strong Alignment',
            'quality': 'Good'
        },
        'fusion_result': fusion_result,
        'strategies': {
            'conservative': conservative_setup,
            'balanced': balanced_setup,
            'aggressive': aggressive_setup
        },
        'engine_details': {
            'regime': regime_result,
            'trend': trend_result,
            'momentum': momentum_result,
            'mtf': mtf_result
        }
    }


def run_complete_demo():
    """Run complete demonstration of the upgrade"""
    print("\n" + "="*80)
    print("HUMAN-CENTERED TRADING INTELLIGENCE - COMPLETE DEMO")
    print("="*80 + "\n")
    
    # Import the upgrade engine
    from trading_engine_upgraded import HumanCenteredIntelligenceEngine
    import json
    
    # Create mock original report
    print("Step 1: Creating mock original report (simulates your engine output)...")
    original_report = create_mock_report("RELIANCE")
    print(f"   ✓ Original report created for {original_report['symbol']}")
    print(f"   ✓ Current price: ₹{original_report['current_price']:.2f}")
    print(f"   ✓ Recommendation: {original_report['fusion_result']['bias']}")
    print(f"   ✓ Confidence: {original_report['fusion_result']['confidence']:.1f}%\n")
    
    # Create upgraded engine
    print("Step 2: Initializing Human-Centered Intelligence Engine...")
    upgraded_engine = HumanCenteredIntelligenceEngine(default_capital=10000.0)
    print("   ✓ Psychology layers initialized")
    print("   ✓ Natural language engine ready")
    print("   ✓ Safety layer active\n")
    
    # Upgrade the analysis
    print("Step 3: Upgrading analysis with human psychology layers...")
    human_analysis = upgraded_engine.analyze_with_psychology(
        'RELIANCE',
        original_report
    )
    print("   ✓ Analysis enriched with beginner-friendly outputs")
    print("   ✓ Natural language explanations generated")
    print("   ✓ Risk assessments computed\n")
    
    # Display human-friendly report
    print("="*80)
    print("STEP 4: HUMAN-FRIENDLY OUTPUT")
    print("="*80 + "\n")
    upgraded_engine.print_human_friendly_report(human_analysis)
    
    # Save JSON output
    print("\n" + "="*80)
    print("STEP 5: GENERATING JSON OUTPUT FOR API")
    print("="*80 + "\n")
    
    json_output = upgraded_engine.get_json_output('RELIANCE', original_report)
    
    with open('c:/python/human_psychology/demo_output.json', 'w', encoding='utf-8') as f:
        f.write(json_output)
    
    print("✓ JSON output saved to: demo_output.json")
    print(f"✓ File size: {len(json_output)} bytes\n")
    
    # Show key improvements
    print("="*80)
    print("KEY IMPROVEMENTS DEMONSTRATED")
    print("="*80 + "\n")
    
    print("1. CLEAR ACTIONS:")
    for tf, data in human_analysis['timeframes'].items():
        print(f"   {tf}: {data['clear_action']} (was: technical 'BUY')")
    
    print("\n2. RISK ASSESSMENTS:")
    for tf, data in human_analysis['timeframes'].items():
        print(f"   {tf}: {data['risk_level']} risk ({data['confidence_percent']:.1f}% confidence)")
    
    print("\n3. WORST-CASE LOSS:")
    for tf, data in human_analysis['timeframes'].items():
        print(f"   {tf}: {data['worst_case_loss_estimate']}")
    
    print("\n4. NATURAL LANGUAGE:")
    print(f"   WHY: {human_analysis['timeframes']['1d']['why_this_trade_summary'][:80]}...")
    
    print("\n5. SAFETY STATUS:")
    print(f"   Trade Allowed: {human_analysis['trade_allowed']}")
    print(f"   Status: {human_analysis['beginner_safety_status'][:80]}...")
    
    print("\n" + "="*80)
    print("DEMO COMPLETE!")
    print("="*80 + "\n")
    
    print("What happened:")
    print("✓ Original technical signals preserved")
    print("✓ Added beginner-friendly translations")
    print("✓ Generated natural language explanations")
    print("✓ Calculated risk metrics and loss estimates")
    print("✓ Applied safety checks and blocking logic")
    print("✓ Formatted output as strict JSON")
    print("\nAll without changing your core trading logic!\n")
    
    return human_analysis


if __name__ == "__main__":
    try:
        result = run_complete_demo()
        print("\n✓ Demo executed successfully!")
        print(f"✓ Check 'demo_output.json' for the full JSON output\n")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
