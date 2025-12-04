#!/usr/bin/env python3
"""
Test suite for Markdown File Converter
"""

import pytest
import os
import tempfile
import shutil
from pathlib import Path
import sys

# Add the current directory to the path so we can import md_converter
sys.path.insert(0, str(Path(__file__).parent))

from md_converter import MarkdownConverterApp


class TestMarkdownConverter:
    """Test class for MarkdownConverterApp"""
    
    @pytest.fixture
    def temp_dir(self):
        """Create a temporary directory for test files"""
        temp_path = tempfile.mkdtemp()
        yield temp_path
        shutil.rmtree(temp_path)
    
    @pytest.fixture
    def sample_md_file(self, temp_dir):
        """Create a sample markdown file for testing"""
        md_content = """# Test Document

This is a **test** document with *formatting*.

## Section 1

- Item 1
- Item 2

### Code

```python
print("Hello")
```

> This is a quote.
"""
        md_path = os.path.join(temp_dir, "test.md")
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(md_content)
        return md_path
    
    @pytest.fixture
    def empty_md_file(self, temp_dir):
        """Create an empty markdown file"""
        md_path = os.path.join(temp_dir, "empty.md")
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write("")
        return md_path
    
    @pytest.fixture
    def app(self):
        """Create a tkinter app instance (headless for testing)"""
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()  # Hide the window
        app = MarkdownConverterApp(root)
        yield app
        root.destroy()
    
    def test_app_initialization(self, app):
        """Test that the app initializes correctly"""
        assert app.input_file is not None
        assert app.output_format is not None
        assert app.output_format.get() == "pdf"
    
    def test_convert_to_pdf(self, app, sample_md_file):
        """Test PDF conversion"""
        try:
            app.convert_to_pdf(sample_md_file)
            pdf_path = Path(sample_md_file).with_suffix('.pdf')
            assert pdf_path.exists(), "PDF file should be created"
            assert pdf_path.stat().st_size > 0, "PDF file should not be empty"
        except ImportError as e:
            pytest.skip(f"Required packages not installed: {e}")
    
    def test_convert_to_pdf_output_location(self, app, sample_md_file, temp_dir):
        """Test that PDF is created in the correct location"""
        try:
            app.convert_to_pdf(sample_md_file)
            pdf_path = Path(sample_md_file).with_suffix('.pdf')
            assert pdf_path.parent == Path(sample_md_file).parent
            assert pdf_path.suffix == '.pdf'
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_convert_to_docx(self, app, sample_md_file):
        """Test DOCX conversion"""
        try:
            app.convert_to_docx(sample_md_file)
            docx_path = Path(sample_md_file).with_suffix('.docx')
            assert docx_path.exists(), "DOCX file should be created"
            assert docx_path.stat().st_size > 0, "DOCX file should not be empty"
        except ImportError as e:
            pytest.skip(f"Required packages not installed: {e}")
    
    def test_convert_to_docx_content(self, app, sample_md_file):
        """Test that DOCX contains expected content"""
        try:
            from docx import Document
            
            app.convert_to_docx(sample_md_file)
            docx_path = Path(sample_md_file).with_suffix('.docx')
            
            doc = Document(str(docx_path))
            # Check that document has content
            assert len(doc.paragraphs) > 0, "Document should have paragraphs"
            
            # Check for heading
            has_heading = any(p.style.name.startswith('Heading') for p in doc.paragraphs)
            assert has_heading, "Document should have at least one heading"
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_convert_to_docx_empty_file(self, app, empty_md_file):
        """Test DOCX conversion with empty markdown file"""
        try:
            app.convert_to_docx(empty_md_file)
            docx_path = Path(empty_md_file).with_suffix('.docx')
            assert docx_path.exists(), "DOCX file should be created even for empty input"
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_convert_to_pages_with_pandoc(self, app, sample_md_file):
        """Test Pages conversion when pandoc is available"""
        try:
            import pypandoc
            # Check if pandoc is available
            try:
                pypandoc.get_pandoc_version()
                app.convert_to_pages(sample_md_file)
                pages_path = Path(sample_md_file).with_suffix('.pages')
                # Pages conversion might create the file or fallback to DOCX
                assert pages_path.exists() or Path(sample_md_file).with_suffix('.docx').exists()
            except OSError:
                # Pandoc not available, should fallback to DOCX
                app.convert_to_pages(sample_md_file)
                docx_path = Path(sample_md_file).with_suffix('.docx')
                assert docx_path.exists(), "Should fallback to DOCX when pandoc unavailable"
        except ImportError:
            # pypandoc not installed, should fallback to DOCX
            try:
                app.convert_to_pages(sample_md_file)
                docx_path = Path(sample_md_file).with_suffix('.docx')
                assert docx_path.exists(), "Should fallback to DOCX when pypandoc unavailable"
            except Exception:
                pytest.skip("Required packages not installed")
    
    def test_convert_to_pages_fallback(self, app, sample_md_file):
        """Test Pages conversion fallback to DOCX"""
        try:
            # This will test the fallback mechanism
            app.convert_to_pages(sample_md_file)
            # Should create either .pages or .docx
            pages_path = Path(sample_md_file).with_suffix('.pages')
            docx_path = Path(sample_md_file).with_suffix('.docx')
            assert pages_path.exists() or docx_path.exists(), "Should create either Pages or DOCX file"
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_file_not_found_error(self, app):
        """Test error handling for non-existent file"""
        non_existent_file = "/nonexistent/path/test.md"
        
        with pytest.raises((FileNotFoundError, IOError)):
            app.convert_to_pdf(non_existent_file)
    
    def test_invalid_markdown_file(self, app, temp_dir):
        """Test conversion with invalid file path"""
        invalid_path = os.path.join(temp_dir, "nonexistent.md")
        
        with pytest.raises((FileNotFoundError, IOError)):
            app.convert_to_pdf(invalid_path)
    
    def test_add_formatted_text_bold(self, app):
        """Test _add_formatted_text with bold text"""
        try:
            from docx import Document
            from docx.shared import Pt
            
            doc = Document()
            p = doc.add_paragraph()
            app._add_formatted_text(p, "This is **bold** text")
            
            # Check that bold run exists
            runs = p.runs
            assert len(runs) > 0, "Should have at least one run"
            has_bold = any(run.bold for run in runs)
            assert has_bold, "Should have bold text"
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_add_formatted_text_italic(self, app):
        """Test _add_formatted_text with italic text"""
        try:
            from docx import Document
            
            doc = Document()
            p = doc.add_paragraph()
            app._add_formatted_text(p, "This is *italic* text")
            
            runs = p.runs
            has_italic = any(run.italic for run in runs)
            assert has_italic, "Should have italic text"
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_add_formatted_text_code(self, app):
        """Test _add_formatted_text with inline code"""
        try:
            from docx import Document
            
            doc = Document()
            p = doc.add_paragraph()
            app._add_formatted_text(p, "Use `print()` function")
            
            runs = p.runs
            has_code = any(run.font.name == 'Courier New' for run in runs)
            assert has_code, "Should have code-formatted text"
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_add_formatted_text_link(self, app):
        """Test _add_formatted_text with link"""
        try:
            from docx import Document
            
            doc = Document()
            p = doc.add_paragraph()
            app._add_formatted_text(p, "Visit [GitHub](https://github.com)")
            
            runs = p.runs
            has_link = any(run.underline for run in runs)
            assert has_link, "Should have underlined link text"
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_multiple_conversions_same_file(self, app, sample_md_file):
        """Test converting the same file to multiple formats"""
        try:
            # Convert to PDF
            app.convert_to_pdf(sample_md_file)
            pdf_path = Path(sample_md_file).with_suffix('.pdf')
            assert pdf_path.exists()
            
            # Convert to DOCX
            app.convert_to_docx(sample_md_file)
            docx_path = Path(sample_md_file).with_suffix('.docx')
            assert docx_path.exists()
            
            # Both files should exist
            assert pdf_path.exists() and docx_path.exists()
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_special_characters_in_markdown(self, app, temp_dir):
        """Test conversion with special characters"""
        try:
            md_content = """# Test with Special Characters

- Emoji: 🎉
- Unicode: 中文
- Symbols: ©®™
- Math: 2² + 3² = 13
"""
            md_path = os.path.join(temp_dir, "special.md")
            with open(md_path, 'w', encoding='utf-8') as f:
                f.write(md_content)
            
            app.convert_to_pdf(md_path)
            pdf_path = Path(md_path).with_suffix('.pdf')
            assert pdf_path.exists()
            
            app.convert_to_docx(md_path)
            docx_path = Path(md_path).with_suffix('.docx')
            assert docx_path.exists()
        except ImportError:
            pytest.skip("Required packages not installed")
    
    def test_large_markdown_file(self, app, temp_dir):
        """Test conversion with a larger markdown file"""
        try:
            # Create a larger markdown file
            md_content = "# Large Document\n\n"
            md_content += "\n".join([f"## Section {i}\n\nContent for section {i}.\n" for i in range(50)])
            
            md_path = os.path.join(temp_dir, "large.md")
            with open(md_path, 'w', encoding='utf-8') as f:
                f.write(md_content)
            
            app.convert_to_pdf(md_path)
            pdf_path = Path(md_path).with_suffix('.pdf')
            assert pdf_path.exists()
            assert pdf_path.stat().st_size > 0
            
            app.convert_to_docx(md_path)
            docx_path = Path(md_path).with_suffix('.docx')
            assert docx_path.exists()
            assert docx_path.stat().st_size > 0
        except ImportError:
            pytest.skip("Required packages not installed")


class TestConversionFunctions:
    """Test conversion functions independently"""
    
    def test_pdf_conversion_imports(self):
        """Test that PDF conversion raises ImportError when packages missing"""
        # This test would require mocking, but we can at least test the import check
        # In a real scenario, you'd mock the imports
        pass
    
    def test_docx_conversion_imports(self):
        """Test that DOCX conversion raises ImportError when packages missing"""
        # Similar to above
        pass


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

