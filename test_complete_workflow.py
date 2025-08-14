#!/usr/bin/env python3
"""
Complete workflow test for optimized analyzer
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from services.analyzer import detect_issues_with_groq, generate_response_templates_with_groq

def test_complete_workflow():
    print("🧪 TESTING COMPLETE OPTIMIZED WORKFLOW")
    print("=" * 60)
    
    # Sample data with more negative posts
    sample_data = [
        {'content': 'The iPhone battery life is terrible. It barely lasts 3 hours with normal use.', 'platform': 'Twitter', 'sentiment': 'Negative'},
        {'content': 'Apple customer service is the worst. They kept me on hold for 2 hours and then hung up.', 'platform': 'Reddit', 'sentiment': 'Negative'},
        {'content': 'My iPhone screen cracked after just one small drop. Poor build quality for such an expensive phone.', 'platform': 'Facebook', 'sentiment': 'Negative'},
        {'content': 'The new iOS update made my phone so slow. Apple is forcing us to upgrade.', 'platform': 'Twitter', 'sentiment': 'Negative'},
        {'content': 'Overpriced products with planned obsolescence. Not worth the money.', 'platform': 'YouTube', 'sentiment': 'Negative'},
        {'content': 'Love my new iPhone! Amazing camera quality.', 'platform': 'Instagram', 'sentiment': 'Positive'},
        {'content': 'Apple support was very helpful today.', 'platform': 'Twitter', 'sentiment': 'Positive'},
    ]
    
    print(f"📊 Sample data: {len(sample_data)} posts ({len([p for p in sample_data if p['sentiment'] == 'Negative'])} negative)")
    
    # Step 1: Issue Detection
    print("\n🔍 Step 1: Issue Detection...")
    issues = detect_issues_with_groq(sample_data, "Apple")
    
    if issues:
        print(f"✅ Detected {len(issues)} issues:")
        for i, issue in enumerate(issues, 1):
            print(f"   {i}. {issue['name']} ({issue['severity']})")
        
        # Step 2: Response Templates
        print(f"\n🎯 Step 2: Response Templates (for top {min(len(issues), 2)} issues)...")
        templates = generate_response_templates_with_groq(issues, "Apple")
        
        if templates:
            print(f"✅ Generated {len(templates)} response templates:")
            for i, template in enumerate(templates, 1):
                print(f"   {i}. {template['issue']} (ID: {template['template_id']})")
                preview = template['template'][:100] + "..." if len(template['template']) > 100 else template['template']
                print(f"      Preview: {preview}")
            
            print(f"\n🎉 SUCCESS: Complete workflow completed!")
            print(f"   ✅ Issues detected: {len(issues)}")
            print(f"   ✅ Templates generated: {len(templates)}")
            print(f"   ⚡ API calls made: ~{len(issues) + len(templates)} (optimized)")
            
        else:
            print("❌ No response templates generated")
    else:
        print("❌ No issues detected")

if __name__ == "__main__":
    test_complete_workflow()
