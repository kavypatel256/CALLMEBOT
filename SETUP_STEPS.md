# STEP-BY-STEP SETUP GUIDE

## ✅ Step 1: Dependencies (DONE!)
Dependencies are already installed ✅

## 🤖 Step 2: Get Your Telegram Bot Token

### Option A: Automatic Setup (Recommended)
```bash
python setup_telegram_bot.py
```
This will guide you through the process!

### Option B: Manual Setup

1. **Open Telegram** (phone or computer)

2. **Search for:** `@BotFather`

3. **Start chat** and send: `/newbot`

4. **Follow prompts:**
   - Name: `My Trading Bot` (or any name you like)
   - Username: `my_trading_bot` (must end with 'bot')

5. **Copy the token** BotFather gives you
   - Looks like: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`

6. **Create .env file:**
   ```bash
   copy .env.example .env
   ```

7. **Edit .env** (use Notepad) and replace:
   ```
   TELEGRAM_BOT_TOKEN=your_bot_token_here
   ```
   with your actual token:
   ```
   TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
   ```

## 🚀 Step 3: Run Your Bot

```bash
python telegram_bot.py
```

You should see:
```
✅ Trading Bot started successfully!
📱 Bot is now running and ready to analyze stocks.
```

## 💬 Step 4: Use Your Bot

1. Open Telegram
2. Search for your bot (the username you created)
3. Click START
4. Send: `RELIANCE`
5. Wait 10-15 seconds
6. Get your analysis! 📊

## 🎯 Quick Commands

```bash
# Setup token
python setup_telegram_bot.py

# Run bot
python telegram_bot.py

# Test formatter (optional)
python test_telegram_formatter.py
```

## ❓ Need Help?

See [TELEGRAM_BOT_GUIDE.md](file:///c:/python/human_psychology_backup/TELEGRAM_BOT_GUIDE.md) for:
- Detailed troubleshooting
- Advanced features
- FAQ
