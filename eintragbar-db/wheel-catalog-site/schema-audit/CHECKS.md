# Executable checks

Fixture checks and frozen-corpus checks establish different kinds of evidence.

| ID | Kind | Group | Result | Assertion |
|---|---|---|---|---|
| absence.no_false_bodywork | synthetic_fixture | absence | passed | An empty bodywork field is not proof of no work required. |
| absence.unknown_sentence | synthetic_fixture | absence | passed | No invented absence wording for a field without a configured sentence. |
| admission.any_conflict | synthetic_fixture | admission | passed | Intersection alone cannot conceal another contradictory ABE. |
| admission.identity_match | synthetic_fixture | admission | passed | Equal explicit ABE sets agree. |
| admission.no_features | synthetic_fixture | admission | passed | No legal/subject/issuer source feature means rejection. |
| admission.no_identity | synthetic_fixture | admission | passed | Missing footer is not a successful comparison. |
| admission.own_0 | synthetic_fixture | admission | passed | Every configured own-output marker rejects even an otherwise plausible report. |
| admission.own_1 | synthetic_fixture | admission | passed | Every configured own-output marker rejects even an otherwise plausible report. |
| admission.own_2 | synthetic_fixture | admission | passed | Every configured own-output marker rejects even an otherwise plausible report. |
| admission.own_3 | synthetic_fixture | admission | passed | Every configured own-output marker rejects even an otherwise plausible report. |
| admission.partial_features | synthetic_fixture | admission | passed | Missing individual source features are explicitly recorded. |
| approval.five_digit | synthetic_fixture | approvals | passed | Preserve the complete printed approval, inherited prefix or national suffix; do not repair D. |
| approval.followed_qualifier | synthetic_fixture | approvals | passed | A qualifier on the following line cannot invalidate a complete approval. |
| approval.ks | synthetic_fixture | approvals | passed | Preserve the complete printed approval, inherited prefix or national suffix; do not repair D. |
| approval.ks_directive | synthetic_fixture | approvals | passed | Printed KS directive prefix must not be dropped. |
| approval.national | synthetic_fixture | approvals | passed | Preserve the complete printed approval, inherited prefix or national suffix; do not repair D. |
| approval.open_extension | synthetic_fixture | approvals | passed | Open upper extension is retained as printed, not truncated to 07. |
| approval.open_then_qualifier | synthetic_fixture | approvals | passed | Open-ended extension followed by body text remains complete. |
| approval.retain_bad_d | synthetic_fixture | approvals | passed | Preserve the complete printed approval, inherited prefix or national suffix; do not repair D. |
| approval.shared | synthetic_fixture | approvals | passed | Preserve the complete printed approval, inherited prefix or national suffix; do not repair D. |
| approval.single_dot | synthetic_fixture | approvals | passed | A single final source dot is not guessed into two dots. |
| approval.wrap | synthetic_fixture | approvals | passed | Preserve the complete printed approval, inherited prefix or national suffix; do not repair D. |
| corpus.admission_and_footer | frozen_54_corpus | admission | passed | Vertical footer glyph evidence enables actual equality checks; absent footer is explicitly unevaluable. |
| corpus.approval_sets | frozen_54_corpus | approvals | passed | Every typed approval set matches the corrected same-cell parser; original spelling remains separately stored. |
| corpus.b_combined_rings | frozen_54_corpus | technical | passed | Four independently annotated B ring literals are present; combined marking cell and variant uncertainty remain available. |
| corpus.c_fastener_axes | frozen_54_corpus | technical | passed | C hardware bindings preserve code/type scope, fastening axle, original kit cell (including blank) and numeric torque. |
| corpus.c_manufacturing_date_counterexample | frozen_54_corpus | occurrence | passed | A real source counterexample is retained; Schema never does not erase an explicit value. |
| corpus.c_true_types | frozen_54_corpus | identity | passed | C type blocks anchored by printed markers and header source lines, including national approvals; no 80-point cutoff. |
| corpus.document_local_namespace | frozen_54_corpus | conditions | passed | Every code retains a namespace and same-document definition; absent meaning is not borrowed from another namespace. |
| corpus.explicit_general_sections | frozen_54_corpus | general | passed | Explicit general headings and two source-only safety paragraphs preserve original lines across page breaks; no conditional code is promoted to a global rule. |
| corpus.field_table_integrity | frozen_54_corpus | source_integrity | passed | No foreign-key errors in the additive field-completion tables. |
| corpus.hardware_statements | frozen_54_corpus | technical | passed | Explicit hardware paragraphs preserve complete local type selector; capture does not assign one candidate to every vehicle on a page. |
| corpus.header_roles | frozen_54_corpus | headers | passed | Every known application grid classified from its physical header; no filename classification. |
| corpus.kba_en_dash | frozen_54_corpus | metadata | passed | RZ KBA – P spelling is captured with its original source. |
| corpus.native_application_geometry | frozen_54_corpus | geometry | passed | All 6,748 application data cells reproduce native finite-length enclosing segments. |
| corpus.no_mixed_family | frozen_54_corpus | roles | passed | No document mixes incompatible application header forms. |
| corpus.ordered_text_accounting | frozen_54_corpus | source_integrity | passed | All native inventory lines have ordered source identity and a typed-reference, physical-table, prior-review, blank or explicit-open reason; this is accounting, not semantic closure. |
| corpus.pair_link_provenance | frozen_54_corpus | pairing | passed | Pair records retain both printed sizes and exact document-local row-code reference. This does not prove every fitment restriction. |
| corpus.physical_source_cells | frozen_54_corpus | geometry | passed | Every application raw field equals its own captured physical cell, including empty cells; no neighbour carry-over. |
| corpus.power_values | frozen_54_corpus | power | passed | Every power record equals its source-only parse, preserving list/range/parenthesis distinction. |
| corpus.profile_links | frozen_54_corpus | profiles | passed | Every stored profile link has its exact printed target and source row-code; scope review remains separate. |
| corpus.report_section_compatibility | frozen_54_corpus | general | passed | New general/source sections use their own typed table; the existing report-section contract and worksheet renderer remain compatible. |
| corpus.source_hashes | frozen_54_corpus | source_integrity | passed | All embedded original source PDF hashes still equal their document identities. |
| corpus.steel_technical_rows | frozen_54_corpus | technical | passed | Both printed steel-wheel variant rows retain 625/615 kg, 1937 mm, ohne ring and unresolved 18/12; no impossible month. |
| corpus.table_glyph_rest | frozen_54_corpus | geometry | passed | No captured table glyph remains unassigned in the stored independent grid verification. |
| corpus.typed_document_metadata | frozen_54_corpus | metadata | passed | Typed report/ABE/service/date/party values have explicit label or name and native source lines. |
| corpus.tyre_values | frozen_54_corpus | tyres | passed | All structured tyre values reproduce their own source tyre cells, with bounded load/size fields. |
| corpus.unparsed_values_retained | frozen_54_corpus | source_integrity | passed | Malformed or ambiguous printed values retain their source and explicit unresolved reason; no guessed correction. |
| date.full_year | synthetic_fixture | technical | passed | Explicit full year remains a full year. |
| date.no_18th_month | synthetic_fixture | technical | passed | Printed 18/12 is not a valid calendar-month token; no week convention is inferred. |
| date.year_not_guessed | synthetic_fixture | technical | passed | Two-digit year retains its literal century uncertainty. |
| geometry.native_segments_fixtures | synthetic_fixture | geometry | passed | Native geometry rectangles, finite edge coverage and segment joining have three independent assertions. |
| hardware.radius | synthetic_fixture | technical | passed | Radius and diameter remain different attributes. |
| hardware.suspect_preserved | synthetic_fixture | technical | passed | A suspect 60-mm printed ball diameter is not corrected or treated as radius. |
| hardware.unf | synthetic_fixture | technical | passed | Imperial thread literal retained. |
| header.A | synthetic_fixture | headers | passed | Physical header-cell roles handle wraps, bilingual lines and special columns. |
| header.A_wheel | synthetic_fixture | headers | passed | Physical header-cell roles handle wraps, bilingual lines and special columns. |
| header.A_wrap | synthetic_fixture | headers | passed | Physical header-cell roles handle wraps, bilingual lines and special columns. |
| header.B_bilingual | synthetic_fixture | headers | passed | Physical header-cell roles handle wraps, bilingual lines and special columns. |
| header.B_space | synthetic_fixture | headers | passed | Physical header-cell roles handle wraps, bilingual lines and special columns. |
| header.B_wrap | synthetic_fixture | headers | passed | Physical header-cell roles handle wraps, bilingual lines and special columns. |
| header.C | synthetic_fixture | headers | passed | Physical header-cell roles handle wraps, bilingual lines and special columns. |
| header.quarantine_two | synthetic_fixture | headers | passed | Never import a table with zero/two tyre columns as a guessed fitment table. |
| header.quarantine_zero | synthetic_fixture | headers | passed | Never import a table with zero/two tyre columns as a guessed fitment table. |
| metrics.never | synthetic_fixture | occurrence | passed | Never-expected families do not inflate the denominator. |
| metrics.rare_excluded | synthetic_fixture | occurrence | passed | 02 header rare-exclusion policy is computed separately. |
| metrics.rare_included | synthetic_fixture | occurrence | passed | 03 rare-inclusion policy is computed separately; no silent reconciliation. |
| namespace.numbered_local | synthetic_fixture | conditions | passed | Short local numbered clauses stay document-local. |
| namespace.numeric_does_not_override | synthetic_fixture | conditions | passed | Numeric code spelling alone cannot override the known B namespace or copy a numeric-family definition. |
| namespace.same_code_different_family | synthetic_fixture | conditions | passed | A10 spelling cannot select its semantic meaning across families. |
| namespace.unknown_family | synthetic_fixture | conditions | passed | Unknown family cannot select a namespace from a familiar-looking code. |
| namespace.verified_issuer_conflict | synthetic_fixture | conditions | passed | An explicitly verified contradictory annex-issuer context requires review, not a guessed namespace. |
| power.empty | synthetic_fixture | power | passed | An empty source cell is retained without inventing a power restriction. |
| power.engine_list | synthetic_fixture | power | passed | Lists, singleton and ranges remain different kinds. |
| power.list | synthetic_fixture | power | passed | Lists, singleton and ranges remain different kinds. |
| power.no_approval_fragment | synthetic_fixture | power | passed | An approval fragment is not a motor-power value. |
| power.parenthesis | synthetic_fixture | power | passed | Lists, singleton and ranges remain different kinds. |
| power.range | synthetic_fixture | power | passed | Lists, singleton and ranges remain different kinds. |
| power.single | synthetic_fixture | power | passed | Lists, singleton and ranges remain different kinds. |
| power.written | synthetic_fixture | power | passed | Lists, singleton and ranges remain different kinds. |
| power.year_not_plausible | synthetic_fixture | power | passed | A model-year-shaped range cannot pass the 15–700 kW plausibility check. |
| role.abe_impact | synthetic_fixture | roles | passed | Impact-test tyres cannot create application rows. |
| role.general | synthetic_fixture | roles | passed | A general part stays present without invented application rows. |
| role.unknown | synthetic_fixture | roles | passed | Unknown construction is quarantined. |
| type.comma | synthetic_fixture | identity | passed | Comma separates names only outside parentheses. |
| type.slash_is_not_alias | synthetic_fixture | identity | passed | Slash identity preserved; no guessed alias expansion. |
| type.stack_blank | synthetic_fixture | identity | passed | Type is anchored before approval; engine, year and trade-name continuations do not replace it. |
| type.stack_extras | synthetic_fixture | identity | passed | Type is anchored before approval; engine, year and trade-name continuations do not replace it. |
| type.stack_trailing_name | synthetic_fixture | identity | passed | Type is anchored before approval; engine, year and trade-name continuations do not replace it. |
| type.unbalanced_parentheses | synthetic_fixture | identity | passed | Wrapped parentheses join inside a name; distinct physical lines remain distinct types. |
| tyre.code_not_li | synthetic_fixture | tyres | passed | Tyre suffix is local to the source tyre cell; invalid load index is not accepted. |
| tyre.commercial | synthetic_fixture | tyres | passed | Commercial C suffix retained. |
| tyre.dash | synthetic_fixture | tyres | passed | Tyre suffix is local to the source tyre cell; invalid load index is not accepted. |
| tyre.highload | synthetic_fixture | tyres | passed | HL prefix retained. |
| tyre.legacy_hr | synthetic_fixture | tyres | passed | Tyre suffix is local to the source tyre cell; invalid load index is not accepted. |
| tyre.load | synthetic_fixture | tyres | passed | Tyre suffix is local to the source tyre cell; invalid load index is not accepted. |
| tyre.load_speed | synthetic_fixture | tyres | passed | Tyre suffix is local to the source tyre cell; invalid load index is not accepted. |
| tyre.winter_not_shared | synthetic_fixture | tyres | passed | M+S on one inline tyre cannot qualify another. |
| tyre.zr | synthetic_fixture | tyres | passed | Tyre suffix is local to the source tyre cell; invalid load index is not accepted. |