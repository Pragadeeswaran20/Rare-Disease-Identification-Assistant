#!/bin/bash
# Setup script for Linux/macOS

echo "================================"
echo "Rare Disease Identification System"
echo "Setup Script"
echo "================================"
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Load data
echo "Loading sample data..."
cd data
python3 load_data.py
cd ..

echo ""
echo "================================"
echo "✓ Setup Complete!"
echo "================================"
echo ""
echo "To start the system:"
echo ""
echo "1. Terminal 1 - Start Backend:"
echo "   source venv/bin/activate"
echo "   python backend/app.py"
echo ""
echo "2. Terminal 2 - Start Frontend:"
echo "   python3 -m http.server 8000 --directory frontend"
echo ""
echo "3. Open browser to:"
echo "   http://localhost:8000"
echo ""
