#!/usr/bin/env python3
"""
Debug script to test response template generation
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from services.analyzer import detect_issues_with_groq, generate_response_templates_with_groq
    print("✅ Successfully imported analyzer functions")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

# Test data - simulate some negative posts
test_data = [
    {
        'platform': 'Twitter',
        'content': 'The customer service for TestBrand is terrible. Waited 2 hours on hold.',
        'sentiment': 'Negative',
        'polarity': -0.8
    },
    {
        'platform': 'Reddit', 
        'content': 'TestBrand product broke after one week. Very disappointed.',
        'sentiment': 'Negative',
        'polarity': -0.6
    },
    {
        'platform': 'Instagram',
        'content': 'Quality issues with TestBrand. Not worth the money.',
        'sentiment': 'Negative',
        'polarity': -0.7
    },
    {
        'platform': 'Twitter',
        'content': 'TestBrand shipping is so slow. Took 3 weeks to arrive.',
        'sentiment': 'Negative',
        'polarity': -0.5
    },
    {
        'platform': 'News',
        'content': 'Great product from TestBrand, highly recommended!',
        'sentiment': 'Positive',
        'polarity': 0.8
    }
]

def test_issue_detection():
    """Test issue detection function"""
    print("\n🔍 Testing Issue Detection...")
    print("-" * 40)
    
    try:
        issues = detect_issues_with_groq(test_data, "TestBrand")
        
        if issues:
            print("✅ Issues detected successfully!")
            print(f"Number of issues: {len(issues)}")
            for i, issue in enumerate(issues, 1):
                print(f"{i}. {issue.get('name', 'Unknown issue')}")
                print(f"   Severity: {issue.get('severity', 'Unknown')}")
                print(f"   Posts: {len(issue.get('posts', []))}")
        else:
            print("❌ No issues detected (function returned None)")
            return None
            
        return issues
        
    except Exception as e:
        print(f"❌ Error in issue detection: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

def test_response_templates(issues):
    """Test response template generation"""
    print("\n📝 Testing Response Template Generation...")
    print("-" * 40)
    
    if not issues:
        print("❌ Cannot test templates - no issues provided")
        return None
    
    try:
        templates = generate_response_templates_with_groq(issues, "TestBrand")
        
        if templates:
            print("✅ Response templates generated successfully!")
            print(f"Number of templates: {len(templates)}")
            for i, template in enumerate(templates):
                print(f"\n{i+1}. {template.get('issue', 'Unknown Issue')}:")
                print(f"   Severity: {template.get('severity', 'N/A')}")
                print(f"   Template: {template.get('template', 'N/A')[:100]}...")
                print(f"   Template ID: {template.get('template_id', 'N/A')}")
        else:
            print("❌ No templates generated (function returned None)")
            
        return templates
        
    except Exception as e:
        print(f"❌ Error in template generation: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    print("🧪 RESPONSE TEMPLATE DEBUG TEST")
    print("=" * 50)
    
    # Test 1: Issue Detection
    issues = test_issue_detection()
    
    # Test 2: Response Templates (if issues were detected)
    if issues:
        templates = test_response_templates(issues)
        
        if templates:
            print("\n🎉 SUCCESS: Both functions are working!")
            print("✅ Issue detection: WORKING")
            print("✅ Response templates: WORKING")
            print("\n💡 If these aren't showing in your app, check:")
            print("   1. Session state management")
            print("   2. UI display functions") 
            print("   3. Error handling in the main app")
        else:
            print("\n⚠️ PARTIAL: Issues detected but templates failed")
            print("✅ Issue detection: WORKING")
            print("❌ Response templates: FAILED")
    else:
        print("\n❌ FAILED: Issue detection is not working")
        print("❌ Issue detection: FAILED")
        print("❌ Response templates: CANNOT TEST")
    
    print(f"\nTest completed at: {os.popen('date /t && time /t').read().strip()}")
