---
icon: author
dob: 1890-09-15
dod: 1976-01-12
pob: Torquay
country: UK
note_id: 20261213-200458
aliases:
  - Mary Westmacott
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

