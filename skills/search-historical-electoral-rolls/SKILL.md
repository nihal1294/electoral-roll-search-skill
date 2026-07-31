---
name: search-historical-electoral-rolls
description: Run privacy-first local searches of historical electoral-roll or voter-list PDFs using multilingual OCR, name aliases, approximate ages, typed relatives, household clues, fuzzy retrieval, and scan-level verification. Use when Codex is asked to find a person or family in ECI SIR or other official historical voter rolls; download or inventory a bounded official PDF corpus; investigate OCR, spelling, or transliteration errors; build a temporary searchable index; produce source-linked evidence; or remove sensitive working data after a verified export.
---

# Search Historical Electoral Rolls

## Operating contract

Treat the untouched scan as authoritative. Treat OCR, parsing, ranking, and transliteration as fallible aids.

- Keep the workflow local and deterministic. Do not call an LLM API or upload PDFs, queries, OCR, or candidates to a remote AI service.
- Never edit, optimize, annotate, or overwrite a source PDF.
- Search only a bounded official corpus for legitimate self, family, or authorized historical research. Decline bulk people discovery, reverse-address lookup, or an unbounded name-only search.
- Use public official sources and ordinary access paths. Honor rate limits and access controls; never bypass a CAPTCHA or authentication boundary.
- Keep candidates distinct from confirmed identities. Require scan review before confirmation.
- Keep private case data outside source-control and public-site folders.

## Load the bundled guidance

- Read [references/case-model.md](references/case-model.md) before normalizing an intake or creating a case file.
- Read [references/retrieval-and-evidence.md](references/retrieval-and-evidence.md) before indexing, matching, ranking, or rendering evidence.
- Read [references/privacy-and-publication.md](references/privacy-and-publication.md) before downloading, exporting, deleting, or publishing anything.
- Copy [assets/search-request-template.md](assets/search-request-template.md) when the user needs a reusable prompt.
- Use `scripts/prepare_case.py` to initialize or validate a private case file without printing names.

## Run the workflow

### 1. Establish a bounded case

Capture the roll authority, year, geography, source page or manifest, languages, search targets, clue-only relatives, aliases, approximate ages, identifiers, address clues, desired evidence, and retention policy.

Distinguish `search_target` people from `clue_only_person` people. Do not silently turn every relative into a separate search target.

Derive age at the roll year from birth year when needed. Preserve the user-supplied value and record the derivation. Default to a review tolerance of plus or minus five years only when the user has not specified one.

Require at least one meaningful scope boundary such as a part, polling station, locality, constituency, explicit URL list, or local PDF set. If the request remains unbounded, ask for the smallest missing boundary before acquisition.

Create a case-scoped working directory with owner-only permissions. Reuse a tested local implementation when one is present; do not replace an established pipeline with ad hoc scripts.

### 2. Plan and acquire the corpus

Inspect the official parent page or supplied manifest and determine the expected document denominator. Resolve historical geography rather than assuming present-day names or constituency boundaries.

Build an explicit acquisition plan containing every expected file, official URL, part identifier, and local destination. For a large plan, report the expected count and approximate storage before downloading.

Download on demand into the private case workspace. Use partial filenames, bounded concurrency, retries with backoff, PDF-magic and parser validation, atomic promotion, SHA-256 hashes, and a resumable manifest. Never write into a completed PDF.

Record missing, blocked, duplicate, drifted, or malformed files. Incomplete acquisition must remain visible in every later conclusion.

### 3. Inventory and index

Inventory physical page objects as well as the normal page tree when malformed archival PDFs may contain detached scans. Record active, detached, duplicate, quarantined, blank, and repaired provenance without deleting source objects.

Prefer a good native text layer. Otherwise render a temporary page image and run local OCR with the source language plus English when appropriate. Preserve separately:

- raw OCR and geometry;
- Unicode-normalized text;
- user-supplied aliases;
- generated transliterations or script variants;
- source URL, PDF hash, part, page, and object locator;
- OCR engine, model, settings, and version fingerprints.

Use a temporary SQLite/FTS index or an equivalently inspectable local store. Do not keep a permanent voter index.

### 4. Retrieve candidates

Search exact identifiers first, then exact aliases, normalized tokens, FTS or n-grams, bounded fuzzy variants, and finally raw OCR fallback. Search elector-name and relative-name fields separately where layout parsing is qualified.

Use typed relationship clues, age bands, sex when supplied, locality, house number, polling part, household co-occurrence, and adjacent serial rows. A sibling may be a household clue even when the printed roll exposes only father, mother, or spouse fields.

Preserve hard conflicts such as a different printed parent or impossible age. Do not let several weak agreements erase a hard conflict. Do not use a silent candidate cap; partition large queues while retaining full coverage counts.

### 5. Review against the scan

Present candidates in an explainable order. For each one, show the source crop or page beside the extracted fields, agreements, conflicts, retrieval method, and scope status.

Let the user confirm, reject, or leave each candidate unresolved. Never infer kinship merely from co-residence, adjacency, a shared surname, or a common relative name.

Say `not found in the searched scope` only when the measured corpus is complete and all required retrieval passes finished. Otherwise say `not found in the available subset` and enumerate the gaps.

### 6. Export evidence

Create a private offline HTML evidence pack containing only user-selected records. Include the untouched source locator, official URL, PDF filename, part, physical and printed page when available, row or serial, SHA-256, raw crop, interpreted fields, reasoning, decision, search receipt, and coverage report.

Create a separate redacted share copy only when requested. Do not publish a private evidence pack, electoral identifiers, source crops, query names, or case screenshots.

### 7. Verify and clean up

Verify the exported manifest, hashes, links, and offline rendering before cleanup. Then remove only app-created downloads, OCR, index, crops, logs, and temporary work covered by the retention policy. Never delete a user-supplied original.

Write a non-sensitive cleanup receipt containing timestamps, artifact categories, counts, and success or failure—never names, OCR text, addresses, or identifiers. If cleanup is interrupted, report `cleanup required` and resume safely.
