# %%
import csv
import glob
import html
import io
import os
import re
import ftfy

_SURROGATE_RE = re.compile(
    r"\\u([dD][89abAB][0-9a-fA-F]{2})\\u([dD][c-fC-F][0-9a-fA-F]{2})"
)
_UNICODE_ESC_RE = re.compile(r"\\u([0-9a-fA-F]{4})")
_UNICODE_ESC_LONG_RE = re.compile(r"\\U([0-9a-fA-F]{8})")


def decode_unicode_escapes(text):
    if "\\u" not in text and "\\U" not in text:
        return text

    # Handle UTF-16 surrogate pairs first (e.g. \ud83d\ude0a)
    def _surrogate(match):
        hi = int(match.group(1), 16)
        lo = int(match.group(2), 16)
        return chr(0x10000 + ((hi - 0xD800) << 10) + (lo - 0xDC00))

    text = _SURROGATE_RE.sub(_surrogate, text)
    text = _UNICODE_ESC_RE.sub(lambda m: chr(int(m.group(1), 16)), text)
    text = _UNICODE_ESC_LONG_RE.sub(lambda m: chr(int(m.group(1), 16)), text)
    return text


def fix_mojibake(text):
    if not text:
        return text

    # 1. Remove null bytes
    text = text.replace("\x00", "")

    # 2. Decode literal \uXXXX escapes (e.g. \u0026 -> &) without corrupting UTF-8
    text = decode_unicode_escapes(text)

    # 3. Decode HTML entities if any (e.g. &amp; -> &, &ccedil; -> ç)
    text = html.unescape(text)

    # 4. Fix mojibake (handles mixed UTF-8/mojibake, cp1252, and double encoding)
    text = ftfy.fix_text(text)

    # 5. Fallback for short isolated cp1252 mojibake tokens ftfy might skip
    try:
        candidate = text.encode("cp1252").decode("utf-8")
        if candidate != text:
            text = ftfy.fix_text(candidate)
    except (UnicodeEncodeError, UnicodeDecodeError):
        pass

    return text


def read_file_text(filepath):
    with open(filepath, "rb") as f:
        raw = f.read()

    # Check UTF-16 BOM or null-byte pattern
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16")
    if b"\x00" in raw[:1024]:
        for enc in ("utf-16-le", "utf-16-be"):
            try:
                return raw.decode(enc)
            except UnicodeDecodeError:
                pass

    # Try strict encodings in order before ever falling back to replacement
    for enc in ("utf-8-sig", "cp1252", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass

    return raw.decode("utf-8", errors="replace")


def merge_files():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data")
    output_filename = os.path.join(data_dir, "skoob_complete_clean.csv")

    csv_files = glob.glob(os.path.join(data_dir, "*.csv"))
    txt_files = glob.glob(os.path.join(data_dir, "*.txt"))
    all_files = sorted(csv_files + txt_files)

    if output_filename in all_files:
        all_files.remove(output_filename)

    if not all_files:
        print(f"No files found in: {data_dir}")
        return

    print(f"Found {len(all_files)} files. Processing...\n")

    unique_books = {}
    header = None

    for filepath in all_files:
        filename = os.path.basename(filepath)
        print(f"Reading: {filename}")

        try:
            content = read_file_text(filepath)
            sample = content[:4096]
            try:
                dialect = csv.Sniffer().sniff(sample, delimiters=",\t;")
            except csv.Error:
                dialect = "excel"

            reader = csv.reader(io.StringIO(content, newline=""), dialect)
            rows = list(reader)
            if not rows:
                continue

            file_header = [fix_mojibake(cell).strip() for cell in rows[0]]
            if header is None:
                header = file_header

            for row in rows[1:]:
                if not row or len(row) < 2:
                    continue

                fixed_row = [fix_mojibake(cell) for cell in row]
                book_key = fixed_row[0].lower().strip()

                if book_key and book_key not in unique_books:
                    unique_books[book_key] = fixed_row

        except Exception as e:
            print(f"  Error reading {filename}: {e}")

    if header and unique_books:
        # utf-8-sig adds a BOM so Excel on Windows detects UTF-8 automatically
        with open(output_filename, mode="w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(unique_books.values())

        print(f"\nSuccess! Merged and cleaned {len(unique_books)} unique books.")
        print(f"Saved to: {output_filename}")
    else:
        print("\nNo data was processed.")


if __name__ == "__main__":
    merge_files()


# %%
