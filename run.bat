@echo off
REM Image to Video Generator - Run Script
REM This script sets up and runs the Flask application on Windows

echo.
echo ========================================
echo  Image to Video Generator - Starting
echo ========================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

REM Check if .env exists
if not exist ".env" (
    echo.
    echo WARNING: .env file not found!
    echo Please copy .env.example to .env and add your Google API key
    echo.
    pause
    exit /b 1
)

REM Start the application
echo.
echo Starting Flask application...
echo.
echo Open your browser at: http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo.
python app.py

pause
