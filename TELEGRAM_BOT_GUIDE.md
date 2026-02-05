# Telegram Bot Setup Guide

Complete step-by-step guide to set up and run your AI Trading Telegram Bot.

---

## 📋 Prerequisites

- Python 3.8 or higher
- Existing AI Trading System installed
- Telegram account
- Internet connection

---

## 🤖 Step 1: Create Telegram Bot

1. **Open Telegram** on your phone or computer

2. **Search for BotFather:**
   - Search for `@BotFather` in Telegram
   - Start a chat with BotFather

3. **Create new bot:**
   ```
   Send: /newbot
   ```

4. **Name your bot:**
   - BotFather will ask for a name
   - Example: "My AI Trading Bot"

5. **Choose username:**
   - Must end with "bot"
   - Example: "my_ai_trading_bot"

6. **Get your token:**
   - BotFather will give you a token
   - It looks like: `1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`
   - **Keep this token secret!** 🔒

---

## ⚙️ Step 2: Install Dependencies

Open your terminal/command prompt and navigate to the project directory:

```bash
cd c:\python\human_psychology_backup
```

Install Telegram bot dependencies:

```bash
pip install -r requirements_telegram.txt
```

This installs:
- `python-telegram-bot` - Telegram API library
- `python-dotenv` - Environment variable management

---

## 🔧 Step 3: Configure Bot Token

1. **Copy the example file:**
   ```bash
   copy .env.example .env
   ```

2. **Edit `.env` file:**
   - Open `.env` in any text editor
   - Replace `your_bot_token_here` with your actual token from BotFather
   
   Example:
   ```
   TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
   ```

3. **Save the file**

⚠️ **Important:** Never commit `.env` to version control!

---

## 🚀 Step 4: Run the Bot

Start the bot:

```bash
python telegram_bot.py
```

You should see:
```
✅ Trading Bot started successfully!
📱 Bot is now running and ready to analyze stocks.
⌨️  Press Ctrl+C to stop.
```

---

## 💬 Step 5: Test Your Bot

1. **Find your bot in Telegram:**
   - Search for your bot's username (e.g., @my_ai_trading_bot)

2. **Start the bot:**
   - Click "START" button or send `/start`
   - Bot should send welcome message

3. **Test with a stock:**
   - Send: `RELIANCE`
   - Wait 10-15 seconds for analysis
   - You should receive formatted analysis!

4. **Try more stocks:**
   - `TCS`
   - `HDFCBANK`
   - `TATAMOTORS`

---

## 📊 Understanding the Output

### Header Section
```
📊 ANALYZING: RELIANCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📈 Market Regime: Bullish
🟢 Volatility: Low (VIX: 13.5)
💰 Current Price: ₹1437.10
✅ Trade Status: Active Setups Found
```

### Engine 1 - Quick Profit (2-5 Days)
Short-term scalping/swing trades with:
- High probability (≥70%)
- Smaller, consistent gains
- Fixed targets

### Engine 2 - Big Runner (2-4 Weeks)
Position trades with:
- Trend-following approach
- Larger profit potential (40-80%+)
- Trailing stops

### Status Indicators
- ✅ **Active** - Setup triggered, ready to enter
- ⏳ **Waiting** - Setup forming, not yet triggered
- ⏸️ **No Setup** - No trade opportunity currently

---

## 🛠️ Troubleshooting

### Bot doesn't start
```
❌ ERROR: TELEGRAM_BOT_TOKEN not found
```
**Solution:** Check your `.env` file exists and has the correct token.

---

### "Unauthorized" error
```
telegram.error.Unauthorized
```
**Solution:** Your bot token is incorrect. Double-check the token from BotFather.

---

### No response from bot
**Possible causes:**
1. Bot script not running (check terminal)
2. No internet connection
3. Telegram servers having issues

**Solution:** 
- Restart the bot: Ctrl+C, then run `python telegram_bot.py` again
- Check internet connection

---

### "Failed to fetch stock data"
**Possible causes:**
1. Invalid stock symbol
2. Stock not listed on NSE/BSE
3. yfinance API issues

**Solution:**
- Verify stock symbol is correct
- Try another stock
- Wait a few minutes and retry

---

### Analysis takes too long
- First analysis may take 15-20 seconds (data fetching)
- Subsequent analyses should be faster (5-10 seconds)
- Depends on internet speed and yfinance API

---

## 🔒 Security Best Practices

1. **Never share your bot token** publicly
2. **Never commit `.env` to Git**
3. **Restrict bot access** to trusted users only
4. **Monitor bot usage** via logs

---

## 📈 Advanced Usage

### Running 24/7 on Server

To keep bot running continuously:

**Windows (using `nohup` alternative):**
```bash
start /B python telegram_bot.py > bot.log 2>&1
```

**Linux/Mac:**
```bash
nohup python telegram_bot.py > bot.log 2>&1 &
```

**Using screen (Linux):**
```bash
screen -S telegram_bot
python telegram_bot.py
# Press Ctrl+A, then D to detach
```

### Monitoring Logs

Bot logs are written to console. To save logs:
```bash
python telegram_bot.py > bot.log 2>&1
```

View logs in real-time:
```bash
tail -f bot.log
```

---

## 📝 Bot Commands

| Command | Description |
|---------|-------------|
| `/start` | Welcome message and instructions |
| `/help` | Detailed help and explanation |
| Any text | Analyzed as stock symbol |

---

## 🎯 Usage Examples

### Example 1: Banking Stock
```
User: HDFCBANK
Bot: [Analysis with both engines]
```

### Example 2: IT Stock
```
User: TCS
Bot: [Analysis with regime, volatility, setups]
```

### Example 3: Unknown Stock
```
User: RANDOMXYZ
Bot: ❌ Error analyzing RANDOMXYZ
     Unable to fetch data...
```

---

## ❓ FAQ

**Q: Can multiple people use the same bot?**  
A: Yes! Your bot can serve unlimited users simultaneously.

**Q: How much does it cost?**  
A: Telegram bots are completely free!

**Q: Can I customize the output format?**  
A: Yes! Edit `telegram_formatter.py` to change formatting.

**Q: How to stop the bot?**  
A: Press `Ctrl+C` in the terminal running the bot.

**Q: Can I add more commands?**  
A: Yes! Edit `telegram_bot.py` and add new command handlers.

**Q: Is trading advice from bot reliable?**  
A: The bot provides AI analysis for educational purposes only. Always do your own research and consult a financial advisor.

---

## 💡 Tips

1. **Start with known stocks** (RELIANCE, TCS, HDFCBANK) to test
2. **Check market regime** - avoid trading in unfavorable conditions
3. **Pay attention to probabilities** - higher is better
4. **Respect the stop-loss** - always use risk management
5. **VIX matters** - High volatility (>25) = higher risk

---

## 🆘 Support

For issues:
1. Check this guide first
2. Review error messages carefully
3. Check internet connection
4. Restart the bot
5. Contact system administrator if problems persist

---

## 🎉 Next Steps

Once your bot is working:
1. ✅ Test with multiple stocks
2. ✅ Familiarize yourself with output format
3. ✅ Share bot with trusted traders
4. ✅ Consider deploying on a cloud server for 24/7 access
5. ✅ Keep the system updated

---

**Happy Trading! 📈🚀**

*Remember: This bot is for educational and analytical purposes only. Always practice proper risk management.*
