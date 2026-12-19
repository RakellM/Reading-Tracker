# %%

# LIBRARY
import os
from pathlib import Path

# %%

MAIN_FOLDER = os.path.join(os.path.expanduser("~"), "OneDrive", "Project_Code", "Reading-Tracker")
NOTES_FOLDER = os.path.join(MAIN_FOLDER, "Books-Tracker", "Authors")
OUTPUT_FOLDER = os.path.join(MAIN_FOLDER, "data", "lists")


# %%
# Get all files from folder
files = sorted(Path(NOTES_FOLDER).rglob("*.md"))
print(f"Found {len(files)} markdown files")
for f in files:
    print(f.name)


# %%
sample = files[0]
print(f"--- Reading: {sample.name} ---\n")

lines = sample.read_text(encoding="utf-8").splitlines()

# Walk the lines until we hit the closing ---
in_frontmatter = False
properties = {}
last_key = None            # <- track the key we're filling

for line in lines:
    if line.strip() == "---":
        if not in_frontmatter:
            in_frontmatter = True
            continue
        else:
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

print("--- Parsed properties ---")
for k, v in properties.items():
    print(f"{k!r:20s} -> {v!r}")


# %%







## READ AUTHORS

note_path = os.path.join(NOTES_FOLDER, "A. G. Howard.md")

with open(note_path, "r", encoding="utf-8") as file:
    content = file.read()

print(content)

# %%
