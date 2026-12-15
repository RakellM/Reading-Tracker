---
icon: author
dob: 1961-07-24
dod:
pob: Louisiana
country: USA
note_id: 20261214-201118
aliases:
  - Cate Tiernan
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

