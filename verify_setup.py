#!/usr/bin/env python3
"""
Verification script to check if the app is ready to run
"""

import sys
import os

def check_dependencies():
    """Check if all required dependencies are available"""
    print("Checking dependencies...")
    print("-" * 50)
    
    dependencies = {
        'tkinter': 'GUI framework',
        'markdown': 'Markdown parsing',
        'docx': 'DOCX conversion',
        'pypandoc': 'Pages conversion (optional)',
    }
    
    missing = []
    optional_missing = []
    
    for module, description in dependencies.items():
        try:
            if module == 'tkinter':
                import tkinter
            elif module == 'docx':
                from docx import Document
            elif module == 'markdown':
                import markdown
            elif module == 'pypandoc':
                import pypandoc
            print(f"✓ {module:15} - {description}")
        except ImportError:
            if module == 'pypandoc':
                print(f"⚠ {module:15} - {description} (optional)")
                optional_missing.append(module)
            else:
                print(f"✗ {module:15} - {description} (MISSING)")
                missing.append(module)
    
    # Check weasyprint separately (has system dependencies)
    print("\nChecking PDF conversion dependencies...")
    try:
        import weasyprint
        print("✓ weasyprint      - PDF conversion")
    except ImportError as e:
        print(f"⚠ weasyprint      - PDF conversion (may need system libraries)")
        print(f"  Note: On macOS, install GTK with: brew install gtk+3")
        optional_missing.append('weasyprint')
    except Exception as e:
        print(f"⚠ weasyprint      - PDF conversion (system libraries needed)")
        print(f"  Error: {str(e)[:100]}")
        optional_missing.append('weasyprint')
    
    print("\n" + "=" * 50)
    
    if missing:
        print(f"✗ Missing required dependencies: {', '.join(missing)}")
        print("  Install with: pip install -r requirements.txt")
        return False
    else:
        print("✓ All required dependencies are installed!")
        if optional_missing:
            print(f"⚠ Optional dependencies: {', '.join(optional_missing)}")
            print("  App will work but some features may be limited.")
        return True

def check_app_code():
    """Check if app code is valid"""
    print("\nChecking app code...")
    print("-" * 50)
    
    try:
        # Try to compile
        import py_compile
        py_compile.compile('md_converter.py', doraise=True)
        print("✓ App code syntax is valid")
        
        # Try to import
        sys.path.insert(0, '.')
        from md_converter import MarkdownConverterApp
        print("✓ App module can be imported")
        
        return True
    except py_compile.PyCompileError as e:
        print(f"✗ Syntax error in app code: {e}")
        return False
    except ImportError as e:
        print(f"✗ Cannot import app: {e}")
        return False
    except Exception as e:
        print(f"✗ Error checking app code: {e}")
        return False

def main():
    """Run all checks"""
    print("=" * 50)
    print("Markdown Converter - Setup Verification")
    print("=" * 50)
    print()
    
    deps_ok = check_dependencies()
    code_ok = check_app_code()
    
    print("\n" + "=" * 50)
    if deps_ok and code_ok:
        print("✓ SETUP VERIFICATION PASSED")
        print("=" * 50)
        print("\nYou can run the app with:")
        print("  python3 md_converter.py")
        print("\nNote: If PDF conversion doesn't work, install GTK:")
        print("  brew install gtk+3")
        return 0
    else:
        print("✗ SETUP VERIFICATION FAILED")
        print("=" * 50)
        print("\nPlease fix the issues above before running the app.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

