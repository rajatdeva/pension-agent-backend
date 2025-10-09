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

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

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

@app.get("/plans/calpers/2-at-62/spec")
def plan_spec():
    """Get CalPERS 2-at-62 plan specification"""
    try:
        p = Path(__file__).resolve().parents[1] / "data/plans/calpers/plan_spec_v1.json"
        if not p.exists():
            raise HTTPException(status_code=404, detail=f"Plan specification file not found: {p}")
        return json.loads(p.read_text())
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Invalid JSON in plan specification file")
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