from decimal import Decimal
from pension.calpers import age_factor_2_at_62

D = Decimal

def test_exact_ages_match_chart():
    assert age_factor_2_at_62(D("62.00")) == D("0.02000")
    assert age_factor_2_at_62(D("63.00")) == D("0.02100")
    assert age_factor_2_at_62(D("65.50")) == D("0.02350")
    assert age_factor_2_at_62(D("67.00")) == D("0.02500")
    assert age_factor_2_at_62(D("70.25")) == D("0.02500")

def test_quarter_increment_is_0_025_percentage_points():
    assert age_factor_2_at_62(D("62.00")) == D("0.02000")
    assert age_factor_2_at_62(D("62.25")) == D("0.02025")
    assert age_factor_2_at_62(D("62.50")) == D("0.02050")
    assert age_factor_2_at_62(D("62.75")) == D("0.02075")
    assert age_factor_2_at_62(D("63.00")) == D("0.02100")

def test_rounding_floor_to_prior_quarter_boundary():
    assert age_factor_2_at_62(D("62.24")) == D("0.02000")
    assert age_factor_2_at_62(D("62.26")) == D("0.02025")

def test_pre_62_and_post_67_bounds():
    assert age_factor_2_at_62(D("61.00")) == D("0.01900")
    assert age_factor_2_at_62(D("67.00")) == D("0.02500")
    assert age_factor_2_at_62(D("68.40")) == D("0.02500")
