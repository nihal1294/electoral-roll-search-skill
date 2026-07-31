# Karnataka 2002 SIR Roll Search skill

> [!IMPORTANT]
> This is **not a generic electoral-roll search skill**. It documents the local workflow developed and tested for the Chief Electoral Officer Karnataka **2002** SIR roll family in Kannada and English. It makes no claim that the same workflow works flawlessly for another state, year, revision, website, or PDF layout.

This repository packages a Codex skill and fill-in request template for bounded family research in Karnataka's scanned 2002 electoral rolls. Codex coordinates the workflow locally; PDF validation, Kannada/English OCR, normalization, indexing, fuzzy retrieval, hashes, and evidence generation remain deterministic and inspectable. No LLM API is required for matching.

The repository contains instructions and intake helpers—not the complete OCR/search application and not any voter data.

## Honest support matrix

| Source scope | Status and permitted claim |
| --- | --- |
| Karnataka 2002, `BANGALORE URBAN`, Uttarahalli `A089`, official parts `0001`–`1104` | Only end-to-end certification candidate. Certification still requires the exact official source identity, 1,104-part denominator, qualified layout, complete page/OCR coverage, and passing audit. |
| Karnataka 2002, Surathkal `A144`, part `0049` | Narrow PDF/source-path check only; not full-AC certification. |
| Another Karnataka 2002 AC | Experimental until its own source and layout qualify. It may support validated structured fields or only limited raw OCR review. No statewide or definitive-negative claim. |
| Other years, states, SIR revisions, authorities, or unrelated voter PDFs | Unsupported by this skill. |

The current wording is intentionally conservative. Similar URL names or visually similar pages do not prove equivalent extraction quality.

## Official source

