from fastapi import FastAPI, HTTPException, Header
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import json
import os
from pathlib import Path
from typing import Optional
from app.models import ComputeRequest, ComputeResponse
from app.compute_service import PensionCalculator

# Environment-based configuration
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
DEBUG = os.getenv("DEBUG", "true").lower() == "true"

app = FastAPI(
    title="Pension Agent Backend API",
    description="A FastAPI backend for CalPERS pension calculations and document processing",
    version="1.0.0",
    debug=DEBUG
)

# Configure CORS
allow_origins = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:5173",
    "https://pension-logic-forge.lovable.app",
    "https://*.lovable.app",
    "https://*.lovable.dev",
    "*"  # Allow all origins for development - remove in production
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files (only if directory exists)
try:
    static_dir = Path("static")
    if static_dir.exists() and static_dir.is_dir():
        app.mount("/static", StaticFiles(directory="static"), name="static")
except Exception:
    # If static directory doesn't exist, skip mounting
    pass

@app.get("/")
async def root():
    """Root endpoint returning a simple HTML page"""
    return HTMLResponse("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Document Processing App</title>
    </head>
    <body>
        <h1>Document Processing API</h1>
        <p>Welcome to the Document Processing application!</p>
        <p><a href="/docs">View API Documentation</a></p>
    </body>
    </html>
    """)

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "document-processing-api"}

@app.get("/debug/env")
def debug_env():
    """Debug endpoint to show environment variables for troubleshooting frontend connection"""
    return {
        "message": "If you can see this, your frontend is successfully connecting to localhost:8000!",
        "backend_url": "http://localhost:8000",
        "endpoints": {
            "health": "http://localhost:8000/health",
            "plan_spec": "http://localhost:8000/plans/calpers/2-at-62/spec",
            "docs": "http://localhost:8000/docs"
        },
        "frontend_should_use": "VITE_API_BASE=http://localhost:8000"
    }

@app.get("/debug/paths")
def debug_paths():
    """Debug endpoint to show path information"""
    import os
    import sys
    
    possible_paths = [
        Path(__file__).resolve().parents[1] / "data/plans/calpers/plan_spec_v1.json",
        Path(__file__).resolve().parent.parent / "data/plans/calpers/plan_spec_v1.json",
        Path.cwd() / "data/plans/calpers/plan_spec_v1.json",
        Path("/opt/render/project/src/data/plans/calpers/plan_spec_v1.json"),
    ]
    
    return {
        "environment": ENVIRONMENT,
        "debug": DEBUG,
        "current_file": str(Path(__file__).resolve()),
        "current_working_directory": str(Path.cwd()),
        "sys_path": sys.path[:3],  # First 3 entries
        "environment_vars": {
            "PATH": os.getenv("PATH", "Not set")[:100] + "..." if os.getenv("PATH") else "Not set",
            "PYTHONPATH": os.getenv("PYTHONPATH", "Not set"),
            "HOME": os.getenv("HOME", "Not set"),
        },
        "possible_paths": [
            {
                "path": str(p),
                "exists": p.exists(),
                "is_file": p.is_file() if p.exists() else False
            }
            for p in possible_paths
        ],
        "directory_structure": [
            str(p) for p in Path.cwd().glob('**/*') if p.is_file()
        ][:20]  # Limit to first 20 files
    }

@app.get("/plans/calpers/2-at-62/spec")
def plan_spec():
    """Get CalPERS 2-at-62 plan specification"""
    try:
        # Try multiple possible paths for robustness across environments
        possible_paths = [
            Path(__file__).resolve().parents[1] / "data/plans/calpers/plan_spec_v1.json",  # Development
            Path(__file__).resolve().parent.parent / "data/plans/calpers/plan_spec_v1.json",  # Alternative
            Path.cwd() / "data/plans/calpers/plan_spec_v1.json",  # Current working directory
            Path("/opt/render/project/src/data/plans/calpers/plan_spec_v1.json"),  # Render deployment path
        ]
        
        for p in possible_paths:
            if p.exists():
                return json.loads(p.read_text())
        
        # If file not found, return embedded fallback data
        fallback_plan_spec = {
            "schema_version": "PlanSpec v1",
            "plan_id": "calpers_state_misc_industrial_pepra_2_at_62",
            "plan_name": "CalPERS State Miscellaneous & Industrial - 2% at 62",
            "sponsor": "California Public Employees' Retirement System (CalPERS)",
            "jurisdiction_type": "state",
            "version_date": "2025-10-09",
            "effective_date_range": {"start": "2013-01-01", "end": None},
            "membership_classes": [
                {"class_id": "state_misc", "name": "State Miscellaneous"},
                {"class_id": "state_industrial", "name": "State Industrial"}
            ],
            "tiers": [{
                "tier_id": "PEPRA_2013_PLUS",
                "eligible_entry_dates": {"start": "2013-01-01", "end": None},
                "class_ids": ["state_misc", "state_industrial"],
                "vesting_years": 5,
                "normal_retirement_age": 62,
                "min_retirement_age": 52,
                "final_comp_method": {
                    "window_months": 36,
                    "reciprocity_allowed": True,
                    "notes": "Final compensation is highest average annual compensation earnable during a 36‑month consecutive period for PEPRA members.",
                    "citation_ids": ["CIT_FC_PEPRA_36", "CIT_RECIPROCITY_CORE"]
                },
                "accrual": {
                    "type": "benefit_factor_by_age",
                    "age_granularity": "quarter_year",
                    "table_ref": "BF_2_AT_62_AGE_TABLE",
                    "max_age_factor": 0.025,
                    "notes": "Age factor comes from official 2% at 62 chart, quarter‑year increments from 52 to 67. For age over 67, factor is 2.5%.",
                    "citation_ids": ["CIT_BF_2_62"]
                }
            }]
        }
        
        return fallback_plan_spec
        
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=500, detail=f"Invalid JSON in plan specification file: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reading plan specification: {str(e)}")

# Initialize pension calculator
calculator = PensionCalculator()

@app.post("/compute/calpers/state-misc-industrial/2-at-62/v1", response_model=ComputeResponse)
async def compute_pension(
    request: ComputeRequest,
    idempotency_key: Optional[str] = Header(None, alias="Idempotency-Key")
):
    """Compute CalPERS pension benefits for state misc/industrial 2% at 62 plan"""
    try:
        # Validate plan ID matches endpoint
        if request.plan_id != "calpers_state_misc_industrial_pepra_2_at_62":
            raise HTTPException(
                status_code=400, 
                detail=f"Plan ID {request.plan_id} does not match endpoint plan"
            )
        
        # Compute the pension
        result = calculator.compute_pension(request)
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Computation failed: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)