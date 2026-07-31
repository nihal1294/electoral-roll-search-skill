# Retrieval and evidence rules

## Retrieval ladder

Run independent retrieval passes and retain method provenance:

1. exact EPIC, serial, house, or other identifier;
2. exact source-script and Latin aliases;
3. Unicode-normalized and punctuation-compacted aliases;
4. token, prefix, FTS5, trigram, or character n-gram retrieval;
5. bounded edit-distance search over plausible name tokens;
6. raw OCR line fallback for rows that could not be structured;
7. household and adjacent-row expansion from strong anchors.

Search the elector field and each relative field separately. Search raw lines too, because layout parsing can fail even when OCR retains enough text.

Keep retrieval exhaustive within the declared corpus. If memory requires batching, union every batch before ranking and report total candidate counts before any display limit.

## Multilingual handling

Use source language OCR together with English only when both are present or useful. Preserve OCR outputs rather than forcing one language into the other.

Apply Unicode normalization, whitespace and punctuation normalization, conservative script-aware tokenization, and deterministic transliteration as separate indexed representations. Score source-script agreements independently from transliteration agreements.

Expect initials to move before or after a name, joined or split tokens, dropped diacritics, visually similar glyphs, and locally conventional romanizations. Bound fuzzy distance by token length and never fuzzy-match one-letter initials as ordinary names.

## Structured reconstruction

Parse fields only after qualifying the layout. Typical fields are elector serial, house number, elector name, relationship label, relative name, sex, age, and electoral identifier.

Retain row geometry and the original OCR line. If field boundaries are uncertain, downgrade to raw-text mode instead of inventing structure.

Classify duplicate, stale, detached, blank, and repaired pages while retaining a physical-page ledger. Repairs produce new OCR artifacts and provenance; they never alter the source PDF.

## Evidence features

Rank with explainable evidence, not an opaque identity probability. Useful agreements include:

- rare exact name or source-script alias;
- exact typed relative in the correct field;
- coherent age band;
- exact house, locality, part, serial, or identifier;
- multiple supplied people in the same printed household;
- a matching adjacent-row family cluster.

Useful hard conflicts include:

- a different clearly printed parent or spouse;
- age outside even the widened review band;
- incompatible sex when the user supplied it confidently;
- a different house or locality where an exact location was required;
- stale or duplicate page provenance.

Do not convert a shared house, adjacent serial, shared surname, or common relative into a kinship claim. Label each fact by its source: user assertion, printed roll, OCR interpretation, or analyst inference.

## Candidate states

Use exactly these human-review states:

- `unreviewed`;
- `confirmed_for_target`;
- `rejected_for_target`;
- `unresolved`.

A decision applies to one target. The same source row can be confirmed for one target and rejected for another.

## Evidence-card minimum

Every displayed candidate should include:

- target ID and review state;
- source crop or full-page link;
- raw source-script OCR and Latin OCR when available;
- checked elector and relative fields;
- age, sex, house, part, serial, and identifier when printed;
- agreements, conflicts, and retrieval methods;
- official source URL and untouched local PDF link;
- PDF filename, source part, physical page/object, printed page, and row locator;
- source SHA-256 and processing fingerprint;
- corpus coverage and unresolved gaps.

## Outcome wording

- Use `confirmed` only after scan review.
- Use `candidate` for machine-retrieved leads.
- Use `not found in the searched scope` only with complete acquisition, page inventory, OCR/index coverage, and completed search passes.
- Use `not found in the available subset` when any required source or processing step is missing.
- Never claim that absence from one historical roll proves a person was not resident, eligible, related, or alive.
