# Quick Start Guide

Get the Rare Disease Identification System up and running in 5 minutes!

## Prerequisites
- Python 3.8 or higher installed
- Terminal/Command Prompt
- Web browser

## Installation (2 minutes)

1. **Navigate to project folder**
```bash
cd "rare disease identification system"
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Load sample data**
```bash
cd data
python load_data.py
cd ..
```

Expected output:
```
Loading symptoms...
Loaded 50 symptoms
Loading diseases...
Loaded 12 diseases
Database loaded successfully!
```

## Running (3 minutes)

### Terminal 1: Start API Backend
```bash
python backend/app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
```

### Terminal 2: Start Web Frontend
```bash
# Windows
python -m http.server 8000 --directory frontend

# macOS/Linux
python3 -m http.server 8000 --directory frontend
```

You should see:
```
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/)
```

## Access the Application

Open your web browser and go to:
```
http://localhost:8000
```

## Using the System

### Symptom Checker (Main Feature)
1. Click on "Symptom Checker" tab
2. Search for or click symptoms you're experiencing
3. Selected symptoms appear in "Selected Symptoms" section
4. Click "Identify Diseases" button
5. View matching diseases with confidence scores

### Disease Database
1. Click on "Disease Database" tab
2. Browse all 12 rare diseases
3. Click on any disease to see details

### Search
1. Click on "Search" tab
2. Type disease or symptom name (min 2 characters)
3. View results

## Example Symptoms to Try

Try selecting these symptoms to test:
- "Tall stature"
- "Chest deformity"
- "Joint hypermobility"

**Expected Result**: Marfan Syndrome with high confidence

## Common Tasks

### Change API Port
In `backend/app.py`, change:
```python
app.run(host='0.0.0.0', port=5001)  # Changed from 5000
```

Then update frontend `script.js`:
```javascript
const API_BASE_URL = 'http://localhost:5001/api';
```

### Add New Diseases
1. Edit `data/sample_diseases.py`
2. Add disease to `SAMPLE_DISEASES` list
3. Run `python data/load_data.py`

### Reset Database
```bash
# Delete database
rm backend/rare_diseases.db  # or del for Windows

# Reload data
cd data
python load_data.py
cd ..
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Port 5000 in use" | Change PORT in backend/app.py or use `set PORT=5001` |
| Import errors | Verify virtual environment is activated |
| "Database not found" | Run `python data/load_data.py` |
| Blank web page | Check that backend is running, verify API URL |
| CORS errors | Ensure backend running on port 5000 |

## Next Steps

1. ✅ Explore the symptom matching feature
2. ✅ Check out the disease database
3. ✅ Try different symptom combinations
4. ✅ Read full documentation in README.md
5. ✅ Review API documentation in docs/API_REFERENCE.md
6. ✅ Consider deploying to production (docs/INSTALLATION.md)

## System Architecture

```
Frontend (Port 8000)
    ↓ (API Calls)
Backend API (Port 5000)
    ↓ (SQL Queries)
Database (rare_diseases.db)
    ↓ (Disease Data)
Disease Database (12 diseases, 50+ symptoms)
```

## Key Features

✨ **Symptom-Based Identification** - Input symptoms, get disease matches  
🔍 **Search** - Find diseases and symptoms  
📊 **Confidence Scoring** - See how likely each match is  
📱 **Responsive UI** - Works on desktop and mobile  
⚡ **Fast Matching** - Results in milliseconds  
🎯 **Comprehensive Database** - 12 rare diseases with detailed info  

## Tips

- Symptoms are case-insensitive and can be searched
- More symptoms = more accurate matching
- Check the "Disease Details" modal for more information
- Confidence scores guide likelihood but aren't diagnostic
- Always consult healthcare professionals

## Stopping the System

1. **Backend**: Press `Ctrl+C` in terminal running `python backend/app.py`
2. **Frontend**: Press `Ctrl+C` in terminal running HTTP server

## Getting Help

- Check error messages in terminals
- Ensure Python 3.8+ is installed: `python --version`
- Verify all dependencies: `pip list`
- Read full README.md for detailed documentation
- Check docs/ folder for additional guides

---

**Congratulations!** Your Rare Disease Identification System is now running! 🎉
