---
icon: author
dob: 1964-05-26
dod:
pob: Dublin
country: Ireland
note_id: 20261213-202029
aliases:
  - Caitlín Rebekah Kiernan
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

