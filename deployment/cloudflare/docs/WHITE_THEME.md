# White and quiet-green theme — 14 December 2026

The owner selected the white background and quiet-green preview. The approved palette is now published at https://www.eintragbar.de/.

| Item | Value |
|---|---|
| Production version | 3531512f-b1d0-4d0f-b1f9-0a35cfb31fff |
| Accepted staging version | 65e6aea3-594f-4c2a-a780-9e456350c5f5 |
| Previous production version retained | 60c0f657-9bcd-4532-98e3-87a686b123a3 |
| Data prefix, unchanged | wheels-ed0ec1d56cfb3f97 |
| Shared CSS SHA-256 | 2ca7c1b7232fb38b240c25ab5f77112d090e2cf6b2e1691991ccebb807772c29 |

## Change

Only `public/deployment.css` differs from the previously published application. An appended palette block sets white surfaces, quiet-green actions (`#315e4b`), pale neutral filter/table fills (`#f3f6f4`) and lighter neutral borders. The existing stylesheet is already used by the home, worksheet, catalogue, evidence and static legal pages.

No font, font size, layout, selector logic, extraction value, worksheet HTML, signed location, orange source marker, warning color, legal content or DNS setting was changed. Print-specific rules remain in control because the additional surface overrides are screen-only. The Worker source and original assets are byte-identical to their pre-theme versions, except for this stylesheet.

## Verification

- All eight existing local Worker tests passed, including selector identity for all 2,088 application rows.
- Staging and production CSS matched the local SHA-256 exactly.
- Home, catalogue and both legal pages loaded the shared theme. The previously requested postal-address removal remained intact.
- Three live worksheets (FIAT, CITROEN and MAZDA) matched their frozen private-R2 HTML exactly. Four-selector restoration, field-K search, brand-only behavior and private-path blocking passed.
- A signed full-page source viewer retained its source marker, manufacturer link and noindex header. HTTPS redirection retained the query.
- Browser inspection confirmed the white page, pale filters, green button, original IBM Plex fonts and no horizontal page overflow at the inspected desktop viewport. The staging appearance was also inspected visually.

This focused presentation check does not repeat the historical full-corpus production check or establish new semantic/legal completeness. No new mobile or physical print-dialog test is claimed.

Receipts: [staging](white-theme-staging-checks.json), [production](white-theme-production-checks.json).

## Preservation and rollback

The original isolated `Eintragber` project and extraction databases were not edited. A local pre-theme copy of the runtime, styles and deployment-reference files is retained under `Cloudflare-build-history/white-theme-20261214`. No secrets were copied into the backup or Git repository.

The previous production version above remains available for rollback. Alternatively, remove the appended palette block from `public/deployment.css` and deploy after verification. The existing private evidence prefix and custom-domain mapping are reused; no R2 data upload is required.
