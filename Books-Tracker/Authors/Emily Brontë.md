---
icon: author
dob: 1818-07-30
dod: 1848-12-19
pob: Yorkshire
country: UK
note_id: 20261213-202831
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

