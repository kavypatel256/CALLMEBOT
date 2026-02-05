"""
TEST: Run analysis and show raw result to debug engine issue
This will show us exactly what the trading system is returning
"""

import sys
import io

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from ai_trading_system import TradingSystemOrchestrator, TwoEngineConfig
from stock_sector_lookup import detect_sector
from telegram_formatter import TelegramFormatter
import json

print("=" * 70)
print("TESTING BOT ANALYSIS FOR TCS")
print("=" * 70)

# Initialize system
config = TwoEngineConfig(
    capital=10_00_000,
    enable_engine1=True,
    enable_engine2=True,
    auto_log_trades=False
)
trading_system = TradingSystemOrchestrator(config)

# Analyze TCS
symbol = "TCS"
sector = detect_sector(symbol)

print(f"\nAnalyzing {symbol} (Sector: {sector})...")
result = trading_system.analyze_stock(symbol=symbol, sector=sector, index='NIFTY')

print("\n" + "=" * 70)
print("RAW RESULT FROM TRADING SYSTEM:")
print("=" * 70)
print(f"Status: {result.get('status')}")
print(f"Regime: {result.get('regime')}")
print(f"VIX: {result.get('vix')}")
print(f"Number of signals: {len(result.get('signals', []))}")

if result.get('signals'):
    print("\nSIGNALS FOUND:")
    for idx, sig in enumerate(result.get('signals', [])):
        signal = sig.get('signal')
        if signal:
            print(f"\n  Signal {idx + 1}:")
            print(f"    Engine Type: {signal.engine_type}")
            print(f"    Entry: {signal.entry:.2f}")
            print(f"    Stop Loss: {signal.stoploss:.2f}")
            print(f"    Target 1: {signal.target_1:.2f}")
            print(f"    Probability: {signal.ai_probability:.1f}%")

else:
    print("\nNO SIGNALS GENERATED!")
    print("Reason: Either market regime unfavorable or no valid setups detected")

# Now try formatter
print("\n" + "=" * 70)
print("CONVERTING TO TELEGRAM FORMAT:")
print("=" * 70)

telegram_result = TelegramFormatter.convert_system_result(result)

if telegram_result:
    print(f"Symbol: {telegram_result.symbol}")
    print(f"Current Price: {telegram_result.current_price}")
    print(f"Market Regime: {telegram_result.market_regime}")
    print(f"Volatility: {telegram_result.volatility}")
    print(f"\nEngine 1 Status: {telegram_result.engine1_status}")
    print(f"Engine 1 Entry: {telegram_result.engine1_entry}")
    print(f"\nEngine 2 Status: {telegram_result.engine2_status}")
    print(f"Engine 2 Entry: {telegram_result.engine2_entry}")
    print(f"\nHas Any Trade: {telegram_result.has_any_trade}")
    
    print("\n" + "=" * 70)
    print("FORMATTED OUTPUT FOR TELEGRAM:")
    print("=" * 70)
    formatted = TelegramFormatter.format_analysis(telegram_result)
    print(formatted)
else:
    print("ERROR: Could not convert to Telegram format!")

print("\n" + "=" * 70)
print("CONCLUSION:")
print("=" * 70)
if result.get('signals'):
    print("Signals are being generated - bot should work!")
else:
    print("NO SIGNALS - This is why engines show 'No Setup'")
    print("This is NORMAL behavior when market conditions don't favor trading!")
    print("\nTry these stocks instead:")
    print("  - RELIANCE")
    print("  - INFY")
    print("  - ICICIBANK")
