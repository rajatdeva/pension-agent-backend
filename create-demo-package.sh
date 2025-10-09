#!/bin/bash

# Create a complete demo package for distribution to wealth advisors

echo "📦 Creating Pension Agent Demo Package..."

# Create temporary package directory
PACKAGE_DIR="pension-agent-demo-package"
rm -rf "$PACKAGE_DIR"
mkdir "$PACKAGE_DIR"

# Copy essential files
echo "📋 Copying demo files..."
cp demo-setup.sh "$PACKAGE_DIR/"
cp demo-setup.bat "$PACKAGE_DIR/"
cp start-demo.sh "$PACKAGE_DIR/"
cp WEALTH_ADVISOR_DEMO_PACKAGE.md "$PACKAGE_DIR/README.md"
cp requirements.txt "$PACKAGE_DIR/"

# Create a simple Windows start script
cat > "$PACKAGE_DIR/start-demo.bat" << 'EOF'
@echo off
echo 🚀 Starting Pension Agent Backend for Windows...

if not exist ".venv" (
    echo ❌ Virtual environment not found. Please run demo-setup.bat first.
    pause
    exit /b 1
)

call .venv\Scripts\activate.bat

echo 🏃‍♂️ Backend starting at http://localhost:8000
echo 📚 API Documentation: http://localhost:8000/docs  
echo ❤️ Health Check: http://localhost:8000/health
echo.
echo 🛑 Press Ctrl+C to stop the backend
echo.

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
EOF

# Create a README for the package
cat > "$PACKAGE_DIR/QUICK_START.md" << 'EOF'
# 🚀 Pension Agent Demo - Quick Start

## For Wealth Advisors

This package contains everything you need to run professional CalPERS pension calculations on your laptop.

### One-Time Setup (5 minutes)

**Mac/Linux:**
1. Open Terminal
2. Run: `./demo-setup.sh`

**Windows:** 
1. Double-click: `demo-setup.bat`

### Running Demo (30 seconds)

**Mac/Linux:**
1. Run: `./start-demo.sh`

**Windows:**
1. Double-click: `start-demo.bat`

2. Open browser to: **https://pension-logic-forge.lovable.app**

### Full Instructions
See `README.md` for complete documentation.

---
**Professional CalPERS calculations in seconds!** 🏦
EOF

# Make scripts executable
chmod +x "$PACKAGE_DIR/demo-setup.sh"
chmod +x "$PACKAGE_DIR/start-demo.sh" 2>/dev/null || true

echo "✅ Demo package created in: $PACKAGE_DIR/"
echo ""
echo "📁 Package contents:"
ls -la "$PACKAGE_DIR/"
echo ""
echo "📧 Send this folder to wealth advisors for easy demo setup!"
echo ""
echo "🚀 They just need to:"
echo "   1. Run the setup script once"  
echo "   2. Run the start script before each demo"
echo "   3. Open the frontend URL in their browser"