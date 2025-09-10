#!/usr/bin/env python3
"""
Startup Script for Career Mentor Backend
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ is required")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import fastapi
        import uvicorn
        import httpx
        print("✅ Core dependencies found")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Run: pip install -r requirements/requirements.txt")
        sys.exit(1)

def setup_environment():
    """Setup environment variables"""
    env_file = Path(".env")
    if not env_file.exists():
        print("📝 Creating .env file...")
        env_content = """# Career Mentor Backend Environment Variables

# MongoDB Configuration
MONGO_URL=mongodb://localhost:27017/career_mentor

# API Keys (Optional)
GITHUB_TOKEN=your_github_token_here
LEADMAGIC_API_KEY=your_leadmagic_api_key_here
PROXYCURL_API_KEY=your_proxycurl_api_key_here

# Timeout Settings
REQUEST_TIMEOUT_SECONDS=30

# Database Names
MONGO_DB_NAME=TWAIN
MONGO_EXTRACTS_DB_NAME=career_mentor
"""
        with open(env_file, "w") as f:
            f.write(env_content)
        print("✅ .env file created")
    else:
        print("✅ .env file exists")

def start_application():
    """Start the application"""
    print("\n🚀 Starting Career Mentor Backend...")
    
    # Check if running in development mode
    if "--dev" in sys.argv:
        print("🔧 Development mode enabled")
        cmd = [sys.executable, "main.py", "--reload"]
    else:
        cmd = [sys.executable, "main.py"]
    
    try:
        subprocess.run(cmd, check=True)
    except KeyboardInterrupt:
        print("\n👋 Shutting down...")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start application: {e}")
        sys.exit(1)

def main():
    """Main startup function"""
    print("🎯 Career Mentor Backend Startup")
    print("=" * 40)
    
    # Change to backend directory
    backend_dir = Path(__file__).parent.parent
    os.chdir(backend_dir)
    
    # Run checks
    check_python_version()
    check_dependencies()
    setup_environment()
    
    # Start application
    start_application()

if __name__ == "__main__":
    main()
