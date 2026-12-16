# %%
#!/usr/bin/env python3
"""Copy a list of cover images, renaming them as {Author}-{Book}.{ext}.

Expects each image to live at:  <root>/<Author>/<Book>/<image>
The author and book are taken from the two parent folder names.
"""

import argparse
import re
import shutil
import sys
from pathlib import Path

# Strip a trailing "(numbers)" block, e.g. "Book (106)"
PAREN_NUMBERS = re.compile(r'\s*\(\d+\)\s*$')

# Remove all punctuation (anything not a word char or whitespace).
# ':' is punctuation here, so it gets removed.
PUNCTUATION = re.compile(r'[^\w\s]', re.UNICODE)

WHITESPACE = re.compile(r'\s+')
UNDERSCORES = re.compile(r'_+')


def clean_name(name: str) -> str:
    """Drop trailing (numbers), remove punctuation, spaces -> underscores."""
    name = PAREN_NUMBERS.sub('', name)
    name = PUNCTUATION.sub('', name)
    name = WHITESPACE.sub('_', name.strip())
    name = UNDERSCORES.sub('_', name)
    return name


def build_target_name(author: str, book: str, ext: str) -> str:
    return f"{clean_name(author)}-{clean_name(book)}{ext}"


def copy_one(src: Path, output: Path) -> bool:
    """Copy a single image, deriving author/book from its parent folders."""
    if not src.is_file():
        print(f"Not a file: {src}")
        return False

    # src = .../<author>/<book>/<image>
    book_dir = src.parent
    author_dir = book_dir.parent
    author = author_dir.name
    book = book_dir.name

    target = output / build_target_name(author, book, src.suffix)

    if target.exists():
        print(f"Skipped (already exists): {target}")
        return False

    try:
        shutil.copy2(src, target)
        print(f"Copied: {src} -> {target}")
        return True
    except OSError as e:
        print(f"Failed '{src}': {e}")
        return False


def copy_bulk(paths: list[Path], output: Path) -> int:
    output.mkdir(parents=True, exist_ok=True)
    copied = 0
    for src in paths:
        if copy_one(Path(src), output):
            copied += 1
    return copied


def main():
    parser = argparse.ArgumentParser(
        description="Copy specific cover images, renamed as {Author}-{Book}.{ext}."
    )
    parser.add_argument("output", nargs="?", help="Destination folder for renamed covers")
    parser.add_argument(
        "images", nargs="*",
        help="One or more image paths (or a .txt file listing them, one per line)"
    )
    args = parser.parse_args()

    output = args.output or input("Output folder: ").strip()
    raw_images = args.images

    # If a single argument is a .txt file, read paths from it
    if len(raw_images) == 1 and Path(raw_images[0]).suffix.lower() == ".txt":
        list_file = Path(raw_images[0])
        images = [
            Path(line.strip())
            for line in list_file.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
    else:
        images = [Path(p) for p in raw_images]

    if not images:
        print("No image paths provided.")
        sys.exit(1)

    copied = copy_bulk(images, Path(output))
    print(f"\nDone. {copied} image(s) copied to '{output}'.")


if __name__ == "__main__":
    main()

# %%

# How to use it

# 1. Pass paths directly on the command line:
# python copy_covers.py "C:\...\Covers" ^
#   "C:\...\Calibri_Main\Ransom Riggs\O Orfanato da Srta. Peregrine Para (106)\cover.jpg" ^
#   "C:\...\Calibri_Main\Laurentino Gomes\1889_ Como um imperador cansado, um (49)\cover.jpg"

# 2. Put the paths in a .txt file (one per line) and pass that
# python copy_covers.py "C:\...\Covers" paths.txt

# 3. Interactive — just run it and paste paths:
# python copy_covers.py

# %%
