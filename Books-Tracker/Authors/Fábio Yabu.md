---
icon: author
dob: 1979-09-01
dod:
pob: Santos, São Paulo
country: Brazil
note_id: 20261213-202952
aliases: Abu Fobiya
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

