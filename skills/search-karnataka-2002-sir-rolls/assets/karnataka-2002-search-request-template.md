# Karnataka 2002 SIR roll search request

Use `$search-karnataka-2002-sir-rolls` for this request. This is a Karnataka 2002-only workflow. Do not claim support for another state/year, do not use an LLM API for OCR or matching, do not modify source PDFs, and do not publish private evidence.

## Official source and historical geography

- Parent page: `https://ceo.karnataka.gov.in/voter_list.html`
- Official district label exactly as shown: [for example `BANGALORE URBAN`]
- District URL segment, if already known: [for example `BANGALORE%20URBAN`]
- AC name: [historical 2002 name]
- AC integer number: [for example `89`]
- AC code: [for example `A089`]
- Official `total_parts` from the parent page: [count]
- Scope mode: [selected parts / full AC]
- Requested parts or ranges: [for example `1-12`, `49`, or `1-1104`]
- Polling-station names, locality, ward, street, or house clues: [values]

The expected PDF form is:

`https://ceo.karnataka.gov.in/uploads/{DISTRICT_URL_SEGMENT}/AC%20{AC_NUMBER}/{AC_CODE}{PART_4_DIGITS}.pdf`

- First expected PDF URL: [URL]
- Last expected PDF URL: [URL]
- User-owned local PDFs instead of download, if any: [private paths]

Before bulk download, verify the parent-page AC entry, `total_parts`, first PDF, last PDF, expected storage, and worker count. Do not automate the website CAPTCHA.

## Search targets

For each person, provide:

- Private ID: [target-1]
- Role: [search_target / clue_only_person]
- Primary English/Latin name: [name]
- English aliases, reordered names, initials, former/married names, known OCR spellings: [aliases]
- Kannada spellings from the user or a trusted source: [aliases]
- Birth year or age in 2002: [value]
- Age tolerance: [for example plus or minus 5]
- Sex, only if useful and known: [value]
- EPIC, serial, house number, exact part, or polling station: [values]
- Typed relatives: [relationship, name/aliases, direction, and provenance]
- Other locality or household clues: [values]

For an AC-wide name search, include at least one independent clue such as age, a relative, EPIC, house, locality, polling station, or exact part.

## Review and output

- Show uncertain candidates: [yes/no]
- Private offline HTML evidence pack: [yes/no]
- Separate redacted share copy: [yes/no]
- Include selected source crops: [yes/no]
- Include cited source PDFs: [yes/no]

For every candidate, show the official URL, untouched PDF filename, district, AC, part, page/object, printed row/serial, SHA-256, Kannada/English OCR, agreements, conflicts, support label, and corpus coverage. Let me confirm or reject the result against the scan.

## Retention

- Delete app-downloaded PDFs after verified export: [yes/no]
- Delete OCR/index/work files after verified export: [yes/no]
- Preserve all user-supplied original PDFs: [yes]
- Inactivity expiry: [hours]

If nothing is verified, distinguish `not found in the available subset` from the much narrower certified, fully covered A089 outcome. List every missing or unsupported source.
