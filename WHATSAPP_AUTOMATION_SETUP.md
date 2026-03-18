# WhatsApp Daily Brief Automation Setup Guide

This guide will help you set up automated daily news briefs delivered to your WhatsApp. The system runs daily at a scheduled time and sends a personalized news summary based on your interests.

## 📋 Overview

**What it does:**
- Automatically generates daily news brief using your interests
- Formats news for WhatsApp (with emojis and proper formatting)
- Sends via multiple WhatsApp API options (Twilio, Meta, Webhook)
- Runs on a schedule (cron job) without manual intervention
- Logs all activities for monitoring

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
# Navigate to your project directory
cd /Users/saukumar/Documents/my-stuffs/scripts

# Install Python packages
pip3 install requests beautifulsoup4 python-dotenv twilio

# Make scripts executable
chmod +x *.py *.sh
```

### Step 2: Configure WhatsApp Integration

Choose ONE of the following options:

#### Option A: Twilio (Recommended - Easiest)
1. Sign up at [Twilio Console](https://console.twilio.com/)
2. Get WhatsApp sandbox access
3. Note down: Account SID, Auth Token, WhatsApp From number

#### Option B: Meta WhatsApp Business API
1. Create a Meta Developer account
2. Set up WhatsApp Business API
3. Get Access Token and Phone Number ID

#### Option C: Custom Webhook
1. Use your existing WhatsApp service
2. Ensure it accepts POST requests with JSON payload

### Step 3: Configure Environment

```bash
# Copy the example configuration
cp .env.example .env

# Edit with your settings
nano .env
```

**Sample .env configuration for Twilio:**
```env
YOUR_PHONE_NUMBER=+1234567890
WHATSAPP_METHOD=twilio
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
```

### Step 4: Test the System

```bash
# Test without sending messages
python3 test_automation.py

# Test with actual WhatsApp message
python3 test_automation.py --send-test-message
```

### Step 5: Setup Automation

```bash
# Setup daily automation (runs at 8:00 AM by default)
./setup-cron.sh

# Or specify custom time (e.g., 7:30 AM)
./setup-cron.sh 07:30
```

## 📱 WhatsApp Integration Options

### 1. Twilio WhatsApp API (Recommended)

**Pros:**
- Easy setup and testing
- Reliable delivery
- Good documentation
- Sandbox mode for testing

**Cons:**
- Costs ~$0.005 per message
- Requires phone number verification

**Setup:**
1. Create Twilio account
2. Enable WhatsApp sandbox
3. Add your number to sandbox
4. Configure credentials in `.env`

**Cost:** ~$1.50/year for daily messages

### 2. Meta WhatsApp Business API

**Pros:**
- Official WhatsApp API
- Lower costs at scale
- Rich features

**Cons:**
- Complex setup process
- Business verification required
- Template approval needed

**Setup:**
1. Create Meta Developer account
2. Create WhatsApp Business account
3. Get access tokens
4. Set up webhook (optional)

### 3. Third-Party Services

**WATI, Interakt, or similar services:**
- Often provide easier API access
- Usually more expensive than direct APIs
- May have usage limits

## ⚙️ Configuration Options

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `YOUR_PHONE_NUMBER` | Yes | Your WhatsApp number (with country code) |
| `WHATSAPP_METHOD` | Yes | `twilio`, `meta`, or `webhook` |
| `TWILIO_ACCOUNT_SID` | Twilio only | Your Twilio Account SID |
| `TWILIO_AUTH_TOKEN` | Twilio only | Your Twilio Auth Token |
| `TWILIO_WHATSAPP_FROM` | Twilio only | Twilio WhatsApp number |
| `META_ACCESS_TOKEN` | Meta only | Meta API access token |
| `META_PHONE_NUMBER_ID` | Meta only | Meta phone number ID |
| `WEBHOOK_URL` | Webhook only | Your webhook endpoint URL |

### Scheduling Options

```bash
# Daily at 8:00 AM
./setup-cron.sh 08:00

