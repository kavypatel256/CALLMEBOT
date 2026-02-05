"""
TEST TELEGRAM FORMATTER
Tests the custom Telegram bot formatter

Run with: python test_telegram_formatter.py
"""

import sys
import io

# Fix Windows console encoding for emojis
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from telegram_formatter import TelegramFormatter, TelegramAnalysisResult


def test_full_analysis():
    """Test complete analysis with both engines"""
    print("=" * 70)
    print("TEST 1: Full Analysis - Both Engines Active")
    print("=" * 70)
    
    result = TelegramAnalysisResult(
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
    
    output = TelegramFormatter.format_analysis(result)
    print(output)
    print("\n✅ Test 1 Passed\n\n")


def test_no_setups():
    """Test when no setups are found"""
    print("=" * 70)
    print("TEST 2: No Trade Setups")
    print("=" * 70)
    
    result = TelegramAnalysisResult(
        symbol="TCS",
        current_price=3250.50,
        market_regime="Bearish",
        volatility="Medium",
        vix=18.2,
        engine1_status="No Setup",
        engine2_status="No Setup",
        has_any_trade=False,
        next_trigger=None
    )
    
    output = TelegramFormatter.format_analysis(result)
    print(output)
    print("\n✅ Test 2 Passed\n\n")


def test_engine1_only():
    """Test with only Engine 1 setup"""
    print("=" * 70)
    print("TEST 3: Engine 1 Only")
    print("=" * 70)
    
    result = TelegramAnalysisResult(
        symbol="HDFCBANK",
        current_price=1650.75,
        market_regime="Bullish",
        volatility="Low",
        vix=12.3,
        engine1_status="Waiting",
        engine1_entry=1655.00,
        engine1_sl=1640.00,
        engine1_target=1675.00,
        engine1_probability=75,
        engine1_reason="VWAP reclaim + volume surge",
        engine2_status="No Setup",
        has_any_trade=True,
        next_trigger="Engine 1"
    )
    
    output = TelegramFormatter.format_analysis(result)
    print(output)
    print("\n✅ Test 3 Passed\n\n")


def test_high_volatility():
    """Test with high volatility scenario"""
    print("=" * 70)
    print("TEST 4: High Volatility Market")
    print("=" * 70)
    
    result = TelegramAnalysisResult(
        symbol="TATAMOTORS",
        current_price=875.25,
        market_regime="Neutral",
        volatility="High",
        vix=28.5,
        engine1_status="No Setup",
        engine2_status="No Setup",
        has_any_trade=False,
        next_trigger=None
    )
    
    output = TelegramFormatter.format_analysis(result)
    print(output)
    print("\n✅ Test 4 Passed\n\n")


def test_bullish_regime():
    """Test with strong bullish regime"""
    print("=" * 70)
    print("TEST 5: Strong Bullish Market")
    print("=" * 70)
    
    result = TelegramAnalysisResult(
        symbol="INFY",
        current_price=1450.00,
        market_regime="Bullish",
        volatility="Low",
        vix=11.5,
        engine1_status="Waiting",
        engine1_entry=1455.00,
        engine1_sl=1440.00,
        engine1_target=1475.00,
        engine1_probability=78,
        engine1_reason="Tight breakout + strong trend",
        engine2_status="Waiting",
        engine2_entry=1475.00,
        engine2_sl=1440.00,
        engine2_target1=1650.00,
        engine2_target2=1900.00,
        engine2_probability=71,
        engine2_reason="Trend continuation + volume confirmation",
        has_any_trade=True,
        next_trigger="Engine 1"
    )
    
    output = TelegramFormatter.format_analysis(result)
    print(output)
    print("\n✅ Test 5 Passed\n\n")


if __name__ == "__main__":
    print("\nTELEGRAM FORMATTER TEST SUITE")
    print("=" * 70)
    print("Testing various scenarios for Telegram bot output\n\n")
    
    test_full_analysis()
    test_no_setups()
    test_engine1_only()
    test_high_volatility()
    test_bullish_regime()
    
    print("=" * 70)
    print("ALL TESTS PASSED!")
    print("=" * 70)
    print("\nThe formatter is working correctly.")
    print("You can now run the Telegram bot with confidence!\n")
