# Validation

The original handover and the isolated publication copy are distinct verification events. Historical reports are retained as evidence, not silently relabelled as fresh execution.

## Current checks

- 99 Schema checks: explicit fixtures, frozen-corpus invariants and native application-cell geometry.

- 2,088 application worksheets: local renderer, source links, recovered cells, conditions and open notices.
- 363 torque follow-up cases: 176 resolved and 187 explicitly open; 20 source notices; source-condition and related-part evidence.
- Publication checks: clean environment, no mixed-demo import, wheel-only dataset boundary, blocked PDF/multi-category endpoints, working field-K search, signed highlighted source pages, private-asset manifests and original-file hashes.

Run the wheel regressions:

```text
python eintragbar-db/wheel-catalog-site/audit_schema_alignment.py --offline
python eintragbar-db/wheel-catalog-site/audit_torque_followup.py --offline
python tools/validate_package.py
```

The offline flags exercise source/database and worksheet-render behaviour without requiring a separately running HTTP service. Publication HTTP smoke checks use an ephemeral loopback port and do not stop the original preview server.

## Cloudflare publication checks

The published production checks are a separate execution event: 2,088 worksheet articles matched, 350 referenced page viewers passed, and all 2,932 R2 objects were read back and SHA-256 checked. Final HTTPS/query behavior, source signatures, indexing, legal-page display and private-path 404s were verified. See deployment/cloudflare/docs/PRODUCTION_ACCEPTANCE.md for the exact full-corpus and final-patch versions.

The GitHub update also performs an isolated repository-root rebuild with a fresh local key, eight Worker tests, object/link verification, a non-deploying Wrangler build and exact private-snapshot restore. New results are saved in publication-cloudflare-validation.json. Historical baseline reports are not rewritten.

Both GitHub workflows use workflow_dispatch only. The new Cloudflare workflow rebuilds locally and runs dry-run without Cloudflare credentials; it is supplied for repetition and is not reported as an executed GitHub Actions run.

## What successful checks do not prove

They do not establish 100% semantic completeness, source-document authenticity, on-car clearance, unrestricted compatibility between modifications, legal acceptance. The historical extraction checks alone do not prove deployment; the later production acceptance independently records the live Cloudflare publication and reused domain mapping.

Original Schema/source hashes, typed value provenance and unresolved reasons remain independently inspectable.

Publication execution is local Windows/Python 3.12. A manual GitHub Actions workflow is supplied for repetition; it was not run as part of this publication. No workflow runs automatically on push.
