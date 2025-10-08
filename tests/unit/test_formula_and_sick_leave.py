from decimal import Decimal
from pension.calpers import age_factor_2_at_62, annual_unmodified

D = Decimal

def test_unmodified_benefit_examples_from_chart_factors():
    age = D("62.00"); factor = age_factor_2_at_62(age)
    assert factor == D("0.02000")
    assert annual_unmodified(factor, D("100000"), D("30.0")) == D("60000.00")

    age = D("63.00"); factor = age_factor_2_at_62(age)
    assert factor == D("0.02100")
    assert annual_unmodified(factor, D("96000"), D("28.5")) == D("57456.00")

    age = D("65.50"); factor = age_factor_2_at_62(age)
    assert factor == D("0.02350")
    assert annual_unmodified(factor, D("120000"), D("20.25")) == D("57105.00")

    age = D("67.00"); factor = age_factor_2_at_62(age)
    assert factor == D("0.02500")
    assert annual_unmodified(factor, D("85000"), D("32.1")) == D("68212.50")

def test_sick_leave_conversion_rule_120_days():
    factor = age_factor_2_at_62(D("62.00"))  # 0.02000
    annual_with = annual_unmodified(factor, D("80000"), D("15.5"))
    annual_without = annual_unmodified(factor, D("80000"), D("15.0"))
    assert annual_with == D("24800.00")
    assert annual_without == D("24000.00")
