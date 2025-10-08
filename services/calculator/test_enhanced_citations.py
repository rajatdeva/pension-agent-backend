#!/usr/bin/env python3
"""
Test Enhanced Citation System

Demonstrates paragraph-level citation precision in calculator responses.
"""

import json
from enhanced_citations import enhanced_citations

def test_enhanced_citation_lookup():
    """Test the enhanced citation system."""
    print("🧪 Testing Enhanced Citation System")
    print("=" * 50)
    
    # Test citation IDs used in calculator
    test_citation_ids = [
        "CIT_BF_2_62",
        "CIT_SICKLEAVE_120", 
        "CIT_COLA_OVERVIEW",
        "CIT_FC_PEPRA_36"
    ]
    
    # Get enhanced citation info
    enhanced_info = enhanced_citations.get_enhanced_citation_info(test_citation_ids)
    
    print(f"📋 Citations Tested: {len(test_citation_ids)}")
    print(f"   Basic Citations Found: {len(enhanced_info['basic_citations'])}")
    print(f"   Enhanced Citations: {len(enhanced_info['enhanced_citations'])}")
    print(f"   Total Paragraphs: {len(enhanced_info['paragraph_details'])}")
    print()
    
    # Show enhanced citations
    for enhanced in enhanced_info['enhanced_citations']:
        print(f"✅ Enhanced Citation: {enhanced['id']}")
        print(f"   PDF: {enhanced['enhanced_pdf']}")
        print(f"   Paragraphs: {enhanced['paragraph_count']}")
        print(f"   Notes: {enhanced['enhancement_notes']}")
        print()
    
    # Show audit trail format
    print("📝 Audit Trail Format:")
    print("-" * 40)
    audit_trail = enhanced_citations.format_citation_audit_trail(["CIT_BF_2_62"])
    
    for entry in audit_trail:
        print(f"Rule: {entry['rule_id']}")
        print(f"Title: {entry['title']}")
        
        if 'enhanced_source' in entry:
            print(f"Enhanced Source: {entry['enhanced_source']['pdf']}")
            print(f"Paragraph Count: {entry['enhanced_source']['paragraph_count']}")
        
        if 'paragraph_precision' in entry:
            print(f"Paragraph Precision ({len(entry['paragraph_precision'])} paragraphs):")
            for i, para in enumerate(entry['paragraph_precision'][:2], 1):  # Show first 2
                print(f"  {i}. {para['location']}")
                print(f"     PID: {para['pid']}")
                print(f"     Text: {para['text_preview']}")
        print()

def test_calculator_integration_example():
    """Show how enhanced citations would appear in calculator responses."""
    print("🧮 Calculator Integration Example")
    print("=" * 40)
    
    # Simulate calculator response with enhanced citations
    example_citation_ids = ["CIT_BF_2_62", "CIT_SICKLEAVE_120"]
    enhanced_audit = enhanced_citations.format_citation_audit_trail(example_citation_ids)
    
    # Mock calculator response structure
    calculator_response = {
        "case_id": "ENHANCED_001",
        "results": {
            "options": [{
                "code": "UNMOD",
                "gross_monthly": 4599.59,
                "annual_gross": 55195.07
            }]
        },
        "rules_applied": enhanced_audit,  # Enhanced with paragraph precision!
        "confidence": "high",
        "warnings": [],
        "evidence_conflicts": []
    }
    
    print("📊 Enhanced Calculator Response:")
    print(json.dumps(calculator_response, indent=2))

if __name__ == "__main__":
    test_enhanced_citation_lookup()
    print("\n" + "="*60 + "\n")
    test_calculator_integration_example()