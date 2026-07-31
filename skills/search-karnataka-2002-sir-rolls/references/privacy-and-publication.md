# Privacy and publication boundary

## Private by default

Treat names, Kannada/English aliases, relationships, addresses, EPICs, serials, OCR, candidates, source crops, and evidence packs as sensitive even when the CEO Karnataka PDFs are publicly reachable.

Keep case artifacts in a dedicated owner-only local workspace. Do not send target names, relatives, OCR, or results to the official site or an LLM API. The official server should receive only ordinary parent-page and PDF requests.

Use no analytics, telemetry, remote fonts, hosted OCR, or remote search service. Prefer full-disk encryption and keep cases out of cloud-synced folders.

## Acquisition safety

- Allow only `https://ceo.karnataka.gov.in/uploads/` and user-selected local PDFs.
- Reject unexpected redirects, HTML masquerading as PDF, path traversal, escaping symlinks, duplicate destinations, and source drift.
- Use bounded parallelism and respectful retries.
- Never automate or bypass the voter-search CAPTCHA.
- Constrain PDF rendering and OCR processes where possible.

## Cleanup

After evidence selection:

1. build the private or redacted pack;
2. verify its manifest, hashes, offline assets, and locators;
3. remove only app-created artifacts covered by policy;
4. verify absence from application-controlled work/temp locations;
5. write a cleanup receipt containing categories and counts, not personal data.

Do not promise physical SSD, snapshot, swap, RAM, or forensic erasure. State exactly which logical deletion and key-revocation steps ran.

## Public repository gate

A public repository may contain software, Karnataka source conventions, and wholly synthetic fixtures only. Scan the working tree and complete Git history for PDFs, scans, OCR, databases, manifests, logs, real names, relationships, addresses, EPICs, serials, screenshots, browser traces, absolute local paths, cookies, and tokens.

Use a fresh code-only repository. Never initialize Git at the root of a mixed private research workspace.

Do not publish a private evidence pack to GitHub Pages, ChatGPT/Codex Sites, Vercel, or another host. A public page may contain this documentation and a wholly synthetic Karnataka-format demo only.
