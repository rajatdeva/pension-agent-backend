#!/usr/bin/env python3

import json
from fastapi.testclient import TestClient
from main import app

def test_sample_request():
    """Test the calculator with the sample request JSON"""
    
    client = TestClient(app)
    
    # Load sample request
    with open("sample_request.json", "r") as f:
        payload = json.load(f)
    
    # Make request to calculator
    response = client.post("/compute/calpers/state-misc-industrial/2-at-62/v1", json=payload)
    
    print(f"Response Status: {response.status_code}")
    
    if response.status_code != 200:
        print(f"Error: {response.text}")
        return
    
    result = response.json()
    
    # Pretty print the response
    print("\n" + "="*80)
    print("CALPERS 2% AT 62 CALCULATION RESULTS")
    print("="*80)
    print(f"Case ID: {result['case_id']}")
    print(f"Plan: {result['plan_id']}")
    print(f"Version: {result['plan_version_date']}")
    print("")
    
    # Show benefit calculation details
    option = result["results"]["options"][0]
    print(f"Retirement Option: {option['code']} (Unmodified)")
    print(f"Monthly Gross Benefit: ${option['gross_monthly']:,.2f}")
    print(f"Annual Gross Benefit: ${option['annual_gross']:,.2f}")
    print("")
    
    # Show calculation steps
    print("CALCULATION BREAKDOWN:")
    print("-" * 40)
    for step in option["math_trace"]:
        step_name = step["step"].replace("_", " ").title()
        print(f"{step_name}:")
        
        if "value" in step:
            units = step.get("units", "")
            print(f"  Value: {step['value']} {units}")
        
        if "components" in step:
            print("  Components:")
            for comp in step["components"]:
                print(f"    {comp['label']}: {comp['value']}")
        
        if "age_at_retirement_years" in step:
            print(f"  Age at retirement: {step['age_at_retirement_years']:.2f} years")
            print(f"  Age factor: {step['factor']:.5f}")
        
        if "formula" in step:
            print(f"  Formula: {step['formula']}")
            print(f"  Annual result: ${step['annual_result']:,.2f}")
            print(f"  Monthly result: ${step['monthly_result']:,.2f}")
        
        print("")
    
    # Show COLA information
    cola = option["cola_bands"]
    print("COST OF LIVING ADJUSTMENT (COLA):")
    print("-" * 40)
    print(f"Annual cap: {cola['cap']*100:.1f}%")
    print(f"PPPA floor: {cola['pppa_floor']*100:.1f}% of original benefit")
    print(f"CPI band: {cola['cpi_band']['min']*100:.1f}% - {cola['cpi_band']['max']*100:.1f}%")
    print("")
    
    # Show rules applied
    print("RULES APPLIED:")
    print("-" * 40)
    for rule in result["rules_applied"]:
        print(f"• {rule['rule_id']}: {', '.join(rule['citation_ids'])}")
    
    print(f"\nConfidence Level: {result['confidence'].upper()}")
    
    return result

if __name__ == "__main__":
    import sys
    import os
    
    # Change to the calculator directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    test_sample_request()