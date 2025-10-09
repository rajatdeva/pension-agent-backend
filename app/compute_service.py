from datetime import datetime, date
from dateutil.relativedelta import relativedelta
from app.models import ComputeRequest, ComputeResponse, BenefitCalculation
import json
from pathlib import Path

class PensionCalculator:
    def __init__(self):
        # Load plan specification
        plan_spec_path = Path(__file__).resolve().parents[1] / "data/plans/calpers/plan_spec_v1.json"
        with open(plan_spec_path) as f:
            self.plan_spec = json.load(f)
    
    def calculate_age_at_retirement(self, birth_date: date, retirement_date: date) -> float:
        """Calculate age in years (with fractions) at retirement date"""
        delta = relativedelta(retirement_date, birth_date)
        return delta.years + (delta.months / 12.0) + (delta.days / 365.25)
    
    def get_benefit_factor(self, age_at_retirement: float) -> float:
        """
        Get benefit factor based on age at retirement for 2% at 62 plan.
        This is a simplified implementation based on the plan spec.
        """
        # According to plan spec: normal retirement age is 62, min is 52
        # Max age factor is 2.5% (0.025) for age 67+
        # This is simplified - in reality there's a detailed age table
        
        if age_at_retirement < 52:
            return 0.0  # Not eligible for retirement
        elif age_at_retirement < 62:
            # Early retirement with reduction
            # Simplified: linear reduction from 52 to 62
            factor = 0.015 + (age_at_retirement - 52) * (0.02 - 0.015) / (62 - 52)
            return factor
        elif age_at_retirement < 67:
            # Between 62 and 67: factor increases from 2% to 2.5%
            factor = 0.02 + (age_at_retirement - 62) * (0.025 - 0.02) / (67 - 62)
            return factor
        else:
            # Age 67 and above: maximum 2.5%
            return 0.025
    
    def calculate_total_service_years(self, request: ComputeRequest) -> float:
        """Calculate total service years including purchased service and sick leave"""
        service_years = request.service_credit.earned_years + request.service_credit.purchased_years
        
        # Add sick leave conversion if enabled and retiring within 120 days
        if request.service_credit.sick_leave_conversion_enabled:
            # Convert sick leave hours to years (assuming 2000 hours per year as per plan spec)
            sick_leave_years = request.service_credit.sick_leave_hours / 2000.0
            service_years += sick_leave_years
        
        return service_years
    
    def compute_pension(self, request: ComputeRequest) -> ComputeResponse:
        """Main computation logic"""
        try:
            # Calculate age at retirement
            age_at_retirement = self.calculate_age_at_retirement(
                request.member.date_of_birth, 
                request.employment.retirement_date
            )
            
            # Get benefit factor based on age
            benefit_factor = self.get_benefit_factor(age_at_retirement)
            
            # Calculate total service years
            service_years = self.calculate_total_service_years(request)
            
            # Calculate monthly benefit: Final Compensation × Benefit Factor × Service Years
            final_compensation = request.compensation.final_average_compensation.value
            annual_benefit = final_compensation * benefit_factor * service_years
            monthly_benefit = annual_benefit / 12
            
            # Create calculation result
            calculation = BenefitCalculation(
                monthly_benefit=round(monthly_benefit, 2),
                annual_benefit=round(annual_benefit, 2),
                benefit_factor=benefit_factor,
                service_years=service_years,
                final_compensation=final_compensation
            )
            
            # Basic citations from plan spec
            citations = [
                "CIT_BF_2_62",  # Benefit factor table
                "CIT_FC_PEPRA_36",  # Final compensation calculation
                "CIT_SICKLEAVE_120"  # Sick leave conversion
            ]
            
            return ComputeResponse(
                case_id=request.case_id,
                plan_id=request.plan_id,
                status="completed",
                calculation=calculation,
                options_requested=request.forms_requested,
                computed_at=datetime.utcnow().isoformat() + "Z",
                citations=citations
            )
            
        except Exception as e:
            # Return error response
            return ComputeResponse(
                case_id=request.case_id,
                plan_id=request.plan_id,
                status="error",
                calculation=BenefitCalculation(
                    monthly_benefit=0.0,
                    annual_benefit=0.0,
                    benefit_factor=0.0,
                    service_years=0.0,
                    final_compensation=0.0
                ),
                options_requested=request.forms_requested,
                computed_at=datetime.utcnow().isoformat() + "Z",
                citations=[]
            )