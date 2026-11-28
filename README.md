# HTML to Markdown Text

Convert saved HTML pages, email markup and other HTML documents to Markdown. The tool works from the command line and from Python, and accepts local files or standard input. It builds on [html2text](https://github.com/Alir3z4/html2text), originally written by Aaron Swartz.

![Terminal output showing an HTML table converted to Markdown](docs/screenshots/terminal.png)

## Quick start

Use Python 3.9 or later. Install the checkout and convert a document:

```sh
python -m pip install .
html-to-markdown-text --pad-tables page.html > page.md
```

Use `-` to read standard input:

```sh
printf '<p>A <strong>short</strong> example.</p>' | html-to-markdown-text -
```

| Option | Use it when you need to |
| --- | --- |
| `--pad-tables` | Align text columns in Markdown tables. |
| `--ignore-links` | Keep link labels without Markdown link syntax. |
| `--reference-links` | Move link destinations into reference definitions. |
| `--body-width 0` | Preserve line width instead of wrapping paragraphs. |

Run `html-to-markdown-text --help` for the full option list. The original `html2text` command and import remain available.

## Python API

```python
from html2text import HTML2Text

converter = HTML2Text(bodywidth=0)
converter.pad_tables = True
print(converter.handle("<p>Convert <strong>one page</strong> at a time.</p>"))
```

You can reuse the converter across documents. The parser clears document-specific state after each conversion while retaining your settings.

## Conversion behavior

The fork preserves text from nested tables and keeps line breaks inside Markdown cells. Nested layout is flattened into text within the containing cell. Redirected CLI output uses UTF-8. Test fixtures cover malformed nested markup and repeated use. [Upstream nested-table report](https://github.com/Alir3z4/html2text/issues/370) · [Upstream parser reuse report](https://github.com/Alir3z4/html2text/issues/375)

```sh
python -m pip install -e . pytest
python -m pytest
```

The project is distributed under GPL-3.0-or-later. [License](COPYING) · [Authors](AUTHORS.rst)
