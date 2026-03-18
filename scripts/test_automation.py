#!/usr/bin/env python3
"""
Test script for Daily Brief WhatsApp Automation

This script tests the automation components without sending actual WhatsApp messages.

Usage:
    python3 test_automation.py [--send-test-message]

Author: Claude Code Assistant  
Date: September 10, 2025
"""

import sys
import os
from pathlib import Path
from datetime import datetime

# Add the scripts directory to Python path
sys.path.append(str(Path(__file__).parent))

def test_environment():
    """Test the environment setup"""
    print("🔍 Testing environment setup...")
    
    issues = []
    
    # Check Python version
    if sys.version_info < (3, 8):
        issues.append("Python 3.8+ required")
    else:
        print(f"✅ Python version: {sys.version.split()[0]}")
    
    # Check required packages
    required_packages = ['requests', 'dotenv']
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ Package {package}: installed")
        except ImportError:
            issues.append(f"Missing package: {package}")
    
    # Check optional packages
    optional_packages = {'twilio': 'Twilio WhatsApp API'}
    for package, description in optional_packages.items():
        try:
            __import__(package)
            print(f"✅ Package {package}: installed ({description})")
        except ImportError:
            print(f"⚠️  Package {package}: not installed ({description})")
    
    if issues:
        print("\n❌ Environment issues found:")
        for issue in issues:
            print(f"   - {issue}")
        return False
    else:
        print("✅ Environment setup complete")
        return True

def test_project_structure():
    """Test project directory structure"""
    print("\n🔍 Testing project structure...")
    
    project_dir = Path("/Users/saukumar/Documents/my-stuffs")
    required_dirs = [
        "daily-news",
        "scripts", 
        "logs"
    ]
    
    required_files = [
        "daily-news/my-interests.md",
        "scripts/daily-brief-automation.py",
        "scripts/whatsapp_integrations.py",
        "scripts/.env.example"
    ]
    
    issues = []
    
    # Check directories
    for dir_name in required_dirs:
        dir_path = project_dir / dir_name
        if dir_path.exists():
            print(f"✅ Directory: {dir_name}")
        else:
            issues.append(f"Missing directory: {dir_name}")
            # Create missing directories
            dir_path.mkdir(parents=True, exist_ok=True)
            print(f"🔧 Created directory: {dir_name}")
    
    # Check files
    for file_path in required_files:
        full_path = project_dir / file_path
        if full_path.exists():
            print(f"✅ File: {file_path}")
        else:
            issues.append(f"Missing file: {file_path}")
    
    if issues:
        print("\n⚠️  Project structure issues:")
        for issue in issues:
            print(f"   - {issue}")
    else:
        print("✅ Project structure complete")
    
    return len(issues) == 0

def test_configuration():
    """Test configuration setup"""
    print("\n🔍 Testing configuration...")
    
    from dotenv import load_dotenv
    
    env_file = Path("/Users/saukumar/Documents/my-stuffs/scripts/.env")
    
    if not env_file.exists():
        print("⚠️  .env file not found")
        print("   Copy .env.example to .env and configure your settings")
        return False
    
    load_dotenv(env_file)
    
    required_vars = ['YOUR_PHONE_NUMBER', 'WHATSAPP_METHOD']
    optional_vars = {
        'TWILIO_ACCOUNT_SID': 'Twilio integration',
        'META_ACCESS_TOKEN': 'Meta WhatsApp API integration',
        'WEBHOOK_URL': 'Custom webhook integration'
    }
    
    issues = []
    
    # Check required variables
    for var in required_vars:
        value = os.getenv(var)
        if value:
            print(f"✅ {var}: configured")
        else:
            issues.append(f"Missing required variable: {var}")
    
    # Check optional variables based on method
    method = os.getenv('WHATSAPP_METHOD', '').lower()
    if method == 'twilio':
        twilio_vars = ['TWILIO_ACCOUNT_SID', 'TWILIO_AUTH_TOKEN', 'TWILIO_WHATSAPP_FROM']
        for var in twilio_vars:
            if os.getenv(var):
                print(f"✅ {var}: configured")
            else:
                issues.append(f"Missing Twilio variable: {var}")
    elif method == 'meta':
        meta_vars = ['META_ACCESS_TOKEN', 'META_PHONE_NUMBER_ID']
        for var in meta_vars:
            if os.getenv(var):
                print(f"✅ {var}: configured")
            else:
                issues.append(f"Missing Meta variable: {var}")
    
    if issues:
        print("\n❌ Configuration issues:")
        for issue in issues:
            print(f"   - {issue}")
        return False
    else:
        print("✅ Configuration complete")
        return True

