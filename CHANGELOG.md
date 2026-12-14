# Changelog

## Unreleased — 2026-12-14

- Clarified wheels and tyres as the starting category within a broader vehicle-modification planning project.
- Documented planned springs, suspension, spacer, brake, lighting and bodywork catalogues and their structured SQL/source-evidence links.
- Highlighted combined-modification analysis as a future capability, including document gaps, potential conflicts and physical checks.
- Updated the README scope and roadmap without changing current functionality, datasets or deployed releases.

## v0.2.0-cloudflare — 2026-12-13

### Production publication
- Added the exact deployed Worker and public assets under deployment/cloudflare.
- Recorded the live www.eintragbar.de publication, separate staging, final version, checks and rollback version.
- Retained SQLite extraction/review masters and published a read-only R2 worksheet/evidence snapshot; D1 is not required by this release.
- Preserved source document/page/line or image bounds, original quotations, signed full-page evidence and orange highlights.
- Included final print-preview styling, owner-requested legal-page display and HTTP-to-HTTPS query preservation.

### Verification and reproducibility
- Documented 2,088 matching production worksheets, 350 checked source pages, all 2,932 remotely read-back objects and eight Worker behavior checks.
- Added safe private snapshot restoration, a checksummed release archive and a manual-only Cloudflare verification workflow.
- Tested repository-root rebuild integration with fresh local signing credentials and preserved staging/production configuration targets.
- Excluded credentials, production signing keys, operator sessions and historical operator postal captures from the Git addition.

### Preservation and remaining work
- Preserved the original local checkout, extraction code, databases, Schema files and the v0.1.0-wheel-audit release.
- Preserved the previous main as archive/pre-cloudflare-2026-12-13; no history is rewritten.
- Extraction/semantic, torque/axle, physical-clearance and legal-acceptance limits remain as documented. A successful deployment is not a completeness or fitment certificate.


## v0.1.0-wheel-audit — 2026-12-13

### Existing wheel extraction baseline preserved
- Preserved the original wheel database, archived wheel documents and six authoritative Schema files.
- Retained the audited 54-document sample and 2,088-row working view.
- Retained original character/table/page evidence and source-specific review decisions.
- Preserved recovered font-encoded rows, explicit type/approval relations, conditional torque evidence and open workshop notices.
- Recorded the complete six-file Schema ledger, related checks, unresolved reasons and next actions.

### Publication preparation
- Created a separate wheel-only copy; the original project was not edited.
- Removed the runtime dependency on the multi-category demo server.
- Isolated generic physical-grid, OCR and clause primitives used by wheel extraction.
- Added portable launchers and a fresh virtual-environment setup.

- Added English project documentation and English generated audit reports, retaining original German evidence.
- Separated large private data assets from Git source history, with checksummed restore manifests.
- Added publication validation and a Cloudflare/domain deployment plan.

### Still open
This is a preview release. Partial Schema proof, source ambiguity, torque/axle scope and production Cloudflare deployment remain as documented in KNOWN_ISSUES.md.
