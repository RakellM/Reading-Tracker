---
icon: author
dob:
dod:
pob:
country:
note_id: "{{date:YYYYMMDD}}-{{time:HHmmss}}"
aliases:
pen_name: false
multiple_authors: false
---
<% await tp.file.move("/Authors/" + tp.file.title ) %>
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

