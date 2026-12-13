# Database guide

## Immutable inputs

The original wheel database and source catalogue are identified by hashes in data/immutable-inputs.json. Their byte identities are preserved in this publication copy.

The source catalogue embeds PDF evidence and source page images. Consequently it belongs in private release data, not a public static-assets directory.

## Current reviewed layer

| Tables | Purpose |
|---|---|
| schema_case | Application rows and their exact source fields |
| schema_value | Typed or literal-bound values with scope state |
| schema_type_approval | Explicit true vehicle-type / approval pairs |
| schema_condition | Document-local code, definition, row reference and namespace |
| schema_fastener_option, schema_rule_c_fastener | Printed hardware/code/type/axis relationships |
| schema_torque_candidate, schema_torque_scope_resolution, schema_exact_torque | Candidates and source-proven resolution mechanisms |
| schema_technical_value, schema_rule_technical_cell | Wheel variants, dimensions, loads, ring markings and other physical cells |
| schema_profile_value, schema_profile_link, schema_pair_link | Source-backed profile/pair relations with separate applicability states |
| schema_general_note, schema_rule_native_section, schema_rule_section_anchor | General text, extended native sections and heading evidence |
| schema_rule_document_metadata | Explicit report, service, date and source-label observations |
| inventory_item, schema_rule_text_accounting | Physical information inventory and ordered source accounting |
| application_scope_recheck, torque_followup_review | Case-specific axle/torque review with unresolved reasons |
| schema_rule_ledger, schema_rule_check, schema_rule_finding | Rule implementation, tests, results and findings |
| schema_rule_field_document, schema_rule_line_coverage | Per-document field observations and full Schema-line accounting |

The extended native-section table is separate from the established report-section interface. This avoids treating a new section kind as an existing worksheet/report field.

## Relationships

A value belongs to a specific application or document-level technical variant. A source location is not an implicit applicability edge. Pair tables, named vehicle types, approval-extension bounds, hardware codes and qualifiers provide different relations and must not be collapsed into a universal fitment statement.

Data joins do not establish physical clearance, combined-modification compatibility or legal acceptance.


The original database has a broader, older dataset than the 54-document audited sample. Counts and claimed verification must always identify which dataset they describe.
