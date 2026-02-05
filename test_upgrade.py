"""
Automated Test Suite for Human Psychology Upgrade
Tests all components to ensure production readiness
"""

import json
from typing import Dict


def test_human_psychology_layer():
    """Test HumanPsychologyLayer functionality"""
    print("\n" + "="*80)
    print("TEST 1: Human Psychology Layer")
    print("="*80)
    
    from human_psychology_layer import (
        HumanPsychologyLayer, ClearAction, RiskLevel, 
        SetupQuality, HoldingPeriod
    )
    
    layer = HumanPsychologyLayer(default_capital=10000)
    
    # Test 1.1: Clear action mapping
    print("\n1.1 Testing clear action determination...")
    action = layer.determine_clear_action("BUY", 75.0, "LOW")
    assert action == ClearAction.BUY, "Should map BUY with high confidence to BUY"
    print(f"   ✓ High confidence BUY → {action.value}")
    
    action = layer.determine_clear_action("BUY", 35.0, "HIGH")
    assert action in [ClearAction.WAIT, ClearAction.DO_NOT_TRADE], "Should block low confidence"
    print(f"   ✓ Low confidence BUY → {action.value}")
    
    # Test 1.2: Risk level calculation
    print("\n1.2 Testing risk level calculation...")
    risk = layer.calculate_risk_level(80.0, 30.0, "Excellent")
    assert risk == RiskLevel.LOW, "High confidence + low volatility = LOW risk"
    print(f"   ✓ High confidence, low volatility → {risk.value}")
    
    risk = layer.calculate_risk_level(45.0, 85.0, "Poor")
    assert risk == RiskLevel.HIGH, "Low confidence + high volatility = HIGH risk"
    print(f"   ✓ Low confidence, high volatility → {risk.value}")
    
    # Test 1.3: Setup quality assessment
    print("\n1.3 Testing setup quality assessment...")
    quality = layer.assess_setup_quality(85.0, 80.0, 90.0)
    assert quality == SetupQuality.EXCELLENT, "All high scores = EXCELLENT"
    print(f"   ✓ High scores across metrics → {quality.value}")
    
    quality = layer.assess_setup_quality(45.0, 40.0, 35.0)
    assert quality == SetupQuality.WEAK, "All low scores = WEAK"
    print(f"   ✓ Low scores across metrics → {quality.value}")
    
    # Test 1.4: Beginner friendliness
    print("\n1.4 Testing beginner friendliness check...")
    is_beginner = layer.is_beginner_friendly(RiskLevel.LOW, 75.0, 40.0)
    assert is_beginner == True, "Low risk + high confidence = beginner friendly"
    print(f"   ✓ Low risk, high confidence → Beginner friendly: {is_beginner}")
    
    is_beginner = layer.is_beginner_friendly(RiskLevel.HIGH, 80.0, 30.0)
    assert is_beginner == False, "High risk = not beginner friendly"
    print(f"   ✓ High risk → Beginner friendly: {is_beginner}")
    
    # Test 1.5: Worst-case loss calculation
    print("\n1.5 Testing worst-case loss calculation...")
    loss = layer.calculate_worst_case_loss(2500.0, 2400.0, 10000.0)
    assert loss['loss_amount'] == 400.0, "Should calculate correct loss amount"
    assert loss['loss_percentage'] == 4.0, "Should calculate correct percentage"
    assert loss['num_shares'] == 4, "Should calculate correct share count"
    print(f"   ✓ Loss calculation: ₹{loss['loss_amount']} ({loss['loss_percentage']}%)")
    
    # Test 1.6: Holding period determination
    print("\n1.6 Testing holding period determination...")
    period = layer.determine_holding_period("3-7 days")
    assert period == HoldingPeriod.SWING, "3-7 days = SWING"
    print(f"   ✓ '3-7 days' → {period.value}")
    
    period = layer.determine_holding_period("1 day")
    assert period == HoldingPeriod.INTRADAY, "1 day = INTRADAY"
    print(f"   ✓ '1 day' → {period.value}")
    
    print("\n✅ TEST 1 PASSED - Human Psychology Layer working correctly\n")
    return True


