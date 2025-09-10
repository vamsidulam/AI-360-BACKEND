#!/usr/bin/env python3
"""
Startup script for AI Resume Parser Service
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app

if __name__ == "__main__":
    port = int(os.getenv("RESUME_PARSER_PORT", 5000))
    print(f"🚀 Starting AI Resume Parser Service on port {port}")
    print(f"📁 Upload folder: {os.path.join(os.getcwd(), 'uploads')}")
    print(f"🔗 Health check: http://localhost:{port}/health")
    print(f"📤 Upload endpoint: http://localhost:{port}/upload")
    
    app.run(debug=True, host="0.0.0.0", port=port)
