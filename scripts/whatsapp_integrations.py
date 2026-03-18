#!/usr/bin/env python3
"""
WhatsApp Integration Modules for Daily Brief Automation

This module provides different WhatsApp integration options:
1. Twilio WhatsApp API
2. Meta WhatsApp Business API  
3. Custom webhook integrations
4. Alternative service providers

Author: Claude Code Assistant
Date: September 10, 2025
"""

import os
import requests
import json
from typing import Optional, Dict, Any
from datetime import datetime
from abc import ABC, abstractmethod

class WhatsAppIntegration(ABC):
    """Abstract base class for WhatsApp integrations"""
    
    def __init__(self, phone_number: str):
        self.phone_number = phone_number.replace('+', '')
        if not self.phone_number.startswith('+'):
            self.phone_number = '+' + self.phone_number
    
    @abstractmethod
    def send_message(self, message: str) -> bool:
        """Send a message via WhatsApp"""
        pass
    
    @abstractmethod
    def validate_config(self) -> bool:
        """Validate configuration"""
        pass

class TwilioWhatsApp(WhatsAppIntegration):
    """Twilio WhatsApp Business API Integration"""
    
    def __init__(self, phone_number: str, account_sid: str, auth_token: str, from_number: str):
        super().__init__(phone_number)
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.from_number = from_number
    
    def validate_config(self) -> bool:
        """Validate Twilio configuration"""
        return all([
            self.account_sid,
            self.auth_token,
            self.from_number,
            self.phone_number
        ])
    
    def send_message(self, message: str) -> bool:
        """Send message via Twilio WhatsApp API"""
        try:
            from twilio.rest import Client
            
            client = Client(self.account_sid, self.auth_token)
            
            message_obj = client.messages.create(
                body=message,
                from_=self.from_number,
                to=f'whatsapp:{self.phone_number}'
            )
            
            print(f"✅ Twilio message sent: {message_obj.sid}")
            return True
            
        except ImportError:
            print("❌ Twilio library not installed. Run: pip install twilio")
            return False
        except Exception as e:
            print(f"❌ Twilio error: {e}")
            return False