def test_natural_language_engine():
    """Test NaturalLanguageEngine functionality"""
    print("="*80)
    print("TEST 2: Natural Language Engine")
    print("="*80)
    
    from natural_language_engine import NaturalLanguageEngine
    
    engine = NaturalLanguageEngine()
    
    # Test 2.1: Why summary generation
    print("\n2.1 Testing 'why' summary generation...")
    why = engine.generate_why_summary("BUY", "Strong Bullish", 75.0, "UPTREND", "Bullish")
    assert "upward" in why.lower() or "bullish" in why.lower(), "Should explain bullish rationale"
    assert len(why) > 20, "Should be substantial explanation"
    print(f"   ✓ Generated: {why[:80]}...")
    
    # Test 2.2: What if wrong message
    print("\n2.2 Testing 'what if wrong' message...")
    wrong = engine.generate_what_if_wrong("BUY", 2400.0, "₹500.00 (5.0%)")
    assert "2400" in wrong, "Should mention stop loss price"
    assert "500" in wrong, "Should mention loss amount"
    assert "exit" in wrong.lower(), "Should mention exit strategy"
    print(f"   ✓ Generated: {wrong[:80]}...")
    
    # Test 2.3: Patience guidance
    print("\n2.3 Testing patience guidance...")
    patience = engine.generate_patience_guidance("BUY", "SWING", 65.0)
    assert len(patience) > 20, "Should provide substantial guidance"
    print(f"   ✓ Generated: {patience[:80]}...")
    
    # Test 2.4: Emotional safety message
    print("\n2.4 Testing emotional safety message...")
    safety = engine.generate_emotional_safety("LOW", True, 75.0)
    assert "low" in safety.lower() or "safe" in safety.lower(), "Should mention low risk"
    print(f"   ✓ Generated: {safety[:80]}...")
    
    safety_high = engine.generate_emotional_safety("HIGH", False, 55.0)
    assert "high" in safety_high.lower() or "risk" in safety_high.lower(), "Should warn about high risk"
    print(f"   ✓ High risk: {safety_high[:80]}...")
    
    # Test 2.5: Full narrative
    print("\n2.5 Testing full narrative generation...")
    narrative = engine.generate_full_narrative(
        "BUY", "Strong Bullish", 75.0, "UPTREND", "Bullish",
        2400.0, "₹500.00 (5.0%)", "SWING", "LOW", True
    )
    assert 'why_this_trade_summary' in narrative
    assert 'what_if_wrong_message' in narrative
    assert 'patience_guidance' in narrative
    assert 'emotional_safety_message' in narrative
    print(f"   ✓ Full narrative generated with {len(narrative)} components")
    
    print("\n✅ TEST 2 PASSED - Natural Language Engine working correctly\n")
    return True


def test_timeframe_intelligence():
    """Test TimeframeIntelligence functionality"""
    print("="*80)
    print("TEST 3: Timeframe Intelligence")
    print("="*80)
    
    from timeframe_intelligence import (
        TimeframeIntelligence, MarketCondition, TradeSuitability
    )
    
    intel = TimeframeIntelligence()
    
    # Test 3.1: Market condition classification
    print("\n3.1 Testing market condition classification...")
    condition = intel.classify_market_condition("STRONG_UPTREND", 30.0, 75.0)
    assert condition == MarketCondition.TRENDING, "Strong trend = TRENDING"
    print(f"   ✓ Strong uptrend, low volatility → {condition.value}")
    
    condition = intel.classify_market_condition("RANGE_BOUND", 45.0, 35.0)
    assert condition == MarketCondition.RANGEBOUND, "Range bound = RANGEBOUND"
    print(f"   ✓ Range bound → {condition.value}")
    
    condition = intel.classify_market_condition("UNKNOWN", 85.0, 40.0)
    assert condition == MarketCondition.VOLATILE, "High volatility = VOLATILE"
    print(f"   ✓ High volatility → {condition.value}")
    
    # Test 3.2: Trade suitability assessment
    print("\n3.2 Testing trade suitability assessment...")
    suitability = intel.assess_trade_suitability("LOW", 75.0, "TRENDING", "STRONG")
    assert suitability == TradeSuitability.BEGINNER, "Low risk + strong setup = BEGINNER"
    print(f"   ✓ Low risk, strong setup → {suitability.value}")
    
    suitability = intel.assess_trade_suitability("HIGH", 55.0, "CHOPPY", "WEAK")
    assert suitability == TradeSuitability.AVOID, "High risk + choppy = AVOID"
    print(f"   ✓ High risk, choppy market → {suitability.value}")
    
    suitability = intel.assess_trade_suitability("MEDIUM", 65.0, "TRENDING", "FAIR")
    assert suitability == TradeSuitability.INTERMEDIATE, "Medium risk = INTERMEDIATE"
    print(f"   ✓ Medium risk, trending → {suitability.value}")
    
    print("\n✅ TEST 3 PASSED - Timeframe Intelligence working correctly\n")
    return True


