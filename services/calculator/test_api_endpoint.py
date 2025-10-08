#!/usr/bin/env python3
"""
Test the calculator API endpoint directly with the new pension library integration.
"""

import sys
from pathlib import Path

# Add parent directory to Python path to find pension module
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from fastapi.testclient import TestClient
from main import app

def test_api_endpoint():
    """Test the calculator API endpoint with a simple request."""
    
    client = TestClient(app)
    
    # Simple test case
    payload = {
        "case_id": "API_TEST_001",
        "plan_id": "calpers_state_misc_industrial_pepra_2_at_62",
        "plan_version_date": "2025-10-07",
        "member": {
            "date_of_birth": "1962-01-01"
        },
        "employment": {
            "retirement_date": "2024-01-01",
            "separation_date": "2023-12-31"
        },
        "service_credit": {
            "earned_years": 20.0,
            "purchased_years": 0.0,
            "sick_leave_hours": 800.0
        },
        "compensation": {
            "final_average_compensation": {
                "value": 75000.00,
                "method": "highest_36_months"
            }
        },
        "forms_requested": ["UNMOD"]
    }
    
    response = client.post("/compute/calpers/state-misc-industrial/2-at-62/v1", json=payload)
    
    print(f"Response Status: {response.status_code}")
    
    if response.status_code != 200:
        print(f"Error: {response.text}")
        return False
    
    result = response.json()
    
    # Verify response structure
    assert result["case_id"] == "API_TEST_001"
    assert "results" in result
    assert "options" in result["results"]
    assert len(result["results"]["options"]) == 1
    
    option = result["results"]["options"][0]
    assert option["code"] == "UNMOD"
    assert "gross_monthly" in option
    assert "annual_gross" in option
    assert "math_trace" in option
    
    # Verify math trace has expected steps
    math_trace = option["math_trace"]
    steps = [step["step"] for step in math_trace]
    expected_steps = ["final_average_compensation", "service_credit_total", "age_factor", "base_unmodified_benefit"]
    
    for step in expected_steps:
        assert step in steps
    
    # Verify citations are present
    assert "rules_applied" in result
    assert len(result["rules_applied"]) > 0
    
    print(f"✅ API Test Passed!")
    print(f"   Monthly Benefit: ${option['gross_monthly']:,.2f}")
    print(f"   Annual Benefit: ${option['annual_gross']:,.2f}")
    print(f"   Math Trace Steps: {len(math_trace)}")
    print(f"   Rules Applied: {len(result['rules_applied'])}")
    
    return True

if __name__ == "__main__":
    test_api_endpoint()