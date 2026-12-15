---
icon: author
dob: 1892-01-03
dod: 1973-09-02
pob: Bloemfontein
country: South Africa
note_id: 20261214-200806
aliases:
  - John Ronald Reuel Tolkien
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

