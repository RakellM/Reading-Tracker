---
icon: author
dob: 1930-06-03
dod: 1999-09-25
pob: New York
country: USA
note_id: 20261214-202753
aliases:
  - Marion Eleanor Zimmer Bradley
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

