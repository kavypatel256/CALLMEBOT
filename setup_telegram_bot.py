"""
TELEGRAM BOT TOKEN SETUP
This script will help you set up your .env file with the bot token
"""

import os
import sys
import io

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

print("=" * 70)
print("TELEGRAM BOT TOKEN SETUP")
print("=" * 70)
print()

print("STEP 1: Create Your Telegram Bot")
print("-" * 70)
print("1. Open Telegram on your phone or computer")
print("2. Search for: @BotFather")
print("3. Click START")
print("4. Send this command: /newbot")
print("5. Follow the prompts:")
print("   - Choose a name (e.g., 'My Trading Bot')")
print("   - Choose a username (must end with 'bot', e.g., 'my_trading_bot')")
print()
print("6. BotFather will give you a TOKEN")
print("   It looks like: 1234567890:ABCdefGHIjklMNOpqrsTUVwxyz")
print()
print("IMPORTANT: Keep this token SECRET!")
print()

token = input("Paste your bot token here: ").strip()

if not token:
    print("\nNo token provided. Exiting...")
    exit(1)

if ':' not in token or len(token) < 30:
    print("\nThat doesn't look like a valid token.")
    print("A valid token looks like: 1234567890:ABCdefGHIjklMNOpqrsTUVwxyz")
    print()
    retry = input("Continue anyway? (y/n): ").strip().lower()
    if retry != 'y':
        print("Exiting...")
        exit(1)

# Create .env file
env_content = f"""# Telegram Bot Configuration
# KEEP THIS FILE SECRET - DO NOT COMMIT TO GIT!

TELEGRAM_BOT_TOKEN={token}
"""

env_path = ".env"

if os.path.exists(env_path):
    print()
    print(f"File {env_path} already exists!")
    overwrite = input("Overwrite it? (y/n): ").strip().lower()
    if overwrite != 'y':
        print("Exiting without changes...")
        exit(0)

with open(env_path, 'w') as f:
    f.write(env_content)

print()
print("=" * 70)
print("SUCCESS! Your .env file has been created!")
print("=" * 70)
print()
print("NEXT STEP: Run your bot")
print("-" * 70)
print("Run this command:")
print()
print("    python telegram_bot.py")
print()
print("Then open Telegram and search for your bot!")
print("Send any stock symbol like: RELIANCE")
print()
print("=" * 70)
