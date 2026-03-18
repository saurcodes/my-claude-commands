#!/usr/bin/env python3
"""
Daily News Brief WhatsApp Automation Script

This script automatically generates daily news brief and sends it via WhatsApp.
It handles news collection, analysis, and formatting for WhatsApp delivery.

Requirements:
- Python 3.8+
- Required packages: requests, beautifulsoup4, python-dotenv
- WhatsApp Business API credentials or third-party service (Twilio/etc.)

Setup:
1. Install dependencies: pip install requests beautifulsoup4 python-dotenv twilio
2. Configure WhatsApp API credentials in .env file
3. Set up cron job to run daily

Author: Claude Code Assistant
Date: September 10, 2025
"""

import os
import sys
import json
import requests
import subprocess
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class DailyBriefAutomation:
    def __init__(self):
        self.project_dir = Path("/Users/saukumar/Documents/my-stuffs")
        self.news_dir = self.project_dir / "daily-news"
        self.today = datetime.now().strftime("%Y-%m-%d")
        
        # WhatsApp API Configuration
        self.whatsapp_method = os.getenv('WHATSAPP_METHOD', 'twilio')  # 'twilio', 'meta', 'webhook'
        self.phone_number = os.getenv('YOUR_PHONE_NUMBER')  # Your WhatsApp number
        
        # Twilio Configuration
        self.twilio_account_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.twilio_auth_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.twilio_whatsapp_from = os.getenv('TWILIO_WHATSAPP_FROM')  # e.g., 'whatsapp:+14155238886'
        
        # Meta WhatsApp Business API Configuration
        self.meta_access_token = os.getenv('META_ACCESS_TOKEN')
        self.meta_phone_number_id = os.getenv('META_PHONE_NUMBER_ID')
        
        # Webhook Configuration (for simple HTTP-based services)
        self.webhook_url = os.getenv('WEBHOOK_URL')
        
    def generate_daily_brief(self) -> bool:
        """Generate daily news brief using Claude Code daily-brief command"""
        try:
            print(f"🔄 Generating daily brief for {self.today}...")
            
            # Change to project directory
            os.chdir(str(self.project_dir))
            
            # Execute the daily-brief command via Claude Code CLI
            result = subprocess.run([
                'claude-code', 'command', '/daily-brief'
            ], capture_output=True, text=True, timeout=300)
            
            if result.returncode == 0:
                print("✅ Daily brief generated successfully")
                return True
            else:
                print(f"❌ Error generating daily brief: {result.stderr}")
                return False
                
        except subprocess.TimeoutExpired:
            print("⏱️ Daily brief generation timed out")
            return False
        except Exception as e:
            print(f"❌ Error in daily brief generation: {e}")
            return False
    
    def read_daily_brief(self) -> Optional[str]:
        """Read the generated daily brief"""
        try:
            brief_file = self.news_dir / f"news-brief-{self.today}.md"
            analysis_file = self.news_dir / f"analysis-{self.today}.md"
            
            if not brief_file.exists():
                print(f"❌ Brief file not found: {brief_file}")
                return None
                
            with open(brief_file, 'r', encoding='utf-8') as f:
                brief_content = f.read()
            
            # Format for WhatsApp (limit length and add emojis)
            formatted_brief = self.format_for_whatsapp(brief_content)
            return formatted_brief
            
        except Exception as e:
            print(f"❌ Error reading daily brief: {e}")
            return None
    
    def format_for_whatsapp(self, content: str) -> str:
        """Format content for WhatsApp message"""
        lines = content.split('\n')
        formatted_lines = []
        
        for line in lines:
            # Convert markdown headers to WhatsApp format
            if line.startswith('# '):
                formatted_lines.append(f"*{line[2:].strip()}*")
            elif line.startswith('## '):
                formatted_lines.append(f"*{line[3:].strip()}*")
            elif line.startswith('### '):
                formatted_lines.append(f"_{line[4:].strip()}_")
            elif line.startswith('- **') and '**:' in line:
                # Format news items
                title = line.split('**:')[0].replace('- **', '📰 *') + '*:'
                desc = line.split('**:')[1]
                formatted_lines.append(title + desc)
            elif line.startswith('**') and line.endswith('**'):
                formatted_lines.append(f"*{line[2:-2]}*")
            elif line.strip():
                formatted_lines.append(line)
        
        # Join and limit length for WhatsApp
        formatted_text = '\n'.join(formatted_lines)
        
        # WhatsApp message size limit is 4096 characters
        if len(formatted_text) > 4000:
            formatted_text = formatted_text[:3900] + "\n\n📄 _Full analysis available in daily report_"
        
        return formatted_text
    
    def send_via_twilio(self, message: str) -> bool:
        """Send message via Twilio WhatsApp API"""
        try:
            from twilio.rest import Client
            
            client = Client(self.twilio_account_sid, self.twilio_auth_token)
            
            message = client.messages.create(
                body=message,
                from_=self.twilio_whatsapp_from,
                to=f'whatsapp:{self.phone_number}'
            )
            
            print(f"✅ Message sent via Twilio: {message.sid}")
            return True
            
        except Exception as e:
            print(f"❌ Twilio error: {e}")
            return False
    
    def send_via_meta_api(self, message: str) -> bool:
        """Send message via Meta WhatsApp Business API"""
        try:
            url = f"https://graph.facebook.com/v18.0/{self.meta_phone_number_id}/messages"
            
            headers = {
                'Authorization': f'Bearer {self.meta_access_token}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                "messaging_product": "whatsapp",
                "to": self.phone_number.replace('+', ''),
                "type": "text",
                "text": {"body": message}
            }
            
            response = requests.post(url, headers=headers, json=payload)
            
            if response.status_code == 200:
                print("✅ Message sent via Meta WhatsApp API")
                return True
            else:
                print(f"❌ Meta API error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Meta API error: {e}")
            return False
    
    def send_via_webhook(self, message: str) -> bool:
        """Send message via custom webhook"""
        try:
            payload = {
                "phone": self.phone_number,
                "message": message,
                "timestamp": datetime.now().isoformat()
            }
            
            response = requests.post(self.webhook_url, json=payload, timeout=30)
            
            if response.status_code == 200:
                print("✅ Message sent via webhook")
                return True
            else:
                print(f"❌ Webhook error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Webhook error: {e}")
            return False
    
    def send_whatsapp_message(self, message: str) -> bool:
        """Send WhatsApp message using configured method"""
        if not self.phone_number:
            print("❌ Phone number not configured")
            return False
        
        print(f"📱 Sending WhatsApp message via {self.whatsapp_method}...")
        
        if self.whatsapp_method == 'twilio':
            return self.send_via_twilio(message)
        elif self.whatsapp_method == 'meta':
            return self.send_via_meta_api(message)
        elif self.whatsapp_method == 'webhook':
            return self.send_via_webhook(message)
        else:
            print(f"❌ Unknown WhatsApp method: {self.whatsapp_method}")
            return False
    
    def log_execution(self, success: bool, error_msg: str = ""):
        """Log execution results"""
        log_file = self.project_dir / "logs" / "daily-brief-automation.log"
        log_file.parent.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "SUCCESS" if success else "FAILED"
        log_entry = f"[{timestamp}] {status}: Daily brief automation"
        
        if error_msg:
            log_entry += f" - Error: {error_msg}"
        
        with open(log_file, 'a') as f:
            f.write(log_entry + '\n')
    
    def run(self):
        """Main execution function"""
        print(f"🚀 Starting daily brief automation for {self.today}")
        
        try:
            # Step 1: Generate daily brief
            if not self.generate_daily_brief():
                self.log_execution(False, "Failed to generate daily brief")
                return
            
            # Step 2: Read the brief
            brief_content = self.read_daily_brief()
            if not brief_content:
                self.log_execution(False, "Failed to read daily brief")
                return
            
            # Step 3: Send via WhatsApp
            if self.send_whatsapp_message(brief_content):
                print("🎉 Daily brief sent successfully!")
                self.log_execution(True)
            else:
                self.log_execution(False, "Failed to send WhatsApp message")
                
        except Exception as e:
            error_msg = f"Unexpected error: {e}"
            print(f"❌ {error_msg}")
            self.log_execution(False, error_msg)

def main():
    """Main entry point"""
    automation = DailyBriefAutomation()
    automation.run()

if __name__ == "__main__":
    main()