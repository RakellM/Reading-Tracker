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

for i, line in enumerate(lines):
    print(f"{i:3d} | {line!r}")          # debug: show every line with index

    if line.strip() == "---":
        if not in_frontmatter:
            in_frontmatter = True       # opening fence
            continue
        else:
            break                        # closing fence — stop
        continue

    if in_frontmatter:
        # Each line should be "key: value"
        if ":" in line:
            key, _, value = line.partition(":")
            key = key.strip()
            value = value.strip()
            properties[key] = value

print("\n--- Parsed properties ---")
for k, v in properties.items():
    print(f"{k!r:20s} -> {v!r}")


# %%







## READ AUTHORS

note_path = os.path.join(NOTES_FOLDER, "A. G. Howard.md")

with open(note_path, "r", encoding="utf-8") as file:
    content = file.read()

print(content)

# %%
