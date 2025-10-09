from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date
from decimal import Decimal

class Member(BaseModel):
    date_of_birth: date

class Reciprocity(BaseModel):
    has_reciprocity: bool
    other_system_name: Optional[str] = None
    same_day_retirement: bool

class Employment(BaseModel):
    class_id: str
    hire_date: date
    separation_date: date
    retirement_date: date
    reciprocity: Reciprocity

class ServiceCredit(BaseModel):
    earned_years: float
    purchased_years: float = 0
    sick_leave_hours: float = 0
    sick_leave_conversion_enabled: bool = True

class FinalAverageCompensation(BaseModel):
    value: float
    currency: str = "USD"
    window_months_override: Optional[int] = None

class Compensation(BaseModel):
    final_average_compensation: FinalAverageCompensation

class CPIBand(BaseModel):
    min: float
    max: float

class COLAProjection(BaseModel):
    enable_banded_outcomes: bool = True
    cpi_band: CPIBand
    apply_cap: bool = True

class Audit(BaseModel):
    require_all_citations: bool = True

class ComputeRequest(BaseModel):
    case_id: str
    plan_id: str
    plan_version_date: str
    member: Member
    employment: Employment
    service_credit: ServiceCredit
    compensation: Compensation
    forms_requested: List[str]
    cola_projection: COLAProjection
    audit: Audit

class BenefitCalculation(BaseModel):
    monthly_benefit: float
    annual_benefit: float
    benefit_factor: float
    service_years: float
    final_compensation: float

class ComputeResponse(BaseModel):
    case_id: str
    plan_id: str
    status: str
    calculation: BenefitCalculation
    options_requested: List[str]
    computed_at: str
    citations: List[str] = []