"""
DEMO: Show what bot looks like with REAL TRADING SIGNALS
This creates a mock example to show you what happens when engines find opportunities
"""

import sys
import io

# Fix Windows encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from telegram_formatter import TelegramFormatter, TelegramAnalysisResult

print("=" * 70)
print("TELEGRAM BOT OUTPUT - WITH REAL TRADING OPPORTUNITIES")
print("=" * 70)
print()

# Create a realistic example with BOTH engines having setups
example_with_trades = TelegramAnalysisResult(
    symbol="RELIANCE",
    current_price=2850.50,
    market_regime="Bullish",
    volatility="Low",
    vix=12.3,
    
    # ENGINE 1 - HAS OPPORTUNITY
    engine1_status="Waiting",
    engine1_entry=2862.00,
    engine1_sl=2838.00,
    engine1_target=2895.00,
    engine1_probability=75,
    engine1_reason="EMA20 pullback + volume surge",
    
    # ENGINE 2 - HAS OPPORTUNITY
    engine2_status="Waiting",
    engine2_entry=2920.00,
    engine2_sl=2835.00,
    engine2_target1=3150.00,
    engine2_target2=3400.00,
    engine2_probability=68,
    engine2_reason="Breakout retest + trend continuation",
    
    has_any_trade=True,
    next_trigger="Engine 1"
)

# Format and display
output = TelegramFormatter.format_analysis(example_with_trades)

print("THIS IS WHAT YOUR BOT SHOWS WHEN IT FINDS OPPORTUNITIES:")
print("=" * 70)
print()
print(output)
print()
print("=" * 70)

print()
print("EXPLANATION:")
print("=" * 70)
print()
print("ENGINE 1 (Quick Profit):")
print("  Status: Waiting - Setup is forming, waiting for price to reach entry")
print("  Entry: Rs 2862.00 - Buy when price reaches this level")
print("  SL: Rs 2838.00 - Exit if price falls to this (stop loss)")
print("  Target: Rs 2895.00 - Target profit level")
print("  Probability: 75% - AI confidence if this setup triggers")
print()
print("ENGINE 2 (Big Runner):")
print("  Status: Waiting - Larger position setup forming")
print("  Entry: Rs 2920.00 - Entry point for bigger move")
print("  SL: Rs 2835.00 - Risk management level")
print("  Target 1: Rs 3150.00 - First profit target")
print("  Target 2: Rs 3400.00 - Extended profit target")
print("  Probability: 68% - AI confidence for this setup")
print()
print("=" * 70)
print()
print("TO SEE THIS IN YOUR BOT:")
print("  1. Send RELIANCE to your Telegram bot")
print("  2. Wait for analysis")
print("  3. If market conditions are good, you'll see similar output!")
print()
print("If you see 'No Setup' - it means wait for better opportunities")
print("The AI only shows entries when conditions are favorable!")
print()
