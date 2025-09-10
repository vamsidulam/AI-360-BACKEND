#!/usr/bin/env python3
"""
Test Runner Script for Career Mentor Backend
"""

import os
import sys
import subprocess
from pathlib import Path

def run_tests(test_pattern=None):
    """Run tests with optional pattern"""
    print("🧪 Running Career Mentor Backend Tests")
    print("=" * 40)
    
    # Change to backend directory
    backend_dir = Path(__file__).parent.parent
    os.chdir(backend_dir)
    
    # Build test command
    if test_pattern:
        cmd = [sys.executable, "-m", "pytest", f"src/tests/{test_pattern}", "-v"]
        print(f"Running tests matching: {test_pattern}")
    else:
        cmd = [sys.executable, "-m", "pytest", "src/tests/", "-v"]
        print("Running all tests")
    
    try:
        subprocess.run(cmd, check=True)
        print("\n✅ All tests passed!")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Some tests failed: {e}")
        sys.exit(1)

def list_tests():
    """List available test files"""
    backend_dir = Path(__file__).parent.parent
    tests_dir = backend_dir / "src" / "tests"
    
    print("📋 Available Test Files:")
    print("=" * 30)
    
    if tests_dir.exists():
        for test_file in tests_dir.glob("test_*.py"):
            print(f"  • {test_file.name}")
    else:
        print("  No test files found")

def main():
    """Main test runner function"""
    if len(sys.argv) > 1:
        if sys.argv[1] == "--list":
            list_tests()
        elif sys.argv[1] == "--help":
            print("""
Test Runner Usage:
  python scripts/run_tests.py           # Run all tests
  python scripts/run_tests.py --list    # List available tests
  python scripts/run_tests.py test_chat # Run specific test file
  python scripts/run_tests.py --help    # Show this help
            """)
        else:
            run_tests(sys.argv[1])
    else:
        run_tests()

if __name__ == "__main__":
    main()
