#!/usr/bin/env python3
"""
Test response template generation function
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from services.analyzer import generate_recommendations_with_groq

# Sample detected issues for testing
test_issues = [
    {
        'name': 'Poor Battery Life',
        'severity': 'High',
        'examples': [
            'The iPhone battery life is terrible. It barely lasts 3 hours with normal use.',
            'Battery drains way too fast'
        ],
        'posts': [
            {
                'content': 'The iPhone battery life is terrible. It barely lasts 3 hours with normal use.',
                'platform': 'Twitter',
                'sentiment': 'Negative'
            },
            {
                'content': 'Battery drains way too fast, very disappointed',
                'platform': 'Reddit',
                'sentiment': 'Negative'
            }
        ],
        'count': 2
    },
    {
        'name': 'Poor Customer Service',
        'severity': 'High',
        'examples': [
            'Apple customer service is the worst. They kept me on hold for 2 hours.',
            'Support team was unhelpful and rude'
        ],
        'posts': [
            {
                'content': 'Apple customer service is the worst. They kept me on hold for 2 hours.',
                'platform': 'Twitter',
                'sentiment': 'Negative'
            }
        ],
        'count': 1
    }
]

def test_response_templates():
    print("🧪 TESTING RESPONSE TEMPLATE GENERATION")
    print("=" * 50)
    
    try:
        print(f"📊 Testing with {len(test_issues)} detected issues...")
        print("🔍 Calling generate_recommendations_with_groq...")
        
        recommendations = generate_recommendations_with_groq(test_issues, "Apple")
        
        print(f"\n✅ Function completed. Result type: {type(recommendations)}")
        print(f"📈 Number of recommendations generated: {len(recommendations) if recommendations else 0}")
        
        if recommendations:
            print("\n🎯 GENERATED RECOMMENDATIONS:")
            print("-" * 40)
            for i, rec in enumerate(recommendations, 1):
                print(f"\n{i}. Issue: {rec.get('issue', 'Unknown')}")
                print(f"   Actions ({len(rec.get('actions', []))} total):")
                for j, action in enumerate(rec.get('actions', [])[:2], 1):
                    print(f"   {j}. {action}")
                if len(rec.get('actions', [])) > 2:
                    print(f"   ... and {len(rec.get('actions', [])) - 2} more actions")
                
                template = rec.get('template', '')
                if template:
                    print(f"   Response Template: {template[:100]}{'...' if len(template) > 100 else ''}")
                else:
                    print("   Response Template: Not generated")
        else:
            print("❌ No recommendations generated")
            
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_response_templates()
