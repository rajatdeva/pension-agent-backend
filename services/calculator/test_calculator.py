import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_calpers_calculation():
    """Test CalPERS 2% at 62 calculation with sample data"""
    
    # Sample test case: Member retiring at age 62 with 25 years service
    payload = {
        "case_id": "TEST_001",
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
            "earned_years": 25.0,
            "purchased_years": 0.0,
            "sick_leave_hours": 1000.0
        },
        "compensation": {
            "final_average_compensation": {
                "value": 80000.00,
                "method": "highest_36_months"
            }
        },
        "forms_requested": ["UNMOD"]
    }
    
    response = client.post("/compute/calpers/state-misc-industrial/2-at-62/v1", json=payload)
    
    assert response.status_code == 200
    
    result = response.json()
    
    # Verify basic structure
    assert result["case_id"] == "TEST_001"
    assert result["plan_id"] == "calpers_state_misc_industrial_pepra_2_at_62"
    assert "results" in result
    assert "options" in result["results"]
    
    # Check the unmodified option
    unmod_option = result["results"]["options"][0]
    assert unmod_option["code"] == "UNMOD"
    assert "gross_monthly" in unmod_option
    assert "annual_gross" in unmod_option
    assert "math_trace" in unmod_option
    
    # Verify math trace includes expected steps
    math_trace = unmod_option["math_trace"]
    trace_steps = [step["step"] for step in math_trace]
    expected_steps = ["final_average_compensation", "service_credit_total", "age_factor", "base_unmodified_benefit"]
    
    for step in expected_steps:
        assert step in trace_steps
    
    # Verify citations are included
    assert "rules_applied" in result
    assert len(result["rules_applied"]) > 0
    
    print(f"Test passed! Monthly benefit: ${unmod_option['gross_monthly']:.2f}")
    print(f"Annual benefit: ${unmod_option['annual_gross']:.2f}")

if __name__ == "__main__":
    test_calpers_calculation()