---
icon: author
dob: 1920-01-02
dod: 1992-04-06
pob: Petrovichi
country: Russia
note_id: 20261214-200336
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

