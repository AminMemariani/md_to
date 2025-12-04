#!/usr/bin/env python3
"""
Markdown File Converter GUI Application
Converts .md files to PDF, DOCX, or Pages format
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import sys
from pathlib import Path


class MarkdownConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Markdown File Converter")
        self.root.geometry("600x500")  # Increased height from 400 to 500
        self.root.resizable(True, True)  # Allow window resizing
        # Set background color to match elements (dark gray for macOS)
        self.root.configure(bg="#2d2d2d")
        
        # Variables
        self.input_file = tk.StringVar()
        self.output_format = tk.StringVar(value="pdf")
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # Configure ttk styles for better macOS compatibility
        style = ttk.Style()
        try:
            # Try to use a style that works on macOS
            style.configure("Browse.TButton",
                          font=("Arial", 10, "bold"),
                          padding=(20, 5))
            style.map("Browse.TButton",
                     background=[("active", "#45a049")])
        except:
            pass
        
        # Title
        title_label = tk.Label(
            self.root,
            text="Markdown File Converter",
            font=("Arial", 18, "bold"),
            pady=20,
            bg="#2d2d2d",  # Match window background
            fg="white"  # White text for dark background
        )
        title_label.pack()
        
        # Input file selection
        input_frame = tk.Frame(self.root, pady=20, bg="#2d2d2d")
        input_frame.pack(fill=tk.X, padx=30)
        
        tk.Label(
            input_frame,
            text="Select Markdown File:",
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="white"
        ).pack(anchor=tk.W)
        
        file_frame = tk.Frame(input_frame, bg="#2d2d2d")
        file_frame.pack(fill=tk.X, pady=5)
        
        self.file_entry = tk.Entry(
            file_frame,
            textvariable=self.input_file,
            font=("Arial", 10),
            state="readonly",
            bg="#3d3d3d",
            fg="white",
            insertbackground="white"
        )
        self.file_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        # Browse button - use very dark green for better visibility on macOS
        browse_btn = tk.Button(
            file_frame,
            text="Browse",
            command=self.browse_file,
            font=("Arial", 11, "bold"),
            padx=25,
            pady=8,
            cursor="hand2",
            width=12,
            height=1
        )
        # Force dark green colors with dark text that macOS will respect
        browse_btn.configure(
            bg="#006400",  # Dark green (darkgreen)
            fg="#000000",  # Dark/black text
            activebackground="#004d00",
            activeforeground="#000000",  # Dark text when pressed
            highlightbackground="#006400",
            highlightcolor="#000000",  # Dark highlight
            borderwidth=3,
            relief=tk.RAISED
        )
        browse_btn.pack(side=tk.RIGHT)
        
        # Format selection
        format_frame = tk.Frame(self.root, pady=20, bg="#2d2d2d")
        format_frame.pack(fill=tk.X, padx=30)
        
        tk.Label(
            format_frame,
            text="Select Output Format:",
            font=("Arial", 11),
            bg="#2d2d2d",
            fg="white"
        ).pack(anchor=tk.W)
        
        format_options_frame = tk.Frame(format_frame)
        format_options_frame.pack(fill=tk.X, pady=10)
        
        formats = [
            ("PDF", "pdf"),
            ("DOCX (Word)", "docx"),
            ("Pages", "pages")
        ]
        
        for text, value in formats:
            rb = tk.Radiobutton(
                format_options_frame,
                text=text,
                variable=self.output_format,
                value=value,
                font=("Arial", 10),
                anchor=tk.W,
                padx=20,
                bg="#2d2d2d",
                fg="white",
                selectcolor="#2d2d2d",
                activebackground="#2d2d2d",
                activeforeground="white"
            )
            rb.pack(fill=tk.X, pady=5)
        
        # Convert button - use very dark blue for better visibility on macOS
        convert_btn = tk.Button(
            self.root,
            text="Convert",
            command=self.convert_file,
            font=("Arial", 14, "bold"),
            padx=50,
            pady=18,
            cursor="hand2",
            width=15,
            height=1  # Same height as Browse button
        )
        # Force dark blue colors with dark text that macOS will respect
        convert_btn.configure(
            bg="#000080",  # Dark blue (navy)
            fg="#000000",  # Dark/black text
            activebackground="#000050",
            activeforeground="#000000",  # Dark text when pressed
            highlightbackground="#000080",
            highlightcolor="#000000",  # Dark highlight
            borderwidth=3,
            relief=tk.RAISED
        )
        convert_btn.pack(pady=30)
        
        # Status label
        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 9),
            fg="gray",
            bg="#2d2d2d"
        )
        self.status_label.pack()
        
    def browse_file(self):
        filename = filedialog.askopenfilename(
            title="Select Markdown File",
            filetypes=[("Markdown files", "*.md"), ("All files", "*.*")]
        )
        if filename:
            self.input_file.set(filename)
            self.status_label.config(text="")
    
    def convert_file(self):
        input_path = self.input_file.get()
        
        if not input_path or not os.path.exists(input_path):
            messagebox.showerror("Error", "Please select a valid markdown file.")
            return
        
        output_format = self.output_format.get()
        
        try:
            # Show progress
            self.status_label.config(text="Converting...", fg="blue")
            self.root.update()
            
            # Perform conversion
            if output_format == "pdf":
                self.convert_to_pdf(input_path)
            elif output_format == "docx":
                self.convert_to_docx(input_path)
            elif output_format == "pages":
                self.convert_to_pages(input_path)
            
            messagebox.showinfo("Success", f"File converted successfully to {output_format.upper()}!")
            self.status_label.config(text="Conversion complete!", fg="green")
            
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed: {str(e)}")
            self.status_label.config(text="Conversion failed", fg="red")
    
    def convert_to_pdf(self, input_path):
        """Convert markdown to PDF"""
        try:
            import markdown
            from weasyprint import HTML, CSS
            from weasyprint.text.fonts import FontConfiguration
        except ImportError:
            raise ImportError(
                "Required packages not installed. Please run: pip install markdown weasyprint"
            )
        
        # Read markdown file
        with open(input_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown.markdown(md_content, extensions=['extra', 'codehilite'])
        
        # Add basic styling
        styled_html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="utf-8">
            <style>
                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                    line-height: 1.6;
                    max-width: 800px;
                    margin: 0 auto;
                    padding: 20px;
                }}
                h1, h2, h3, h4, h5, h6 {{
                    color: #333;
                    margin-top: 1.5em;
                }}
                code {{
                    background-color: #f4f4f4;
                    padding: 2px 6px;
                    border-radius: 3px;
                    font-family: 'Courier New', monospace;
                }}
                pre {{
                    background-color: #f4f4f4;
                    padding: 15px;
                    border-radius: 5px;
                    overflow-x: auto;
                }}
                pre code {{
                    background-color: transparent;
                    padding: 0;
                }}
                blockquote {{
                    border-left: 4px solid #ddd;
                    margin: 0;
                    padding-left: 20px;
                    color: #666;
                }}
                table {{
                    border-collapse: collapse;
                    width: 100%;
                }}
                th, td {{
                    border: 1px solid #ddd;
                    padding: 8px;
                    text-align: left;
                }}
                th {{
                    background-color: #f2f2f2;
                }}
            </style>
        </head>
        <body>
            {html_content}
        </body>
        </html>
        """
        
        # Generate output filename
        output_path = Path(input_path).with_suffix('.pdf')
        
        # Convert HTML to PDF
        font_config = FontConfiguration()
        HTML(string=styled_html).write_pdf(output_path, font_config=font_config)
    
    def convert_to_docx(self, input_path):
        """Convert markdown to DOCX"""
        try:
            import markdown
            from docx import Document
            from docx.shared import Pt, RGBColor
            from docx.enum.text import WD_ALIGN_PARAGRAPH
            import re
        except ImportError:
            raise ImportError(
                "Required packages not installed. Please run: pip install markdown python-docx"
            )
        
        # Read markdown file
        with open(input_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Create a new Document
        doc = Document()
        
        # Set default font
        style = doc.styles['Normal']
        font = style.font
        font.name = 'Calibri'
        font.size = Pt(11)
        
        # Convert markdown to HTML first, then parse
        html_content = markdown.markdown(md_content, extensions=['extra', 'codehilite'])
        
        # Simple HTML to DOCX conversion
        # This is a simplified version - for complex markdown, consider using pandoc
        lines = md_content.split('\n')
        
        for line in lines:
            line = line.strip()
            if not line:
                doc.add_paragraph()
                continue
            
            # Headers
            if line.startswith('# '):
                p = doc.add_heading(line[2:], level=1)
            elif line.startswith('## '):
                p = doc.add_heading(line[3:], level=2)
            elif line.startswith('### '):
                p = doc.add_heading(line[4:], level=3)
            elif line.startswith('#### '):
                p = doc.add_heading(line[5:], level=4)
            elif line.startswith('##### '):
                p = doc.add_heading(line[6:], level=5)
            elif line.startswith('###### '):
                p = doc.add_heading(line[7:], level=6)
            # Lists
            elif line.startswith('- ') or line.startswith('* '):
                p = doc.add_paragraph(line[2:], style='List Bullet')
            elif re.match(r'^\d+\.\s', line):
                p = doc.add_paragraph(re.sub(r'^\d+\.\s', '', line), style='List Number')
            # Blockquote
            elif line.startswith('> '):
                p = doc.add_paragraph(line[2:], style='Quote')
            # Code block
            elif line.startswith('```'):
                continue  # Skip code block markers
            # Regular paragraph
            else:
                # Handle inline formatting
                p = doc.add_paragraph()
                self._add_formatted_text(p, line)
        
        # Generate output filename
        output_path = Path(input_path).with_suffix('.docx')
        doc.save(str(output_path))
    
    def _add_formatted_text(self, paragraph, text):
        """Add text with markdown formatting to paragraph"""
        import re
        
        # Split by markdown formatting
        parts = re.split(r'(\*\*.*?\*\*|\*.*?\*|`.*?`|\[.*?\]\(.*?\))', text)
        
        for part in parts:
            if not part:
                continue
            
            # Bold
            if part.startswith('**') and part.endswith('**'):
                run = paragraph.add_run(part[2:-2])
                run.bold = True
            # Italic
            elif part.startswith('*') and part.endswith('*') and not part.startswith('**'):
                run = paragraph.add_run(part[1:-1])
                run.italic = True
            # Code
            elif part.startswith('`') and part.endswith('`'):
                run = paragraph.add_run(part[1:-1])
                run.font.name = 'Courier New'
                run.font.size = Pt(10)
            # Link (simplified - just show text)
            elif part.startswith('[') and '](' in part:
                match = re.match(r'\[(.*?)\]\(.*?\)', part)
                if match:
                    run = paragraph.add_run(match.group(1))
                    run.font.color.rgb = RGBColor(0, 0, 255)
                    run.underline = True
            else:
                paragraph.add_run(part)
    
    def convert_to_pages(self, input_path):
        """Convert markdown to Pages format"""
        try:
            import pypandoc
        except ImportError:
            # Fallback: convert to DOCX which Pages can open
            try:
                self.convert_to_docx(input_path)
                output_path = Path(input_path).with_suffix('.docx')
                messagebox.showinfo(
                    "Info",
                    "Pages format conversion requires pandoc.\n"
                    "Converted to DOCX instead, which Pages can open.\n"
                    "To convert directly to Pages, install pandoc:\n"
                    "brew install pandoc (on macOS)\n"
                    "Then: pip install pypandoc"
                )
                return
            except Exception as e:
                raise ImportError(
                    "For Pages conversion, please install:\n"
                    "1. pandoc: brew install pandoc (macOS) or visit https://pandoc.org/installing.html\n"
                    "2. pypandoc: pip install pypandoc\n"
                    f"Or use DOCX format instead. Error: {str(e)}"
                )
        
        # Check if pandoc is available
        try:
            pypandoc.get_pandoc_version()
        except OSError:
            # Fallback to DOCX
            self.convert_to_docx(input_path)
            messagebox.showinfo(
                "Info",
                "Pandoc not found. Converted to DOCX instead, which Pages can open.\n"
                "To convert directly to Pages, install pandoc:\n"
                "brew install pandoc (on macOS)"
            )
            return
        
        # Generate output filename
        output_path = Path(input_path).with_suffix('.pages')
        
        # Convert using pandoc
        pypandoc.convert_file(
            input_path,
            'pages',
            outputfile=str(output_path),
            extra_args=['--standalone']
        )


def main():
    root = tk.Tk()
    app = MarkdownConverterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

