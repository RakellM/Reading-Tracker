---
icon: author
dob: 1958-09-04
dod: 2025-03-08
pob: Florida
country: USA
note_id: 20261214-201902
aliases: Lisa Jane Smith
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

