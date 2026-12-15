---
icon: author
dob: 1899-08-09
dod: 1996-04-23
pob: Mayborough
country: Australia
note_id: 20261214-203455
aliases:
  - Pamela Lyndon Travers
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

