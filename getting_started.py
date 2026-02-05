"""
Getting Started - Minimal Example
Run this file to see the human psychology upgrade in action!

This script works standalone - no need for your original engine yet.
"""

from trading_engine_upgraded import HumanCenteredIntelligenceEngine
from dataclasses import dataclass
from typing import Dict, Tuple
import json


@dataclass
class TradeSetup:
    """Simple trade setup dataclass matching engine expectations"""
    action: str
    entry_zone: Tuple[float, float]
    stop_loss: float
    targets: Dict[str, float]
    expected_holding_time: str
    risk_reward: float
    confidence: float
    explanation: str = ""
    position_size_pct: float = 1.0


def create_sample_report(symbol: str = "RELIANCE"):
    """
    Creates a sample report that mimics your original engine output.
    Replace this with your actual engine later.
    """
    return {
        'symbol': symbol,
        'current_price': 2500.00,
        'fusion_result': {
            'bias': 'BULLISH',
            'confidence': 78.5,
            'risk_grade': 'MODERATE',
            'quality': 'Excellent'
        },
        'strategies': {
            'conservative': TradeSetup(
                action='BUY',
                confidence=70.0,
                entry_zone=(2425.00, 2475.00),
                stop_loss=2350.00,
                targets={'T1': 2575.00, 'T2': 2650.00, 'T3': 2725.00},
                expected_holding_time='7-14 days',
                risk_reward=2.5,
                explanation="Conservative entry with wider stop"
            ),
            'balanced': TradeSetup(
                action='BUY',
                confidence=78.5,
                entry_zone=(2462.50, 2500.00),
                stop_loss=2375.00,
                targets={'T1': 2600.00, 'T2': 2700.00, 'T3': 2800.00},
                expected_holding_time='5-10 days',
                risk_reward=2.8,
                explanation="Balanced risk/reward approach"
            ),
            'aggressive': TradeSetup(
                action='BUY',
                confidence=62.8,
                entry_zone=(2487.50, 2512.50),
                stop_loss=2425.00,
                targets={'T1': 2625.00, 'T2': 2750.00, 'T3': 2950.00},
                expected_holding_time='3-7 days',
                risk_reward=3.2,
                explanation="Aggressive entry for higher returns"
            )
        },
        'engine_details': {
            'regime': type('obj', (object,), {
                'signals': {
                    'primary_regime': 'STRONG_UPTREND',
                    'regime_strength': 85
                }
            })(),
            'trend': type('obj', (object,), {
                'strength': 78.0,
                'direction': type('obj', (object,), {'value': 'Strong Bullish'})()
            })(),
            'momentum': type('obj', (object,), {
                'momentum_phase': 'Expansion (Accelerating)',
                'rsi_value': 62.5,
                'macd_signal': 'Bullish and Strengthening'
            })(),
            'mtf': type('obj', (object,), {
                'score': 75,
                'signals': {'alignment_type': 'Strong Alignment'}
            })()
        }
    }


