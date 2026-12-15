---
icon: author
dob: 1955-05-11
dod:
pob: Grande Prairie, Alberta
country: Canada
note_id: 20261214-204813
aliases:
  - William Paul Young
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

