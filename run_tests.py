#!/usr/bin/env python3
"""
Simple test runner script for the Markdown Converter
"""

import sys
import subprocess
import os

def main():
    """Run pytest with appropriate options"""
    # Change to the script's directory
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Run pytest
    cmd = [sys.executable, "-m", "pytest", "-v", "--tb=short"]
    
    # Add any command line arguments
    if len(sys.argv) > 1:
        cmd.extend(sys.argv[1:])
    else:
        # Default: run all tests
        cmd.extend(["test_md_converter.py", "test_integration.py"])
    
    result = subprocess.run(cmd)
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()

