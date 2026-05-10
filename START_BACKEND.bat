@echo off
echo ======================================================================
echo    AI ACADEMIC ASSISTANT - STARTING BACKEND
echo ======================================================================
echo.

cd backend

echo Checking Python installation...
python --version
if errorlevel 1 (
    echo ERROR: Python not found! Please install Python 3.8+
    pause
    exit /b 1
)

echo.
echo Starting Flask backend...
echo.
echo ======================================================================
echo    Backend will start on http://localhost:5000
echo    Open frontend/chat.html in your browser
echo    Press Ctrl+C to stop the server
echo ======================================================================
echo.

python app.py

pause
