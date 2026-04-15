#!/usr/bin/env python3
"""
Markdown to HTML Converter - Convert Markdown to HTML with syntax-highlighted code blocks.
"""
import sys
from pathlib import Path
import click
import markdown
from markdown.extensions import codehilite, fenced_code, tables, toc
from pygments.formatters import HtmlFormatter


# Dark theme CSS
DARK_CSS = """
<style>
:root {
    --bg: #1e1e1e;
    --text: #e0e0e0;
    --border: #333;
    --accent: #61afef;
}

body {
    background-color: var(--bg);
    color: var(--text);
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
    line-height: 1.6;
    max-width: 900px;
    margin: 0 auto;
    padding: 2rem;
}

h1, h2, h3, h4, h5, h6 {
    color: var(--accent);
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.5rem;
    margin-top: 1.5rem;
}

h1 { font-size: 2rem; }
h2 { font-size: 1.75rem; }
h3 { font-size: 1.5rem; }

a {
    color: var(--accent);
    text-decoration: none;
}

a:hover {
    text-decoration: underline;
}

code {
    background-color: #2d2d2d;
    padding: 0.2rem 0.4rem;
    border-radius: 4px;
    font-family: 'Monaco', 'Courier New', monospace;
    font-size: 0.9rem;
    color: #98c379;
}

pre {
    background-color: #2d2d2d;
    border-left: 4px solid var(--accent);
    padding: 1rem;
    border-radius: 4px;
    overflow-x: auto;
}

pre code {
    background-color: transparent;
    padding: 0;
    color: inherit;
}

blockquote {
    border-left: 4px solid var(--accent);
    padding-left: 1rem;
    margin-left: 0;
    color: #999;
    font-style: italic;
}

table {
    border-collapse: collapse;
    width: 100%;
    margin: 1rem 0;
}

th, td {
    border: 1px solid var(--border);
    padding: 0.75rem;
    text-align: left;
}

th {
    background-color: #2d2d2d;
    color: var(--accent);
    font-weight: bold;
}

hr {
    border: none;
    border-top: 1px solid var(--border);
    margin: 2rem 0;
}

ul, ol {
    margin: 1rem 0;
    padding-left: 2rem;
}

li {
    margin: 0.5rem 0;
}
</style>
"""

# Pygments dark theme CSS
PYGMENTS_CSS = HtmlFormatter(style='monokai').get_style_defs('.highlight')


@click.group()
def cli():
    """Markdown to HTML Converter - Transform Markdown with syntax highlighting."""
    pass


@cli.command()
@click.argument("markdown_input", required=False)
@click.option(
    "-f",
    "--file",
    "markdown_file",
    type=click.Path(exists=True),
    help="Read Markdown from file",
)
@click.option(
    "-o",
    "--output",
    type=click.Path(),
    help="Save HTML to file",
)
@click.option(
    "-t",
    "--title",
    type=str,
    default="Document",
    help="HTML document title (default: 'Document')",
)
@click.option(
    "--dark-theme",
    is_flag=True,
    default=True,
    help="Use dark theme (default: enabled)",
)
@click.option(
    "--toc",
    is_flag=True,
    help="Generate table of contents",
)
@click.option(
    "--standalone",
    is_flag=True,
    default=True,
    help="Generate complete HTML document (default: enabled)",
)
def convert(markdown_input, markdown_file, output, title, dark_theme, toc, standalone):
    """Convert Markdown to HTML with syntax highlighting."""
    
    # Get Markdown source
    if markdown_file:
        try:
            md_text = Path(markdown_file).read_text()
        except FileNotFoundError:
            click.echo(click.style(f"❌ File not found: {markdown_file}", fg="red"), err=True)
            sys.exit(1)
    elif markdown_input:
        md_text = markdown_input
    else:
        click.echo(click.style("ℹ️  Reading Markdown from stdin... (Ctrl+D to finish)", fg="blue"))
        md_text = sys.stdin.read()
    
    # Configure extensions
    extensions = [
        'pymdownx.highlight',
        'pymdownx.superfences',
        'tables',
        'extra',
        'nl2br',
    ]
    
    extension_configs = {
        'pymdownx.highlight': {
            'use_pygments': True,
            'pygments_style': 'monokai'
        }
    }
    
    if toc:
        extensions.append('toc')
    
    # Convert Markdown to HTML
    html_content = markdown.markdown(
        md_text,
        extensions=extensions,
        extension_configs=extension_configs,
    )
    
    # Wrap in standalone HTML document if requested
    if standalone:
        html_output = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    {DARK_CSS}
    {PYGMENTS_CSS}
</head>
<body>
    {html_content}
</body>
</html>
"""
    else:
        html_output = html_content
    
    # Output
    if output:
        Path(output).write_text(html_output)
        click.echo(click.style(f"✅ Saved to {output}", fg="green"))
    else:
        click.echo(html_output)


@cli.command()
@click.argument("markdown_input", required=False)
@click.option(
    "-f",
    "--file",
    "markdown_file",
    type=click.Path(exists=True),
    help="Read Markdown from file",
)
def stats(markdown_input, markdown_file):
    """Show Markdown document statistics."""
    
    # Get Markdown source
    if markdown_file:
        try:
            md_text = Path(markdown_file).read_text()
        except FileNotFoundError:
            click.echo(click.style(f"❌ File not found: {markdown_file}", fg="red"), err=True)
            sys.exit(1)
    elif markdown_input:
        md_text = markdown_input
    else:
        click.echo(click.style("ℹ️  Reading Markdown from stdin... (Ctrl+D to finish)", fg="blue"))
        md_text = sys.stdin.read()
    
    # Calculate stats
    lines = md_text.split('\n')
    words = md_text.split()
    headings = sum(1 for line in lines if line.startswith('#'))
    code_blocks = md_text.count('```')
    links = md_text.count('[') + md_text.count(']')
    tables = md_text.count('|')
    
    click.echo(click.style("📊 Markdown Document Statistics", fg="cyan"))
    click.echo(click.style("─" * 40, fg="cyan"))
    click.echo(f"Lines:        {len(lines)}")
    click.echo(f"Words:        {len(words)}")
    click.echo(f"Characters:   {len(md_text)}")
    click.echo(f"Headings:     {headings}")
    click.echo(f"Code Blocks:  {code_blocks // 2}")
    click.echo(f"Links:        {links // 2}")
    click.echo(f"Tables:       {tables // 3 if tables > 0 else 0}")


@cli.command()
@click.option(
    "-o",
    "--output",
    type=click.Path(),
    help="Save template to file",
)
def template(output):
    """Generate a Markdown template."""
    
    template_text = """# Document Title

## Introduction

Write your introduction here. You can use **bold** or *italic* text.

### Subsection

Add subsections as needed.

## Code Example

```python
def hello_world():
    print("Hello, World!")
    return True
```

You can also use other languages:

```javascript
const greeting = "Hello, World!";
console.log(greeting);
```

## Features

- Feature 1
- Feature 2
- Feature 3

## Lists

1. First item
2. Second item
3. Third item

## Blockquote

> This is a blockquote. It's useful for highlighting important information.

## Table

| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Data 1   | Data 2   | Data 3   |
| Data 4   | Data 5   | Data 6   |

## Links

[OpenAI](https://openai.com)
[GitHub](https://github.com)

## Conclusion

Wrap up your document here.
"""
    
    if output:
        Path(output).write_text(template_text)
        click.echo(click.style(f"✅ Template saved to {output}", fg="green"))
    else:
        click.echo(template_text)


if __name__ == "__main__":
    cli()