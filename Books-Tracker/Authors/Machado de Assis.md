---
icon: author
dob: 1839-06-21
dod: 1908-09-29
pob: Rio de Janeiro
country: Brazil
note_id: 20261214-202451
aliases:
  - Joaquim Maria Machado de Assis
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

