@echo off
REM Pension Agent Demo Setup Script for Windows
REM Run this once to set up the demo environment

echo 🏦 Setting up Pension Agent Demo for Windows...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is required. Please install Python 3.8+ from python.org first.
    pause
    exit /b 1
)

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git is required. Please install Git from git-scm.com first.
    pause
    exit /b 1
)

REM Create demo directory
set DEMO_DIR=%USERPROFILE%\pension-agent-demo
mkdir "%DEMO_DIR%" 2>nul
cd /d "%DEMO_DIR%"

echo 📂 Demo directory: %DEMO_DIR%

REM Clone the repository
if not exist "pension-agent-backend" (
    echo 📥 Downloading backend...
    git clone https://github.com/rajatdeva/pension-agent-backend.git
)

cd pension-agent-backend

REM Create virtual environment
if not exist ".venv" (
    echo 🏗️ Setting up Python environment...
    python -m venv .venv
)

REM Activate virtual environment and install dependencies
echo 📦 Installing dependencies...
call .venv\Scripts\activate.bat
pip install -r requirements.txt

echo ✅ Setup complete!
echo.
echo 🚀 To start the demo backend:
echo    cd %DEMO_DIR%\pension-agent-backend
echo    .venv\Scripts\activate.bat
echo    uvicorn app.main:app --host 0.0.0.0 --port 8000
echo.
echo Then open your browser to: https://pension-logic-forge.lovable.app
echo.
echo 📱 The frontend will work with your local backend
echo 🔧 The backend will be running at http://localhost:8000

pause