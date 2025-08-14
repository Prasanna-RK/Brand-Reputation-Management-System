#!/usr/bin/env python3
"""
Debug script to see what Groq API is actually returning
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from groq import Groq

# Initialize Groq client
client = Groq(api_key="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")

# Sample negative posts for testing
test_negative_posts = [
    {
        'content': 'The iPhone battery life is terrible. It barely lasts 3 hours with normal use.',
        'platform': 'Twitter',
        'sentiment': 'Negative',
        'engagement': '50'
    },
    {
        'content': 'Apple customer service is the worst. They kept me on hold for 2 hours and then hung up.',
        'platform': 'Reddit',
        'sentiment': 'Negative',
        'engagement': '120'
    },
    {
        'content': 'My iPhone screen cracked after just one small drop. Poor build quality for such an expensive phone.',
        'platform': 'Facebook',
        'sentiment': 'Negative',
        'engagement': '200'
    }
]

def test_groq_response():
    print("🧪 TESTING RAW GROQ API RESPONSE")
    print("=" * 50)
    
    # Prepare posts text
    posts_text = "\n".join([f"- {post['content']}" for post in test_negative_posts])
    
    conversation = [
        {
            "role": "system",
            "content": f"You are a brand analyst. Extract specific issues from negative reviews about Apple."
        },
        {
            "role": "user",
            "content": f"""
            Analyze these negative posts about Apple and identify specific recurring issues:
            
            {posts_text}
            
            For each issue found, respond in this EXACT format:
            
            Issue: [Clear issue name]
            Severity: [High/Medium/Low]
            - [Example from the posts]
            - [Another example if exists]
            
            Issue: [Next issue name]
            Severity: [High/Medium/Low]
            - [Example from the posts]
            """
        }
    ]
    
    try:
        print("📡 Making API call...")
        response = client.chat.completions.create(
            model="llama3-8b-8192",  # Using smaller model due to rate limits
            messages=conversation,
            temperature=0.3,
            max_tokens=2000
        )
        
        print("✅ API call successful!")
        print(f"📊 Response choices: {len(response.choices)}")
        
        if response.choices:
            response_text = response.choices[0].message.content
            print(f"\n📝 RAW RESPONSE TEXT:")
            print("-" * 40)
            print(response_text)
            print("-" * 40)
            
            # Parse like the actual function does
            print(f"\n🔍 PARSING RESPONSE:")
            lines = response_text.split('\n')
            result = []
            current_issue = None
            
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                    
                print(f"Processing line: '{line}'")
                    
                if line.startswith('Issue:'):
                    if current_issue and current_issue.get('examples'):
                        result.append(current_issue)
                        print(f"  ✅ Added issue: {current_issue['name']}")
                    current_issue = {
                        'name': line.split(':', 1)[1].strip(),
                        'examples': [],
                        'severity': 'Medium',
                        'posts': []
                    }
                    print(f"  🆕 New issue: {current_issue['name']}")
                elif line.startswith('Severity:'):
                    if current_issue:
                        current_issue['severity'] = line.split(':', 1)[1].strip()
                        print(f"  📊 Set severity: {current_issue['severity']}")
                elif line.startswith('-') and current_issue:
                    example = line[1:].strip()
                    if example:
                        current_issue['examples'].append(example)
                        print(f"  📝 Added example: {example}")

            # Add the last issue
            if current_issue and current_issue.get('examples'):
                result.append(current_issue)
                print(f"  ✅ Added final issue: {current_issue['name']}")
            
            print(f"\n🎯 FINAL RESULT: {len(result)} issues detected")
            for i, issue in enumerate(result, 1):
                print(f"{i}. {issue['name']} ({issue['severity']}) - {len(issue['examples'])} examples")
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_groq_response()
