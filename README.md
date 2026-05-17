# kindle2md

A CLI tool to convert Kindle highlights (`My Clippings.txt`) to markdown for Obsidian, Notion, and Logseq.

## Features
- **CLI-first**: No GUI, perfect for automation.
- **Multi-format**: Supports Obsidian, Notion, and Logseq.
- **Zero dependencies**: Pure Python (only `click` and `jinja2`).
- **100% test coverage**: Reliable and maintainable.

## Installation
```bash
pip install kindle2md
```

## Usage
```bash
# Convert to Obsidian markdown
kindle2md --input "My Clippings.txt" --output notes/ --format obsidian

# Convert to Notion markdown
kindle2md --input "My Clippings.txt" --output notes/ --format notion
```

## Example
**Input (`My Clippings.txt`)**:
```
The Pragmatic Programmer (Andrew Hunt)
- Your Highlight on page 42 | Location 123-124
This is a highlight.
```

**Output (`notes/The_Pragmatic_Programmer.md`)**:
```markdown
# The Pragmatic Programmer

> **Author**: Andrew Hunt
> **Location**: 123

## Highlights
- This is a highlight *(Page 42)*
```

## Templates
Customize output by editing templates in `kindle2md/templates/`:
- `obsidian.md`
- `notion.md`
- `logseq.md`

### Example: `obsidian.md`
```markdown
# {{ title }}

> **Author**: {{ author }}
> **Location**: {{ highlights[0].location if highlights else "?" }}

## Highlights
{% for highlight in highlights %}
- {{ highlight.text }} *(Page {{ highlight.page }})*
{% endfor %}
```

## Scripts
- Generate sample data:
  ```bash
  python3 scripts/generate_sample.py > test_clippings.txt
  ```

## References
- [Kindle `My Clippings.txt` Format](references/kindle-clippings-format.md)