# Daily at 7:30 AM  
./setup-cron.sh 07:30

# Daily at 6:45 AM
./setup-cron.sh 06:45
```

### Custom Interests

Edit `/daily-news/my-interests.md` to customize your news topics:

```markdown
## Primary Interests
- Technology & AI
- Cryptocurrency & Finance  
- Science & Research
- Your custom topics...
```

## 🔧 Advanced Configuration

### Custom Message Format

Edit `daily-brief-automation.py` in the `format_for_whatsapp()` function to customize:
- Message length limits
- Emoji usage
- Section formatting
- Link inclusion

### Multiple Recipients

To send to multiple numbers, modify the script to loop through a list:

```python
recipients = ["+1234567890", "+0987654321"]
for phone in recipients:
    # Send message logic
```

### Different Time Zones

Set timezone in your environment:
```env
TZ=America/New_York
```

## 📊 Monitoring & Logs

### Check Logs
```bash
# View automation logs
tail -f logs/daily-brief-automation.log

# View cron execution logs
tail -f logs/cron.log
```

### View Cron Jobs
```bash
# List current cron jobs
crontab -l

# Edit cron jobs
crontab -e
```

### Manual Execution
```bash
# Run automation manually
python3 daily-brief-automation.py

# Test with verbose output
python3 daily-brief-automation.py --verbose
```

## 🛠️ Troubleshooting

### Common Issues

**1. "Phone number not configured"**
```bash
# Check your .env file
cat .env | grep PHONE_NUMBER
```

**2. "Twilio authentication failed"**
- Verify Account SID and Auth Token
- Check Twilio console for account status
- Ensure WhatsApp sandbox is active

**3. "Daily brief generation failed"**
- Check Claude Code CLI installation
- Verify internet connection
- Review error logs

**4. "Message not received"**
- Verify phone number format (+1234567890)
- Check WhatsApp Business API status
- Review Twilio delivery logs

### Debug Commands

```bash
# Test environment
python3 test_automation.py

# Test WhatsApp integration only
python3 whatsapp_integrations.py

# Manual daily brief generation
claude-code command /daily-brief

# Check system status
python3 -c "from daily_brief_automation import DailyBriefAutomation; DailyBriefAutomation().validate_config()"
```

## 📈 Scaling & Optimization

### For Heavy Usage
- Consider Meta WhatsApp Business API for lower per-message costs
- Implement message queuing for multiple recipients
- Add error retry logic with exponential backoff

### For Enterprise
- Set up proper webhook endpoints
- Implement message templates
- Add user management system
- Monitor delivery rates and failures

## 🔐 Security Best Practices

1. **Never commit API keys to version control**
2. **Use environment variables for all secrets**
3. **Regularly rotate API tokens**
4. **Monitor API usage and costs**
5. **Set up alerts for failed deliveries**

## 💰 Cost Estimation

### Twilio Pricing (2025)
- WhatsApp messages: ~$0.005 per message
- Daily automation: ~$1.80/year
- Testing and setup: ~$0.50

### Meta WhatsApp Business API
- Conversation-based pricing
- First 1000 conversations/month free
- ~$0.0025 per conversation after

## 🆘 Support & Maintenance

### Regular Tasks
- Monitor delivery success rates
- Update news interests periodically
- Review and rotate API credentials
- Check for service updates/changes

### Getting Help
- Check logs first: `logs/daily-brief-automation.log`
- Test individual components: `python3 test_automation.py`
- Review API provider documentation
- Check Claude Code CLI status

---

## ✅ Final Checklist

Before going live, ensure:

- [ ] Python dependencies installed
- [ ] `.env` file configured with valid credentials
- [ ] Test message sent successfully
- [ ] Cron job scheduled and active
- [ ] Logs directory created and writable
- [ ] Phone number verified with WhatsApp API provider
- [ ] News interests configured to your preferences
- [ ] System test passed: `python3 test_automation.py`

**Your daily news briefs will now be delivered automatically to WhatsApp every morning! 📱📰**