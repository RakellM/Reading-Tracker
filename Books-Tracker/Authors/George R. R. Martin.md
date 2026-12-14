---
icon: author
dob: 1948-09-20
dod:
pob: New Jersey
country: USA
note_id: 20261213-203457
aliases:
  - George Raymond Richard Martin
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

