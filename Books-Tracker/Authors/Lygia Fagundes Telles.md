---
icon: author
dob: 1918-04-19
dod: 2022-04-03
pob: São Paulo
country: Brazil
note_id: "20261214-202415"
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

