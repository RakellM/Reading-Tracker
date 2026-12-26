---
icon: author
dob: 1812-02-07
dod: 1870-06-09
pob: Portsmouth
country: UK
note_id: 20261225-191416
aliases:
  - Charles John Huffam Dickens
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

