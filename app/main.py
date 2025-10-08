from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import uvicorn
import json
from pathlib import Path

app = FastAPI(
    title="Document Processing API",
    description="A FastAPI application for processing documents with OCR and vector search capabilities",
    version="0.1.0"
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
    p = Path(__file__).resolve().parents[2] / "data/plans/calpers/plan_spec_v1.json"
    return json.loads(p.read_text())

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)