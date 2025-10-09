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
