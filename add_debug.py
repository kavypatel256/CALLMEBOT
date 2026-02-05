"""
Quick script to add debug logging to see why engines aren't showing
"""

import sys

# Read the current file
with open('telegram_bot.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Add debug logging after line where we get the result
old_code = '''            )
            
            # Check for errors'''

new_code = '''            )
            
            # DEBUG: Log the result to see what we're getting
            logger.info(f"Analysis result for {symbol}:")
            logger.info(f"  Status: {result.get('status')}")
            logger.info(f"  Number of signals: {len(result.get('signals', []))}")
            if result.get('signals'):
                for idx, sig in enumerate(result.get('signals', [])):
                    signal = sig.get('signal')
                    if signal:
                        logger.info(f"  Signal {idx + 1}: Engine={signal.engine_type}, Entry={signal.entry:.2f}")
            
            # Check for errors'''

content = content.replace(old_code, new_code)

# Write back
with open('telegram_bot.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Added debug logging to telegram_bot.py")
print("Now restart the bot and send it a stock symbol")
print("Check the console output to see what signals are being detected!")
