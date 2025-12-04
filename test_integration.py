#!/usr/bin/env python3
"""
Integration tests for Markdown File Converter
Tests the full conversion workflow
"""

import pytest
import os
import tempfile
import shutil
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))

from md_converter import MarkdownConverterApp


class TestIntegration:
    """Integration tests for the full conversion workflow"""
    
    @pytest.fixture
    def temp_dir(self):
        """Create a temporary directory for test files"""
        temp_path = tempfile.mkdtemp()
        yield temp_path
        shutil.rmtree(temp_path)
    
    @pytest.fixture
    def comprehensive_md_file(self, temp_dir):
        """Create a comprehensive markdown file with various features"""
        md_content = """# Comprehensive Test Document

This document tests **various** markdown *features*.

## Headers

### Level 3 Header

#### Level 4 Header

##### Level 5 Header

###### Level 6 Header

## Text Formatting

- **Bold text**
- *Italic text*
- ***Bold and italic***
- `Inline code`
- ~~Strikethrough~~ (if supported)

## Lists

### Unordered List

- First item
- Second item
  - Nested item
  - Another nested item
- Third item

### Ordered List

1. First numbered item
2. Second numbered item
3. Third numbered item

## Code Blocks

### Python Code

```python
def hello_world():
    print("Hello, World!")
    return True
```

### JavaScript Code

```javascript
function greet(name) {
    console.log(`Hello, ${name}!`);
}
```

## Blockquotes

> This is a blockquote.
> It can span multiple lines.
> 
> And include multiple paragraphs.

## Links and Images

[GitHub](https://github.com)

[Google](https://www.google.com "Google Search")

## Tables

| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Data 1   | Data 2   | Data 3   |
| Data 4   | Data 5   | Data 6   |

## Horizontal Rule

---

## Mixed Content

This paragraph has **bold**, *italic*, and `code` all in one line.

1. First item with **bold**
2. Second item with *italic*
3. Third item with `code`

> This quote contains **bold** and *italic* text.

## End of Document

That's all for this test document!
"""
        md_path = os.path.join(temp_dir, "comprehensive.md")
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        return md_path
    
    def test_full_pdf_conversion_workflow(self, comprehensive_md_file):
        """Test complete PDF conversion workflow"""
        try:
            import tkinter as tk
            root = tk.Tk()
            root.withdraw()
            app = MarkdownConverterApp(root)
            
            # Perform conversion
            app.convert_to_pdf(comprehensive_md_file)
            
            # Verify output
            pdf_path = Path(comprehensive_md_file).with_suffix('.pdf')
            assert pdf_path.exists(), "PDF should be created"
            assert pdf_path.stat().st_size > 1000, "PDF should have reasonable size"
            
            root.destroy()
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_full_docx_conversion_workflow(self, comprehensive_md_file):
        """Test complete DOCX conversion workflow"""
        try:
            from docx import Document
            
            import tkinter as tk
            root = tk.Tk()
            root.withdraw()
            app = MarkdownConverterApp(root)
            
            # Perform conversion
            app.convert_to_docx(comprehensive_md_file)
            
            # Verify output
            docx_path = Path(comprehensive_md_file).with_suffix('.docx')
            assert docx_path.exists(), "DOCX should be created"
            assert docx_path.stat().st_size > 0, "DOCX should not be empty"
            
            # Verify content
            doc = Document(str(docx_path))
            assert len(doc.paragraphs) > 10, "Document should have multiple paragraphs"
            
            # Check for various elements
            has_headings = any(p.style.name.startswith('Heading') for p in doc.paragraphs)
            assert has_headings, "Document should have headings"
            
            root.destroy()
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_conversion_preserves_content(self, comprehensive_md_file):
        """Test that conversion preserves markdown content"""
        try:
            import tkinter as tk
            root = tk.Tk()
            root.withdraw()
            app = MarkdownConverterApp(root)
            
            # Convert to DOCX
            app.convert_to_docx(comprehensive_md_file)
            docx_path = Path(comprehensive_md_file).with_suffix('.docx')
            
            # Read DOCX and verify key content exists
            from docx import Document
            doc = Document(str(docx_path))
            
            # Get all text
            full_text = '\n'.join([p.text for p in doc.paragraphs])
            
            # Check for key phrases from original markdown
            assert "Comprehensive Test Document" in full_text or "comprehensive" in full_text.lower()
            assert len(full_text) > 100, "Document should have substantial content"
            
            root.destroy()
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_multiple_format_conversion(self, comprehensive_md_file):
        """Test converting same file to multiple formats"""
        try:
            import tkinter as tk
            root = tk.Tk()
            root.withdraw()
            app = MarkdownConverterApp(root)
            
            # Convert to all formats
            app.convert_to_pdf(comprehensive_md_file)
            app.convert_to_docx(comprehensive_md_file)
            
            # Verify all outputs exist
            pdf_path = Path(comprehensive_md_file).with_suffix('.pdf')
            docx_path = Path(comprehensive_md_file).with_suffix('.docx')
            
            assert pdf_path.exists(), "PDF should exist"
            assert docx_path.exists(), "DOCX should exist"
            
            # Both should have content
            assert pdf_path.stat().st_size > 0
            assert docx_path.stat().st_size > 0
            
            root.destroy()
        except ImportError:
            pytest.skip("Required packages not installed")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

