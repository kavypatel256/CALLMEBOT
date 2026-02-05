@echo off
REM Telegram Bot Startup Script
REM This will start the bot and keep it running

echo ========================================
echo Starting Telegram Bot
echo ========================================
echo.

cd /d "%~dp0"

:START
echo [%date% %time%] Starting bot...
python telegram_bot.py

echo.
echo [%date% %time%] Bot stopped! Restarting in 5 seconds...
timeout /t 5 /nobreak
goto START
