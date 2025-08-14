#!/usr/bin/env python3
"""
Test script to debug issue detection with real negative posts
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from services.analyzer import detect_issues_with_groq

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
    },
    {
        'content': 'The new iOS update made my phone so slow. Apple is forcing us to upgrade.',
        'platform': 'Twitter',
        'sentiment': 'Negative',
        'engagement': '80'
    },
    {
        'content': 'Overpriced products with planned obsolescence. Not worth the money.',
        'platform': 'YouTube',
        'sentiment': 'Negative',
        'engagement': '300'
    }
]

def test_issue_detection():
    print("🧪 TESTING ISSUE DETECTION WITH REAL DATA")
    print("=" * 50)
    
    try:
        print(f"📊 Testing with {len(test_negative_posts)} negative posts...")
        print("🔍 Calling detect_issues_with_groq...")
        
        issues = detect_issues_with_groq(test_negative_posts, "Apple")
        
        print(f"\n✅ Function completed. Result type: {type(issues)}")
        print(f"📈 Number of issues detected: {len(issues) if issues else 0}")
        
        if issues:
            print("\n🎯 DETECTED ISSUES:")
            print("-" * 30)
            for i, issue in enumerate(issues, 1):
                print(f"\n{i}. Issue: {issue.get('name', 'Unknown')}")
                print(f"   Severity: {issue.get('severity', 'Unknown')}")
                print(f"   Examples: {len(issue.get('examples', []))}")
                print(f"   Matching Posts: {issue.get('count', 0)}")
                if issue.get('examples'):
                    print("   Sample Examples:")
                    for ex in issue['examples'][:2]:
                        print(f"   - {ex}")
        else:
            print("❌ No issues detected")
            
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_issue_detection()