Parent page: [CEO Karnataka — Electoral Rolls 2002](https://ceo.karnataka.gov.in/voter_list.html)

The page asks for:

1. District
2. AC Name / Number
3. Part Number
4. Name / EPIC / Relative Name for its built-in search
5. A CAPTCHA for the built-in search

This workflow does **not** automate or bypass that CAPTCHA. It builds a bounded plan for the official scanned-PDF fallback URLs.

As verified on 31 July 2026, the official page lists the tested corpus as:

- District: `BANGALORE URBAN`
- AC: `Uttarahalli (A089)`
- Total parts: `1104`

Always check the live parent-page entry again before starting a new download.

## Karnataka PDF URL anatomy

The tested URL structure is:

```text
https://ceo.karnataka.gov.in/uploads/{DISTRICT_URL_SEGMENT}/AC%20{AC_NUMBER}/{AC_CODE}{PART_4_DIGITS}.pdf
```

A089 part 1 is:

```text
https://ceo.karnataka.gov.in/uploads/BANGALORE%20URBAN/AC%2089/A0890001.pdf
```

For the tested full-AC scope, the bounds are:

```text
first: https://ceo.karnataka.gov.in/uploads/BANGALORE%20URBAN/AC%2089/A0890001.pdf
last:  https://ceo.karnataka.gov.in/uploads/BANGALORE%20URBAN/AC%2089/A0891104.pdf
```

Both endpoints were rechecked as PDFs on 31 July 2026. The completed source run contained 1,104 PDFs totalling 7,724,135,112 bytes (about 7.72 GB decimal). Treat that as a historical measurement, not a future download guarantee, and reserve additional space for rendered pages, OCR, SQLite indexes, and temporary files.

Field mapping:

| Input | A089 example | Rule |
| --- | --- | --- |
| Official district label | `BANGALORE URBAN` | Use the exact historical label from the CEO page, not a modern renamed district. |
| District URL segment | `BANGALORE%20URBAN` | Percent-encode the official uppercase label. |
| AC integer number | `89` | Folder is `AC%2089`; do not use `A089` in the folder. |
| AC code | `A089` | `A` plus a three-digit number. |
| Part | `1` | Filename pads it to `0001`. |
| PDF filename | `A0890001.pdf` | `{AC_CODE}{part:04d}.pdf`. |

The downloader may try uppercase `.PDF` only if lowercase `.pdf` fails, and must record the URL that succeeded.

## What you must provide

### Required source scope

- Official district label exactly as shown on the CEO page.
- Historical AC name, integer AC number, and `A###` code.
- Official `total_parts` value from the parent page.
- `selected_parts` or `full_ac` mode.
- Explicit part numbers/ranges. For full AC, enumerate `1-total_parts`.
- First and last expected PDF URL, checked manually.
- Whether to download official PDFs or use user-owned local copies.
- Private working directory, expected storage budget, and safe worker count.

Do not confuse a voter count printed inside a PDF with the official part denominator.

The acquisition layer should receive values equivalent to:

| Input | Meaning |
| --- | --- |
| `district_label` | Exact CEO page label, for example `BANGALORE URBAN`. |
| `ac_number` | Integer folder number, for example `89`. |
| `ac_code` | Matching filename prefix, for example `A089`. |
| `parts` | Explicit positive parts/ranges, for example `1-1104`. |
| `output_dir` | Private case directory for app-created PDFs. |
| `manifest` | Private resumable TSV/JSON manifest path. |
| `workers` | Bounded parallel download count chosen for the machine and source. |
| `retries` | Bounded retry count with backoff. |

For each planned part, record district, AC number/code, part, filename, source URL, status, bytes, SHA-256, page count, timestamps, and error.

### Local processing prerequisites

The proven workflow expects local equivalents of:

- an HTTPS client such as `curl`;
- a PDF parser for magic/readability/page-count validation;
- Poppler tools such as `pdfinfo` and `pdftoppm`;
- Tesseract 5 with Kannada `kan` and English `eng` language data;
- SQLite with FTS5 for the temporary search index;
- enough private local disk for sources, rendered pages, OCR geometry, indexes, and export staging.

Tool versions and model hashes should be recorded in the case audit. Availability of these tools does not by itself qualify a new AC layout.

### Required search target data

For each person, provide as much of this as is known:

- whether the person is a `search_target` or only a `clue_only_person`;
- primary English/Latin name;
- English aliases, initials, reordered names, former/married names, and known OCR spellings;
- Kannada spellings supplied by the user or another trusted source;
- birth year or approximate age in 2002, with tolerance;
- sex as an optional clue;
- EPIC, serial, house number, exact part, polling station, locality, ward, street, or address;
- typed relatives—father, mother, spouse, sibling, or another relative—with their English/Kannada aliases and the source of that relationship.

An AC-wide name search needs at least one independent clue such as age, relative, EPIC, house, locality, polling station, or exact part. A common name alone is not enough.

## Copy-paste request

The complete fill-in prompt is [karnataka-2002-search-request-template.md](skills/search-karnataka-2002-sir-rolls/assets/karnataka-2002-search-request-template.md).

A short example:

```text
Use $search-karnataka-2002-sir-rolls.

Source: https://ceo.karnataka.gov.in/voter_list.html
Roll: Karnataka 2002
District label: BANGALORE URBAN
AC: Uttarahalli, number 89, code A089
Official total_parts: 1104
Scope: parts 1-1104
Languages: Kannada and English

Target A:
- English name and aliases: [...]
- Kannada spellings: [...]
- Birth year or age in 2002: [...], tolerance: ±5
- Typed relatives and aliases: [...]
- EPIC/house/locality/polling-station clues: [...]

Keep all PDFs, OCR, and search data local. Verify candidates against the untouched scan, produce a private offline HTML evidence pack with exact PDF/page/hash provenance, then delete app-created downloads and indexes after the export is verified. Preserve user-supplied originals.
```

## Skill contents

- [SKILL.md](skills/search-karnataka-2002-sir-rolls/SKILL.md) — the Karnataka 2002 operating procedure.
- [Karnataka source conventions](skills/search-karnataka-2002-sir-rolls/references/karnataka-source-conventions.md) — exact URL and support rules.
- [Fill-in request](skills/search-karnataka-2002-sir-rolls/assets/karnataka-2002-search-request-template.md) — complete intake prompt.
- [Private case template](skills/search-karnataka-2002-sir-rolls/assets/case-template.json) — schema-version-2 JSON shape.
- `prepare_case.py` — initializes an owner-only case file and validates Karnataka scope without printing names.
- [Synthetic A089-format example](examples/synthetic-case.json) — contains fictional targets only.

## Initialize and validate a private case

Keep the filled case outside this repository:

```sh
python3 skills/search-karnataka-2002-sir-rolls/scripts/prepare_case.py init /private/path/case.json
python3 skills/search-karnataka-2002-sir-rolls/scripts/prepare_case.py validate /private/path/case.json
```

The helper creates a new parent directory with mode `0700` and the case file with mode `0600`. It refuses unsupported jurisdiction/year values, mismatched AC number/code, missing denominators, invalid part ranges, non-CEO source URLs, and unsafe full-AC coverage declarations.

## Result language

- `candidate`: retrieved by deterministic search; not yet confirmed.
- `confirmed_for_target`: reviewed against the source scan by the user.
- `not found in the available subset`: normal wording for incomplete jobs and non-certified ACs.
- `not found in the searched records`: available only when the exact A089 certification and complete audited coverage requirements pass.

Absence from this roll does not prove residence, eligibility, kinship, or life status.

## Privacy boundary

This repository contains no voter PDFs, OCR corpus, electoral identifiers, real targets, source crops, or evidence exports. Keep private cases out of Git and public hosting. A public demo must use wholly synthetic people and must not receive user PDFs or queries.

## License

Licensed under the [Apache License 2.0](LICENSE).
