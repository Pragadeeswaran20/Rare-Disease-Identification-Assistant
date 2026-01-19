@echo off
REM Simple startup script for Windows

echo Installing dependencies...
python -m pip install flask flask-cors python-dotenv sqlalchemy numpy pandas scikit-learn requests 2>nul

echo.
echo Loading data...
cd data
python load_data.py
cd ..

echo.
echo Starting Flask server on http://localhost:5000
echo Frontend: http://localhost:8000
echo.
cd backend
python app.py
