# Six-file Schema audit

The authoritative YAML files remain unchanged in Schema/. German quotations are preserved.

| File | Subject |
|---|---|
| 01_erkennung.yaml | Document roles, header families, code form, namespace and admission contracts |
| 02_felder_pflicht.yaml | Required data-field contracts |
| 03_felder_familienabhaengig.yaml | Family-dependent values, spellings, locations and exceptions |
| 04_abnahme.yaml | Learned/historical header vocabulary and observed zones |
| 05_abstand_und_versatz.yaml | Spacing/offset ambiguities and earlier reader limitations |
| 06_raster.yaml | Native drawn-grid geometry and its relationship to text parsing |

The ledger has 1,101 entries: 1,069 scalar values, 25 comment blocks and seven inline comments. Not every scalar is an independent executable rule; some are definitions, examples or historical census values.

Every entry records the original text/lines, implementation functions and code hashes, related test IDs, result scope, open reason and next action. Group-level test success is not a pass of every sentence in an entry.

English generated reports live in eintragbar-db/wheel-catalog-site/schema-audit/. The same evidence exists in the derived SQLite tables, with a machine-readable rule-ledger.json export.

Run the default check for a fresh native-geometry and corpus verification:

```text
python eintragbar-db/wheel-catalog-site/schema_rule_audit.py check
python eintragbar-db/wheel-catalog-site/schema_rule_final_report.py
```

The read-only inventory and show commands can inspect individual ledger entries. The learn command writes observed headings separately; it does not overwrite the original YAML or promote a new family automatically.

A new family still needs independent page-image review and explicit rule adoption. No external KBA authenticity lookup is implemented.
