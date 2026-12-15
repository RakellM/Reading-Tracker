---
icon: author
dob: 1975-11-25
dod:
pob:
country: USA
note_id: 20261214-200419
aliases:
  - Jessica Redmerski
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

