#!/bin/bash

# Pension Agent Demo Setup Script
# Run this once to set up the demo environment

echo "🏦 Setting up Pension Agent Demo..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required. Please install Python 3.8+ first."
    exit 1
fi

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is required. Please install Git first."
    exit 1
fi

# Create demo directory
DEMO_DIR="$HOME/pension-agent-demo"
mkdir -p "$DEMO_DIR"
cd "$DEMO_DIR"

echo "📂 Demo directory: $DEMO_DIR"

# Clone the repository
if [ ! -d "document-processing-app" ]; then
    echo "📥 Downloading backend..."
    git clone https://github.com/rajatdeva/pension-agent-backend.git document-processing-app
fi

cd document-processing-app

# Create virtual environment
if [ ! -d ".venv" ]; then
    echo "🏗️  Setting up Python environment..."
    python3 -m venv .venv
fi

# Activate virtual environment and install dependencies
echo "📦 Installing dependencies..."
source .venv/bin/activate
pip install -r requirements.txt

echo "✅ Setup complete!"
echo ""
echo "🚀 To start the demo backend:"
echo "   cd $DEMO_DIR/document-processing-app"
echo "   source .venv/bin/activate"
echo "   uvicorn app.main:app --host 0.0.0.0 --port 8000"
echo ""
echo "Then update your Lovable frontend to use:"
echo "   VITE_API_BASE=http://localhost:8000"
echo ""
echo "📱 The frontend will be available at your Lovable URL"
echo "🔧 The backend will be running at http://localhost:8000"