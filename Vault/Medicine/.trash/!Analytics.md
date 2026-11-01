---
Authors:
Month: " "
Year:
Publisher:
Event:
Location: " "
Type:
Status:
Group: ""
DOI:
PMID:
PMCID: " "
Volume:
Issue Number:
Pages:
Created:
Date Created: 2025-03-31
tags:
  - Research
Project:
sticker: lucide//trending-up
---
Total Published:
`$= dv.pages().where(page => (page.Status == "Accepted" | page.Status == "Published")).length`

Manuscripts Accepted:
`$= dv.pages().where(page => page.Type == "Manuscript" && (page.Status == "Accepted" | page.Status == "Published")).length`

Abstracts:
`$= dv.pages().where(page => page.Type == "Abstract" && (page.Status == "Accepted" | page.Status == "Published")).length`
+2 Published

Oral Presentations:
`$= dv.pages().where(page => page.Type == "Presentation" && (page.Status == "Accepted" || page.Status == "Published")).length`
+5 Published

Published Conference
`$= dv.pages().where(page => page.Type == "Published Conference" && (page.Status == "Accepted" || page.Status == "Published")).length`


