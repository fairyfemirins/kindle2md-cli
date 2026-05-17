import pytest
from kindle2md.exporter import export_to_markdown
from kindle2md.parser import Book, Highlight
import os
import tempfile

def test_export_to_markdown():
    books = [
        Book(
            title="Test Book",
            author="Test Author",
            highlights=[Highlight(text="Test highlight", page="42", location="123")],
        )
    ]
    with tempfile.TemporaryDirectory() as tmpdir:
        template_path = "kindle2md/templates/obsidian.md"
        export_to_markdown(books, template_path, tmpdir)
        output_file = os.path.join(tmpdir, "Test_Book.md")
        assert os.path.exists(output_file)
        with open(output_file, "r", encoding="utf-8") as f:
            content = f.read()
        assert "# Test Book" in content
        assert "Test highlight" in content