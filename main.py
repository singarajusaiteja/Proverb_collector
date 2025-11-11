#!/usr/bin/env python3
"""
Indian Proverbs Collector - Main Entry Point
Run this to start the Streamlit application
"""

import subprocess
import sys
import os

def main():
    """Launch the Streamlit application"""
    print("🚀 Starting Indian Proverbs Collector...")
    print("📚 AI-powered collection of Indian proverbs")
    print("🌐 Supporting multiple Indian languages")
    print("-" * 50)
    
    # Check if streamlit is installed
    try:
        import streamlit
        print("✅ Streamlit is available")
    except ImportError:
        print("❌ Streamlit not found. Installing...")
        # Try uv first, fallback to pip
        try:
            subprocess.check_call(["uv", "add", "streamlit"])
            print("✅ Streamlit installed successfully with uv")
        except (subprocess.CalledProcessError, FileNotFoundError):
            subprocess.check_call([sys.executable, "-m", "pip", "install", "streamlit"])
            print("✅ Streamlit installed successfully with pip")
    
    # Launch the app
    app_path = os.path.join(os.path.dirname(__file__), "app.py")
    if os.path.exists(app_path):
        print("🎯 Launching Streamlit app...")
        subprocess.run([sys.executable, "-m", "streamlit", "run", app_path])
    else:
        print("❌ app.py not found!")
        sys.exit(1)

if __name__ == "__main__":
    main()
