#!/usr/bin/env python
"""Quick setup and run script"""
import subprocess
import sys
import os

# Install dependencies
packages = [
    'flask',
    'flask-cors',
    'python-dotenv',
    'sqlalchemy',
    'numpy',
    'pandas',
    'scikit-learn',
    'requests'
]

print("Installing dependencies...")
for pkg in packages:
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', pkg, '-q'])

print("Loading data...")
os.chdir('data')
subprocess.check_call([sys.executable, 'load_data.py'])
os.chdir('..')

print("\nStarting backend server on http://localhost:5000...")
os.chdir('backend')
subprocess.check_call([sys.executable, 'app.py'])
