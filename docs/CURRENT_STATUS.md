# Current status

Data baseline: 2026-12-13. Presentation updated: 2026-12-14. Scope: wheels/rims and tyres only.

## Published application

The 54-document wheel/tyre worksheet is live at https://www.eintragbar.de/ on Cloudflare Worker spring-moon-e9e0. The current recorded version is 3531512f-b1d0-4d0f-b1f9-0a35cfb31fff. It reads a frozen index and private R2 worksheets/source pages. D1 is not deployed; extraction/review remains in SQLite. See [Cloudflare publication](CLOUDFLARE.md).

Production validation matched 2,088 worksheet articles and rendered all 350 referenced source pages; all 2,932 R2 objects were independently read back and hashed. The live snapshot includes 379 namespace-qualified codes and 702 reviewed profile rows, with counting definitions and scope cautions in deployment/cloudflare/data/statistics.json.

The owner-approved white and quiet-green palette is published, with the original fonts, worksheet data, orange source markers and warning colors retained. See [theme validation](../deployment/cloudflare/docs/WHITE_THEME.md).

## Distinct datasets

| Dataset | Verified description |
|---|---|
| Original wheel database | 426 indexed documents and 26,837 vehicle rows; preserved unchanged |
| Original document archive | 3,436 PDF files across seven wheel-source folders; counts include duplicated files/paths and do not imply full review |
| Audited working sample | 54 distinct documents, 422 pages |
| Current source application catalogue | 1,818 original application rows |
| Current combined worksheet view | 2,088 rows, including 270 previously recovered font-encoded rows |
| Captured structure | 569 tables and 24,049 physical cells |
| Schema ledger | 1,069 YAML scalar values, 25 comment blocks, 7 inline comments: 1,101 entries |

## Implemented

- Original source PDF bytes, page images, native characters, coordinates, table cells and review states are retained.
- Families A, B and C have separate physical-header/identity handling.
- Restored font-encoded rows remain bound to the exact known source, rather than a universal font substitution.

- Type/approval sets, legacy tyre forms, load/speed markings, power ranges, wheel variants, ring markings, hardware and explicit manufacturing-date tokens are structured where the source establishes them.
- Document-local condition meanings, explicit printed type blocks and source-specific qualifiers are retained.
- Approval wrapping, KS prefixes and open-ended extension ranges are handled; malformed or ambiguous fragments remain explicit findings.
- The lexical shape of a condition code cannot override its semantic namespace. A10 can have different meanings in different families/documents.
- General instructions and extended native sections are stored without breaking the established worksheet/report interface.
- Every Schema item has source lines, code references, linked checks, a result and a reason/next step where still open.
- The isolated preview keeps wheel search, worksheet, print/copy actions and highlighted page evidence, without importing the multi-category demo.

## Verified baseline

99 Schema checks, all 2,088 worksheet renders, 363 torque follow-up cases and the original source hashes pass the documented local checks. Those original local checks are not a production deployment test or a legal approval. Later production checks are recorded separately under deployment/cloudflare/docs; prior JSON receipts retain their historical pre-deployment status.

The 6,748 application data cells pass independent finite-segment geometry checks. There are 248 other geometry observations in technical/composite/borderless captures; none is silently converted into a corrected fitment value.

## Remaining

- 452 entries have related checks but do not have independent proof of their entire clause.
- Eight Schema/source conflicts remain recorded.
- Eleven required-field family expectations need source, blank-value or mapping review.
- 35 source findings include incomplete approval fragments and ambiguous date readings.
- 187 of 363 torque follow-up cases remain unresolved; 20 source notices remain visible.
- Axle scope and other qualifiers remain open when the source does not establish them.

See KNOWN_ISSUES.md and the generated per-item ledger for exact reasons.
