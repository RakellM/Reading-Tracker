# My Reading Tracker Project

Extract my reading information from Skoob portal and then create a personal tracker using GSheets and GForms, with a possible integration with Obsidian.

## Project Structure

```text
Reading-Tracker/
├── data/
│   ├── skoob_page_1.csv
│   ├── skoob_page_2.csv
│   └── ... (other CSVs)
├── scripts/ 
|   ├── o1_create_author_list.py
|   ├── o2_pupulate_books_properties.py
|   ├── copy_covers.py
|   ├── create_notes.py   # create multiple notes based on a txt file
|   ├── extract_skoob.py  # currently not working
│   └── merge_skoob.py    # not in use
├── Books-Tracker/        # obsidian-vault
├── README.md
└── .gitignore
```

## 

