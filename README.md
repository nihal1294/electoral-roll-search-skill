# Historical Electoral Roll Search skill

This repository packages a reusable Codex skill and fill-in prompt for local, privacy-first family research in scanned historical electoral rolls. It captures the workflow that matters: bounded official-source acquisition, multilingual OCR, alias and relative matching, explainable candidate review, page-verifiable evidence, and cleanup of temporary voter data.

The matching pipeline does not require an LLM or paid API. Codex acts as the local workflow operator; OCR, normalization, indexing, fuzzy retrieval, hashes, and evidence generation remain deterministic and inspectable.

## What is included

- [`skills/search-historical-electoral-rolls/SKILL.md`](skills/search-historical-electoral-rolls/SKILL.md) — the installable agent workflow.
- [`search-request-template.md`](skills/search-historical-electoral-rolls/assets/search-request-template.md) — a copy-paste prompt for people who do not install skills.
- [`case-template.json`](skills/search-historical-electoral-rolls/assets/case-template.json) — a private case interchange template.
- `prepare_case.py` — a standard-library helper that creates an owner-only case file and validates it without printing names.

## Use it

Point Codex at the skill folder or copy it into your Codex skills directory, then ask:

> Use `$search-historical-electoral-rolls` to search a bounded set of official historical voter-roll PDFs for my family, verify every lead against the untouched scan, export private offline evidence, and remove the temporary corpus after the export is verified.

For a structured intake, copy the bundled [search request template](skills/search-historical-electoral-rolls/assets/search-request-template.md). Keep the filled request outside this repository.

To create and validate a private JSON case file:

```sh
python3 skills/search-historical-electoral-rolls/scripts/prepare_case.py init /private/path/case.json
python3 skills/search-historical-electoral-rolls/scripts/prepare_case.py validate /private/path/case.json
```

## Important boundary

This repository contains no voter PDFs, OCR corpus, electoral identifiers, real search targets, source crops, or evidence exports. It is not a hosted people-search service and should not be used for bulk or unbounded discovery. Public demos must use wholly synthetic data.

The skill is the reusable operating procedure, not a replacement for the underlying local OCR/search application. It is most useful when paired with a tested local pipeline or when Codex is building one for a new official source format.

## License

Licensed under the [Apache License 2.0](LICENSE).
