# Karnataka 2002 source conventions

## Support truth

Use this skill only for the CEO Karnataka 2002 electoral-roll family.

| Scope | Allowed claim |
| --- | --- |
| `BANGALORE URBAN`, Uttarahalli `A089`, official parts `0001`–`1104` | Certification candidate after exact source, denominator, layout, page, OCR, and audit checks pass |
| Surathkal `A144`, part `0049` | Narrow source-path and page-format check only |
| Another Karnataka 2002 AC with a recognized, qualified layout | Validated-layout search; no statewide or definitive-negative claim |
| Karnataka 2002 PDF with unknown or failing layout | Limited Kannada/English raw review |
| Any other state, year, authority, revision, or unrelated PDF family | Unsupported by this skill |

`A089` is not automatically certified merely because its code matches. Certification also requires the tested official source identity, the 1,104-part denominator, complete processing, and matching qualification evidence.

## Official page

Use:

`https://ceo.karnataka.gov.in/voter_list.html`

The page exposes these source-selection fields:

1. District
2. AC Name / Number
3. Part Number

Its search UI also accepts Name / EPIC / Relative Name and returns fields such as serial, EPIC, elector name, relative name, relation, age, and gender. Treat the CSV result as a lead; verify against the scanned PDF.

As verified on 2026-07-31, the page entry for the tested corpus is:

- district: `BANGALORE URBAN`
- AC code: `A089`
- AC name: `Uttarahalli`
- `total_parts`: `1104`

Re-read the page before a new run because official metadata and availability can change.

## URL anatomy

Official PDFs follow this tested shape:

`https://ceo.karnataka.gov.in/uploads/{DISTRICT_URL_SEGMENT}/AC%20{AC_NUMBER}/{AC_CODE}{PART_4_DIGITS}.pdf`

For A089 part 1:

`https://ceo.karnataka.gov.in/uploads/BANGALORE%20URBAN/AC%2089/A0890001.pdf`

Map the fields exactly:

- `DISTRICT_URL_SEGMENT`: percent-encoded official district label, normally uppercase; `BANGALORE URBAN` becomes `BANGALORE%20URBAN`.
- `AC_NUMBER`: integer without the `A` prefix or zero padding in the folder; `A089` becomes `89`.
- `AC_CODE`: `A` plus a three-digit code; `89` becomes `A089`.
- `PART_4_DIGITS`: positive part number padded to four digits; `1` becomes `0001`, `49` becomes `0049`.

The deterministic form is:

```text
filename = f"A{ac_number:03d}{part:04d}.pdf"
url = f"https://ceo.karnataka.gov.in/uploads/{quote(district.upper())}/AC%20{ac_number}/{filename}"
```

The tested downloader also tries an uppercase `.PDF` suffix if the lowercase URL fails. Record which URL actually succeeded.

## Inputs required before downloading

Require all of the following:

- official district label from the page;
- AC name, integer number, and `A###` code;
- official `total_parts` denominator;
- explicit part numbers/ranges or a declared full-AC scope;
- the first generated URL, manually checked for the expected PDF;
- a private output directory and manifest path;
- expected storage and worker limit approved by the user.

Never derive `total_parts` from an elector count printed inside part 1. Never use a modern renamed district when the official 2002 path uses a historical label such as `BANGALORE URBAN`, `BBMP`, or another page-provided value.

## Acquisition behavior

- Fetch only from `https://ceo.karnataka.gov.in/uploads/` or ingest local user-owned PDFs.
- Do not automate or bypass the voter-search CAPTCHA.
- Use the public PDF fallback URL pattern, respectful concurrency, and bounded retries.
- Write into `filename.pdf.part`; validate `%PDF-`, parser readability, and a positive page count before atomic promotion.
- Preserve source URL, bytes, SHA-256, pages, timestamps, and failures in a resumable manifest.
- Check the first and last expected parts and compare the acquired count with `total_parts`.
- Mark the job incomplete when any planned PDF or required page fails.
