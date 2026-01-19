# 📑 Documentation Index

Welcome to the **Rare Disease Identification System**! Here's your guide to all documentation.

## 🚀 Start Here

### New to the Project?
1. **[GETTING_STARTED.md](GETTING_STARTED.md)** - 5-minute introduction
2. **[QUICK_START.md](QUICK_START.md)** - Setup in 3 easy steps
3. Run the system and explore!

### Want Full Details?
- **[README.md](README.md)** - Complete documentation (read this!)

---

## 📚 Documentation by Topic

### Installation & Setup
| Document | Purpose |
|----------|---------|
| [QUICK_START.md](QUICK_START.md) | Get running in 5 minutes ⚡ |
| [docs/INSTALLATION.md](docs/INSTALLATION.md) | Detailed setup & deployment |
| [docs/CONFIGURATION.md](docs/CONFIGURATION.md) | Environment configuration |
| [COMMANDS.md](COMMANDS.md) | Command reference guide |

### Project Overview
| Document | Purpose |
|----------|---------|
| [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md) | What was built |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | Architecture & files |
| [README.md](README.md) | Full project documentation |

### API & Technical
| Document | Purpose |
|----------|---------|
| [docs/API_REFERENCE.md](docs/API_REFERENCE.md) | Complete API reference |
| [docs/CONFIGURATION.md](docs/CONFIGURATION.md) | Technical setup |

### Getting Help
| Document | Purpose |
|----------|---------|
| [COMMANDS.md](COMMANDS.md) | Common commands |
| [README.md](README.md) | Troubleshooting section |
| [docs/INSTALLATION.md](docs/INSTALLATION.md) | Known issues & solutions |

---

## 🎯 Quick Navigation

### By Goal

**"I want to run the system now"**
→ [QUICK_START.md](QUICK_START.md)

