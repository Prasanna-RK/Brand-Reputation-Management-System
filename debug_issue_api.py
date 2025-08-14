#!/usr/bin/env python3
"""
Debug the issue detection API call
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from groq import Groq

# Initialize Groq client
client = Groq(api_key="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")

def debug_issue_detection():
    print("🧪 DEBUGGING ISSUE DETECTION API CALL")
    print("=" * 50)
    
    # Sample negative posts
    negative_posts = [
        {'content': 'The iPhone battery life is terrible. It barely lasts 3 hours.', 'sentiment': 'Negative'},
        {'content': 'Apple customer service is awful. Kept me on hold for 2 hours.', 'sentiment': 'Negative'},
        {'content': 'iPhone screen cracked after one drop. Poor build quality.', 'sentiment': 'Negative'}
    ]
    
    # Create the exact same prompt as the function
    reviews_text = "\n".join([
        f"Review {i+1}: {post['content'][:150]}..." if len(post['content']) > 150 
        else f"Review {i+1}: {post['content']}"
        for i, post in enumerate(negative_posts[:8])
    ])
    
    conversation = [
        {
            "role": "system",
            "content": "You are a brand analyst. Extract specific issues from negative reviews about Apple."
        },
        {
            "role": "user",
            "content": f"""Analyze these reviews for Apple and identify 2 main issues:
                
{reviews_text}

Format: 
Issue: [Name]
Severity: [High/Medium/Low]
Examples:
- [brief quote]"""
        }
    ]
    
    print("📝 Prompt being sent:")
    print(f"System: {conversation[0]['content']}")
    print(f"User: {conversation[1]['content']}")
    print("\n" + "="*50)
    
    try:
        print("📡 Making API call...")
        response = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=conversation,
            temperature=0.3,
            max_tokens=600
        )
        
        if response.choices:
            response_text = response.choices[0].message.content
            print("✅ API Response received:")
            print("-" * 40)
            print(response_text)
            print("-" * 40)
            
            # Test parsing
            print("\n🔍 Parsing response:")
            lines = response_text.split('\n')
            issues_found = 0
            
            for line in lines:
                line = line.strip()
                if line.startswith('Issue:'):
                    issues_found += 1
                    issue_name = line.split(':', 1)[1].strip()
                    print(f"  ✅ Found issue: {issue_name}")
                elif line.startswith('Severity:'):
                    severity = line.split(':', 1)[1].strip()
                    print(f"     Severity: {severity}")
                elif line.startswith('-'):
                    example = line[1:].strip()
                    print(f"     Example: {example}")
            
            print(f"\n🎯 Total issues found: {issues_found}")
        else:
            print("❌ No response choices received")
            
    except Exception as e:
        print(f"❌ API Error: {str(e)}")

if __name__ == "__main__":
    debug_issue_detection()
