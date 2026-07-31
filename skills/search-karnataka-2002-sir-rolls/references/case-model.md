# Karnataka 2002 case model

Keep every filled case file outside the skill/application repository and any cloud-synced folder.

## Jurisdiction

Fix these values:

- country: `India`
- state: `Karnataka`
- roll year: `2002`
- authority: `Chief Electoral Officer, Karnataka`
- parent page: `https://ceo.karnataka.gov.in/voter_list.html`

If a request differs, mark it outside this skill's scope instead of silently generalizing.

## Source and bounded scope

Record:

- official district label exactly as displayed;
- AC name, integer number, and matching `A###` code;
- official `total_parts` value from the parent page;
- scope mode: `selected_parts` or `full_ac`;
- explicit part numbers and inclusive ranges;
- polling-station names, locality, and house clues when known;
- official upload base and URL template, explicit source URLs, or local PDF paths;
- expected OCR languages `kan` and `eng`;
- support expectation: `a089_tested_profile`, `needs_layout_qualification`, or `limited_raw_review`.

`a089_tested_profile` identifies the exact tested source profile; it does not certify a selected-parts job. A full A089 job becomes only a certification candidate after all 1,104 parts are declared, and final certification still depends on the source, page, OCR, layout, and evidence audits.

For `full_ac`, enumerate all parts from 1 through `total_parts`. For `selected_parts`, name every selected part. A completed subset is not complete AC coverage.

## People

Represent each person once with a private ID:

- `search_target`: retrieve and review possible elector rows for this person.
- `clue_only_person`: use this person only in relative or household matching unless explicitly promoted.

Capture, when known:

- primary English/Latin spelling;
- English aliases, reordered names, initials, former or married names, and known OCR spellings;
- Kannada spellings supplied by the user or a trusted source;
- birth year or age in 2002 plus tolerance;
- sex as a clue, not an identity decision;
- EPIC, serial, house number, part, polling station, locality, and address clues;
- typed relatives with direction and provenance.

Use relationship types such as `father`, `mother`, `spouse`, `brother`, `sister`, `sibling`, `son`, `daughter`, `parent`, and `other_relative`. Keep user-asserted kinship separate from the relation actually printed in the roll.

Require at least one independent clue for a name search across a full AC: age/birth year, relative, EPIC, serial, house, locality, polling station, or exact part. Do not run an AC-wide common-name search with no other clue.

## Age and variants

Preserve the original birth year or age. Derive `2002 - birth_year` only as a labelled derived age. Use a plus-or-minus five-year band by default because roll ages can be stale or mis-entered.

Keep user spelling, Kannada spelling, normalization, deterministic transliteration, OCR spelling, and fuzzy variant as separate provenance classes. Never replace source Kannada with transliterated Latin text.

## Output and retention

Record whether the user wants a private offline HTML pack, a separately redacted share copy, selected crops, cited source PDFs, and a machine-readable search receipt.

Default to deleting app-downloaded PDFs and the temporary OCR/index after verified export. Always preserve user-supplied originals. Do not delete anything outside the case workspace without explicit permission.

Use `assets/case-template.json` as the interchange shape and run `scripts/prepare_case.py validate PRIVATE_CASE.json` before acquisition.
