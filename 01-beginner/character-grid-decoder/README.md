# Character Grid Decoder

A small Python script that reads a table of characters and coordinates from a web page, then prints the grid they form in the terminal.

## How it works

The page must contain an HTML table with three columns, in this order:

| x-coordinate | Character | y-coordinate |
|---|---|---|
| 0 | █ | 0 |
| 1 | █ | 0 |
| 2 | █ | 0 |
| 0 | █ | 1 |
| 0 | █ | 2 |

This table prints:

```text
█
█
███
```

The point `(0, 0)` is at the bottom left: `x` grows to the right and `y` grows upward. Missing positions before a character are filled with spaces.

The script works in three steps:

1. `extract_html_table_from_url_page` downloads the page and finds its first table.
2. `create_dict_of_coordinate_from_html_table` turns the rows into a dictionary of `(x, y)` to character. Rows whose coordinates are not integers, such as the header, are skipped.
3. `create_string_from_dict_of_coordinate` sorts the points and builds the text to print.

`print_secret_message` runs all three.

## Requirements

- Python 3.12 or later
- [uv](https://docs.astral.sh/uv/)

## Installation

From this folder:

```bash
uv sync
```

## Usage

Set `url` at the bottom of `main.py` to the page you want to read, then run:

```bash
uv run main.py
```

You can also call the function from Python:

```python
from main import print_secret_message

print_secret_message("https://example.com/page-with-a-table")
```

## Limitations

- Only the first table on the page is read.
- The page must be public and contain the table in its HTML. Tables added by JavaScript are not found.
- If the page cannot be downloaded, the script prints the error and then stops with an `AttributeError`.
- Rows of the grid that contain no characters are not printed as blank lines.
