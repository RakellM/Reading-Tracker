---
icon: author
dob: 1786-01-01
dod: 1859-01-01
pob:
country: Germany
note_id: 20261214-200232
aliases:
  - Jacob Grimm
  - Wilhelm Grimm
pen_name: true
multiple_authors: true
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

