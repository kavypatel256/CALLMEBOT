# 🤖 HOW TO RUN YOUR TELEGRAM BOT 24/7

## 🚀 Quick Start (Run Now)

### Option 1: Simple Start
```bash
python telegram_bot.py
```

### Option 2: Auto-Restart (Recommended)
Double-click: `start_bot.bat`

This will:
- ✅ Start the bot
- ✅ Auto-restart if it crashes
- ✅ Keep running until you close the window

---

## 💡 HOW TO KEEP IT RUNNING 24/7

### Method 1: Keep Your PC On (Easiest)
1. Double-click `start_bot.bat`
2. **DO NOT close the window**
3. Keep your PC running 24/7

**Pros:** Simple, free
**Cons:** PC must stay on, uses electricity

---

### Method 2: Windows Task Scheduler (Better)

**Run bot automatically on startup:**

1. **Open Task Scheduler**
   - Press `Win + R`
   - Type: `taskschd.msc`
   - Press Enter

2. **Create New Task**
   - Click "Create Basic Task"
   - Name: "Telegram Trading Bot"
   - Trigger: "When the computer starts"

3. **Action**
   - Action: "Start a program"
   - Program: `C:\python\human_psychology_backup\start_bot.bat`

4. **Settings**
   - ✅ Run whether user is logged on or not
   - ✅ Run with highest privileges
   - ✅ If task fails, restart every 1 minute

**Now bot starts automatically when PC boots!**

---

### Method 3: Cloud Hosting (Best for 24/7)

If you want TRUE 24/7 without keeping PC on:

#### **Free Options:**
1. **PythonAnywhere** (Free tier)
   - Upload your code
   - Install dependencies
   - Run bot as "Always-on task"
   - Free for 1 always-on task

2. **Heroku** (Free tier)
   - Deploy via Git
   - Free 550 hours/month
   - Runs 24/7

3. **Railway.app**
   - Free $5 credit/month
   - Easy deployment

#### **Paid Options ($5-10/month):**
- AWS EC2 (t2.micro)
- DigitalOcean Droplet
- Linode
- Vultr

---

## 📝 Deployment to Cloud (PythonAnywhere Example)

### Step 1: Create Account
Go to: https://www.pythonanywhere.com

### Step 2: Upload Files
Upload these files:
- `telegram_bot.py`
- `ai_trading_system.py`
- `stock_sector_lookup.py`
- `.env` (with your bot token)
- All other dependencies

### Step 3: Install Requirements
In PythonAnywhere console:
```bash
pip install --user python-telegram-bot yfinance pandas numpy scikit-learn python-dotenv
```

### Step 4: Create Always-On Task
- Go to "Tasks"
- Add new task
- Command: `python3 telegram_bot.py`

**Done! Bot runs 24/7 on cloud!**

---

## 🔍 Check If Bot Is Running

### On Your PC:
```powershell
tasklist | findstr python
```

If you see `python.exe`, bot is running!

### In Telegram:
Send `/start` to your bot. If it responds, it's running!

---

## 🛑 Stop the Bot

### If started with start_bot.bat:
- Close the command window

### If started with python command:
- Press `Ctrl + C` in terminal

### Kill all Python processes:
```powershell
taskkill /F /IM python.exe
```

---

## 📱 Test Your Bot

1. Open Telegram
2. Search for your bot
3. Send: `/start`
4. Follow prompts!

---

## ⚡ QUICK COMMAND REFERENCE

```powershell
# Start bot
python telegram_bot.py

# Start with auto-restart
start_bot.bat

# Kill all python
taskkill /F /IM python.exe

# Check if running
tasklist | findstr python
```

---

**Choose based on your needs:**
- **Test/Development**: Use `python telegram_bot.py`
- **Daily use on PC**: Use `start_bot.bat` + keep PC on
- **True 24/7**: Deploy to cloud (PythonAnywhere recommended)
