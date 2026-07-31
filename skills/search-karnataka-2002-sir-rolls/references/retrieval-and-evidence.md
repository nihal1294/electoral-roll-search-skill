# Karnataka 2002 retrieval and evidence rules

## Qualification before structure

Classify each observed PDF/layout family before parsing rows:

- `certification_candidate`: only the exact A089 source family and denominator, subject to all qualification and coverage gates;
- `validated_layout`: the observed Karnataka 2002 layout supports the demonstrated structured fields, but not a definitive no-match;
- `limited_raw_review`: Kannada/English page OCR is searchable, but structured elector, relative, and household claims are unavailable;
- `unsupported`: the source cannot be processed safely.

Unknown or failing layouts must fall back to limited or unsupported mode. Never inherit A089 capabilities because another PDF looks similar.

## Page inventory and OCR

Inventory the active PDF page tree plus merged cross-reference and object-stream entries. The tested A089 corpus includes detached scans, byte-identical duplicates, rescans, stale objects, and unusually large embedded images.

Retain a physical-page ledger. Quarantine duplicates or stale pages from primary search without deleting them. Treat any repair as a derived OCR artifact with its own renderer, pixel, model, settings, and tool fingerprints; never modify the official PDF.

Use local Tesseract Kannada and English models (`kan`, `eng`) when a reliable text layer is absent. Preserve independently:

- untouched scan pixels;
- raw Kannada/English OCR and TSV geometry;
- Unicode-normalized text;
- deterministic Kannada/Latin transliterations;
- user aliases and OCR-derived variants;
- source URL, PDF SHA-256, part, physical page/object, and printed page.

## Retrieval ladder

Run independent passes and retain method provenance:

1. exact EPIC, serial, house, or other identifier;
2. exact Kannada and English aliases;
3. Unicode-normalized, punctuation-compacted, reordered, and initial variants;
4. token, FTS5, trigram, or character n-gram retrieval;
5. bounded edit distance over plausible name tokens;
6. raw OCR line fallback when row reconstruction fails;
7. same-house and adjacent-serial expansion from strong anchors.

Search elector and printed-relative fields separately only when layout parsing is qualified. Keep retrieval exhaustive within the authorized part set; batching must not become a silent cap.

Do not fuzzy-match a one-letter initial as an ordinary name. Score Kannada-source agreement separately from Latin transliteration. Preserve different printed parents, implausible ages, and wrong localities as hard conflicts.

## Review states and claims

Use `unreviewed`, `confirmed_for_target`, `rejected_for_target`, and `unresolved`. A decision applies to one target.

Do not infer kinship from co-residence, adjacency, shared surname, or a common relative name. Label each fact as user assertion, printed roll, OCR interpretation, or analyst inference.

Use `not found in the searched records` only for a certified capability with complete audited coverage. For another Karnataka 2002 AC or an incomplete A089 job, use `not found in the available subset` and list every missing document, page, or unsupported capability.

## Evidence-card minimum

Include:

- target ID and review state;
- official CEO Karnataka URL and untouched local PDF link;
- district, AC name/code, part, physical page/object, printed page, and row/serial;
- source crop beside raw Kannada/English OCR;
- checked elector, relative, age, sex, house, and EPIC fields when printed and qualified;
- agreements, conflicts, retrieval methods, and support label;
- PDF SHA-256, processing fingerprint, planned/acquired/processed counts, and coverage gaps.

Never claim that absence from the 2002 roll proves residence, eligibility, kinship, or life status.
