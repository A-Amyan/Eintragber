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

## What successful checks do not prove

They do not establish 100% semantic completeness, source-document authenticity, on-car clearance, unrestricted compatibility between modifications, legal acceptance, a live Cloudflare deployment or a change to the existing production domain.

Original Schema/source hashes, typed value provenance and unresolved reasons remain independently inspectable.

Publication execution is local Windows/Python 3.12. A manual GitHub Actions workflow is supplied for repetition; it was not run as part of this publication. No workflow runs automatically on push.
