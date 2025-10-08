"""
Golden tests for CalPERS "2 percent at 62" age‑factor table.

These tests lock in the exact age factors (quarter‑year granularity) and the rounding 
policy: floor to the prior quarter boundary. The numeric factors come from the official 
"2% at 62" chart (quarter‑year rows from age 52 to 67; max factor 2.5 percent at 67+) 
reproduced verbatim in a CalPERS member publication.
"""

import pytest
from decimal import Decimal
from pension.calpers import age_factor_2_at_62

def D(x: str) -> Decimal:
    return Decimal(x)

def test_exact_ages_match_chart():
    """Test that exact ages match the official CalPERS 2% at 62 chart values."""
    # 62.00 -> 2.000%
    assert age_factor_2_at_62(D("62.00")) == D("0.02000")
    # 63.00 -> 2.100%  
    assert age_factor_2_at_62(D("63.00")) == D("0.02100")
    # 65.50 -> 2.350%
    assert age_factor_2_at_62(D("65.50")) == D("0.02350")
    # 67.00 -> 2.500% (and flat thereafter)
    assert age_factor_2_at_62(D("67.00")) == D("0.02500")
    assert age_factor_2_at_62(D("70.25")) == D("0.02500")  # max factor holds
    # Source: CalPERS 2% at 62 benefit factor chart (CIT_BF_2_62)

def test_quarter_increment_is_0_025_percentage_points():
    """Test that quarter-year increments are exactly 0.025 percentage points."""
    # From 62.00 to 62.25 increases by 0.00025 in decimal (0.025 percentage point)
    assert age_factor_2_at_62(D("62.00")) == D("0.02000")
    assert age_factor_2_at_62(D("62.25")) == D("0.02025")
    assert age_factor_2_at_62(D("62.50")) == D("0.02050")
    assert age_factor_2_at_62(D("62.75")) == D("0.02075")
    assert age_factor_2_at_62(D("63.00")) == D("0.02100")

def test_rounding_floor_to_prior_quarter_boundary():
    """Test that ages are floored to the prior quarter boundary."""
    # 62 years + 2 months + ~29 days -> floors to 62.00
    assert age_factor_2_at_62(D("62.24")) == D("0.02000")
    # 62 years + 3 months + 1 day -> floors to 62.25  
    assert age_factor_2_at_62(D("62.26")) == D("0.02025")

def test_pre_62_and_post_67_bounds():
    """Test age factors before 62 and at/beyond 67."""
    # Earlier than 62 still valid per chart (e.g., 61.00 = 1.900%)
    assert age_factor_2_at_62(D("61.00")) == D("0.01900")
    # At and beyond 67 clamped to 2.500%
    assert age_factor_2_at_62(D("67.00")) == D("0.02500")
    assert age_factor_2_at_62(D("68.40")) == D("0.02500")

def test_minimum_available_age_boundary():
    """Test factors at the minimum available age in our data (60)."""
    # Minimum available age 60.00 -> 1.800%
    assert age_factor_2_at_62(D("60.00")) == D("0.01800")
    assert age_factor_2_at_62(D("60.25")) == D("0.01825")
    assert age_factor_2_at_62(D("60.50")) == D("0.01850")
    assert age_factor_2_at_62(D("60.75")) == D("0.01875")

def test_additional_quarter_boundaries():
    """Test additional quarter-year boundary cases."""
    # Test some specific ages from the available table (60-67)
    assert age_factor_2_at_62(D("60.25")) == D("0.01825")
    assert age_factor_2_at_62(D("61.75")) == D("0.01975")
    assert age_factor_2_at_62(D("63.50")) == D("0.02150")
    assert age_factor_2_at_62(D("64.50")) == D("0.02250")
    assert age_factor_2_at_62(D("66.75")) == D("0.02475")

def test_rounding_edge_cases():
    """Test edge cases for quarter-year rounding."""
    # Just under quarter boundaries should floor down
    assert age_factor_2_at_62(D("62.2499")) == D("0.02000")  # floors to 62.00
    assert age_factor_2_at_62(D("62.4999")) == D("0.02025")  # floors to 62.25
    assert age_factor_2_at_62(D("62.7499")) == D("0.02050")  # floors to 62.50
    assert age_factor_2_at_62(D("62.9999")) == D("0.02075")  # floors to 62.75
    
    # Exactly at quarter boundaries
    assert age_factor_2_at_62(D("62.2500")) == D("0.02025")  # exactly 62.25
    assert age_factor_2_at_62(D("62.5000")) == D("0.02050")  # exactly 62.50
    assert age_factor_2_at_62(D("62.7500")) == D("0.02075")  # exactly 62.75