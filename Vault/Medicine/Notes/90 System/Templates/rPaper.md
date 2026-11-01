<%*
const regions = ["hand","craniofacial","head-neck","breast","trunk","lower-extremity","skin","aesthetic","general"];
let name = tp.file.title.startsWith("Untitled") ? await tp.system.prompt("FirstAuthor Year Short Title (e.g. Graham 2008 CTS-6)") : tp.file.title.replace(/\s*\(Paper\)$/, "");
const region = await tp.system.suggester(regions, regions);
await tp.file.move("Notes/20 Research/Papers/" + name + " (Paper)");
-%>
---
type: paper
region: <% region %>
status: draft
created: <% tp.file.creation_date("YYYY-MM-DD") %>
updated: <% tp.date.now("YYYY-MM-DD") %>
authors: []
year:
journal:
doi:
pmid:
topic: []
tags: []
---
## Citation

## Question

## Design

## Findings

## Limitations

## Takeaway

## Related
