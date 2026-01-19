@echo off
REM Setup script for Windows

echo ================================
echo Rare Disease Identification System
echo Setup Script
echo ================================
echo.

REM Check Python version
echo Checking Python version...
python --version

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Load data
echo Loading sample data...
cd data
python load_data.py
cd ..

echo.
echo ================================
echo Setup Complete!
echo ================================
echo.
echo To start the system:
echo.
echo 1. Terminal 1 - Start Backend:
echo    venv\Scripts\activate
echo    python backend\app.py
echo.
echo 2. Terminal 2 - Start Frontend:
echo    python -m http.server 8000 --directory frontend
echo.
echo 3. Open browser to:
echo    http://localhost:8000
echo.
pause
