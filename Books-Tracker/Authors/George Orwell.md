---
icon: author
dob: 1903-06-25
dod: 1950-01-21
pob: Motihari
country: India
note_id: 20261225-180046
aliases:
  - Eric Arthur Blair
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

