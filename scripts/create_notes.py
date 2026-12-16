# %%
# #!/usr/bin/env python3
"""Create one .md file per line of a .txt file."""

import argparse
import re
import sys
from pathlib import Path

# Characters to strip from filenames (OS-illegal + your original rule)
INVALID_CHARS = re.compile(r'[#\^\[\]\|:<>"/\\?*]')


def sanitize(name: str) -> str:
    """Replace ':' with ';' (preserves punctuation), then strip illegal chars."""
    name = name.replace(':', ';')
    name = INVALID_CHARS.sub('', name)
    # Windows also rejects trailing dots and spaces
    return name.strip().rstrip(' .')


def create_md_files(input_path: Path, output_path: Path) -> int:
    """Read lines from input_path, create one .md per line in output_path."""
    if not input_path.is_file():
        raise FileNotFoundError(f"Input file '{input_path}' not found.")

    output_path.mkdir(parents=True, exist_ok=True)

    created = 0
    for line in input_path.read_text(encoding="utf-8").splitlines():
        title = line.strip()
        fname = sanitize(title)
        if not fname:
            continue

        md_file = output_path / f"{fname}.md"
        if md_file.exists():
            print(f"Skipped (already exists): {md_file}")
            continue

        try:
            md_file.write_text(f"# {title}\n", encoding="utf-8")
            print(f"Created: {md_file}")
            created += 1
        except OSError as e:
            print(f"Skipped '{line}': {e}")

    return created


def main():
    parser = argparse.ArgumentParser(
        description="Create one .md file per line of a .txt file."
    )
    parser.add_argument("input_file", nargs="?", help="Path to the input .txt file")
    parser.add_argument("output_path", nargs="?", help="Directory for .md files")
    args = parser.parse_args()

    input_file = args.input_file or input("Input .txt path: ").strip()
    output_path = args.output_path or input("Output directory: ").strip()

    try:
        created = create_md_files(Path(input_file), Path(output_path))
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)

    print(f"\nDone. {created} file(s) created in '{output_path}'.")


if __name__ == "__main__":
    interactive_choice = input  # keep reference
    main()

# %%
# How to use it

# python .\scripts\create_notes.py .\data\multi_book_list.txt .\Books-Tracker\

# %%
