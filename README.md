# HTML to Markdown Text

Convert HTML documents to Markdown from the command line or Python. This project is a GPL-3.0-or-later fork of [html2text](https://github.com/Alir3z4/html2text), originally written by Aaron Swartz.

## Install and use

Python 3.9 or later is required.

```sh
python -m pip install .
html-to-markdown-text --pad-tables page.html > page.md
```

The original `html2text` command and Python import remain available. Pass `-` as the filename to read standard input, or run `html-to-markdown-text --help` for options.

```python
from html2text import HTML2Text

convert = HTML2Text()
print(convert.handle("<p>A <strong>short</strong> example.</p>"))
```

## Changes from upstream

- Keep nested table text and avoid crashes when padding tables ([#147](https://github.com/Alir3z4/html2text/issues/147), [#370](https://github.com/Alir3z4/html2text/issues/370)).
- Preserve line breaks within Markdown table cells ([#115](https://github.com/Alir3z4/html2text/issues/115)).
- Reset document state when reusing a converter ([#375](https://github.com/Alir3z4/html2text/issues/375)).
- Write redirected command output as UTF-8.

Run the test suite with `python -m pytest`.

See [COPYING](COPYING) and [AUTHORS.rst](AUTHORS.rst) for licensing and attribution.
