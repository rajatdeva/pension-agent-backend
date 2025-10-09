import sys
from pathlib import Path

# Add parent directory to Python path to find pension module
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from decimal import Decimal
from datetime import date
from pension.calpers import age_factor_2_at_62, annual_unmodified

app = FastAPI(
    title="Pension Calculator - CalPERS 2@62 v1",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
openapi_url="/openapi.json"   # <- force exposure
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://pension-logic-forge.lovable.app",
        "https://*.lovable.app",
        "https://*.lovable.dev"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Inputs(BaseModel):
    case_id: str
    plan_id: str = "calpers_state_misc_industrial_pepra_2_at_62"
    plan_version_date: str
    member: dict
    employment: dict
    service_credit: dict
    compensation: dict
    forms_requested: list[str] = ["UNMOD"]
    cola_projection: dict = {}
    audit: dict = {}

def _parse_iso(d: str) -> date:
    y, m, dd = map(int, d.split("-"))
    return date(y, m, dd)

@app.post("/compute/calpers/state-misc-industrial/2-at-62/v1")
def compute(payload: Inputs):
    try:
        dob = _parse_iso(payload.member["date_of_birth"])
        ret_date = _parse_iso(payload.employment["retirement_date"])
        sep_date = _parse_iso(payload.employment["separation_date"])
    except Exception:
        raise HTTPException(400, "Invalid dates")

    age_years = Decimal((ret_date - dob).days) / Decimal("365.25")
    earned = Decimal(str(payload.service_credit["earned_years"]))
    purchased = Decimal(str(payload.service_credit.get("purchased_years", 0)))
    sick_hours = Decimal(str(payload.service_credit.get("sick_leave_hours", 0)))

    within_120 = (ret_date - sep_date).days <= 120
    sick_years = (sick_hours / Decimal("2000")).quantize(Decimal("0.0001")) if within_120 else Decimal("0")

    fas = Decimal(str(payload.compensation["final_average_compensation"]["value"]))

    total_service = (earned + purchased + sick_years).quantize(Decimal("0.0001"))
    factor = age_factor_2_at_62(age_years)
    ann = annual_unmodified(factor, fas, total_service)
    monthly = (ann / Decimal("12")).quantize(Decimal("0.01"))

    math_trace = [
        {"step":"final_average_compensation","value":float(fas),"units":"USD/year","citation_ids":["CIT_FC_PEPRA_36"]},
        {"step":"service_credit_total","value":float(total_service),"units":"years",
         "components":[{"label":"earned","value":float(earned)},
                       {"label":"purchased","value":float(purchased)},
                       {"label":"sick_leave_converted","value":float(sick_years),"assumption":"counts for calc only"}],
         "citation_ids":["CIT_SICKLEAVE_120","CIT_SERVICE_PURCHASE"]},
        {"step":"age_factor","age_at_retirement_years":float(age_years),
         "rounding":"floor_to_quarter","factor":float(factor),"citation_ids":["CIT_BF_2_62"]},
        {"step":"base_unmodified_benefit","formula":"factor * FAS * service_years",
         "annual_result":float(ann),"monthly_result":float(monthly)}
    ]

    return {
        "case_id": payload.case_id,
        "plan_id": payload.plan_id,
        "plan_version_date": payload.plan_version_date,
        "results":{
            "options":[
                {"code":"UNMOD","gross_monthly":float(monthly),"annual_gross":float(ann),
                 "survivor_percent":0,"math_trace":math_trace,
                 "cola_bands":{"cap":0.02,"pppa_floor":0.75,"cpi_band":{"min":0.00,"max":0.05}}}
            ]
        },
        "rules_applied":[
            {"rule_id":"benefit_factor_table","citation_ids":["CIT_BF_2_62"]},
            {"rule_id":"final_comp_method","citation_ids":["CIT_FC_PEPRA_36","CIT_RECIPROCITY_CORE"]},
            {"rule_id":"service_credit_rules","citation_ids":["CIT_SICKLEAVE_120","CIT_SERVICE_PURCHASE"]},
            {"rule_id":"cola_cap_and_pppa","citation_ids":["CIT_COLA_OVERVIEW","CIT_PPPA_THRESHOLDS"]}
        ],
        "confidence":"high","warnings":[],
        "evidence_conflicts":[]
    }
