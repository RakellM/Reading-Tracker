---
icon: author
dob: 1970-05-26
dod:
pob: Tokyo
country: Japan
note_id: 20261214-203421
aliases:
  - Nobuhiro Nishiwaki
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

