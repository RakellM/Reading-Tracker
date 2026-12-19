# %%

# LIBRARY
import os
from pathlib import Path
import csv

# %%

# parameter_ = "Authors"
parameter_ = "Books"

MAIN_FOLDER = os.path.join(os.path.expanduser("~"), "OneDrive", "Project_Code", "Reading-Tracker")

# NOTES_FOLDER = os.path.join(MAIN_FOLDER, "Books-Tracker", parameter_)
NOTES_FOLDER = os.path.join(MAIN_FOLDER, "Books-Tracker")

OUTPUT_FOLDER = os.path.join(MAIN_FOLDER, "data", "lists")

# OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, f'list_{parameter_}.csv')
OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, f'list_{parameter_}_unfilled.csv')

# %%
# Get all files from folder
files = sorted(Path(NOTES_FOLDER).rglob("*.md"))
print(f"Found {len(files)} markdown files")
for f in files:
    print(f.name)


# %%
# ---------- EXTRACT PROPERTY ----------
def extract_properties(md_path):
    """Read a markdown file and return its YAML frontmatter as a dict.
    Returns None if the file has no valid frontmatter."""
    lines = md_path.read_text(encoding="utf-8").splitlines()

    if not lines or lines[0].strip() != "---":
        return None

    # Walk the lines until we hit the closing ---
    in_frontmatter = False
    properties = {}
    last_key = None  
    closed = False          # <- track the key we're filling

    for line in lines:
        if line.strip() == "---":
            if not in_frontmatter:
                in_frontmatter = True
                continue
            else:
                closed = True
                break

        if not in_frontmatter:
            continue

        stripped = line.strip()
        if not stripped:
            continue

        # --- Case 1: list item, e.g. "  - V. E. Schwab"
        if stripped.startswith("- ") and last_key is not None:
            item = stripped[2:].strip()
            # strip quotes if present
            if len(item) >= 2 and item[0] == item[-1] and item[0] in ("'", '"'):
                item = item[1:-1]

            # promote the key to a list if it's currently empty
            if properties[last_key] == "":
                properties[last_key] = []
            if isinstance(properties[last_key], list):
                properties[last_key].append(item)
            continue

        # --- Case 2: "key: value"
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip()

            # cleanup quotes
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
                value = value[1:-1]

            # cleanup booleans
            if value.lower() == "true":
                value = True
            elif value.lower() == "false":
                value = False

            properties[key] = value
            last_key = key

    if not closed:
        return None

    return properties        


# %%
# ---------- MAIN ----------
rows = []
skipped = []

for md in files:
    props = extract_properties(md)
    if props is None:
        skipped.append(md.name)
        continue
    props["file"] = md.name
    rows.append(props)

print(f"Parsed:  {len(rows)}")
print(f"Skipped: {len(skipped)}")
for name in skipped:
    print(f"  - {name}")

print("\n--- First 3 rows ---")
for r in rows[:3]:
    print(r)

# %%
# ---------- COLUMNS ----------
columns = []
for r in rows:
    for k in r:
        if k not in columns:
            columns.append(k)

print(columns)

# %%
# ---------- WRITE CSV ----------
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
    writer.writeheader()

    for r in rows:
        out = {}
        for col in columns:
            value = r.get(col, "")

            # lists -> comma-separated string
            if isinstance(value, list):
                value = "; ".join(map(str, value))
            # booleans -> "true"/"false"
            elif isinstance(value, bool):
                value = "true" if value else "false"

            out[col] = value

        writer.writerow(out)

print(f"✅ Wrote {len(rows)} rows to {OUTPUT_FILE}")

# %%