class MetaWhatsApp(WhatsAppIntegration):
    """Meta WhatsApp Business API Integration"""
    
    def __init__(self, phone_number: str, access_token: str, phone_number_id: str):
        super().__init__(phone_number)
        self.access_token = access_token
        self.phone_number_id = phone_number_id
        self.base_url = f"https://graph.facebook.com/v18.0/{phone_number_id}/messages"
    
    def validate_config(self) -> bool:
        """Validate Meta configuration"""
        return all([
            self.access_token,
            self.phone_number_id,
            self.phone_number
        ])
    
    def send_message(self, message: str) -> bool:
        """Send message via Meta WhatsApp Business API"""
        try:
            headers = {
                'Authorization': f'Bearer {self.access_token}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                "messaging_product": "whatsapp",
                "to": self.phone_number.replace('+', ''),
                "type": "text",
                "text": {"body": message}
            }
            
            response = requests.post(self.base_url, headers=headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Meta WhatsApp message sent: {result}")
                return True
            else:
                print(f"❌ Meta API error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Meta API error: {e}")
            return False

class WebhookWhatsApp(WhatsAppIntegration):
    """Custom Webhook WhatsApp Integration"""
    
    def __init__(self, phone_number: str, webhook_url: str, api_key: Optional[str] = None):
        super().__init__(phone_number)
        self.webhook_url = webhook_url
        self.api_key = api_key
    
    def validate_config(self) -> bool:
        """Validate webhook configuration"""
        return bool(self.webhook_url and self.phone_number)
    
    def send_message(self, message: str) -> bool:
        """Send message via custom webhook"""
        try:
            headers = {'Content-Type': 'application/json'}
            if self.api_key:
                headers['Authorization'] = f'Bearer {self.api_key}'
            
            payload = {
                "phone": self.phone_number,
                "message": message,
                "timestamp": datetime.now().isoformat(),
                "source": "daily-brief-automation"
            }
            
            response = requests.post(
                self.webhook_url, 
                headers=headers, 
                json=payload, 
                timeout=30
            )
            
            if response.status_code == 200:
                print("✅ Webhook message sent successfully")
                return True
            else:
                print(f"❌ Webhook error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Webhook error: {e}")
            return False

class WATIWhatsApp(WhatsAppIntegration):
    """WATI WhatsApp Business API Integration"""
    
    def __init__(self, phone_number: str, api_key: str, api_url: str = "https://live-server-XXX.wati.io"):
        super().__init__(phone_number)
        self.api_key = api_key
        self.api_url = api_url.rstrip('/')
    
    def validate_config(self) -> bool:
        """Validate WATI configuration"""
        return all([self.api_key, self.api_url, self.phone_number])
    
    def send_message(self, message: str) -> bool:
        """Send message via WATI API"""
        try:
            headers = {
                'Authorization': self.api_key,
                'Content-Type': 'application/json'
            }
            
            payload = {
                "broadcast_name": "Daily Brief",
                "receivers": [{"whatsappNumber": self.phone_number}],
                "message": {
                    "text": message
                }
            }
            
            response = requests.post(
                f"{self.api_url}/api/v1/sendSessionMessage/{self.phone_number}",
                headers=headers,
                json={"messageText": message},
                timeout=30
            )
            
            if response.status_code == 200:
                print("✅ WATI message sent successfully")
                return True
            else:
                print(f"❌ WATI error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ WATI error: {e}")
            return False

class InteraktWhatsApp(WhatsAppIntegration):
    """Interakt WhatsApp Business API Integration"""
    
    def __init__(self, phone_number: str, api_key: str):
        super().__init__(phone_number)
        self.api_key = api_key
        self.base_url = "https://api.interakt.ai/v1/public/message/"
    
    def validate_config(self) -> bool:
        """Validate Interakt configuration"""
        return all([self.api_key, self.phone_number])
    
    def send_message(self, message: str) -> bool:
        """Send message via Interakt API"""
        try:
            headers = {
                'Authorization': f'Basic {self.api_key}',
                'Content-Type': 'application/json'
            }
            
            payload = {
                "countryCode": self.phone_number[:3],
                "phoneNumber": self.phone_number[3:],
                "type": "text",
                "message": message
            }
            
            response = requests.post(
                self.base_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                print("✅ Interakt message sent successfully")
                return True
            else:
                print(f"❌ Interakt error: {response.status_code} - {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Interakt error: {e}")
            return False

def create_whatsapp_integration(method: str, config: Dict[str, Any]) -> Optional[WhatsAppIntegration]:
    """Factory function to create WhatsApp integration instances"""
    
    phone_number = config.get('phone_number')
    if not phone_number:
        print("❌ Phone number is required")
        return None
    
    if method.lower() == 'twilio':
        return TwilioWhatsApp(
            phone_number=phone_number,
            account_sid=config.get('twilio_account_sid'),
            auth_token=config.get('twilio_auth_token'),
            from_number=config.get('twilio_whatsapp_from')
        )
    
    elif method.lower() == 'meta':
        return MetaWhatsApp(
            phone_number=phone_number,
            access_token=config.get('meta_access_token'),
            phone_number_id=config.get('meta_phone_number_id')
        )
    
    elif method.lower() == 'webhook':
        return WebhookWhatsApp(
            phone_number=phone_number,
            webhook_url=config.get('webhook_url'),
            api_key=config.get('webhook_api_key')
        )
    
    elif method.lower() == 'wati':
        return WATIWhatsApp(
            phone_number=phone_number,
            api_key=config.get('wati_api_key'),
            api_url=config.get('wati_api_url', "https://live-server-XXX.wati.io")
        )
    
    elif method.lower() == 'interakt':
        return InteraktWhatsApp(
            phone_number=phone_number,
            api_key=config.get('interakt_api_key')
        )
    
    else:
        print(f"❌ Unknown WhatsApp integration method: {method}")
        return None

# Example usage and testing
def test_integrations():
    """Test function for WhatsApp integrations"""
    
    # Example configurations (use environment variables in production)
    test_configs = {
        'twilio': {
            'phone_number': os.getenv('YOUR_PHONE_NUMBER'),
            'twilio_account_sid': os.getenv('TWILIO_ACCOUNT_SID'),
            'twilio_auth_token': os.getenv('TWILIO_AUTH_TOKEN'),
            'twilio_whatsapp_from': os.getenv('TWILIO_WHATSAPP_FROM')
        },
        'meta': {
            'phone_number': os.getenv('YOUR_PHONE_NUMBER'),
            'meta_access_token': os.getenv('META_ACCESS_TOKEN'),
            'meta_phone_number_id': os.getenv('META_PHONE_NUMBER_ID')
        }
    }
    
    for method, config in test_configs.items():
        print(f"\n🧪 Testing {method.upper()} integration...")
        
        integration = create_whatsapp_integration(method, config)
        if integration and integration.validate_config():
            test_message = f"🧪 Test message from Daily Brief Automation ({method.upper()}) - {datetime.now()}"
            success = integration.send_message(test_message)
            print(f"{'✅ SUCCESS' if success else '❌ FAILED'}: {method.upper()} integration test")
        else:
            print(f"❌ FAILED: {method.upper()} configuration invalid")

if __name__ == "__main__":
    test_integrations()