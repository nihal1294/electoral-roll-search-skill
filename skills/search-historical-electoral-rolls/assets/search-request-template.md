# Historical electoral-roll search request

Use `$search-historical-electoral-rolls` to run a bounded, local, source-verifiable search. Do not use an LLM API for OCR or matching, do not modify source PDFs, and do not publish private evidence.

## Goal and authority

- Purpose: [self / family / authorized historical research]
- What I want to establish: [brief description]
- Electoral authority or parent website: [official URL]
- Roll/revision year: [year]

## Historical geography and corpus

- Country: [country]
- State/province: [historical name]
- District: [historical name]
- Constituency name and code: [name/code]
- Polling station or part numbers, if known: [values]
- Locality, ward, village, street, or house clues: [values]
- Official URL pattern, manifest, or local PDF paths: [values]
- Expected number of PDFs/parts, if known: [count]
- Languages/scripts expected in the roll: [for example Kannada and English]

## Search targets

For each person, provide:

- Private ID: [target-1]
- Search this person, or use only as a clue: [search_target / clue_only_person]
- Primary name exactly as known: [name]
- Latin aliases, reordered names, initials, former/married names: [aliases]
- Source-script spellings: [aliases]
- Birth year or age in the roll year: [value]
- Age tolerance: [for example plus or minus 5 years]
- Sex, only if useful and known: [value]
- EPIC, serial, house number, or other exact identifiers: [values]
- Typed relatives: [relationship, name, aliases, and whether this is user-supplied or printed elsewhere]
- Other locality or household clues: [values]

## Review and output

- Show candidates even when uncertain: [yes/no]
- Private offline HTML evidence pack: [yes/no]
- Redacted share copy: [yes/no]
- Include selected source crops: [yes/no]
- Include cited source PDFs in the export: [yes/no]

For every candidate, cite the official URL, untouched PDF filename, part, page/object, printed serial or row, source SHA-256, agreements, conflicts, and corpus coverage. Let me confirm or reject candidates after viewing the raw scan.

## Retention

- Delete app-downloaded PDFs after verified export: [yes/no]
- Delete OCR/index/work files after verified export: [yes/no]
- Preserve all user-supplied original PDFs: [yes]
- Inactivity expiry: [hours]

If nothing is verified, report that clearly and distinguish a complete searched scope from missing or failed source material.
