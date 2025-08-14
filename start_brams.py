#!/usr/bin/env python3
"""
BRAMS Startup Script
This script starts the BRAMS system by opening the homepage and launching the Streamlit app.
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_python_requirements():
    """Check if required Python packages are installed."""
    required_packages = [
        'streamlit', 'pandas', 'plotly', 'nltk', 'textblob', 
        'selenium', 'requests', 'feedparser', 'groq'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"Installing missing packages: {', '.join(missing_packages)}")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)

def start_brams():
    """Start the BRAMS system."""
    print("🚀 Starting BRAMS - Brand Reputation Management System...")
    print()
    
    # Get the directory paths
    current_dir = Path(__file__).parent
    src_dir = current_dir / "src"
    html_file = src_dir / "views" / "brams1.html"
    app_file = src_dir / "app.py"
    
    # Check if files exist
    if not html_file.exists():
        print(f"❌ Error: HTML file not found at {html_file}")
        return
    
    if not app_file.exists():
        print(f"❌ Error: App file not found at {app_file}")
        return
    
    # Check Python requirements
    try:
        check_python_requirements()
        print("✅ All Python packages are installed")
    except Exception as e:
        print(f"❌ Error installing packages: {e}")
        return
    
    # Open the BRAMS homepage
    print("🌐 Opening BRAMS homepage...")
    webbrowser.open(f"file://{html_file.absolute()}")
    
    # Wait a moment for the browser to load
    time.sleep(3)
    
    # Change to src directory
    os.chdir(src_dir)
    
    # Start Streamlit app
    print("⚡ Starting BRAMS analysis engine...")
    print()
    print("📋 Instructions:")
    print("1. The BRAMS homepage should open in your browser")
    print("2. Click 'Get Started' to access the analysis dashboard")
    print("3. Press Ctrl+C to stop the application")
    print()
    print("🔗 Dashboard URL: http://localhost:8501")
    print()
    
    try:
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 'app.py',
            '--server.port=8501',
            '--server.address=localhost',
            '--browser.gatherUsageStats=false'
        ])
    except KeyboardInterrupt:
        print("\n👋 BRAMS stopped by user")
    except Exception as e:
        print(f"❌ Error starting Streamlit: {e}")

if __name__ == "__main__":
    start_brams()