def test_news_generation():
    """Test news brief generation (mock)"""
    print("\n🔍 Testing news brief generation...")
    
    try:
        # Read interests file
        interests_file = Path("/Users/saukumar/Documents/my-stuffs/daily-news/my-interests.md")
        if interests_file.exists():
            print("✅ Interests file: found")
        else:
            print("❌ Interests file: missing")
            return False
        
        # Check if today's brief exists
        today = datetime.now().strftime("%Y-%m-%d")
        brief_file = Path(f"/Users/saukumar/Documents/my-stuffs/daily-news/news-brief-{today}.md")
        
        if brief_file.exists():
            print("✅ Today's brief: already exists")
            
            # Read and validate brief content
            with open(brief_file, 'r') as f:
                content = f.read()
                if len(content) > 100:  # Basic validation
                    print("✅ Brief content: valid")
                else:
                    print("⚠️  Brief content: too short")
        else:
            print("⚠️  Today's brief: not found (will be generated on first run)")
        
        return True
        
    except Exception as e:
        print(f"❌ News generation test failed: {e}")
        return False

def test_whatsapp_integration():
    """Test WhatsApp integration without sending messages"""
    print("\n🔍 Testing WhatsApp integration...")
    
    try:
        from whatsapp_integrations import create_whatsapp_integration
        from dotenv import load_dotenv
        
        load_dotenv()
        
        method = os.getenv('WHATSAPP_METHOD', 'twilio')
        phone_number = os.getenv('YOUR_PHONE_NUMBER')
        
        if not phone_number:
            print("❌ Phone number not configured")
            return False
        
        config = {
            'phone_number': phone_number,
            'twilio_account_sid': os.getenv('TWILIO_ACCOUNT_SID'),
            'twilio_auth_token': os.getenv('TWILIO_AUTH_TOKEN'),
            'twilio_whatsapp_from': os.getenv('TWILIO_WHATSAPP_FROM'),
            'meta_access_token': os.getenv('META_ACCESS_TOKEN'),
            'meta_phone_number_id': os.getenv('META_PHONE_NUMBER_ID'),
            'webhook_url': os.getenv('WEBHOOK_URL')
        }
        
        integration = create_whatsapp_integration(method, config)
        
        if integration:
            print(f"✅ WhatsApp integration: {method} created")
            
            if integration.validate_config():
                print("✅ WhatsApp config: valid")
                return True
            else:
                print("❌ WhatsApp config: invalid")
                return False
        else:
            print("❌ WhatsApp integration: creation failed")
            return False
            
    except Exception as e:
        print(f"❌ WhatsApp integration test failed: {e}")
        return False

def send_test_message():
    """Send a test WhatsApp message"""
    print("\n📱 Sending test WhatsApp message...")
    
    try:
        from whatsapp_integrations import create_whatsapp_integration
        from dotenv import load_dotenv
        
        load_dotenv()
        
        method = os.getenv('WHATSAPP_METHOD', 'twilio')
        phone_number = os.getenv('YOUR_PHONE_NUMBER')
        
        config = {
            'phone_number': phone_number,
            'twilio_account_sid': os.getenv('TWILIO_ACCOUNT_SID'),
            'twilio_auth_token': os.getenv('TWILIO_AUTH_TOKEN'),
            'twilio_whatsapp_from': os.getenv('TWILIO_WHATSAPP_FROM'),
            'meta_access_token': os.getenv('META_ACCESS_TOKEN'),
            'meta_phone_number_id': os.getenv('META_PHONE_NUMBER_ID'),
            'webhook_url': os.getenv('WEBHOOK_URL')
        }
        
        integration = create_whatsapp_integration(method, config)
        
        if integration and integration.validate_config():
            test_message = f"""🧪 *Daily Brief Automation Test*

This is a test message from your Daily Brief WhatsApp automation system.

✅ System working correctly
📅 Test time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
🔧 Integration: {method.upper()}

Your daily news briefs will be delivered automatically each morning! 🌅📰"""
            
            success = integration.send_message(test_message)
            return success
        else:
            print("❌ Integration not properly configured")
            return False
            
    except Exception as e:
        print(f"❌ Test message failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 Daily Brief WhatsApp Automation - System Test")
    print("=" * 60)
    
    tests = [
        ("Environment Setup", test_environment),
        ("Project Structure", test_project_structure),
        ("Configuration", test_configuration),
        ("News Generation", test_news_generation),
        ("WhatsApp Integration", test_whatsapp_integration)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY:")
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {status}: {test_name}")
        if result:
            passed += 1
    
    print(f"\n🎯 Tests passed: {passed}/{len(results)}")
    
    # Send test message if requested and all tests passed
    if '--send-test-message' in sys.argv and passed == len(results):
        print("\n" + "=" * 60)
        if send_test_message():
            print("✅ Test WhatsApp message sent successfully!")
        else:
            print("❌ Failed to send test WhatsApp message")
    elif '--send-test-message' in sys.argv:
        print("\n⚠️  Skipping test message - fix failed tests first")
    
    return passed == len(results)

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)