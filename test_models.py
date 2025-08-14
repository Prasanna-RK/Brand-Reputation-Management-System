#!/usr/bin/env python3
"""
Test different Groq models to see which ones are available
"""

from groq import Groq
import json

def test_groq_models():
    """Test different Groq model names"""
    
    api_key = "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"
    client = Groq(api_key=api_key)
    
    # List of models to test
    models_to_test = [
        "llama3-8b-8192",           # Known working model
        "llama-3.3-70b-versatile",  # Used in detect_issues function
        "llama3-70b-8192",          # Alternative
        "llama-3.1-70b-versatile",  # Another possibility
        "mixtral-8x7b-32768"        # Mixtral model
    ]
    
    print("🔍 Testing Groq Models...")
    print("=" * 50)
    
    for model in models_to_test:
        print(f"\n🧪 Testing model: {model}")
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=10,
                timeout=10
            )
            
            if response.choices:
                print(f"✅ {model}: WORKING")
            else:
                print(f"⚠️ {model}: Empty response")
                
        except Exception as e:
            error_msg = str(e).lower()
            if "model" in error_msg and ("not found" in error_msg or "invalid" in error_msg):
                print(f"❌ {model}: MODEL NOT FOUND")
            elif "rate limit" in error_msg:
                print(f"🚫 {model}: RATE LIMITED")
            else:
                print(f"❌ {model}: ERROR - {str(e)}")

if __name__ == "__main__":
    test_groq_models()
