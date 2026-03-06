#!/bin/bash
# Setup cron job untuk autopost Telegram

echo "Setup Cron Job Autopost Telegram"
echo "================================="

# Install cron jika belum
if ! command -v crontab &> /dev/null; then
    apt-get update
    apt-get install -y cron
fi

# Path ke script
SCRIPT_PATH="/root/.openclaw/workspace/telegram_bot/telegram_poster.py"
LOG_PATH="/root/.openclaw/workspace/telegram_bot/cron.log"

# Cron jobs untuk posting random (3-5 kali sehari)
# Jam: 06:00, 10:00, 14:00, 18:00, 22:00
CRON_JOBS="# Telegram Autopost Bot
# Posting otomatis jam 6, 10, 14, 18, 22
0 6 * * * cd /root/.openclaw/workspace/telegram_bot && python3 telegram_poster.py >> $LOG_PATH 2>&1
0 10 * * * cd /root/.openclaw/workspace/telegram_bot && python3 telegram_poster.py >> $LOG_PATH 2>&1
0 14 * * * cd /root/.openclaw/workspace/telegram_bot && python3 telegram_poster.py >> $LOG_PATH 2>&1
0 18 * * * cd /root/.openclaw/workspace/telegram_bot && python3 telegram_poster.py >> $LOG_PATH 2>&1
0 22 * * * cd /root/.openclaw/workspace/telegram_bot && python3 telegram_poster.py >> $LOG_PATH 2>&1
"

# Install cron jobs
echo "$CRON_JOBS" | crontab -

# Start cron service
service cron start

echo "✅ Cron job terinstall!"
echo ""
echo "Jadwal posting:"
echo "- 06:00 pagi"
echo "- 10:00 pagi"
echo "- 14:00 siang"
echo "- 18:00 sore"
echo "- 22:00 malam"
echo ""
echo "Log file: $LOG_PATH"
echo ""
echo "Command untuk cek cron:"
echo "  crontab -l"
echo ""
echo "Command untuk hapus cron:"
echo "  crontab -r"
