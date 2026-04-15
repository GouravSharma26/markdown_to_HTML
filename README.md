# Markdown to HTML Converter 📝

A fast CLI tool to convert Markdown to beautifully styled HTML with syntax-highlighted code blocks and a dark terminal theme.

## Features

- ✨ **Syntax Highlighting** - Code blocks with Pygments (Monokai theme)
- 🎨 **Dark Theme** - Modern, dark-themed HTML output
- 📊 **Tables Support** - Converts Markdown tables to HTML
- 🔗 **Links & Images** - Full Markdown link/image support
- 📑 **Table of Contents** - Auto-generate ToC from headings
- 📈 **Document Stats** - Analyze Markdown file structure
- 🎯 **Flexible Input** - CLI args, files, or stdin
- 💾 **File Output** - Save to HTML or use stdout

## Installation

```bash
git clone https://github.com/yourusername/markdown-to-html.git
cd markdown-to-html
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On macOS/Linux
pip install -r requirements.txt
```

## Usage

### **Convert Markdown to HTML**

From CLI argument:
```bash
python converter.py convert "# Hello World\n\nThis is **bold** text."
```

From file:
```bash
python converter.py convert -f README.md -o README.html
```

From stdin:
```bash
cat notes.md | python converter.py convert
```

Custom title:
```bash
python converter.py convert -f guide.md -o guide.html -t "My Guide"
```

With Table of Contents:
```bash
python converter.py convert -f doc.md -o doc.html --toc
```

### **Get Document Statistics**

Analyze a Markdown file:
```bash
python converter.py stats -f README.md
```

Output:
```
📊 Markdown Document Statistics
────────────────────────────────
Lines:        42
Words:        365
Characters:   2847
Headings:     5
Code Blocks:  3
Links:        2
Tables:       1
```

### **Generate Template**

Create a starter Markdown template:
```bash
python converter.py template -o template.md
```

## Command Structure

```bash
python converter.py [COMMAND] [OPTIONS]
```

### Commands:

| Command | Purpose |
|---------|---------|
| `convert` | Convert Markdown to HTML |
| `stats` | Show document statistics |
| `template` | Generate Markdown template |

### Options:

**For `convert`:**
- `-f, --file FILE` - Read from Markdown file
- `-o, --output FILE` - Save HTML to file
- `-t, --title TEXT` - HTML document title
- `--toc` - Generate table of contents
- `--dark-theme` - Apply dark theme (default: enabled)
- `--standalone` - Generate complete HTML document (default: enabled)

**For `stats` & `template`:**
- `-f, --file FILE` - Input file
- `-o, --output FILE` - Output file

## Examples

### Example 1: Convert with Syntax Highlighting

**Input (test.md):**
```markdown
# Python Tutorial

```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```

## Features

- Fast execution
- Clean code
```

**Command:**
```bash
python converter.py convert -f test.md -o test.html
```

**Output:** Beautiful HTML file with syntax-highlighted code block in dark theme.

### Example 2: Pipeline with curl

```bash
# Convert API documentation on the fly
curl https://example.com/api-docs.md | python converter.py convert -o api.html
```

### Example 3: Batch Convert Multiple Files

```bash
# Convert all Markdown files
for file in *.md; do
    python converter.py convert -f "$file" -o "${file%.md}.html"
done
```

## HTML Output Features

The generated HTML includes:
- ✅ Dark background (#1e1e1e) with light text
- ✅ Syntax-highlighted code blocks (Monokai theme)
- ✅ Styled tables with border
- ✅ Responsive typography
- ✅ Styled blockquotes
- ✅ Clickable links with hover effects
- ✅ Line breaks with `<br>` tags
- ✅ Self-contained (no external CSS required)

## Markdown Support

Supports all standard Markdown + extras:
- **Headers**: `# H1`, `## H2`, etc.
- **Text**: **bold**, *italic*, `code`
- **Lists**: Ordered, unordered, nested
- **Code Blocks**: Fenced with language (e.g., ```python)
- **Tables**: Pipe-delimited
- **Blockquotes**: `> Quote`
- **Links**: `[text](url)`
- **Images**: `![alt](url)`
- **Horizontal Rules**: `---`

## Architecture

- **Click** - CLI framework
- **Markdown** - Markdown parsing with extensions
- **Pygments** - Syntax highlighting for code blocks

## Why This Stack?

- **Click**: Easy command composition (convert, stats, template)
- **Python-Markdown**: Standard library + community extensions
- **Pygments**: Industry-standard syntax highlighting
- **No Node.js**: Pure Python, lightweight

## Performance

- Single-file conversions: ~100ms
- Batch processing: Negligible overhead per file

## License

MIT