def test_safety_layer():
    """Test SafetyLayer functionality"""
    print("="*80)
    print("TEST 4: Safety Layer")
    print("="*80)
    
    from safety_layer import SafetyLayer
    
    safety = SafetyLayer()
    
    # Test 4.1: Trade blocking logic
    print("\n4.1 Testing trade blocking logic...")
    should_block = safety.should_block_trade(35.0, "MEDIUM", 50.0, "TRENDING", "FAIR")
    assert should_block == True, "Should block low confidence (< 40%)"
    print(f"   ✓ Low confidence (35%) → Blocked: {should_block}")
    
    should_block = safety.should_block_trade(75.0, "LOW", 40.0, "TRENDING", "STRONG")
    assert should_block == False, "Should allow good setup"
    print(f"   ✓ Good setup → Blocked: {should_block}")
    
    should_block = safety.should_block_trade(55.0, "HIGH", 90.0, "VOLATILE", "FAIR")
    assert should_block == True, "Should block extreme volatility"
    print(f"   ✓ Extreme volatility → Blocked: {should_block}")
    
    # Test 4.2: Block reason generation
    print("\n4.2 Testing block reason generation...")
    reason = safety.generate_block_reason(35.0, "MEDIUM", 50.0, "TRENDING", "FAIR")
    assert reason is not None, "Should provide reason for blocking"
    assert "confidence" in reason.lower() or "low" in reason.lower(), "Should mention confidence"
    print(f"   ✓ Block reason: {reason[:80]}...")
    
    reason = safety.generate_block_reason(75.0, "LOW", 40.0, "TRENDING", "STRONG")
    assert reason is None, "Should return None for allowed trades"
    print(f"   ✓ Good trade → No block reason (None)")
    
    # Test 4.3: Safety package creation
    print("\n4.3 Testing complete safety package...")
    package = safety.create_safety_package(75.0, "LOW", 40.0, "TRENDING", "STRONG", True)
    assert package['trade_allowed'] == True, "Should allow good trade"
    assert package['block_trade_reason'] is None, "Should have no block reason"
    assert 'disclaimer' in package, "Should include disclaimer"
    assert 'beginner_safety_status' in package, "Should include safety status"
    print(f"   ✓ Safety package: trade_allowed={package['trade_allowed']}")
    print(f"   ✓ Safety status: {package['beginner_safety_status'][:60]}...")
    
    print("\n✅ TEST 4 PASSED - Safety Layer working correctly\n")
    return True