def main():
    print("\n" + "="*80)
    print("GETTING STARTED - Human Psychology Upgrade")
    print("="*80)
    
    # Step 1: Initialize the upgraded engine
    print("\n1️⃣  Initializing Human-Centered Intelligence Engine...")
    engine = HumanCenteredIntelligenceEngine(default_capital=10000)
    print("   ✓ Engine ready with ₹10,000 default capital")
    
    # Step 2: Get a sample report (replace with your actual engine)
    print("\n2️⃣  Getting sample trading report...")
    symbol = "RELIANCE"
    original_report = create_sample_report(symbol)
    print(f"   ✓ Sample report created for {symbol}")
    print(f"   ✓ Original recommendation: {original_report['fusion_result']['bias']}")
    print(f"   ✓ Confidence: {original_report['fusion_result']['confidence']}%")
    
    # Step 3: Upgrade with psychology layers
    print("\n3️⃣  Upgrading with human psychology layers...")
    human_output = engine.analyze_with_psychology(symbol, original_report)
    print("   ✓ Psychology layers applied")
    print("   ✓ Natural language generated")
    print("   ✓ Safety checks completed")
    
    # Step 4: Display key results
    print("\n" + "="*80)
    print("📊 HUMAN-CENTERED OUTPUT")
    print("="*80)
    
    print(f"\n🎯 RECOMMENDATION: {human_output['recommended_action']}")
    print(f"📈 Confidence: {human_output['confidence_percent']}%")
    print(f"⚠️  Risk Level: {human_output['overall_risk_environment']}")
    print(f"🛡️  Trade Allowed: {'✅ Yes' if human_output['trade_allowed'] else '❌ No'}")
    
    print(f"\n💬 SAFETY STATUS:")
    print(f"   {human_output['beginner_safety_status']}")
    
    # Show one timeframe in detail
    print("\n" + "-"*80)
    print("📅 DAILY TIMEFRAME (1d) - DETAILED VIEW")
    print("-"*80)
    
    daily = human_output['timeframes']['1d']
    
    print(f"\n🎯 Action: {daily['clear_action']}")
    print(f"⚠️  Risk: {daily['risk_level']}")
    print(f"💰 Worst Case Loss: {daily['worst_case_loss_estimate']}")
    print(f"⭐ Setup Quality: {daily['setup_quality']}")
    print(f"👤 Beginner Friendly: {'✅ Yes' if daily['beginner_friendly'] else '❌ No'}")
    print(f"⏰ Holding Period: {daily['holding_period_label']}")
    
    print(f"\n💡 WHY THIS TRADE:")
    print(f"   {daily['why_this_trade_summary']}")
    
    print(f"\n⚠️  IF TRADE GOES WRONG:")
    print(f"   {daily['what_if_wrong_message']}")
    
    print(f"\n⏳ PATIENCE GUIDANCE:")
    print(f"   {daily['patience_guidance']}")
    
    print(f"\n🧠 EMOTIONAL SAFETY:")
    print(f"   {daily['emotional_safety_message']}")
    
    print(f"\n📊 ENTRY DETAILS:")
    print(f"   Entry Zone: {daily['entry_zone']}")
    print(f"   Stop Loss: {daily['stop_loss']}")
    print(f"   Targets: {', '.join(daily['targets'])}")
    
    # Step 5: Save JSON output
    print("\n" + "="*80)
    print("4️⃣  Saving JSON output...")
    output_file = "getting_started_output.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(human_output, f, indent=2, ensure_ascii=False)
    print(f"   ✓ JSON saved to: {output_file}")
    
    # Summary
    print("\n" + "="*80)
    print("✅ SUCCESS - UPGRADE WORKING!")
    print("="*80)
    
    print("\n📋 What Just Happened:")
    print("   ✓ Created sample report (like your original engine)")
    print("   ✓ Applied human psychology layers")
    print("   ✓ Generated beginner-friendly outputs")
    print("   ✓ Added natural language explanations")
    print("   ✓ Calculated worst-case loss in rupees")
    print("   ✓ Applied safety checks")
    print("   ✓ Saved strict JSON output")
    
    print("\n🎯 Key Improvements Shown:")
    print(f"   • Clear Action: {daily['clear_action']} (not just 'BUY')")
    print(f"   • Risk Level: {daily['risk_level']} (visible at a glance)")
    print(f"   • Worst Loss: {daily['worst_case_loss_estimate']} (concrete amount)")
    print(f"   • Why: Simple English explanation")
    print(f"   • Exit Plan: Clear instructions if wrong")
    print(f"   • Safety: Supportive guidance")
    
    print("\n🚀 Next Steps:")
    print("   1. Review 'getting_started_output.json' to see full JSON")
    print("   2. Replace create_sample_report() with your actual engine")
    print("   3. Test with real stock symbols (INFY, TCS, HDFCBANK, etc.)")
    print("   4. Deploy using FastAPI or Gradio (see INTEGRATION_GUIDE.md)")
    
    print("\n" + "="*80)
    print("🎉 Your engine is now beginner-friendly!")
    print("="*80 + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTroubleshooting:")
        print("  • Make sure you're in c:/python/human_psychology/")
        print("  • Check that all module files are present")
        print("  • Run with: $env:PYTHONIOENCODING='utf-8'; python getting_started.py")
