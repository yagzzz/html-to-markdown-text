from html2text import HTML2Text


def test_nested_table_keeps_text_when_padding():
    converter = HTML2Text(bodywidth=0)
    converter.pad_tables = True
    html = (
        "<table><tr><th>Outer</th></tr>"
        "<tr><td><table><tr><td>Nested</td><td>Cell</td></tr></table></td></tr>"
        "</table><p>Following text</p>"
    )
    result = converter.handle(html)
    assert any(
        "Nested Cell" in line and line.startswith("|") for line in result.splitlines()
    )
    assert "Following text" in result
    assert converter.handle("<table><table></table></table>")


def test_unclosed_table_keeps_content():
    converter = HTML2Text(bodywidth=0)
    converter.pad_tables = True
    assert "Content" in converter.handle("<table><tr><td>Content</td></tr>")


def test_br_remains_in_table_cell():
    converter = HTML2Text(bodywidth=0)
    converter.pad_tables = True
    result = converter.handle(
        "<table><tr><th>Title</th></tr><tr><td>First<br>Second</td></tr></table>"
    )
    assert any(
        "First<br>Second" in line and line.startswith("|")
        for line in result.splitlines()
    )


def test_reusing_converter_resets_document_state_and_preserves_options():
    converter = HTML2Text(bodywidth=0)
    converter.ignore_links = True
    first = converter.handle('<abbr title="example definition">EX</abbr>')
    assert "example definition" in first
    converter.handle("<script>")
    assert converter.handle('<p><a href="https://example.com">Next</a></p>') == "Next\n"
