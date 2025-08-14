#!/usr/bin/env python3
"""
Test the generate_response_templates_with_groq function specifically
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from services.analyzer import generate_response_templates_with_groq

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
            }
        ],
        'count': 1
    }
]

def test_templates():
    print("🧪 TESTING generate_response_templates_with_groq")
    print("=" * 50)
    
    try:
        print("🔍 Calling generate_response_templates_with_groq...")
        
        templates = generate_response_templates_with_groq(test_issues, "Apple")
        
        print(f"\n✅ Function completed. Result type: {type(templates)}")
        print(f"📈 Number of templates generated: {len(templates) if templates else 0}")
        
        if templates:
            print("\n🎯 GENERATED TEMPLATES:")
            print("-" * 40)
            for i, template in enumerate(templates, 1):
                print(f"\n{i}. Issue: {template.get('issue', 'Unknown')}")
                print(f"   Brand: {template.get('brand', 'Unknown')}")
                print(f"   Template ID: {template.get('template_id', 'Unknown')}")
                print(f"   Generated At: {template.get('generated_at', 'Unknown')}")
                template_text = template.get('template', '')
                if template_text:
                    print(f"   Template Preview: {template_text[:150]}{'...' if len(template_text) > 150 else ''}")
                else:
                    print("   Template: Not generated")
        else:
            print("❌ No templates generated")
            
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_templates()
