#!/bin/bash
# Script to run the Markdown Converter app
# Handles macOS compatibility issues

cd "$(dirname "$0")"

# Try Python 3.13 first (if available)
if [ -f "/Library/Frameworks/Python.framework/Versions/3.13/bin/python3" ]; then
    echo "Running with Python 3.13..."
    /Library/Frameworks/Python.framework/Versions/3.13/bin/python3 md_converter.py &
    exit 0
fi

# Fallback to system python3
echo "Running with system Python 3..."
python3 md_converter.py &

