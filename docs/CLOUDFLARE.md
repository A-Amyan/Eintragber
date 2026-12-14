# Cloudflare production deployment

Production has been published and verified at **https://www.eintragbar.de/**.

| Item | Recorded value |
|---|---|
| Publication date | 13 December 2026 |
| Production Worker | spring-moon-e9e0 |
| Current version | 3531512f-b1d0-4d0f-b1f9-0a35cfb31fff |
| Latest presentation update | 14 December 2026 |
| Initial HTTPS deployment | ee3868d9-0eeb-43fa-adda-894337012a10, 100% traffic |
| Staging Worker | spring-moon-e9e0-staging |
| Private evidence bucket | eintragbar-wheel-evidence |
| Immutable data prefix | wheels-ed0ec1d56cfb3f97 |
| Previous production version retained | 60c0f657-9bcd-4532-98e3-87a686b123a3 |

## Implemented architecture

The original Python/SQLite worksheet and extractor remain available unchanged. The new [deployment/cloudflare](../deployment/cloudflare/README.md) folder contains the published JavaScript Worker, static assets, configuration, source indexes and verification tools.

The Worker filters the frozen selector index and reads pre-rendered worksheets from private R2. HMAC-signed location links display an entire source page with the relevant value/phrase outlined in orange and a manufacturer link. Original PDFs, raw evidence-object paths, complete SQL databases and operator secrets have no public download endpoint.

The authoritative extraction and review data remain in SQLite. An offline derived website-catalog.sqlite accompanies the private publication snapshot. **D1 is not used by this release**; a future SQL-backed request API is separate work.

## Domain cutover

The existing www.eintragbar.de custom-domain mapping was reused on the same Worker, after staging acceptance and the owner's explicit production authorization. No apex or mail DNS changes were part of the cutover. Production workers.dev is disabled, while the independent staging URL remains available.

HTTP redirects to HTTPS with search/case query parameters preserved. Public production pages are indexable; signed source pages and staging are noindex. Fonts are self-hosted. The two public legal pages retain the owner's name/email, without the postal address, as requested by the owner.

## Results and exact scope

- 2,932 R2 objects uploaded, then all read back and SHA-256 verified with zero failures.
- All 2,088 production worksheet articles matched the frozen local HTML exactly.
- All 350 referenced source pages rendered successfully, including full page images, markers and source noindex.
- Field-K search, dependent selectors, deep links, legal pages, statistics, tampered-signature rejection and private-path 404 checks passed.
- The final HTTPS redirect and query preservation were checked separately, along with eight local Worker tests.

The full-corpus production check ran against version b1f2d0cb-dad0-4bfe-860d-abfdf451ebb3. The 13 December HTTPS version adds HTTPS enforcement without changing data or HTTPS worksheet content; the affected behavior and final page/source/asset checks were repeated. Browser print preview was checked; the actual print dialog and clipboard transfer were not invoked.

See [production acceptance](../deployment/cloudflare/docs/PRODUCTION_ACCEPTANCE.md), [machine-readable receipt](../deployment/cloudflare/docs/PRODUCTION_ACCEPTANCE.json), [full production checks](../deployment/cloudflare/docs/cloud-production-validation.json) and [final checks](../deployment/cloudflare/docs/production-final-checks.json).

## Restore, rebuild and safeguards

See the [adapter guide](../deployment/cloudflare/README.md) for a fresh local build and private snapshot restoration. Rebuilding creates a fresh local key and a new signed data prefix. Credentials and production signing keys are deliberately absent from Git and release assets.

The original release v0.1.0-wheel-audit and its datasets are retained. The source branch before this update is preserved separately. The new private v0.2.0-cloudflare release archives the exact published R2 object set and derived SQLite projection.

Both workflows are manual-only. Pushing this update does not deploy to Cloudflare, change DNS or run inference. No current source ambiguity is resolved merely by publication; workshop/source limitations remain explicit.

Official platform references:
- https://developers.cloudflare.com/workers/static-assets/binding/
- https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
- https://developers.cloudflare.com/r2/api/workers/workers-api-usage/

## White theme update — 14 December 2026

Only the shared deployment stylesheet changed after the initial publication. The approved white/quiet-green theme passed staging, production and browser checks; the Worker runtime, frozen data and existing warning/source colors remain unchanged. See [change, exact versions and receipts](../deployment/cloudflare/docs/WHITE_THEME.md). The historical full-corpus receipts above remain unchanged.
