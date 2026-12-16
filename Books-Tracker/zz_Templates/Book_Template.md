---
icon: book
cover:
author:
published:
tags:
rating:
pages:
lists:
comment:
series:
series_nbr:
ISBN:
aliases:
est_time:
note_id: "{{date:YYYYMMDD}}-{{time:HHmmss}}"
language:
finished:
status:
dt_start:
dt_end:
publisher:
---
<% await tp.file.move("/Books/" + tp.file.title ) %>
# {{title}}

## Reading Journey
```dataviewjs
await dv.view("zz_Scripts/reading-journey");
```


