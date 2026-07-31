# Privacy and publication boundary

## Private by default

Treat names, aliases, relationships, addresses, electoral identifiers, OCR, candidate lists, source crops, and evidence packs as sensitive even when the underlying roll is publicly accessible.

Keep all case artifacts in a dedicated owner-only workspace. Prefer encrypted storage when the platform supports it. Keep temporary directories, browser assets, logs, databases, and process output inside that workspace.

Do not send target names or results to the official source server. It should receive only ordinary catalog and PDF requests. Do not use analytics, telemetry, remote fonts, CDNs, hosted OCR, or remote search services.

## Acquisition safety

- Allow only approved official HTTPS origins or user-selected local files.
- Reject unexpected redirects, HTML masquerading as PDF, path traversal, symlinks escaping the workspace, duplicate destinations, and source drift.
- Use bounded parallelism and respectful retry behavior.
- Never bypass CAPTCHA, login, robots controls, or other access restrictions.
- Sandbox or constrain PDF rendering and OCR processes where possible.

## Storage lifecycle

Separate permanent non-personal application state from per-case data. A private case may temporarily contain source PDFs, OCR, rendered pages, indexes, targets, candidates, decisions, and export staging.

After the user selects evidence:

1. build the requested private or redacted pack;
2. verify its manifest, hashes, offline assets, and source links;
3. record the verified destination;
4. remove only app-created case artifacts covered by policy;
5. verify absence from the workspace and application-controlled temporary locations;
6. write a non-sensitive cleanup receipt.

Do not promise physical SSD, snapshot, swap, RAM, or forensic erasure. State that the application performed logical deletion and, where implemented, key revocation.

## Public repository gate

A public repository may contain only software, instructions, adapter metadata, and wholly synthetic fixtures. Before committing or publishing, scan the working tree and Git history for:

- source PDFs or page images;
- OCR text, SQLite databases, manifests, logs, and evidence exports;
- real names, aliases, relationships, addresses, house numbers, EPICs, serials, and search targets;
- screenshots and browser traces;
- absolute local paths and private source URLs;
- credentials, cookies, session tokens, and environment files.

Use a fresh code-only repository when the development workspace contains private data. Copy allowlisted files into it; do not initialize Git at the root of a mixed private workspace.

Do not publish a private evidence website to GitHub Pages, ChatGPT/Codex Sites, Vercel, or another host. A public microsite may contain documentation and a synthetic demo only.

## Shareable output

Generate a separate redacted share copy rather than attempting to make the private pack public-safe in place. Remove or replace query names, relatives, addresses, identifiers, source crops, local paths, hashes that reveal private source selection, and unreviewed candidates. Verify rendered pixels as well as HTML text and metadata.

The safe public story may describe aggregate scale, architecture, languages, runtime, and a synthetic example. Obtain explicit consent before sharing any real family finding.
