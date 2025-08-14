#!/usr/bin/env python3
"""
Optimized analyzer with reduced API usage for better performance
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from services.analyzer import detect_issues_with_groq, generate_recommendations_with_groq

def create_optimized_analyzer():
    """Create optimized functions with minimal API usage"""
    
    def lightweight_issue_detection(posts, keyword, max_posts=10):
        """Lightweight issue detection with limited posts"""
        # Filter negative posts and limit count
        negative_posts = [
            post for post in posts 
            if post.get('sentiment', '') == 'Negative'
        ][:max_posts]  # Limit to max_posts for reduced API usage
        
        if not negative_posts:
            return []
        
        print(f"🔍 Processing {len(negative_posts)} negative posts for issue detection...")
        return detect_issues_with_groq(negative_posts, keyword)
    
    def lightweight_recommendations(issues, keyword, max_issues=3):
        """Generate recommendations for limited issues"""
        if not issues:
            return []
        
        # Limit to top 3 most critical issues
        limited_issues = issues[:max_issues]
        print(f"🎯 Generating recommendations for {len(limited_issues)} critical issues...")
        return generate_recommendations_with_groq(limited_issues, keyword)
    
    return lightweight_issue_detection, lightweight_recommendations

# Test the optimized functions
if __name__ == "__main__":
    # Sample test data
    test_posts = [
        {
            'content': 'The iPhone battery life is terrible. It barely lasts 3 hours.',
            'platform': 'Twitter',
            'sentiment': 'Negative'
        },
        {
            'content': 'Apple customer service is the worst. They kept me on hold for 2 hours.',
            'platform': 'Reddit', 
            'sentiment': 'Negative'
        },
        {
            'content': 'My iPhone screen cracked after one drop. Poor build quality.',
            'platform': 'Facebook',
            'sentiment': 'Negative'
        }
    ]
    
    print("🧪 TESTING OPTIMIZED ANALYZER")
    print("=" * 50)
    
    lightweight_issues, lightweight_recs = create_optimized_analyzer()
    
    # Test issue detection
    issues = lightweight_issues(test_posts, "Apple")
    print(f"✅ Issues detected: {len(issues) if issues else 0}")
    
    # Test recommendations
    if issues:
        recommendations = lightweight_recs(issues, "Apple")
        print(f"✅ Recommendations generated: {len(recommendations) if recommendations else 0}")
        
        if recommendations:
            for i, rec in enumerate(recommendations[:2], 1):
                print(f"\n{i}. Issue: {rec.get('issue', 'Unknown')}")
                template = rec.get('template', '')
                if template:
                    print(f"   Template: {template[:80]}...")
    else:
        print("❌ No issues to generate recommendations for")
