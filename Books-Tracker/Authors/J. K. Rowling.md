---
icon: author
dob: 1965-07-31
dod:
pob: Yate
country: UK
note_id: 20261214-200504
aliases:
  - Joanne Rowling
pen_name: true
multiple_authors: false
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

