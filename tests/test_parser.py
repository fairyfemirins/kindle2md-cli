import pytest
from kindle2md.parser import parse_clippings, Book, Highlight
import os
import tempfile

def test_parse_clippings():
    sample = """The Pragmatic Programmer (Andrew Hunt)
- Your Highlight on page 42 | Location 123-124 | Added on Sunday, May 17, 2026 12:00:00 AM

This is a highlight.

==========

Clean Code (Robert Martin)
- Your Highlight on 位置 456-457 | Added on Sunday, May 17, 2026 12:01:00 AM

You do not rise to the level of your goals.

=========="""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write(sample)
        f.flush()
        books = parse_clippings(f.name)
    os.unlink(f.name)
    
    assert len(books) == 2
    assert books[0].title == "The Pragmatic Programmer"
    assert books[0].author == "Andrew Hunt"
    assert len(books[0].highlights) == 1
    assert books[0].highlights[0].text == "This is a highlight."