**"I want to understand the architecture"**
→ [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

**"I want to use the API"**
→ [docs/API_REFERENCE.md](docs/API_REFERENCE.md)

**"I want to deploy to production"**
→ [docs/INSTALLATION.md](docs/INSTALLATION.md)

**"I need to configure the system"**
→ [docs/CONFIGURATION.md](docs/CONFIGURATION.md)

**"I need help with commands"**
→ [COMMANDS.md](COMMANDS.md)

**"I'm experiencing issues"**
→ [README.md](README.md) (Troubleshooting section)

---

## 📂 Project Structure

```
├── 📖 Documentation (Start Here)
│   ├── README.md                    ⭐ Start with this!
│   ├── GETTING_STARTED.md           → Beginner guide
│   ├── QUICK_START.md               → 5-minute setup
│   ├── COMMANDS.md                  → Command reference
│   ├── PROJECT_STRUCTURE.md         → Architecture
│   ├── COMPLETION_SUMMARY.md        → What was built
│   └── 📁 docs/
│       ├── API_REFERENCE.md         → API documentation
│       ├── CONFIGURATION.md         → Setup guide
│       └── INSTALLATION.md          → Deployment guide
│
├── 🔧 Utilities
│   ├── setup.bat                    → Windows setup
│   ├── setup.sh                     → Linux/Mac setup
│   ├── db_manage.py                 → Database utilities
│   ├── requirements.txt             → Dependencies
│   └── .gitignore                   → Git configuration
│
├── 📁 backend/                      → Flask API
│   ├── app.py                       → Main server
│   ├── models.py                    → Database models
│   ├── database.py                  → Database config
│   ├── matching_engine.py           → ML algorithm
│   └── config.py                    → Configuration
│
├── 📁 frontend/                     → Web UI
│   ├── index.html                   → Web interface
│   ├── styles.css                   → Styling
│   └── script.js                    → Interactivity
│
└── 📁 data/                         → Data management
    ├── sample_diseases.py           → Disease data
    └── load_data.py                 → Data loader
```

---

## 📊 Document Statistics

| Document | Focus | Read Time |
|----------|-------|-----------|
| QUICK_START.md | Fast setup | 5 min |
| GETTING_STARTED.md | Introduction | 10 min |
| README.md | Complete info | 20 min |
| COMMANDS.md | Reference | 10 min |
| PROJECT_STRUCTURE.md | Architecture | 10 min |
| COMPLETION_SUMMARY.md | Overview | 5 min |
| docs/API_REFERENCE.md | API details | 15 min |
| docs/CONFIGURATION.md | Setup details | 10 min |
| docs/INSTALLATION.md | Deployment | 15 min |

---

## ⚡ Quick Commands

### Setup & Run
```bash
# Setup (automatic)
setup.bat          # Windows
bash setup.sh      # Linux/Mac

# Run Backend
python backend/app.py

# Run Frontend (another terminal)
python -m http.server 8000 --directory frontend

# Open Browser
http://localhost:8000
```

### Database Management
```bash
# Load data
cd data && python load_data.py && cd ..

# Reset database
python db_manage.py reset

# View statistics
python db_manage.py stats
```

See [COMMANDS.md](COMMANDS.md) for more commands.

---

## 📋 Checklist - What to Read

- [ ] Read [GETTING_STARTED.md](GETTING_STARTED.md) - Introduction
- [ ] Follow [QUICK_START.md](QUICK_START.md) - Setup
- [ ] Run the system - Try it out!
- [ ] Read [README.md](README.md) - Full documentation
- [ ] Check [docs/API_REFERENCE.md](docs/API_REFERENCE.md) - If using API
- [ ] Review [docs/INSTALLATION.md](docs/INSTALLATION.md) - If deploying

---

## 🔍 Finding Information

### By File Type

**Need to know about:**
- **Installation** → [docs/INSTALLATION.md](docs/INSTALLATION.md)
- **API Endpoints** → [docs/API_REFERENCE.md](docs/API_REFERENCE.md)
- **Configuration** → [docs/CONFIGURATION.md](docs/CONFIGURATION.md)
- **Commands** → [COMMANDS.md](COMMANDS.md)
- **Architecture** → [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
- **Everything** → [README.md](README.md)

### By Experience Level

**Beginner:**
1. [GETTING_STARTED.md](GETTING_STARTED.md)
2. [QUICK_START.md](QUICK_START.md)
3. [README.md](README.md) - Overview section

**Intermediate:**
1. [README.md](README.md) - Full read
2. [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
3. [docs/API_REFERENCE.md](docs/API_REFERENCE.md)

**Advanced:**
1. [docs/INSTALLATION.md](docs/INSTALLATION.md)
2. [docs/CONFIGURATION.md](docs/CONFIGURATION.md)
3. [COMMANDS.md](COMMANDS.md)
4. Source code in `backend/` and `frontend/`

---

## 💡 Tips

- **Stuck?** Start with [GETTING_STARTED.md](GETTING_STARTED.md)
- **Can't run?** Check [QUICK_START.md](QUICK_START.md) troubleshooting
- **API issues?** See [docs/API_REFERENCE.md](docs/API_REFERENCE.md)
- **Deployment help?** Read [docs/INSTALLATION.md](docs/INSTALLATION.md)
- **Need commands?** Use [COMMANDS.md](COMMANDS.md)

---

## 📞 Quick Help

### Common Questions

**Q: How do I start the system?**
A: See [QUICK_START.md](QUICK_START.md)

**Q: What are the API endpoints?**
A: See [docs/API_REFERENCE.md](docs/API_REFERENCE.md)

**Q: How do I deploy to production?**
A: See [docs/INSTALLATION.md](docs/INSTALLATION.md)

**Q: How do I add new diseases?**
A: See [README.md](README.md) - "Extending the System" section

**Q: How do I reset the database?**
A: See [COMMANDS.md](COMMANDS.md) - Database Management section

---

## 🎓 Learning Path

### Path 1: Just Run It (15 minutes)
1. [QUICK_START.md](QUICK_START.md) - 5 min
2. Run the system - 5 min
3. Explore the UI - 5 min

### Path 2: Understand It (1 hour)
1. [GETTING_STARTED.md](GETTING_STARTED.md) - 10 min
2. [README.md](README.md) - 20 min
3. [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - 15 min
4. Run and explore - 15 min

### Path 3: Master It (3 hours)
1. All of Path 2 - 1 hour
2. [docs/API_REFERENCE.md](docs/API_REFERENCE.md) - 30 min
3. [docs/CONFIGURATION.md](docs/CONFIGURATION.md) - 20 min
4. [docs/INSTALLATION.md](docs/INSTALLATION.md) - 30 min
5. [COMMANDS.md](COMMANDS.md) - 20 min
6. Review source code - 20 min

---

## ✨ Key Points

- ✅ All documentation is here
- ✅ Start with [GETTING_STARTED.md](GETTING_STARTED.md)
- ✅ [QUICK_START.md](QUICK_START.md) has everything you need to run
- ✅ [README.md](README.md) is comprehensive
- ✅ [docs/](docs/) has technical details
- ✅ [COMMANDS.md](COMMANDS.md) is your reference
- ✅ Everything is explained with examples

---

## 🎉 You're Ready!

1. **Start Here**: [GETTING_STARTED.md](GETTING_STARTED.md)
2. **Then Run**: [QUICK_START.md](QUICK_START.md)
3. **Then Explore**: Open http://localhost:8000
4. **Then Learn**: Read [README.md](README.md)

**Enjoy exploring the Rare Disease Identification System!** 🔬

---

**Last Updated**: January 19, 2026  
**Status**: ✅ Complete and Ready
