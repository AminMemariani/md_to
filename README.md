# Markdown File Converter

A simple GUI desktop application for converting Markdown (.md) files to PDF, DOCX (Word), or Pages format.

## Features

- **User-friendly GUI**: Built with tkinter for easy file selection and format conversion
- **Multiple Output Formats**: Convert to PDF, DOCX, or Pages
- **Simple Interface**: Browse for your markdown file, select output format, and convert

## Requirements

- Python 3.7 or higher
- Required Python packages (see Installation)

### Additional Requirements for Pages Format

For direct Pages format conversion, you need to install **pandoc**:

**macOS:**
```bash
brew install pandoc
```

**Linux:**
```bash
# Ubuntu/Debian
sudo apt-get install pandoc

# Fedora
sudo dnf install pandoc
```

**Windows:**
Download from [pandoc.org/installing.html](https://pandoc.org/installing.html)

**Note:** If pandoc is not installed, the app will convert to DOCX format instead, which Pages can open.

## Installation

### Quick Start

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd md_to
   ```
   Or download and extract the ZIP file.

2. **Install Python dependencies**
   ```bash
   pip3 install -r requirements.txt
   ```
   
   Or if you prefer using a virtual environment (recommended):
   ```bash
   # Create virtual environment
   python3 -m venv venv
   
   # Activate virtual environment
   # On macOS/Linux:
   source venv/bin/activate
   # On Windows:
   venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python3 md_converter.py
   ```
   
   Or use the run script:
   ```bash
   ./run_app.sh
   ```

### System Requirements

- **Python 3.7 or higher** (Python 3.9+ recommended)
- **macOS**: Python 3.13 recommended (comes with better tkinter support)
- **Linux**: Python 3.7+ with tkinter support
- **Windows**: Python 3.7+ with tkinter support

### Optional: PDF Conversion Support

For PDF conversion to work, you need to install GTK+3 libraries:

**macOS:**
```bash
brew install gtk+3
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install libgtk-3-dev
```

**Linux (Fedora):**
```bash
sudo dnf install gtk3-devel
```

**Note:** DOCX and Pages conversion work without GTK installation.

## Usage

### Running the Application

**Option 1: Direct Python execution**
```bash
python3 md_converter.py
```

**Option 2: Using the run script (macOS/Linux)**
```bash
chmod +x run_app.sh
./run_app.sh
```

**Option 3: Using Python 3.13 (recommended for macOS)**
```bash
/Library/Frameworks/Python.framework/Versions/3.13/bin/python3 md_converter.py
```

### Using the Application

1. **Select a Markdown file**
   - Click the "Browse" button
   - Navigate to and select your `.md` file
   - The file path will appear in the text field

2. **Choose output format**
   - Select one of the radio buttons:
     - **PDF**: Creates a PDF file with styled formatting
     - **DOCX (Word)**: Creates a Microsoft Word document
     - **Pages**: Creates an Apple Pages document (requires pandoc)

3. **Convert**
   - Click the "Convert" button
   - Wait for the conversion to complete
   - A success message will appear

4. **Find your converted file**
   - The converted file will be saved in the same directory as your input file
   - It will have the same name but with the appropriate extension (`.pdf`, `.docx`, or `.pages`)

## Supported Markdown Features

The converter supports standard Markdown features including:
- Headers (H1-H6)
- Bold and italic text
- Code blocks and inline code
- Lists (ordered and unordered)
- Blockquotes
- Links
- Tables (in PDF format)
- And more...

## Testing

The project includes comprehensive tests to ensure the converter works correctly.

### Running Tests

Run all tests:
```bash
pytest
```

Run with verbose output:
```bash
pytest -v
```

Run specific test files:
```bash
pytest test_md_converter.py
pytest test_integration.py
```

Run tests with coverage:
```bash
pytest --cov=md_converter --cov-report=html
```

### Test Coverage

The test suite includes:
- **Unit tests** (`test_md_converter.py`): Test individual conversion functions
  - PDF conversion
  - DOCX conversion
  - Pages conversion (with fallback)
  - Text formatting functions
  - Error handling
  - Edge cases (empty files, special characters, large files)

- **Integration tests** (`test_integration.py`): Test full conversion workflows
  - Complete conversion workflows
  - Content preservation
  - Multiple format conversions

### Test Files

- `test_sample.md`: Sample markdown file for testing
- `test_md_converter.py`: Unit tests for conversion functions
- `test_integration.py`: Integration tests for full workflows

## Troubleshooting

### PDF Conversion Issues
- Ensure `weasyprint` is properly installed
- On macOS, you need to install GTK+3 libraries for PDF conversion:
  ```bash
  brew install gtk+3
  ```
- If GTK is not installed, PDF conversion will fail but DOCX and Pages conversion will still work
- After installing GTK, you may need to restart your terminal

### Pages Conversion Issues
- If Pages conversion fails, install pandoc (see Requirements above)
- Alternatively, convert to DOCX format which Pages can open natively

### DOCX Conversion Issues
- The DOCX converter uses a simplified parser
- For complex markdown files, consider using pandoc for better results

## License

This project is open source and available for personal and commercial use.

