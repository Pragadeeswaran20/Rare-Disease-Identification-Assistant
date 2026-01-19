# Command Reference Guide

Quick reference for common commands to run the Rare Disease Identification System.

## Initial Setup

### Option 1: Automated Setup (Recommended)

**Windows:**
```bash
setup.bat
```

**macOS/Linux:**
```bash
bash setup.sh
```

### Option 2: Manual Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Load sample data
cd data
python load_data.py
cd ..
```

---

## Running the System

### Terminal 1: Start Backend API
```bash
# Activate virtual environment (if not already active)
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Start Flask server
python backend/app.py
```

Expected output:
```
 * Running on http://0.0.0.0:5000
```

### Terminal 2: Start Frontend Server
```bash
# Activate virtual environment (if not already active)
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Start HTTP server for frontend
python -m http.server 8000 --directory frontend
```

Expected output:
```
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/)
```

### Browser
```
http://localhost:8000
```

---

## Database Management

### Initialize Database
```bash
venv\Scripts\activate  # Windows
python data/load_data.py
```

### Reset Database
```bash
# Delete existing database file
rm backend/rare_diseases.db  # Linux/macOS
del backend\rare_diseases.db  # Windows

# Reload data
cd data
python load_data.py
cd ..
```

### View Database Stats
```bash
python db_manage.py stats
```

### List All Diseases
```bash
python db_manage.py list_diseases
```

### List All Symptoms
```bash
python db_manage.py list_symptoms
```

---

## Testing & Development

### Test Backend Health
```bash
curl http://localhost:5000/health
```

### Test API Endpoints
```bash
# Get symptoms
curl http://localhost:5000/api/symptoms

# Get diseases
curl http://localhost:5000/api/diseases

# Get disease by ID
curl http://localhost:5000/api/disease/1

# Identify diseases from symptoms
curl -X POST http://localhost:5000/api/identify \
  -H "Content-Type: application/json" \
  -d '{"symptom_ids": [1, 3, 5]}'

# Search
curl "http://localhost:5000/api/search?q=Gaucher"
```

### Python Test Script
```python
import requests

BASE_URL = "http://localhost:5000/api"

# Get symptoms
response = requests.get(f"{BASE_URL}/symptoms")
print(response.json())

# Identify diseases
data = {"symptom_ids": [1, 3, 5]}
response = requests.post(f"{BASE_URL}/identify", json=data)
print(response.json())
```

---

## Configuration

### Set Environment Variables

**Windows (PowerShell):**
```powershell
$env:FLASK_ENV = "development"
$env:DEBUG = "True"
$env:PORT = "5000"
```

**Windows (Command Prompt):**
```bash
set FLASK_ENV=development
set DEBUG=True
set PORT=5000
```

**macOS/Linux (Bash):**
```bash
export FLASK_ENV=development
export DEBUG=True
export PORT=5000
```

### Create .env File
Create `backend/.env`:
```env
FLASK_ENV=development
DEBUG=True
PORT=5000
DATABASE_URL=sqlite:///rare_diseases.db
CORS_ORIGINS=*
MAX_RESULTS=10
CONFIDENCE_THRESHOLD=0.1
```

---

## Dependency Management

### Install Specific Package
```bash
pip install flask==2.3.3
```

### Update All Packages
```bash
pip install --upgrade -r requirements.txt
```

### Check Installed Packages
```bash
pip list
```

### Find Outdated Packages
```bash
pip list --outdated
```

### Generate Requirements
```bash
pip freeze > requirements.txt
```

---

## Troubleshooting Commands

### Check Python Version
```bash
python --version
```

### Verify Virtual Environment
```bash
# Should show path to venv
which python  # macOS/Linux
where python  # Windows
```

### Check Port Usage
```bash
# macOS/Linux: Check port 5000
lsof -i :5000

# Windows: Check port 5000
netstat -ano | findstr :5000
```

### Kill Process Using Port
```bash
# macOS/Linux
lsof -ti:5000 | xargs kill -9

# Windows (PowerShell as admin)
Get-Process -Id (Get-NetTCPConnection -LocalPort 5000).OwningProcess | Stop-Process
```

---

## Development Workflows

### Adding a New Disease

1. Edit `data/sample_diseases.py`
2. Add to `SAMPLE_DISEASES` list:
```python
{
    'name': 'Disease Name',
    'description': 'Description...',
    'prevalence': 'Rare',
    'severity': 'High',
    'icd_code': 'ABC.123',
    'omim_id': '123456',
    'symptoms': ['symptom1', 'symptom2']
}
```
3. Reload database:
```bash
cd data
python load_data.py
cd ..
```

### Adding a New Symptom

1. Edit `data/sample_diseases.py`
2. Add to `SAMPLE_SYMPTOMS` list:
```python
{
    'name': 'Symptom Name',
    'category': 'Category',
    'severity_level': 'Mild'
}
```
3. Associate with disease in `SAMPLE_DISEASES`
4. Reload database (see above)

### Testing Frontend Changes

```bash
# No rebuild needed - just refresh browser
# Changes take effect immediately
```

### Testing Backend Changes

```bash
# Restart Flask server
# Press Ctrl+C in backend terminal
# Run: python backend/app.py
```

---

## Production Deployment

### Using Gunicorn (Linux/macOS)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app
```

### Using Waitress (Windows)
```bash
pip install waitress
waitress-serve --port=5000 backend.app:app
```

### Using Docker
```bash
# Build
docker build -t rare-disease-id .

# Run
docker run -p 5000:5000 rare-disease-id
```

### Deploy to Heroku
```bash
heroku login
heroku create your-app-name
git push heroku main
```

---

## Stopping the System

### Stop Backend
```bash
# Press Ctrl+C in the backend terminal
```

### Stop Frontend
```bash
# Press Ctrl+C in the frontend terminal
```

### Stop All Services
```bash
# Close all terminal windows or:
# Press Ctrl+C in each terminal
```

---

## Deactivate Virtual Environment
```bash
deactivate
```

---

## Quick Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Data loaded into database
- [ ] Backend running on port 5000
- [ ] Frontend running on port 8000
- [ ] Browser accessing http://localhost:8000
- [ ] Can select symptoms and identify diseases

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Port 5000/8000 in use | Change port or kill process |
| Python not found | Add to PATH or use python3 |
| Import errors | Activate virtual environment |
| Database missing | Run `python data/load_data.py` |
| Blank page | Check backend running, refresh browser |
| Symptoms don't load | Check database was initialized |
| CORS errors | Backend must be running first |

---

## Resources

- **Python**: `python --help`
- **Flask**: `python backend/app.py --help`
- **pip**: `pip --help`
- **Documentation**: See README.md and docs/

---

**Pro Tip**: Create shell scripts or batch files for frequently used commands!

Example `start.sh`:
```bash
#!/bin/bash
source venv/bin/activate
python backend/app.py &
python -m http.server 8000 --directory frontend
```

Example `start.bat`:
```batch
@echo off
call venv\Scripts\activate
start python backend\app.py
python -m http.server 8000 --directory frontend
```
