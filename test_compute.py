#!/usr/bin/env python3
"""
Test script for the compute endpoint using the JavaScript payload structure
"""
import requests
import json
import uuid
from datetime import date

# Test payload matching your JavaScript function
test_payload = {
    "case_id": str(uuid.uuid4()),
    "plan_id": "calpers_state_misc_industrial_pepra_2_at_62",
    "plan_version_date": "2025-10-07",
    "member": {
        "date_of_birth": "1980-01-15"  # Will be 45 at retirement in 2025
    },
    "employment": {
        "class_id": "state_misc",
        "hire_date": "2000-06-01",
        "separation_date": "2025-12-31", 
        "retirement_date": "2026-01-01",
        "reciprocity": {
            "has_reciprocity": False,
            "other_system_name": None,
            "same_day_retirement": False
        }
    },
    "service_credit": {
        "earned_years": 25.5,
        "purchased_years": 2.0,
        "sick_leave_hours": 1000,
        "sick_leave_conversion_enabled": True
    },
    "compensation": {
        "final_average_compensation": {
            "value": 85000.0,
            "currency": "USD",
            "window_months_override": None
        }
    },
    "forms_requested": ["UNMOD"],
    "cola_projection": {
        "enable_banded_outcomes": True,
        "cpi_band": {
            "min": 0.00,
            "max": 0.05
        },
        "apply_cap": True
    },
    "audit": {
        "require_all_citations": True
    }
}

def test_compute_endpoint():
    """Test the compute endpoint"""
    url = "http://localhost:8000/compute/calpers/state-misc-industrial/2-at-62/v1"
    headers = {
        "Content-Type": "application/json",
        "Idempotency-Key": test_payload["case_id"]
    }
    
    print("Testing compute endpoint...")
    print(f"URL: {url}")
    print(f"Payload: {json.dumps(test_payload, indent=2)}")
    
    try:
        response = requests.post(url, json=test_payload, headers=headers, timeout=30)
        
        print(f"\nHTTP Status: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        
        if response.ok:
            result = response.json()
            print(f"✅ Success! Response: {json.dumps(result, indent=2)}")
            return True
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection error - make sure the server is running on localhost:8000")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {str(e)}")
        return False

def test_health_endpoint():
    """Test the health endpoint first"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=10)
        if response.ok:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except:
        print("❌ Server not reachable")
        return False

if __name__ == "__main__":
    print("🧪 Testing CalPERS Compute API")
    print("=" * 50)
    
    # First test if server is running
    if test_health_endpoint():
        test_compute_endpoint()
    else:
        print("\n💡 To start the server, run:")
        print("   python app/main.py")
        print("   or")
        print("   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload")