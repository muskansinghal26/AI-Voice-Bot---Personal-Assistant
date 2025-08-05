#!/usr/bin/env python3
"""
Simple runner script for the AI Voice Bot application.
This script checks for dependencies and starts the Flask application.
"""

import os
import sys
import subprocess
import importlib.util

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required.")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version.split()[0]}")

def check_dependencies():
    """Check if required packages are installed."""
    required_packages = ['flask', 'openai']
    missing_packages = []
    
    for package in required_packages:
        if importlib.util.find_spec(package) is None:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("Installing dependencies...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
            print("✅ Dependencies installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install dependencies. Please run: pip install -r requirements.txt")
            sys.exit(1)
    else:
        print("✅ All dependencies are installed.")

def check_api_key():
    """Check if OpenAI API key is set."""
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        print("⚠️  Warning: OPENAI_API_KEY environment variable is not set.")
        print("Please set your OpenAI API key:")
        print("Windows: set OPENAI_API_KEY=your_api_key_here")
        print("macOS/Linux: export OPENAI_API_KEY=your_api_key_here")
        print("\nYou can still run the app, but AI features won't work without the API key.")
        return False
    else:
        print("✅ OpenAI API key is configured.")
        return True

def main():
    """Main function to run the application."""
    print("🚀 Starting AI Voice Bot...")
    print("=" * 50)
    
    # Check requirements
    check_python_version()
    check_dependencies()
    api_key_configured = check_api_key()
    
    print("\n" + "=" * 50)
    
    if not api_key_configured:
        print("⚠️  Running without OpenAI API key - AI features will be limited.")
    
    print("🌐 Starting web server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop the server")
    print("=" * 50)
    
    # Import and run the Flask app
    try:
        from main import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Server stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main() 