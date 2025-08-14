#!/usr/bin/env python3
"""
Comprehensive test to debug why response templates and issue detection aren't working in the app
This simulates the actual app flow
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from services.analyzer import detect_issues_with_groq, generate_response_templates_with_groq

def create_sample_negative_posts():
    """Create sample negative posts that would come from scraping"""
    return [
        {
            'content': 'Apple iPhone battery life is absolutely terrible. Dies in 2 hours.',
            'platform': 'Twitter',
            'sentiment': 'Negative',
            'engagement': '50',
            'polarity': -0.8
        },
        {
            'content': 'The worst customer service from Apple. They kept me waiting for hours.',
            'platform': 'Reddit',
            'sentiment': 'Negative',
            'engagement': '120',
            'polarity': -0.6
        },
        {
            'content': 'iPhone screen cracked after one drop. Poor build quality for the price.',
            'platform': 'Facebook',
            'sentiment': 'Negative',
            'engagement': '200',
            'polarity': -0.7
        },
        {
            'content': 'Apple products are overpriced. Not worth the money at all.',
            'platform': 'Twitter',
            'sentiment': 'Negative',
            'engagement': '80',
            'polarity': -0.5
        },
        {
            'content': 'iOS update made my phone super slow. Planned obsolescence!',
            'platform': 'YouTube',
            'sentiment': 'Negative',
            'engagement': '300',
            'polarity': -0.6
        }
    ]

def test_complete_flow():
    print("🧪 COMPREHENSIVE FLOW TEST - RESPONSE TEMPLATES & ISSUE DETECTION")
    print("=" * 80)
    
    # Step 1: Create sample data (simulating what scraper would return)
    posts = create_sample_negative_posts()
    print(f"📊 Step 1: Created {len(posts)} sample posts")
    
    # Filter negative posts (simulating app logic)
    negative_posts = [post for post in posts if post.get('sentiment') == 'Negative']
    print(f"🔍 Step 2: Filtered to {len(negative_posts)} negative posts")
    
    if not negative_posts:
        print("❌ No negative posts found - this would be why templates don't generate")
        return
    
    # Step 3: Test issue detection
    print("\n🎯 Step 3: Testing Issue Detection...")
    print("-" * 40)
    
    try:
        detected_issues = detect_issues_with_groq(negative_posts, "Apple")
        print(f"✅ Issue detection completed. Result type: {type(detected_issues)}")
        print(f"📈 Number of issues detected: {len(detected_issues) if detected_issues else 0}")
        
        if detected_issues:
            print("\n🔍 DETECTED ISSUES:")
            for i, issue in enumerate(detected_issues, 1):
                print(f"{i}. {issue.get('name', 'Unknown')} (Severity: {issue.get('severity', 'Unknown')})")
                print(f"   Examples: {len(issue.get('examples', []))}")
                print(f"   Matching Posts: {issue.get('count', 0)}")
        else:
            print("❌ No issues detected")
            print("   This is why response templates won't generate in the app!")
            return
            
    except Exception as e:
        print(f"❌ ERROR in issue detection: {str(e)}")
        return
    
    # Step 4: Test response template generation
    print("\n🎯 Step 4: Testing Response Template Generation...")
    print("-" * 50)
    
    try:
        response_templates = generate_response_templates_with_groq(detected_issues, "Apple")
        print(f"✅ Template generation completed. Result type: {type(response_templates)}")
        print(f"📈 Number of templates generated: {len(response_templates) if response_templates else 0}")
        
        if response_templates:
            print("\n📝 GENERATED TEMPLATES:")
            for i, template in enumerate(response_templates, 1):
                print(f"{i}. Issue: {template.get('issue', 'Unknown')}")
                print(f"   Brand: {template.get('brand', 'Unknown')}")
                print(f"   Template ID: {template.get('template_id', 'Unknown')}")
                template_text = template.get('template', '')
                if template_text:
                    print(f"   Preview: {template_text[:100]}...")
                print()
        else:
            print("❌ No templates generated")
            
    except Exception as e:
        print(f"❌ ERROR in template generation: {str(e)}")
        import traceback
        traceback.print_exc()
    
    # Step 5: Summary
    print("\n📋 SUMMARY:")
    print("-" * 20)
    print(f"✅ Posts collected: {len(posts)}")
    print(f"✅ Negative posts: {len(negative_posts)}")
    print(f"✅ Issues detected: {len(detected_issues) if detected_issues else 0}")
    print(f"✅ Templates generated: {len(response_templates) if response_templates else 0}")
    
    if detected_issues and response_templates:
        print("\n🎉 SUCCESS: Both issue detection and response templates are working!")
        print("   If they're not showing in the app, the issue is elsewhere (UI, session state, etc.)")
    else:
        print("\n❌ PROBLEM IDENTIFIED: Functions are not working properly")

if __name__ == "__main__":
    test_complete_flow()
