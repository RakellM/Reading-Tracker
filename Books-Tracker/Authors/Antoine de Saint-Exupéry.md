---
icon: author
dob: 1900-06-29
dod: 1944-07-31
pob: Lyon
country: France
note_id: 20261213-200750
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

