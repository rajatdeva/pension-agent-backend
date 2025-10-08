#!/bin/bash
# Start the CalPERS Calculator Service

echo "Starting CalPERS Calculator Service..."
echo "Working directory: $(pwd)"
echo "Calculator directory: $(dirname "$0")"

# Change to the calculator service directory
cd "$(dirname "$0")"

# Activate virtual environment if it exists
if [ -f "../../.venv/bin/activate" ]; then
    source ../../.venv/bin/activate
    echo "Virtual environment activated"
fi

echo "Starting uvicorn server..."
uvicorn main:app --host 0.0.0.0 --port 8001 --reload
