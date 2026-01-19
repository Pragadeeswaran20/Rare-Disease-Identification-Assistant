# Getting Started - Rare Disease Identification System

## What You Have

A complete, production-ready **Rare Disease Identification System** with:
- ✅ Python Flask backend API
- ✅ Interactive web frontend
- ✅ SQLite database with 12 rare diseases
- ✅ Advanced matching algorithm
- ✅ Comprehensive documentation
- ✅ Automated setup scripts
- ✅ Ready for deployment

---

## Start Here: 3 Easy Steps

### Step 1: Install (1 minute)
```bash
# Open terminal/PowerShell in the project folder
cd "rare disease identification system"

# Windows
setup.bat

# Or macOS/Linux
bash setup.sh
```

### Step 2: Run Backend (1 minute)
```bash
# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Start Flask server
python backend/app.py
```

You should see:
```
 * Running on http://0.0.0.0:5000
```

### Step 3: Run Frontend (1 minute)
Open **another terminal** in the same folder:
```bash
# Activate virtual environment (same as step 2)
venv\Scripts\activate  # or: source venv/bin/activate

# Start web server
python -m http.server 8000 --directory frontend
```

Then open your browser to: **http://localhost:8000**

---

## Quick Test

1. Go to "Symptom Checker" tab
2. Select these symptoms:
   - Tall stature
   - Chest deformity
   - Joint hypermobility
3. Click "Identify Diseases"
4. You should see **Marfan Syndrome** with high confidence!

---

## Project Contents

| What | Where |
|------|-------|
| 📖 Full Documentation | `README.md` |
| ⚡ Quick 5-min Guide | `QUICK_START.md` |
| 🏗️ Architecture & Files | `PROJECT_STRUCTURE.md` |
| 🔌 API Endpoints | `docs/API_REFERENCE.md` |
| ⚙️ Configuration | `docs/CONFIGURATION.md` |
| 📦 Installation Guide | `docs/INSTALLATION.md` |

---

## What Each Part Does

### Backend (`backend/`)
- **app.py** - The REST API server (receives symptom data, identifies diseases)
- **models.py** - Database schema (defines Disease and Symptom tables)
- **matching_engine.py** - Smart algorithm that matches symptoms to diseases
- **database.py** - Database connection and setup

### Frontend (`frontend/`)
- **index.html** - Web page layout
- **styles.css** - Beautiful styling
- **script.js** - Makes it interactive (sends symptoms to API, displays results)

### Data (`data/`)
- **sample_diseases.py** - 12 rare diseases with 50+ symptoms
- **load_data.py** - Loads this data into the database

---

## Key Features Explained

### 🔍 Symptom Checker
- Select symptoms you're interested in
- Click "Identify Diseases"
- Get list of matching rare diseases with confidence scores
- Click on results to see full disease details

### 📚 Disease Database
- Browse all 12 diseases in the system
- View full descriptions, prevalence, severity
- See all associated symptoms for each disease

### 🔎 Search
- Search for any disease or symptom by name
- Find related information quickly

---

## The Matching Algorithm Explained

When you provide symptoms, the system:
1. **Compares** your symptoms against each disease's symptom list
2. **Calculates** how well they match (Jaccard similarity)
3. **Scores** based on overlap percentage
4. **Ranks** diseases from best to worst match
5. **Displays** results with confidence percentages

**Example**: If Marfan Syndrome has 5 main symptoms, and you select 3 of them, it gets a higher confidence score!

---

## Troubleshooting

### Problem: Can't connect to http://localhost:8000
- Check that backend (port 5000) is running
- Check that frontend server (port 8000) is running
- Try refreshing the browser

### Problem: Blank page or "Cannot GET"
- Backend might not be running
- Try going to http://localhost:5000/health to test
- Check terminal for error messages

### Problem: Port already in use
- Close other applications using ports 5000 or 8000
- Or change the port:
  - Backend: Edit `backend/app.py` line with `app.run(port=5001)`
  - Frontend: `python -m http.server 8001 --directory frontend`

### Problem: Symptoms don't load
- Make sure data was loaded: Check if `backend/rare_diseases.db` exists
- If not, run: `cd data && python load_data.py && cd ..`

---

## What's Included

✅ **12 Rare Diseases**
- Marfan Syndrome
- Ehlers-Danlos Syndrome
- Fabry Disease
- Gaucher Disease
- And 8 more...

✅ **50+ Symptoms**
- Organized by category
- Linked to relevant diseases
- Severity levels included

✅ **6 API Endpoints**
- Get symptoms
- Get diseases
- Identify matching diseases
- Get disease details
- Search functionality
- Health check

✅ **Production Ready**
- Docker support (optional)
- Database migration ready
- Configuration management
- Error handling
- Logging support

---

## Next Steps

### To Learn More
1. Read `README.md` for comprehensive documentation
2. Check `docs/API_REFERENCE.md` for API details
3. Review `PROJECT_STRUCTURE.md` for architecture

### To Modify
1. **Add new diseases**: Edit `data/sample_diseases.py`
2. **Change algorithm**: Edit `backend/matching_engine.py`
3. **Customize UI**: Edit `frontend/styles.css` or `index.html`

### To Deploy
1. See `docs/INSTALLATION.md` for cloud deployment options
2. Choose: AWS, Heroku, Azure, DigitalOcean, Docker, etc.
3. Follow platform-specific instructions

---

## Technology Used

**Backend**:
- Python 3.8+
- Flask web framework
- SQLAlchemy database ORM
- scikit-learn for algorithms

**Frontend**:
- HTML5
- CSS3 (modern, responsive)
- Vanilla JavaScript (no dependencies)

**Database**:
- SQLite (built-in, no setup)
- Supports: PostgreSQL, MySQL

---

## Important Notes

⚠️ **Educational Purpose**
- This is a demonstration system
- NOT for clinical use
- Always consult healthcare professionals
- Results are probabilistic, not diagnostic

✨ **Expandable**
- Easy to add more diseases
- Can integrate with medical databases
- Ready for machine learning improvements

🚀 **Deployment Ready**
- Can run locally or on cloud
- Scalable architecture
- Docker containerization ready

---

## Support Resources

- **Python**: https://www.python.org/
- **Flask**: https://flask.palletsprojects.com/
- **SQLAlchemy**: https://www.sqlalchemy.org/
- **scikit-learn**: https://scikit-learn.org/

---

## Summary

You now have a complete **rare disease identification system** that:
1. ✅ Identifies diseases based on symptoms
2. ✅ Provides detailed disease information
3. ✅ Has a beautiful web interface
4. ✅ Offers a REST API for integration
5. ✅ Includes 12 diseases and 50+ symptoms
6. ✅ Uses smart matching algorithms
7. ✅ Is ready for deployment

**To start**: Run `setup.bat` (or `setup.sh`), then start backend and frontend servers! 🎉

---

**Happy exploring!** 🔬
