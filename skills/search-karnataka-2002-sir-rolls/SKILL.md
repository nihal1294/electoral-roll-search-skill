---
name: search-karnataka-2002-sir-rolls
description: Run local, source-verifiable family searches over the Chief Electoral Officer Karnataka 2002 SIR electoral-roll PDFs using Kannada and English OCR, name aliases, approximate ages, typed relatives, household clues, and scan review. Use only for the Karnataka 2002 roll family served from ceo.karnataka.gov.in with A### plus four-digit-part PDF names. Uttarahalli A089 is the only end-to-end validated corpus and sole certification candidate; every other Karnataka constituency must first qualify its source and layout and may support only limited raw review. Do not use this skill for another state, year, SIR revision, or generic voter-list source.
---

# Search Karnataka 2002 SIR Rolls

## Enforce the support boundary

Treat this as a Karnataka 2002 workflow, not a generic electoral-roll workflow.

- Treat Bengaluru Urban, Uttarahalli `A089`, parts `0001` through `1104`, as the only certification candidate—and only when the official source identity, denominator, page inventory, layout qualification, and processing audit match the tested corpus.
- Treat another Karnataka 2002 AC as `needs_layout_qualification`. Promote it only to the capabilities demonstrated by its own scans. Fall back to raw Kannada/English review when the layout is unknown or inconsistent.
- Treat the narrow Surathkal `A144`, part `0049`, check as source-path evidence only, not as full-corpus certification.
- Refuse or clearly mark outside scope any other state, year, revision, authority, or filename/layout family. Do not imply that the same heuristics will work flawlessly.

Keep the untouched scan authoritative. Treat OCR, parsing, transliteration, retrieval, and ranking as fallible aids. Keep candidates separate from user-confirmed identities.

## Load the bundled guidance

- Read [references/karnataka-source-conventions.md](references/karnataka-source-conventions.md) before constructing URLs, choosing parts, or downloading.
- Read [references/case-model.md](references/case-model.md) before normalizing user input or creating a case file.
- Read [references/retrieval-and-evidence.md](references/retrieval-and-evidence.md) before OCR, indexing, matching, or evidence rendering.
- Read [references/privacy-and-publication.md](references/privacy-and-publication.md) before acquisition, export, cleanup, or publication.
- Copy [assets/karnataka-2002-search-request-template.md](assets/karnataka-2002-search-request-template.md) when the user needs a fill-in prompt.
- Use `scripts/prepare_case.py` to initialize or validate a private Karnataka 2002 case without printing names.

## Run the workflow

### 1. Normalize the Karnataka scope

Capture the official district label exactly as the 2002 CEO page prints it, the AC name, integer AC number, `A###` code, official `total_parts`, requested parts or ranges, polling-station/locality clues, and either official PDF URLs or user-owned local PDFs.

Use the official parent page:

`https://ceo.karnataka.gov.in/voter_list.html`

Do not substitute modern district or constituency names. Do not infer `total_parts` from a number printed inside a PDF. Re-read the current parent-page entry before every new acquisition plan.

### 2. Capture useful search clues

Represent every person as either `search_target` or `clue_only_person`. Do not silently search every relative as a separate target.

For each target, capture English/Latin spellings, Kannada spellings, initials, reordered names, former or married names, known OCR spellings, birth year or age in 2002, tolerance, sex when useful, EPIC, serial, house number, locality, and typed relatives. Require an independently supplied clue for an AC-wide name search.

Derive `age_at_roll = 2002 - birth_year` when needed, preserve the birth year, and mark the age as derived. Use plus or minus five years only as a default review band.

### 3. Build and confirm the PDF plan

Construct filenames as `{AC_CODE}{PART_4_DIGITS}.pdf`, for example `A0890001.pdf`. Construct directories from the exact uppercase district label and integer AC number. Verify the first and last requested URLs before bulk acquisition.

Build an explicit manifest containing every expected part, filename, URL, local destination, status, byte count, SHA-256, page count, and error. Show the document count and estimated storage to the user before a large download.

Download only official CEO Karnataka PDFs or ingest user-owned local copies. Use `.part` files, bounded workers, retries, PDF-magic and parser checks, atomic promotion, and resumable manifests. Try uppercase `.PDF` only as a recorded fallback. Never edit a completed source PDF and never automate the website CAPTCHA.

### 4. Inventory and OCR the scans

Inventory the normal page tree and physical PDF objects because the tested A089 corpus contains detached and duplicate scan objects. Retain provenance for active, detached, duplicate, stale, blank, quarantined, and repaired pages.

Use a qualified native text layer when available; otherwise OCR locally with Kannada and English models (`kan` and `eng`). Preserve raw OCR, geometry, normalized text, deterministic transliterations, source URL, PDF hash, part, page/object locator, and tool/model fingerprints separately.

Use a temporary SQLite/FTS index or an equally inspectable local store. Do not maintain a permanent voter index.

### 5. Retrieve and review

Search exact identifiers, exact Kannada and English aliases, normalized forms, FTS or n-grams, bounded fuzzy variants, and raw OCR fallback. Search elector and printed-relative fields separately only after layout qualification. Use ages, typed relatives, house/locality, same-house groups, and adjacent serial rows as explainable clues.

Preserve hard conflicts such as a clearly different parent, incompatible age, or wrong locality. Do not infer kinship from adjacency, surname, or co-residence. Do not use a silent candidate cap.

Require source-scan review before confirmation. For non-A089 cases, never issue a definitive negative unless that exact corpus has independently earned equivalent certification; ordinarily report `not found in the available Karnataka 2002 subset` with coverage gaps.

### 6. Export and clean up

Create a private offline HTML evidence pack containing only user-selected rows. Include the official URL, untouched filename, district, AC, part, physical/printed page, row or serial, source crop, raw OCR, interpreted fields, agreements, conflicts, SHA-256, support label, and job coverage.

Verify the export before deleting app-created PDFs, OCR, indexes, crops, logs, and temporary work covered by policy. Never delete user-supplied originals. Write a cleanup receipt without names, OCR, addresses, or identifiers.
