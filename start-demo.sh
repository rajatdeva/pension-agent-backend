#!/bin/bash

# Pension Agent Demo Startup Script
# Run this to start the demo backend

echo "🚀 Starting Pension Agent Backend..."

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "❌ Virtual environment not found. Please run ./demo-setup.sh first."
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Check if dependencies are installed
if ! python -c "import fastapi" 2>/dev/null; then
    echo "❌ Dependencies not installed. Please run ./demo-setup.sh first."
    exit 1
fi

echo "🏃‍♂️ Backend starting at http://localhost:8000"
echo "📚 API Documentation: http://localhost:8000/docs"
echo "❤️  Health Check: http://localhost:8000/health"
echo ""
echo "🛑 Press Ctrl+C to stop the backend"
echo ""

# Start the FastAPI server
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload