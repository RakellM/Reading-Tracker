---
icon: author
dob: 1832-01-27
dod: 1898-01-14
pob: Daresbury
country: UK
note_id: 20261214-202205
aliases:
  - Charles Lutwidge Dodgson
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

