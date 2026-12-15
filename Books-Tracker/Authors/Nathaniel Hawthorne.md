---
icon: author
dob: 1804-07-04
dod: 1864-05-19
pob: Salem, Massachusetts
country: USA
note_id: 20261214-203235
aliases:
pen_name: false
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

