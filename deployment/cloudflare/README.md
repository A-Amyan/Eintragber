# Cloudflare wheel and tyre publication

Production: https://www.eintragbar.de/ — Worker **spring-moon-e9e0**, version **60c0f657-9bcd-4532-98e3-87a686b123a3**, published on 13 December 2026.

Staging: https://spring-moon-e9e0-staging.aymanfadel471.workers.dev/.

This folder adds the published JavaScript Worker and its exact public assets to the existing Python/SQLite extraction repository. It does not replace the extractor, rewrite original databases, introduce another modification category, or deploy on Git push.

## Published architecture

- Worker: field-K search, four dependent selectors, restored case links and read-only worksheets.
- Static assets: local IBM Plex fonts, stylesheet, German interface and legal pages.
- Private R2: 2,088 prepared worksheets plus all 422 source-page images and their geometry.
- SQL: reviewed SQLite sources remain the extraction masters. website-catalog.sqlite is an offline projection. D1 is not used by this release.
- Evidence: source document, page, stored lines/image bounds, HMAC-signed locations, whole-page view and orange highlight. No public PDF/database download endpoint.
- Production uses HTTPS and indexable public pages; evidence and staging are noindex.
- Original German quotes and unresolved workshop notices remain visible.

## Fresh-clone local preview

From the repository root, using Python 3.12+ and Node.js 24:

~~~text
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python tools/fetch_data.py --group core
npm --prefix deployment/cloudflare ci
.venv/Scripts/python deployment/cloudflare/tools/build.py --source .
npm --prefix deployment/cloudflare test
npm --prefix deployment/cloudflare run verify
npm --prefix deployment/cloudflare run preview
~~~

On Linux/macOS, replace .venv/Scripts/python with .venv/bin/python. Open http://127.0.0.1:8796/. Python's original worksheet still starts independently through run.py on port 8795.

The exporter reads immutable inputs, creates a **fresh local signing key** under .operator/, and writes a new immutable R2 prefix. Checked-in indexes/configs describe the live snapshot before rebuilding; a local build intentionally produces new signatures and updates all three local configuration prefixes. Reviewed Worker names and the www-only route are retained.

Repository integration changes to the earlier standalone exporter are repository-root source discovery and preservation of existing target settings on rebuild. They do not alter the published Worker, quoted evidence, source scope or extraction decisions.

## Exact production snapshot

Private release **v0.2.0-cloudflare** contains a checksummed ZIP: 2,932 R2 objects and the derived website-catalog.sqlite, totaling 2,933 members. Large files remain outside ordinary source history.

~~~text
python tools/restore_cloudflare_snapshot.py
python tools/restore_cloudflare_snapshot.py --verify
~~~

Restore refuses modified existing files and unsafe paths. The old v0.1.0-wheel-audit release remains unchanged. Production signing keys, OAuth/API credentials, original PDFs, operator sessions and dependency caches are absent from this new snapshot.

Archived HTML retains its original signatures for provenance. A historical data snapshot cannot reproduce a deliberately excluded production secret. For a working local preview, restore core inputs and rebuild as shown above. An authorized update of the existing Cloudflare deployment can retain its already installed signing secret.

## Files and operations

- src/worker.mjs and public/: exact deployed runtime source and public assets.
- data/: frozen publication indexes, statistics, object hashes and private snapshot-release manifest.
- tools/build.py: offline export with source provenance and fresh location signatures.
- tools/verify.mjs: all object hashes, page targets, source signatures and bounds.
- tools/test-cloud.mjs / test-production.mjs: explicit read-only HTTPS corpus verification.
- tests/: eight Worker behavior checks, including all 2,088 case identities and HTTPS query preservation.
- wrangler.staging.json: separate staging Worker with no custom domains.
- wrangler.production.json: existing production Worker and www.eintragbar.de only.
- wrangler.upload.json: loopback-only authenticated remote-binding helper. Never deploy this helper publicly.
- docs/PRODUCTION_ACCEPTANCE.md and .json: exact versions, checks, retained uncertainty and rollback evidence.

Node dependencies are pinned. Build, preview, unit tests, verify and dry-run do not create cloud resources. For an authorized release, install the matching signing key and upload only manifest-listed objects to private R2. The optional uploader uses Wrangler OAuth through 127.0.0.1:8797 or S3 credentials from environment variables. Keep r2.dev public access and public bucket domains disabled.

Use staging and validate it before an explicitly authorized production update. The historical cutover is not authorization for arbitrary future deployments.

All new documentation is English. German UI/legal text and technical quotes retain their language. Historical raw operator postal captures and .operator/ credentials are excluded from this repository addition.

## White theme update — 14 December 2026

The approved white and quiet-green palette is deployed. See [theme change and validation](docs/WHITE_THEME.md). Original fonts, workshop evidence and the frozen wheel/tyre data remain unchanged.
