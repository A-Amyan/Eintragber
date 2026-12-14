# Roadmap

Development starts with wheels and tyres and will expand toward source-traceable review of combined vehicle modifications across independently audited component catalogues.

## Next: close source and rule gaps

- Add independent fixtures or annotated source expectations for partially proven Schema clauses.
- Resolve the recorded Schema/source conflicts through explicit, versioned decisions.
- Review remaining text/table scope and axle constraints from source evidence.
- Resolve torque cases only where vehicle version, fastening hardware and qualifying conditions match.
- Obtain clearer manufacturer documents for readings that the available source cannot settle.
- Keep per-case workshop notices for everything that remains genuinely unresolved.

## Expand wheel and tyre coverage

- Add controlled samples from every wheel archive folder and manufacturer family.
- Version source ingestion, table ownership, condition namespaces and appendix relationships.
- Improve mixed front/rear tyre pairing, variant-specific ring/load/circumference assignment and approval-extension handling.
- Make the distinction between absent data, blank source cells and missing document parts explicit throughout the system.
- Keep original evidence and typed values separately queryable.

## Workshop pilot

- Collect workshop feedback on field-K search, selector state, printed worksheets, conditions, abbreviations and source highlighting.
- Reconcile usability changes against source accuracy and regression tests.
- Measure unresolved-case rates without excluding difficult sources to inflate a completeness score.

## Cloudflare publication and follow-up

Completed: the 54-document Worker/private-R2 release is live at https://www.eintragbar.de/, with staging, full corpus/source checks, HTTPS, English operational documentation, private snapshot restoration and a retained rollback version.

Next:
- Automate source-reviewed export promotion while preserving explicit staging/production approval boundaries.
- Add an optional D1 application-facing projection only when continuous ingestion/query needs justify it.
- Expand evidence-backed coverage without treating archive size or successful publication as proof of semantic completeness.
- Preserve independent source decisions, unresolved workshop notices, immutable prefixes and rollback material.

## Optional assisted interpretation

Local or separately configured AI may propose readings for difficult text, but proposals must retain their source location, reviewer decision and uncertainty. No suggestion automatically changes a verified value or grants fitment/legal approval.

## Expand category catalogues and combined-modification analysis

This is the project's broader development goal. Wheels and tyres are the starting category. Future stages will add springs, suspension systems, spacers, brakes, lighting, bodywork and other components covered by approval documentation.

Individual approval documents may refer to other modifications without fully establishing the compatibility of a combined configuration. The platform should connect the relevant evidence and make those remaining gaps visible.

Planned stages:

- Build and audit a separate extractor and structured SQL catalogue for each category, retaining original values and document/page/line or image-location evidence.
- Link categories through verified vehicle identity, approval/type/variant, axle scope, component identifiers and installation conditions.
- Cross-reference component conditions to identify dependencies, potential conflicts and missing documents across a selected configuration.
- Support workshop review of wheels/tyres together with suspension changes, spacers, brakes and related bodywork, then broaden the combinations as other catalogues mature.
- Keep source-supported conclusions, unresolved compatibility, required measurements and physical inspection clearly distinguishable. Missing combination details must not become guessed compatibility.

These stages do not change the current wheel-only implementation or import additional category data.
