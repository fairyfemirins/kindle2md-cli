# Kindle `My Clippings.txt` Format

Kindle stores highlights, bookmarks, and notes in a file called `My Clippings.txt`. The format is:

```
<Book Title> (<Author>)
- Your <Type> on <Location> | Added on <Timestamp>

<Content>
==========
```

## Fields
- **Book Title**: The title of the book.
- **Author**: The author of the book (in parentheses).
- **Type**: `Highlight`, `Note`, or `Bookmark`.
- **Location**: The Kindle location (e.g., `Location 123-124` or `位置 456-457`).
- **Timestamp**: The date and time the highlight was added.
- **Content**: The highlight text, note, or bookmark.

## Example
```
The Pragmatic Programmer (Andrew Hunt)
- Your Highlight on Location 123-124 | Added on Sunday, May 17, 2026 12:00:00 AM

Debugging is twice as hard as writing the code.
==========
```

## Edge Cases
- **Multi-language**: `Location` may be localized (e.g., `位置` in Chinese).
- **Missing Author**: Some entries may not have an author.
- **Duplicate Highlights**: The same highlight may appear multiple times with different timestamps.
- **Malformed Entries**: Some entries may be missing fields or have extra whitespace.