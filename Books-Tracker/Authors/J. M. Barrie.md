---
icon: author
dob: 1890-05-09
dod: 1937-06-19
pob: Scotland
country: UK
note_id: 20261214-200721
aliases:
  - James Matthew Barrie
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

