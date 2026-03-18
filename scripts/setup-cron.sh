#!/bin/bash

# Daily Brief WhatsApp Automation - Cron Setup Script
# This script sets up automated daily execution of the news brief

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
AUTOMATION_SCRIPT="$SCRIPT_DIR/daily-brief-automation.py"
LOG_DIR="$PROJECT_DIR/logs"

echo "🔧 Setting up Daily Brief WhatsApp Automation..."
echo "📁 Project Directory: $PROJECT_DIR"
echo "🐍 Automation Script: $AUTOMATION_SCRIPT"

# Create logs directory if it doesn't exist
mkdir -p "$LOG_DIR"

# Make scripts executable
chmod +x "$AUTOMATION_SCRIPT"
chmod +x "$0"

# Check if Python3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 is not installed. Please install Python3 first."
    exit 1
fi

# Check if pip is available
if ! command -v pip3 &> /dev/null && ! command -v pip &> /dev/null; then
    echo "❌ pip is not installed. Please install pip first."
    exit 1
fi

# Install required Python packages
echo "📦 Installing required Python packages..."
pip3 install requests beautifulsoup4 python-dotenv twilio

# Check if .env file exists
ENV_FILE="$SCRIPT_DIR/.env"
if [ ! -f "$ENV_FILE" ]; then
    echo "⚠️  .env file not found. Please copy .env.example to .env and configure your settings."
    echo "   cp $SCRIPT_DIR/.env.example $ENV_FILE"
    echo "   Then edit $ENV_FILE with your WhatsApp API credentials."
fi

# Create cron job entry
CRON_TIME="${1:-08:00}"  # Default to 8:00 AM, or use first argument
CRON_JOB="0 8 * * * cd '$PROJECT_DIR' && python3 '$AUTOMATION_SCRIPT' >> '$LOG_DIR/cron.log' 2>&1"

# Convert time format if provided (e.g., 08:30)
if [[ "$CRON_TIME" =~ ^([0-9]{1,2}):([0-9]{2})$ ]]; then
    HOUR="${BASH_REMATCH[1]}"
    MINUTE="${BASH_REMATCH[2]}"
    CRON_JOB="$MINUTE $HOUR * * * cd '$PROJECT_DIR' && python3 '$AUTOMATION_SCRIPT' >> '$LOG_DIR/cron.log' 2>&1"
fi

echo "⏰ Setting up cron job to run daily at $CRON_TIME"
echo "📝 Cron job: $CRON_JOB"

# Backup existing crontab
echo "💾 Backing up existing crontab..."
crontab -l > "$SCRIPT_DIR/crontab_backup_$(date +%Y%m%d_%H%M%S).txt" 2>/dev/null || echo "No existing crontab found."

# Add new cron job (remove any existing daily-brief-automation jobs first)
echo "🔄 Adding new cron job..."
(crontab -l 2>/dev/null | grep -v "daily-brief-automation.py"; echo "$CRON_JOB") | crontab -

echo "✅ Cron job added successfully!"

# Test the automation script
echo "🧪 Testing the automation script..."
if python3 "$AUTOMATION_SCRIPT" --test 2>/dev/null; then
    echo "✅ Automation script test passed!"
else
    echo "⚠️  Automation script test failed. Please check your configuration."
    echo "   Make sure to configure your .env file with valid WhatsApp API credentials."
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "📋 Next steps:"
echo "1. Configure your .env file: $ENV_FILE"
echo "2. Test manually: python3 '$AUTOMATION_SCRIPT'"
echo "3. Check logs: tail -f '$LOG_DIR/daily-brief-automation.log'"
echo "4. View cron jobs: crontab -l"
echo "5. Remove cron job (if needed): crontab -e"
echo ""
echo "📱 Your daily news brief will be sent to WhatsApp every day at $CRON_TIME"