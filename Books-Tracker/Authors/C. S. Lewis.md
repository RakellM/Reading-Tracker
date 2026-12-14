---
icon: author
dob: 1898-11-29
dod: 1963-11-22
pob: Belfast
country: UK
note_id: 20261213-201917
aliases:
  - Clive Staples Lewis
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

