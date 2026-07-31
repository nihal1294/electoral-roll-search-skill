# Case model

Use this model to turn a conversational request into a bounded private case. Keep the case file outside the skill or application repository.

## Roll and source

Record:

- country and electoral authority;
- roll or revision year;
- state or province, historical district, constituency name and code;
- official parent page, explicit source URLs, canonical manifest, or user-owned local PDFs;
- source-script and Latin OCR language codes;
- expected document or part denominator, when known.

Do not assume that current geography, spelling, polling parts, or URL patterns match the historical roll. Preserve both user wording and resolved official identifiers.

## Scope

A valid case must have a meaningful boundary. Prefer the narrowest useful combination of:

- explicit PDF or URL list;
- part or polling-station number;
- polling-station name;
- locality, ward, village, street, or house number;
- assembly or parliamentary constituency;
- district and state plus a justified acquisition plan.

Treat a whole constituency as bounded but potentially expensive. Do not run statewide or nationwide name-only discovery.

## People

Represent each person once and give them a stable private ID.

- `search_target`: retrieve and review this person's possible elector rows.
- `clue_only_person`: use this person only as a relative or household clue unless the user explicitly promotes them.

For each person, preserve:

- primary name exactly as supplied;
- Latin aliases, source-script aliases, initials, former or married names, reordered names, and known OCR spellings;
- birth year or age at the roll date, plus tolerance;
- sex only when supplied and relevant to the historical source;
- EPIC or other roll identifier, serial number, house number, and locality clues;
- typed relatives with direction and provenance.

Useful relationship types include `father`, `mother`, `spouse`, `brother`, `sister`, `sibling`, `son`, `daughter`, `parent`, and `other_relative`. Keep the user's asserted family relationship separate from what the roll itself prints.

## Age semantics

Store the original birth year or age. If deriving age, calculate `roll_year - birth_year` and mark it derived. Search a band rather than one exact value because roll ages are often stale, rounded, transcribed incorrectly, or calculated at a different qualifying date.

Use a plus-or-minus five-year review band as a default, not a universal truth. Widen it only with a stated reason and preserve age conflicts for review.

## Aliases and script variants

Keep these provenance classes separate:

1. user-supplied spelling;
2. source-script spelling;
3. historical or former name;
4. deterministic normalization;
5. deterministic transliteration;
6. OCR-derived spelling;
7. fuzzy search variant.

Never replace the user's spelling with a transliteration. Generate conservative reorderings and initial expansions only when supported by the supplied names. Avoid speculative aliases that create broad unrelated matches.

## Output and retention

Capture whether the user wants:

- a private evidence website;
- a redacted share copy;
- selected crops or cited source PDFs;
- a machine-readable search receipt;
- automatic deletion after verified export;
- an inactivity expiry.

Default to deleting downloaded PDFs and the temporary index after verified export while preserving user-supplied originals. Require an explicit action before deleting anything outside the case workspace.

Use the bundled `assets/case-template.json` as the concrete interchange shape. Run `scripts/prepare_case.py validate PRIVATE_CASE.json` before acquisition.