def test_json_output_format():
    """Test JSON output format compliance"""
    print("="*80)
    print("TEST 5: JSON Output Format")
    print("="*80)
    
    # Load the demo output
    print("\n5.1 Loading demo output JSON...")
    try:
        with open('c:/python/human_psychology/demo_output.json', 'r', encoding='utf-8') as f:
            output = json.load(f)
        print(f"   ✓ JSON loaded successfully ({len(json.dumps(output))} bytes)")
    except Exception as e:
        print(f"   ✗ Failed to load JSON: {e}")
        return False
    
    # Test 5.2: Required top-level fields
    print("\n5.2 Checking required top-level fields...")
    required_fields = [
        'symbol', 'overall_market_state', 'overall_risk_environment',
        'recommended_action', 'confidence_percent', 'beginner_safety_status',
        'trade_allowed', 'block_trade_reason', 'timeframes', 'disclaimer'
    ]
    for field in required_fields:
        assert field in output, f"Missing required field: {field}"
        print(f"   ✓ {field}: present")
    
    # Test 5.3: Timeframe structure
    print("\n5.3 Checking timeframe structure...")
    assert len(output['timeframes']) > 0, "Should have at least one timeframe"
    print(f"   ✓ {len(output['timeframes'])} timeframes present")
    
    for tf_label, tf_data in output['timeframes'].items():
        required_tf_fields = [
            'clear_action', 'risk_level', 'setup_quality', 'beginner_friendly',
            'holding_period_label', 'confidence_percent', 'worst_case_loss_estimate',
            'why_this_trade_summary', 'what_if_wrong_message', 'patience_guidance',
            'emotional_safety_message', 'market_condition', 'trade_suitability'
        ]
        for field in required_tf_fields:
            assert field in tf_data, f"Missing timeframe field in {tf_label}: {field}"
        print(f"   ✓ {tf_label}: all required fields present")
    
    # Test 5.4: Enum value validation
    print("\n5.4 Validating enum values...")
    valid_actions = ['BUY', 'SELL', 'WAIT', 'DO NOT TRADE']
    valid_risks = ['LOW', 'MEDIUM', 'HIGH']
    valid_qualities = ['WEAK', 'FAIR', 'STRONG', 'EXCELLENT']
    valid_conditions = ['TRENDING', 'RANGEBOUND', 'VOLATILE', 'CHOPPY']
    valid_suitability = ['BEGINNER', 'INTERMEDIATE', 'ADVANCED', 'AVOID']
    
    assert output['recommended_action'] in valid_actions, "Invalid recommended_action"
    print(f"   ✓ recommended_action: {output['recommended_action']}")
    
    assert output['overall_risk_environment'] in valid_risks, "Invalid risk level"
    print(f"   ✓ overall_risk_environment: {output['overall_risk_environment']}")
    
    for tf_label, tf_data in output['timeframes'].items():
        assert tf_data['clear_action'] in valid_actions, f"Invalid action in {tf_label}"
        assert tf_data['risk_level'] in valid_risks, f"Invalid risk in {tf_label}"
        assert tf_data['setup_quality'] in valid_qualities, f"Invalid quality in {tf_label}"
        assert tf_data['market_condition'] in valid_conditions, f"Invalid condition in {tf_label}"
        assert tf_data['trade_suitability'] in valid_suitability, f"Invalid suitability in {tf_label}"
    print(f"   ✓ All enum values valid across all timeframes")
    
    # Test 5.5: Data types
    print("\n5.5 Validating data types...")
    assert isinstance(output['confidence_percent'], (int, float)), "confidence_percent should be numeric"
    assert isinstance(output['trade_allowed'], bool), "trade_allowed should be boolean"
    print(f"   ✓ confidence_percent: {type(output['confidence_percent']).__name__}")
    print(f"   ✓ trade_allowed: {type(output['trade_allowed']).__name__}")
    
    for tf_label, tf_data in output['timeframes'].items():
        assert isinstance(tf_data['confidence_percent'], (int, float)), "Confidence should be numeric"
        assert isinstance(tf_data['beginner_friendly'], bool), "beginner_friendly should be boolean"
    print(f"   ✓ All timeframe data types correct")
    
    print("\n✅ TEST 5 PASSED - JSON output format compliant\n")
    return True


def run_all_tests():
    """Run all tests"""
    print("\n" + "="*80)
    print("AUTOMATED TEST SUITE - Human Psychology Upgrade")
    print("="*80)
    print("\nRunning comprehensive tests to verify production readiness...\n")
    
    results = []
    
    try:
        results.append(("Human Psychology Layer", test_human_psychology_layer()))
    except Exception as e:
        print(f"\n✗ TEST 1 FAILED: {e}\n")
        results.append(("Human Psychology Layer", False))
    
    try:
        results.append(("Natural Language Engine", test_natural_language_engine()))
    except Exception as e:
        print(f"\n✗ TEST 2 FAILED: {e}\n")
        results.append(("Natural Language Engine", False))
    
    try:
        results.append(("Timeframe Intelligence", test_timeframe_intelligence()))
    except Exception as e:
        print(f"\n✗ TEST 3 FAILED: {e}\n")
        results.append(("Timeframe Intelligence", False))
    
    try:
        results.append(("Safety Layer", test_safety_layer()))
    except Exception as e:
        print(f"\n✗ TEST 4 FAILED: {e}\n")
        results.append(("Safety Layer", False))
    
    try:
        results.append(("JSON Output Format", test_json_output_format()))
    except Exception as e:
        print(f"\n✗ TEST 5 FAILED: {e}\n")
        results.append(("JSON Output Format", False))
    
    # Summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80 + "\n")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "PASSED" if result else "FAILED"
        symbol = "✓" if result else "✗"
        print(f"  {symbol} {name}: {status}")
    
    print(f"\n  Total: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n" + "="*80)
        print("🎉 ALL TESTS PASSED - PRODUCTION READY!")
        print("="*80 + "\n")
        return True
    else:
        print("\n" + "="*80)
        print("⚠️  SOME TESTS FAILED - REVIEW NEEDED")
        print("="*80 + "\n")
        return False


if __name__ == "__main__":
    import sys
    success = run_all_tests()
    sys.exit(0 if success else 1)
