# Production publication acceptance

Published and verified on 13 December 2026 after the owner explicitly approved production publication and domain connection.

- Live URL: https://www.eintragbar.de/
- Production Worker: spring-moon-e9e0
- Final version: 60c0f657-9bcd-4532-98e3-87a686b123a3
- Deployment: ee3868d9-0eeb-43fa-adda-894337012a10, serving 100% of traffic
- Private R2 bucket: eintragbar-wheel-evidence
- Data prefix: wheels-ed0ec1d56cfb3f97

The existing www custom-domain mapping was reused on the same production Worker. No apex or mail DNS changes were made. The production workers.dev endpoint is disabled; the separate staging Worker remains available.

## Verification

All 2,088 production worksheet articles matched the frozen source-preserving local export. All 350 referenced source pages rendered successfully, including full page images and signed location markers. Field-K search, catalogue search, selectors restored from case links, legal pages, statistics, production indexing, source noindex, rejected signature tampering, and 404s for private PDFs/databases/paths passed with zero failures.

These full-corpus checks ran on production version b1f2d0cb-dad0-4bfe-860d-abfdf451ebb3. The final update adds an HTTP-to-HTTPS redirect and preserves query parameters. It does not change data or HTTPS worksheet content. The redirect, final HTTPS worksheet and torque, signed source image/highlight, public legal pages, live CSS, and robots/sitemap behavior were checked again against the final version. Eight local Worker tests passed, including HTTP redirect query preservation.

The live browser displayed the updated 54-document homepage, and field-K search found four FIAT / ALFA GIULIETTA source rows. The live homepage was left open for the owner.

The owner's postal address remains absent from both legal pages. Name and email remain visible. Original PDFs and SQL databases have no public download endpoint; full source-page evidence is available only through the signed source-location viewer. Existing unresolved workshop values and scope notes remain unchanged.

## Preservation and rollback

Cloudflare still retains previous production version 41091392-81c1-41d4-a278-1c2384906ce1; its metadata was read successfully after cutover and saved under .operator/rollback-version.json. The original local repository has no modifications. The staging deployment and immutable data prefix are retained.

See PRODUCTION_ROLLBACK.md for rollback scope. This publication acceptance is not a new extraction-completeness or legal-approval claim.

Detailed evidence:
- PRODUCTION_ACCEPTANCE.json
- cloud-production-validation.json
- production-final-checks.json
