---
icon: author
dob:
dod:
pob:
country: USA
note_id: 20261214-204057
aliases:
  - Sorcha Black
  - Justice Serai
pen_name: true
multiple_authors: true
---

# List
```dataview
TABLE WITHOUT ID
  file.link AS "Book",
  series AS "Series",
  series_nbr AS "#",
  rating AS "Rating",
  status AS "Status",
  published AS "Published"
WHERE contains(author, this.file.link)
SORT series ASC, series_nbr ASC, published ASC
```

---

