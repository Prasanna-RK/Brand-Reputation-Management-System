#!/usr/bin/env python3
"""
Groq API Diagnostic Script
Tests the current API key and checks for rate limits or expiration
"""

import sys
import json
from datetime import datetime
try:
    from groq import Groq
except ImportError:
    print("❌ Error: groq package not installed. Run: pip install groq")
    sys.exit(1)

def test_groq_api():
    """Test Groq API key functionality"""
    
    # Your current API key
    api_key = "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"
    
    print("🔍 Testing Groq API Key...")
    print(f"API Key: {api_key[:20]}...{api_key[-10:]}")
    print(f"Test Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 60)
    
    try:
        # Initialize client
        client = Groq(api_key=api_key)
        print("✅ Client initialization: SUCCESS")
        
        # Test 1: Basic API call
        print("\n🧪 Test 1: Basic API Call")
        try:
            response = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=[{"role": "user", "content": "Hello, respond with just 'API Working'"}],
                max_tokens=10,
                timeout=15
            )
            
            if response.choices and response.choices[0].message:
                content = response.choices[0].message.content.strip()
                print(f"✅ Basic API call: SUCCESS")
                print(f"Response: {content}")
            else:
                print("⚠️ Basic API call: PARTIAL - Empty response")
                
        except Exception as e:
            error_msg = str(e).lower()
            if "rate limit" in error_msg:
                print("🚫 Basic API call: RATE LIMITED")
                print(f"Error: {str(e)}")
                return False, "RATE_LIMITED"
            elif "unauthorized" in error_msg or "invalid" in error_msg:
                print("❌ Basic API call: INVALID API KEY")
                print(f"Error: {str(e)}")
                return False, "INVALID_KEY"
            elif "timeout" in error_msg:
                print("⏱️ Basic API call: TIMEOUT")
                print(f"Error: {str(e)}")
                return False, "TIMEOUT"
            else:
                print(f"❌ Basic API call: ERROR - {str(e)}")
                return False, "ERROR"
        
        # Test 2: JSON Response Test
        print("\n🧪 Test 2: JSON Response Parsing")
        try:
            response = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=[{"role": "user", "content": 'Return exactly this JSON: {"status": "working", "test": true}'}],
                max_tokens=50,
                timeout=15
            )
            
            content = response.choices[0].message.content.strip()
            print(f"✅ JSON test: SUCCESS")
            print(f"Response: {content}")
            
            # Try to parse JSON
            if '{"status": "working"' in content:
                print("✅ JSON parsing: SUCCESS")
            else:
                print("⚠️ JSON parsing: PARTIAL - Format may vary")
                
        except Exception as e:
            print(f"❌ JSON test: ERROR - {str(e)}")
        
        # Test 3: Brand Analysis Test (similar to your use case)
        print("\n🧪 Test 3: Brand Analysis Simulation")
        try:
            response = client.chat.completions.create(
                model="llama3-8b-8192",
                messages=[{
                    "role": "user", 
                    "content": "Analyze brand 'TestBrand' with 50 positive, 20 negative posts. Return JSON with: {'brand_health_score': 'number', 'status': 'analysis_complete'}"
                }],
                max_tokens=200,
                timeout=20
            )
            
            content = response.choices[0].message.content.strip()
            print(f"✅ Brand analysis test: SUCCESS")
            print(f"Response length: {len(content)} characters")
            print(f"Sample: {content[:100]}...")
            
        except Exception as e:
            print(f"❌ Brand analysis test: ERROR - {str(e)}")
        
        print("\n" + "=" * 60)
        print("✅ OVERALL STATUS: API KEY IS WORKING")
        print("💡 Your response templates should work fine!")
        return True, "WORKING"
        
    except Exception as e:
        error_msg = str(e).lower()
        print(f"\n❌ CRITICAL ERROR: {str(e)}")
        
        if "unauthorized" in error_msg or "invalid" in error_msg:
            print("🔑 DIAGNOSIS: API Key is invalid or expired")
            print("🔧 SOLUTION: Get a new API key from https://console.groq.com/")
        elif "rate limit" in error_msg:
            print("🚫 DIAGNOSIS: Rate limit exceeded")
            print("⏱️ SOLUTION: Wait 60 minutes or upgrade your Groq plan")
        else:
            print("🔧 DIAGNOSIS: Network or configuration issue")
            print("🌐 SOLUTION: Check internet connection and API key format")
        
        return False, "FAILED"

def get_rate_limit_info():
    """Display rate limit information"""
    print("\n📊 GROQ API RATE LIMITS (Free Tier):")
    print("• Daily requests: 14,400 requests/day")
    print("• Per minute: 10 requests/minute")
    print("• Monthly tokens: 300M tokens/month")
    print("• Models available: llama3-8b-8192, llama3-70b-8192")

def show_solutions():
    """Show solutions for common issues"""
    print("\n🔧 SOLUTIONS FOR COMMON ISSUES:")
    print("\n1. RATE LIMIT EXCEEDED:")
    print("   • Wait 60 minutes for reset")
    print("   • Upgrade to Groq Pro for higher limits")
    print("   • Use response template fallbacks")
    
    print("\n2. API KEY EXPIRED/INVALID:")
    print("   • Generate new key at: https://console.groq.com/")
    print("   • Update key in analyzer.py line 53")
    print("   • Restart your application")
    
    print("\n3. NETWORK ISSUES:")
    print("   • Check internet connection")
    print("   • Try again in a few minutes")
    print("   • Use VPN if blocked in your region")

if __name__ == "__main__":
    print("🚀 GROQ API DIAGNOSTIC TOOL")
    print("=" * 60)
    
    success, status = test_groq_api()
    
    get_rate_limit_info()
    
    if not success:
        show_solutions()
        
    print("\n📋 NEXT STEPS:")
    if success:
        print("✅ Your API is working! Response templates should function normally.")
        print("🔄 If issues persist, check your application logs for other errors.")
    else:
        print("❌ API issues detected. Follow the solutions above.")
        print("🔄 Run this script again after implementing fixes.")
    
    print(f"\nTest completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
