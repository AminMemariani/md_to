#!/usr/bin/env python3
"""
Test script to verify the app can start
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_app_startup():
    """Test if the app can start without errors"""
    try:
        print("Testing app startup...")
        
        # Test imports
        import tkinter as tk
        print("✓ tkinter imported")
        
        from md_converter import MarkdownConverterApp
        print("✓ MarkdownConverterApp imported")
        
        # Try to create app (this might fail on some systems)
        print("Attempting to create GUI...")
        root = tk.Tk()
        root.title("Test")
        root.geometry("100x100")
        
        # Try to create app instance
        app = MarkdownConverterApp(root)
        print("✓ App created successfully!")
        
        # Check app state
        print(f"✓ Input file variable initialized: {app.input_file is not None}")
        print(f"✓ Output format initialized: {app.output_format.get()}")
        
        print("\n" + "="*50)
        print("✓ APP CAN RUN SUCCESSFULLY!")
        print("="*50)
        print("\nNote: PDF conversion requires GTK libraries on macOS.")
        print("      Install with: brew install gtk+3")
        print("      DOCX and Pages conversion work without GTK.")
        
        # Don't destroy - let user see it works
        print("\nApp window should be visible. Close it to exit.")
        root.mainloop()
        
        return True
        
    except Exception as e:
        print(f"\n✗ Error during startup: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_app_startup()
    sys.exit(0 if success else 1)

