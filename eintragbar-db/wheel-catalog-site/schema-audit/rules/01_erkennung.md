# Item-by-item audit: 01_erkennung.yaml

German source quotations are retained verbatim. Related tests are evidence for their stated scope, not automatic proof of every sentence in a clause.

## debad646262d: /@comment/1

Source: [01_erkennung.yaml, line 1](<../../../../Schema/01_erkennung.yaml#L1>), ending at line 24.

```text
=====================================================================
Eintragbar — Datenschema der Gutachten
Teil 1 von 3: ERKENNUNG — zu welcher Familie gehört ein Gutachten?

Stand: 2026-10-26 · gemessen an 1.133 Gutachten

WIE DIESE DATEI ZU LESEN IST. Sie beschreibt nicht, was der Leser
heute kann, sondern was in den Gutachten STEHT. Wo beides auseinander
geht, ist das ein offener Punkt, kein Fehler der Datei.

DREI ACHSEN, und sie sind NICHT dasselbe:
1. kopfform    — wie die Fahrzeugtabelle aufgebaut ist
2. codeform    — wie die Auflagenschlüssel aussehen
3. namensraum  — was ein Schlüssel BEDEUTET
Achse 1 und 2 laufen fast parallel (877 von 888, 200 von 206, 11 von
11). Achse 3 nicht: `A10` heisst im Raum ALPHA_RHEINLAND „nur
feingliedrige Schneeketten", im Raum ALPHA_RA „nur an der Innenseite
auswuchten". Zwei Räume zu verwechseln erzeugt eine FALSCHE Auflage
auf dem Werkstattblatt — deshalb ist der Namensraum eigenständig.

WAS NICHT GEHT: nach Dateinamen zu gruppieren. Gemessen widerlegt:
`2012-ABE-PSA-*` (507 Gutachten) trägt Kopfform A, `09-*` trägt
Kopfform B — der Name sagt über die Form nichts.
=====================================================================
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 559609adef75: /erkennung/reihenfolge/0

Source: [01_erkennung.yaml, line 27](<../../../../Schema/01_erkennung.yaml#L27>), ending at line 27.

```text
rolle
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /erkennung/reihenfolge/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /erkennung/reihenfolge/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## d18ef0ad006c: /erkennung/reihenfolge/1

Source: [01_erkennung.yaml, line 27](<../../../../Schema/01_erkennung.yaml#L27>), ending at line 27.

```text
kopfform
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /erkennung/reihenfolge/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /erkennung/reihenfolge/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 541504c7c435: /erkennung/reihenfolge/2

Source: [01_erkennung.yaml, line 27](<../../../../Schema/01_erkennung.yaml#L27>), ending at line 27.

```text
codeform
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /erkennung/reihenfolge/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /erkennung/reihenfolge/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## d7b1092ee9c8: /erkennung/reihenfolge/3

Source: [01_erkennung.yaml, line 27](<../../../../Schema/01_erkennung.yaml#L27>), ending at line 27.

```text
namensraum
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /erkennung/reihenfolge/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /erkennung/reihenfolge/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## dc03a0b6ad49: /erkennung/reihenfolge/4

Source: [01_erkennung.yaml, line 27](<../../../../Schema/01_erkennung.yaml#L27>), ending at line 27.

```text
pruefstelle
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /erkennung/reihenfolge/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /erkennung/reihenfolge/4 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0990e23ab333: /erkennung/grundsatz

Source: [01_erkennung.yaml, line 28](<../../../../Schema/01_erkennung.yaml#L28>), ending at line 33.

```text
Jedes Merkmal wird aus dem TEXT bestimmt, nie aus dem Dateinamen und nie aus dem Ordner. Lässt sich eines nicht bestimmen, wird das Gutachten als `unbestimmt` abgelegt und gemeldet — es wird nicht geraten.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /erkennung/grundsatz

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /erkennung/grundsatz before declaring full closure.

**SQLite targets:** No direct data-field target.

## f3dd7b0fbcad: /@comment/34

Source: [01_erkennung.yaml, line 34](<../../../../Schema/01_erkennung.yaml#L34>), ending at line 36.

```text
---------------------------------------------------------------------
Achse 0: Rolle — hat das Dokument überhaupt eine Fahrzeugtabelle?
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 10b260095f8b: /rolle/anlage/bedeutung

Source: [01_erkennung.yaml, line 39](<../../../../Schema/01_erkennung.yaml#L39>), ending at line 39.

```text
Gutachten mit Fahrzeugtabelle. Der Normalfall.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## 9821494eb41d: /rolle/anlage/erkennung

Source: [01_erkennung.yaml, line 40](<../../../../Schema/01_erkennung.yaml#L40>), ending at line 40.

```text
mindestens eine Kopfzeile aus `kopfform` gefunden
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /rolle/anlage/erkennung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /rolle/anlage/erkennung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 278a19e52ac8: /rolle/anlage/anzahl

Source: [01_erkennung.yaml, line 41](<../../../../Schema/01_erkennung.yaml#L41>), ending at line 41.

```text
1105
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 8b9008f98305: /rolle/allgemeiner_teil/bedeutung

Source: [01_erkennung.yaml, line 43](<../../../../Schema/01_erkennung.yaml#L43>), ending at line 46.

```text
Der technische Teil eines Gutachtens. Die Fahrzeugtabellen liegen in den Anlagen, die eigene Dateien sind. KEINE Fahrzeugzeilen zu finden ist hier das RICHTIGE Ergebnis, keine Lücke.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## a8eec5c45e59: /rolle/allgemeiner_teil/erkennung

Source: [01_erkennung.yaml, line 47](<../../../../Schema/01_erkennung.yaml#L47>), ending at line 49.

```text
keine Kopfzeile, aber Raddaten und Ausführungstabelle vorhanden; Dateiname endet typisch auf 100, 300, 400, 410, 610, 700

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /rolle/allgemeiner_teil/erkennung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /rolle/allgemeiner_teil/erkennung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 60cc6916e4bc: /rolle/allgemeiner_teil/anzahl

Source: [01_erkennung.yaml, line 50](<../../../../Schema/01_erkennung.yaml#L50>), ending at line 50.

```text
26
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## cc12116c4f23: /rolle/allgemeiner_teil/beispiele/0

Source: [01_erkennung.yaml, line 51](<../../../../Schema/01_erkennung.yaml#L51>), ending at line 51.

```text
64396100
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 7144aa4bd440: /rolle/allgemeiner_teil/beispiele/1

Source: [01_erkennung.yaml, line 51](<../../../../Schema/01_erkennung.yaml#L51>), ending at line 51.

```text
66365400
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 2122a52b3899: /rolle/allgemeiner_teil/beispiele/2

Source: [01_erkennung.yaml, line 51](<../../../../Schema/01_erkennung.yaml#L51>), ending at line 51.

```text
68764610
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 74671041db2c: /rolle/reine_abe/bedeutung

Source: [01_erkennung.yaml, line 53](<../../../../Schema/01_erkennung.yaml#L53>), ending at line 55.

```text
Allgemeine Betriebserlaubnis ohne Verwendungsbereich. Sagt selbst: „Verwendungsbereichsgutachten zu entnehmen".

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## a5a0c2eff959: /rolle/reine_abe/erkennung

Source: [01_erkennung.yaml, line 56](<../../../../Schema/01_erkennung.yaml#L56>), ending at line 56.

```text
Text enthält `Verwendungsbereichsgutachten zu entnehmen`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /rolle/reine_abe/erkennung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /rolle/reine_abe/erkennung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 9b6fdafeb186: /rolle/reine_abe/anzahl

Source: [01_erkennung.yaml, line 57](<../../../../Schema/01_erkennung.yaml#L57>), ending at line 57.

```text
1
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 2a41666a0190: /rolle/reine_abe/beispiele/0

Source: [01_erkennung.yaml, line 58](<../../../../Schema/01_erkennung.yaml#L58>), ending at line 58.

```text
AX100.8020_20_abe
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 393270805dea: /rolle/reine_abe/falle

Source: [01_erkennung.yaml, line 59](<../../../../Schema/01_erkennung.yaml#L59>), ending at line 62.

```text
Trägt Reifengrössen in der IMPACT-Prüftabelle (`Radlast (kg) | Reifengrösse | Datum | Ort`). Wer sie als Fahrzeugtabelle liest, erfindet Freigaben.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /rolle/reine_abe/falle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /rolle/reine_abe/falle before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6ad8fca1f5e3: /rolle/fremd/bedeutung

Source: [01_erkennung.yaml, line 64](<../../../../Schema/01_erkennung.yaml#L64>), ending at line 64.

```text
Gehört nicht in den Bestand.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## f56a09e634e3: /rolle/fremd/erkennung

Source: [01_erkennung.yaml, line 65](<../../../../Schema/01_erkennung.yaml#L65>), ending at line 67.

```text
Dateiname beginnt mit `Eintragbar___` — das sind von UNS erzeugte Werkstattblätter, die in den Gutachtenordner geraten sind.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /rolle/fremd/erkennung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /rolle/fremd/erkennung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8eb5eec44b94: /rolle/fremd/anzahl

Source: [01_erkennung.yaml, line 68](<../../../../Schema/01_erkennung.yaml#L68>), ending at line 68.

```text
1
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 78e1502aa026: /rolle/fremd/regel

Source: [01_erkennung.yaml, line 69](<../../../../Schema/01_erkennung.yaml#L69>), ending at line 69.

```text
beim Einlesen aussortieren, nicht auswerten
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /rolle/fremd/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /rolle/fremd/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 884e92a21e2e: /@comment/71

Source: [01_erkennung.yaml, line 71](<../../../../Schema/01_erkennung.yaml#L71>), ending at line 73.

```text
---------------------------------------------------------------------
Achse 1: Kopfform der Fahrzeugtabelle
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 04a89e5eae98: /kopfform/A_fahrzeugtyp/name

Source: [01_erkennung.yaml, line 76](<../../../../Schema/01_erkennung.yaml#L76>), ending at line 76.

```text
Fahrzeugtyp | Betriebserlaubnis | kW | Reifen
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## e22c7b297d10: /kopfform/A_fahrzeugtyp/anzahl

Source: [01_erkennung.yaml, line 77](<../../../../Schema/01_erkennung.yaml#L77>), ending at line 77.

```text
888
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 4f8da90869b1: /kopfform/A_fahrzeugtyp/anteil

Source: [01_erkennung.yaml, line 78](<../../../../Schema/01_erkennung.yaml#L78>), ending at line 78.

```text
78 %
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 0562ec3910d4: /kopfform/A_fahrzeugtyp/muster

Source: [01_erkennung.yaml, line 79](<../../../../Schema/01_erkennung.yaml#L79>), ending at line 79.

```text
^(\s*)(Fahrzeugtyp)\s+(Betriebserlaubnis)\s+(kW)\s+(Reifen)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/A_fahrzeugtyp/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/A_fahrzeugtyp/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## f81baf2275ef: /kopfform/A_fahrzeugtyp/spalten_aus_muster/identitaet

Source: [01_erkennung.yaml, line 81](<../../../../Schema/01_erkennung.yaml#L81>), ending at line 81.

```text
gruppe 2
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## b35c982ef186: /kopfform/A_fahrzeugtyp/spalten_aus_muster/genehmigung

Source: [01_erkennung.yaml, line 82](<../../../../Schema/01_erkennung.yaml#L82>), ending at line 82.

```text
gruppe 3
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## 903bde4fb06f: /kopfform/A_fahrzeugtyp/spalten_aus_muster/leistung

Source: [01_erkennung.yaml, line 83](<../../../../Schema/01_erkennung.yaml#L83>), ending at line 83.

```text
gruppe 4
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## 159f00c5a6ff: /kopfform/A_fahrzeugtyp/spalten_aus_muster/reifen

Source: [01_erkennung.yaml, line 84](<../../../../Schema/01_erkennung.yaml#L84>), ending at line 84.

```text
gruppe 5
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## 21fb833c7697: /kopfform/A_fahrzeugtyp/kopfzeilen

Source: [01_erkennung.yaml, line 85](<../../../../Schema/01_erkennung.yaml#L85>), ending at line 85.

```text
1
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/A_fahrzeugtyp/kopfzeilen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/A_fahrzeugtyp/kopfzeilen before declaring full closure.

**SQLite targets:** No direct data-field target.

## 585767a4005d: /kopfform/A_fahrzeugtyp/typisch_fuer/0

Source: [01_erkennung.yaml, line 86](<../../../../Schema/01_erkennung.yaml#L86>), ending at line 86.

```text
ALCAR WHEELS
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 63eec8db0287: /kopfform/A_fahrzeugtyp/typisch_fuer/1

Source: [01_erkennung.yaml, line 86](<../../../../Schema/01_erkennung.yaml#L86>), ending at line 86.

```text
TÜV AUSTRIA
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## bf1be20d4644: /kopfform/A_fahrzeugtyp/typisch_fuer/2

Source: [01_erkennung.yaml, line 86](<../../../../Schema/01_erkennung.yaml#L86>), ending at line 86.

```text
Dateinamen 366-*
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 6aff899b7668: /kopfform/A_fahrzeugtyp/typisch_fuer/3

Source: [01_erkennung.yaml, line 86](<../../../../Schema/01_erkennung.yaml#L86>), ending at line 86.

```text
6xxxxxxx
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 9e7e358c7e88: /kopfform/A_fahrzeugtyp/typisch_fuer/4

Source: [01_erkennung.yaml, line 86](<../../../../Schema/01_erkennung.yaml#L86>), ending at line 86.

```text
2012-ABE-PSA-*
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 3d80af259776: /kopfform/B_handelsbezeichnung/name

Source: [01_erkennung.yaml, line 88](<../../../../Schema/01_erkennung.yaml#L88>), ending at line 88.

```text
Handelsbezeichnung | kW-Bereich | Reifen
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## aba09143f454: /kopfform/B_handelsbezeichnung/anzahl

Source: [01_erkennung.yaml, line 89](<../../../../Schema/01_erkennung.yaml#L89>), ending at line 89.

```text
206
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 96972ad63fae: /kopfform/B_handelsbezeichnung/anteil

Source: [01_erkennung.yaml, line 90](<../../../../Schema/01_erkennung.yaml#L90>), ending at line 90.

```text
18 %
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## ee3b112534dc: /kopfform/B_handelsbezeichnung/muster

Source: [01_erkennung.yaml, line 91](<../../../../Schema/01_erkennung.yaml#L91>), ending at line 91.

```text
^(\s*)(Handelsbezeichnung)\s+(kW(?:[-\s]*Bereich)?-?)\s+(Reifen)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/B_handelsbezeichnung/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/B_handelsbezeichnung/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## 172b36c185d9: /kopfform/B_handelsbezeichnung/spalten_aus_muster/identitaet

Source: [01_erkennung.yaml, line 93](<../../../../Schema/01_erkennung.yaml#L93>), ending at line 93.

```text
gruppe 2
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## a91614568e55: /kopfform/B_handelsbezeichnung/spalten_aus_muster/leistung

Source: [01_erkennung.yaml, line 94](<../../../../Schema/01_erkennung.yaml#L94>), ending at line 94.

```text
gruppe 3
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## 6fbe2e61e178: /kopfform/B_handelsbezeichnung/spalten_aus_muster/reifen

Source: [01_erkennung.yaml, line 95](<../../../../Schema/01_erkennung.yaml#L95>), ending at line 95.

```text
gruppe 4
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## 15c73bfa4597: /kopfform/B_handelsbezeichnung/kopfzeilen

Source: [01_erkennung.yaml, line 96](<../../../../Schema/01_erkennung.yaml#L96>), ending at line 96.

```text
3
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/B_handelsbezeichnung/kopfzeilen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/B_handelsbezeichnung/kopfzeilen before declaring full closure.

**SQLite targets:** No direct data-field target.

## f325be1bba63: /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/0

Source: [01_erkennung.yaml, line 97](<../../../../Schema/01_erkennung.yaml#L97>), ending at line 97.

```text
Fahrzeug-Typ
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## be177773edcb: /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/1

Source: [01_erkennung.yaml, line 97](<../../../../Schema/01_erkennung.yaml#L97>), ending at line 97.

```text
ABE/EWG-Nr.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## a660b046e9c1: /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/2

Source: [01_erkennung.yaml, line 97](<../../../../Schema/01_erkennung.yaml#L97>), ending at line 97.

```text
Hinweise
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/B_handelsbezeichnung/weitere_kopfzeilen/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 5fa60219e6f7: /kopfform/B_handelsbezeichnung/falle

Source: [01_erkennung.yaml, line 98](<../../../../Schema/01_erkennung.yaml#L98>), ending at line 103.

```text
`kW-Bereich` bricht um: `kW-` in Zeile 1, `Bereich` in Zeile 2 unter `Fahrzeug-Typ`. Manche schreiben `kW Bereich` mit Leerzeichen. Ein strenges Muster verliert 13 Gutachten, darunter eines mit 71 Reifengrössen — und sie sehen aus wie eine eigene Familie, die es nicht gibt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/B_handelsbezeichnung/falle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/B_handelsbezeichnung/falle before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8e0749ae0299: /kopfform/B_handelsbezeichnung/typisch_fuer/0

Source: [01_erkennung.yaml, line 104](<../../../../Schema/01_erkennung.yaml#L104>), ending at line 104.

```text
TÜV Rheinland
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## d73420b9b9f3: /kopfform/B_handelsbezeichnung/typisch_fuer/1

Source: [01_erkennung.yaml, line 104](<../../../../Schema/01_erkennung.yaml#L104>), ending at line 104.

```text
TZT Lambsheim
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## d766727d78fe: /kopfform/B_handelsbezeichnung/typisch_fuer/2

Source: [01_erkennung.yaml, line 104](<../../../../Schema/01_erkennung.yaml#L104>), ending at line 104.

```text
Dateinamen 55*
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## a355609eadac: /kopfform/B_handelsbezeichnung/typisch_fuer/3

Source: [01_erkennung.yaml, line 104](<../../../../Schema/01_erkennung.yaml#L104>), ending at line 104.

```text
09-*
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 202f02f8e4b9: /kopfform/B_handelsbezeichnung/typisch_fuer/4

Source: [01_erkennung.yaml, line 104](<../../../../Schema/01_erkennung.yaml#L104>), ending at line 104.

```text
13-*
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 49dd6caf7cd1: /kopfform/C_motorleistung/name

Source: [01_erkennung.yaml, line 106](<../../../../Schema/01_erkennung.yaml#L106>), ending at line 106.

```text
Motorleistung | Handelsbezeichnungen | zulässige Reifengrößen
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## 665bd40c3aff: /kopfform/C_motorleistung/anzahl

Source: [01_erkennung.yaml, line 107](<../../../../Schema/01_erkennung.yaml#L107>), ending at line 107.

```text
11
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 80b727da672e: /kopfform/C_motorleistung/anteil

Source: [01_erkennung.yaml, line 108](<../../../../Schema/01_erkennung.yaml#L108>), ending at line 108.

```text
1 %
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 507c442e0605: /kopfform/C_motorleistung/muster

Source: [01_erkennung.yaml, line 109](<../../../../Schema/01_erkennung.yaml#L109>), ending at line 109.

```text
^(\s*)(Motorleistung)\s+(Handelsbezeichnungen)\s+(zulässige Reifengrößen)(\s+)(Auflagen)?
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/C_motorleistung/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/C_motorleistung/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4bd227d02d96: /kopfform/C_motorleistung/spalten_aus_muster/leistung

Source: [01_erkennung.yaml, line 111](<../../../../Schema/01_erkennung.yaml#L111>), ending at line 111.

```text
gruppe 2
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## f80f984e9ec7: /kopfform/C_motorleistung/spalten_aus_muster/handelsbezeichnung

Source: [01_erkennung.yaml, line 112](<../../../../Schema/01_erkennung.yaml#L112>), ending at line 112.

```text
gruppe 3
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## 2089e5c86d0e: /kopfform/C_motorleistung/spalten_aus_muster/reifen

Source: [01_erkennung.yaml, line 113](<../../../../Schema/01_erkennung.yaml#L113>), ending at line 113.

```text
gruppe 4
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## 256962b3cdd7: /kopfform/C_motorleistung/spalten_aus_muster/auflagen

Source: [01_erkennung.yaml, line 114](<../../../../Schema/01_erkennung.yaml#L114>), ending at line 114.

```text
gruppe 6
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** No direct data-field target.

## ddbf19b12068: /kopfform/C_motorleistung/kopfzeilen

Source: [01_erkennung.yaml, line 115](<../../../../Schema/01_erkennung.yaml#L115>), ending at line 115.

```text
2
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/C_motorleistung/kopfzeilen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/C_motorleistung/kopfzeilen before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0834a7c43aa8: /kopfform/C_motorleistung/weitere_kopfzeilen/0

Source: [01_erkennung.yaml, line 116](<../../../../Schema/01_erkennung.yaml#L116>), ending at line 116.

```text
(kW)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/C_motorleistung/weitere_kopfzeilen/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/C_motorleistung/weitere_kopfzeilen/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 790a09757cd6: /kopfform/C_motorleistung/besonderheit

Source: [01_erkennung.yaml, line 117](<../../../../Schema/01_erkennung.yaml#L117>), ending at line 120.

```text
Die Fahrzeugtypen stehen NICHT in der Tabelle, sondern in einem eigenen Block `Typ(en): / ABE / EG-Genehmigung(en):` darüber. Alle Typen des Blocks gelten für alle Reifen der Tabelle.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/C_motorleistung/besonderheit

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/C_motorleistung/besonderheit before declaring full closure.

**SQLite targets:** No direct data-field target.

## 90d388f901e8: /kopfform/C_motorleistung/typ_block/beschreibung

Source: [01_erkennung.yaml, line 122](<../../../../Schema/01_erkennung.yaml#L122>), ending at line 126.

```text
Gemessen am 29.10. über alle 11 Gutachten: der Block steht in ZWEI Formen — in `RZ-066314` in seitenbreiten ZELLEN über dem Kopf, in `RA-001413` als freier TEXT NEBEN dem Rahmen, dessen Zeilen TIEFER liegen als die Oberkante des Tabellenkopfes.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## fa7caf236c91: /kopfform/C_motorleistung/typ_block/erkennung

Source: [01_erkennung.yaml, line 127](<../../../../Schema/01_erkennung.yaml#L127>), ending at line 130.

```text
An zwei gedruckten Marken, nicht an der Lage: die Zeile `Typ(en):`, und dass jede Blockzeile eine Genehmigungsnummer trägt. Die erste Zeile ohne eine beendet den Block.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/C_motorleistung/typ_block/erkennung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/C_motorleistung/typ_block/erkennung before declaring full closure.

**SQLite targets:** No direct data-field target.

## e2f53d058dec: /kopfform/C_motorleistung/typ_block/falle

Source: [01_erkennung.yaml, line 131](<../../../../Schema/01_erkennung.yaml#L131>), ending at line 135.

```text
Die rechte Spalte des Blocks führt auch NATIONALE Nummern (`L765`, `L766`). Sie sind Genehmigungen, keine zweite Typspalte. Dieselbe Form hat der Bestand anderswo zum Fahrzeugtyp gemacht: `L320`, `G363`, `G517`, `F772`.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/C_motorleistung/typ_block/falle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/C_motorleistung/typ_block/falle before declaring full closure.

**SQLite targets:** No direct data-field target.

## 931216fd0e2b: /kopfform/C_motorleistung/typ_block/wirkung

Source: [01_erkennung.yaml, line 136](<../../../../Schema/01_erkennung.yaml#L136>), ending at line 140.

```text
Vorher 0 Fahrzeugtypen aus 11 Gutachten mit 23 Tabellenseiten, nachher 206 Paare. Der Bestand führt für diese Familie 6 Paare, und alle 6 sind falsch (`W906`, `W907` — aus dem Fliesstext der Handelsbezeichnung, nicht aus dem Block). FALLSTRICKE 6.61.

```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 7c3ce48b7db2: /kopfform/C_motorleistung/typisch_fuer/0

Source: [01_erkennung.yaml, line 141](<../../../../Schema/01_erkennung.yaml#L141>), ending at line 141.

```text
Dateinamen RA-*
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 05fbd97dd5c7: /kopfform/C_motorleistung/typisch_fuer/1

Source: [01_erkennung.yaml, line 141](<../../../../Schema/01_erkennung.yaml#L141>), ending at line 141.

```text
RZ-*
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## bf4a4abc4e25: /kopfform/unbestimmt/anzahl

Source: [01_erkennung.yaml, line 143](<../../../../Schema/01_erkennung.yaml#L143>), ending at line 143.

```text
28
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 1de2e38d63c1: /kopfform/unbestimmt/regel

Source: [01_erkennung.yaml, line 144](<../../../../Schema/01_erkennung.yaml#L144>), ending at line 149.

```text
Keine der drei Kopfzeilen gefunden. Erst `rolle` prüfen: 27 davon sind allgemeiner Teil oder reine ABE und haben RICHTIGERWEISE keine Tabelle. Bleibt eines übrig, das Reifengrössen trägt, ist es eine NEUE Kopfform — dann Abschnitt `neue_familie` unten.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /kopfform/unbestimmt/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /kopfform/unbestimmt/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3db967c9c016: /@comment/150

Source: [01_erkennung.yaml, line 150](<../../../../Schema/01_erkennung.yaml#L150>), ending at line 152.

```text
---------------------------------------------------------------------
Achse 2: Codeform — wie der Auflagenschlüssel aussieht
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 03b8e8898aa2: /codeform/numerisch_klammer/beispiel

Source: [01_erkennung.yaml, line 155](<../../../../Schema/01_erkennung.yaml#L155>), ending at line 155.

```text
10B) Die mit „M+S" gekennzeichneten Reifen ...
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /codeform/numerisch_klammer/beispiel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /codeform/numerisch_klammer/beispiel before declaring full closure.

**SQLite targets:** No direct data-field target.

## d22a00c6d1e1: /codeform/numerisch_klammer/muster

Source: [01_erkennung.yaml, line 156](<../../../../Schema/01_erkennung.yaml#L156>), ending at line 156.

```text
^\s*(\d{2,3}[A-Z]?)\)\s+[A-ZÄÖÜ]
```

**Status:** Schema/source conflict remains open.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** The stated regex does not accept 5ET, although Schema NUMERISCH lists it and the corpus contains it. Reader uses document-local wider code handling.

**Required next action:** Retain the source value and both competing rules; update the Schema only after explicitly resolving the contradiction.

**SQLite targets:** No direct data-field target.

## 6dbb947c90d1: /codeform/numerisch_klammer/anzahl

Source: [01_erkennung.yaml, line 157](<../../../../Schema/01_erkennung.yaml#L157>), ending at line 157.

```text
882
```

**Status:** Historical reference or example.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## bcc18a468a54: /codeform/numerisch_klammer/gehoert_zu_kopfform/0

Source: [01_erkennung.yaml, line 158](<../../../../Schema/01_erkennung.yaml#L158>), ending at line 158.

```text
A_fahrzeugtyp
```

**Status:** Historical reference or example.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 7f66cfbc0923: /codeform/numerisch_klammer/gehoert_zu_kopfform/1

Source: [01_erkennung.yaml, line 158](<../../../../Schema/01_erkennung.yaml#L158>), ending at line 158.

```text
B_handelsbezeichnung
```

**Status:** Historical reference or example.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 8d2dcc268041: /codeform/numerisch_blank/beispiel

Source: [01_erkennung.yaml, line 160](<../../../../Schema/01_erkennung.yaml#L160>), ending at line 160.

```text
10B   Die  mindestens  erforderlichen ...
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /codeform/numerisch_blank/beispiel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /codeform/numerisch_blank/beispiel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 1a073ba170a9: /codeform/numerisch_blank/muster

Source: [01_erkennung.yaml, line 161](<../../../../Schema/01_erkennung.yaml#L161>), ending at line 161.

```text
^\s*(\d{2,3}[A-Z]?)\s{2,}[A-ZÄÖÜ][a-zäöü]
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /codeform/numerisch_blank/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /codeform/numerisch_blank/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## a301434cbfcf: /codeform/numerisch_blank/anzahl

Source: [01_erkennung.yaml, line 162](<../../../../Schema/01_erkennung.yaml#L162>), ending at line 162.

```text
9
```

**Status:** Historical reference or example.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## a916876b0e5d: /codeform/numerisch_blank/hinweis

Source: [01_erkennung.yaml, line 163](<../../../../Schema/01_erkennung.yaml#L163>), ending at line 166.

```text
Dieselben Schlüssel wie `numerisch_klammer`, nur ohne Klammer — das kommt von der verschobenen Schrift, die pdftotext anders ausgibt. KEIN eigener Namensraum.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /codeform/numerisch_blank/hinweis

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /codeform/numerisch_blank/hinweis before declaring full closure.

**SQLite targets:** No direct data-field target.

## ce971ab6b62d: /codeform/alpha_buchstabe_zahl/beispiel

Source: [01_erkennung.yaml, line 168](<../../../../Schema/01_erkennung.yaml#L168>), ending at line 168.

```text
K1a Die Radabdeckung an Achse 1 ist durch Ausstellen ...
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /codeform/alpha_buchstabe_zahl/beispiel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /codeform/alpha_buchstabe_zahl/beispiel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 67dfbaca9706: /codeform/alpha_buchstabe_zahl/muster

Source: [01_erkennung.yaml, line 169](<../../../../Schema/01_erkennung.yaml#L169>), ending at line 169.

```text
^\s*([A-Z]\d{1,3}[a-z]?)\s+[A-ZÄÖÜ][a-zäöü]
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /codeform/alpha_buchstabe_zahl/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /codeform/alpha_buchstabe_zahl/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## a5e430641cca: /codeform/alpha_buchstabe_zahl/anzahl

Source: [01_erkennung.yaml, line 170](<../../../../Schema/01_erkennung.yaml#L170>), ending at line 170.

```text
200
```

**Status:** Historical reference or example.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 3543515eeedc: /codeform/alpha_buchstabe_zahl/gehoert_zu_kopfform/0

Source: [01_erkennung.yaml, line 171](<../../../../Schema/01_erkennung.yaml#L171>), ending at line 171.

```text
B_handelsbezeichnung
```

**Status:** Historical reference or example.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 17112a9c8ee9: /codeform/alpha_klammer/beispiel

Source: [01_erkennung.yaml, line 173](<../../../../Schema/01_erkennung.yaml#L173>), ending at line 173.

```text
A02) bis A10)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /codeform/alpha_klammer/beispiel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /codeform/alpha_klammer/beispiel before declaring full closure.

**SQLite targets:** No direct data-field target.

## aae00bd445b2: /codeform/alpha_klammer/muster

Source: [01_erkennung.yaml, line 174](<../../../../Schema/01_erkennung.yaml#L174>), ending at line 174.

```text
^\s*([A-Z]{1,3}\d{1,3}[a-z]?)\)\s
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /codeform/alpha_klammer/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /codeform/alpha_klammer/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## 08fa2ccd58a2: /codeform/alpha_klammer/anzahl

Source: [01_erkennung.yaml, line 175](<../../../../Schema/01_erkennung.yaml#L175>), ending at line 175.

```text
11
```

**Status:** Historical reference or example.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 6c9edf617b5c: /codeform/alpha_klammer/gehoert_zu_kopfform/0

Source: [01_erkennung.yaml, line 176](<../../../../Schema/01_erkennung.yaml#L176>), ending at line 176.

```text
C_motorleistung
```

**Status:** Historical reference or example.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## b0b1d9fdc7f9: /@comment/178

Source: [01_erkennung.yaml, line 178](<../../../../Schema/01_erkennung.yaml#L178>), ending at line 180.

```text
---------------------------------------------------------------------
Achse 3: Namensraum — was ein Schlüssel BEDEUTET
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 43be768f6791: /namensraum/grundsatz

Source: [01_erkennung.yaml, line 182](<../../../../Schema/01_erkennung.yaml#L182>), ending at line 186.

```text
Der Namensraum ist NICHT aus der Codeform ableitbar. `A10` gibt es in zwei Räumen mit völlig verschiedener Bedeutung. Er wird aus der Kopfform plus der Prüfstelle bestimmt und MUSS je Gutachten festgehalten werden.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/grundsatz

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/grundsatz before declaring full closure.

**SQLite targets:** No direct data-field target.

## 06f82e9f2126: /namensraum/NUMERISCH/codes/0

Source: [01_erkennung.yaml, line 188](<../../../../Schema/01_erkennung.yaml#L188>), ending at line 188.

```text
10B
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/NUMERISCH/codes/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/NUMERISCH/codes/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## b379e287dc88: /namensraum/NUMERISCH/codes/1

Source: [01_erkennung.yaml, line 188](<../../../../Schema/01_erkennung.yaml#L188>), ending at line 188.

```text
11A
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/NUMERISCH/codes/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/NUMERISCH/codes/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## bfe71643fbb4: /namensraum/NUMERISCH/codes/2

Source: [01_erkennung.yaml, line 188](<../../../../Schema/01_erkennung.yaml#L188>), ending at line 188.

```text
24J
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/NUMERISCH/codes/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/NUMERISCH/codes/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 86ab509283b7: /namensraum/NUMERISCH/codes/3

Source: [01_erkennung.yaml, line 188](<../../../../Schema/01_erkennung.yaml#L188>), ending at line 188.

```text
247
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/NUMERISCH/codes/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/NUMERISCH/codes/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## fd45b4d9d08a: /namensraum/NUMERISCH/codes/4

Source: [01_erkennung.yaml, line 188](<../../../../Schema/01_erkennung.yaml#L188>), ending at line 188.

```text
5ET
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/NUMERISCH/codes/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/NUMERISCH/codes/4 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 18dd51335eee: /namensraum/NUMERISCH/codes/5

Source: [01_erkennung.yaml, line 188](<../../../../Schema/01_erkennung.yaml#L188>), ending at line 188.

```text
76S
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/NUMERISCH/codes/5

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/NUMERISCH/codes/5 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0e3907fb1104: /namensraum/NUMERISCH/umfang

Source: [01_erkennung.yaml, line 189](<../../../../Schema/01_erkennung.yaml#L189>), ending at line 189.

```text
690 Schlüssel mit Wortlaut
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## d9b9a55b1b98: /namensraum/NUMERISCH/kopfform

Source: [01_erkennung.yaml, line 190](<../../../../Schema/01_erkennung.yaml#L190>), ending at line 190.

```text
A_fahrzeugtyp
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/NUMERISCH/kopfform

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/NUMERISCH/kopfform before declaring full closure.

**SQLite targets:** No direct data-field target.

## b15f5db9a5e8: /namensraum/ALPHA_RHEINLAND/codes/0

Source: [01_erkennung.yaml, line 192](<../../../../Schema/01_erkennung.yaml#L192>), ending at line 192.

```text
A01
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RHEINLAND/codes/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RHEINLAND/codes/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7ccb2d791268: /namensraum/ALPHA_RHEINLAND/codes/1

Source: [01_erkennung.yaml, line 192](<../../../../Schema/01_erkennung.yaml#L192>), ending at line 192.

```text
A12
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RHEINLAND/codes/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RHEINLAND/codes/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 011db92119cf: /namensraum/ALPHA_RHEINLAND/codes/2

Source: [01_erkennung.yaml, line 192](<../../../../Schema/01_erkennung.yaml#L192>), ending at line 192.

```text
K1a
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RHEINLAND/codes/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RHEINLAND/codes/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## ba988cc17c7a: /namensraum/ALPHA_RHEINLAND/codes/3

Source: [01_erkennung.yaml, line 192](<../../../../Schema/01_erkennung.yaml#L192>), ending at line 192.

```text
K2b
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RHEINLAND/codes/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RHEINLAND/codes/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 5b12bc85ffc1: /namensraum/ALPHA_RHEINLAND/codes/4

Source: [01_erkennung.yaml, line 192](<../../../../Schema/01_erkennung.yaml#L192>), ending at line 192.

```text
T87
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RHEINLAND/codes/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RHEINLAND/codes/4 before declaring full closure.

**SQLite targets:** No direct data-field target.

## e06d058f4fdc: /namensraum/ALPHA_RHEINLAND/codes/5

Source: [01_erkennung.yaml, line 192](<../../../../Schema/01_erkennung.yaml#L192>), ending at line 192.

```text
G01
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RHEINLAND/codes/5

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RHEINLAND/codes/5 before declaring full closure.

**SQLite targets:** No direct data-field target.

## f9ad570fd4c8: /namensraum/ALPHA_RHEINLAND/codes/6

Source: [01_erkennung.yaml, line 192](<../../../../Schema/01_erkennung.yaml#L192>), ending at line 192.

```text
M+S
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RHEINLAND/codes/6

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RHEINLAND/codes/6 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 82fc0d043d02: /namensraum/ALPHA_RHEINLAND/umfang

Source: [01_erkennung.yaml, line 193](<../../../../Schema/01_erkennung.yaml#L193>), ending at line 193.

```text
270 Schlüssel mit Wortlaut
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## 2afacf4ca642: /namensraum/ALPHA_RHEINLAND/kopfform

Source: [01_erkennung.yaml, line 194](<../../../../Schema/01_erkennung.yaml#L194>), ending at line 194.

```text
B_handelsbezeichnung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RHEINLAND/kopfform

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RHEINLAND/kopfform before declaring full closure.

**SQLite targets:** No direct data-field target.

## e8da0d5474a8: /namensraum/ALPHA_RA/codes/0

Source: [01_erkennung.yaml, line 196](<../../../../Schema/01_erkennung.yaml#L196>), ending at line 196.

```text
A02
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/codes/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/codes/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6512f98a9dc8: /namensraum/ALPHA_RA/codes/1

Source: [01_erkennung.yaml, line 196](<../../../../Schema/01_erkennung.yaml#L196>), ending at line 196.

```text
A93
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/codes/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/codes/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## ea87f17898e5: /namensraum/ALPHA_RA/codes/2

Source: [01_erkennung.yaml, line 196](<../../../../Schema/01_erkennung.yaml#L196>), ending at line 196.

```text
A93a
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/codes/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/codes/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## dd27b6181037: /namensraum/ALPHA_RA/codes/3

Source: [01_erkennung.yaml, line 196](<../../../../Schema/01_erkennung.yaml#L196>), ending at line 196.

```text
T99
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/codes/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/codes/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2f78f45d0bbf: /namensraum/ALPHA_RA/codes/4

Source: [01_erkennung.yaml, line 196](<../../../../Schema/01_erkennung.yaml#L196>), ending at line 196.

```text
T103
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/codes/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/codes/4 before declaring full closure.

**SQLite targets:** No direct data-field target.

## c0dd9224279e: /namensraum/ALPHA_RA/codes/5

Source: [01_erkennung.yaml, line 196](<../../../../Schema/01_erkennung.yaml#L196>), ending at line 196.

```text
GDX
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/codes/5

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/codes/5 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8cb4ae5cc6c9: /namensraum/ALPHA_RA/codes/6

Source: [01_erkennung.yaml, line 196](<../../../../Schema/01_erkennung.yaml#L196>), ending at line 196.

```text
K01
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/codes/6

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/codes/6 before declaring full closure.

**SQLite targets:** No direct data-field target.

## ef6f2cf74b61: /namensraum/ALPHA_RA/codes/7

Source: [01_erkennung.yaml, line 196](<../../../../Schema/01_erkennung.yaml#L196>), ending at line 196.

```text
N255
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/codes/7

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/codes/7 before declaring full closure.

**SQLite targets:** No direct data-field target.

## cf5e90695d5b: /namensraum/ALPHA_RA/umfang

Source: [01_erkennung.yaml, line 197](<../../../../Schema/01_erkennung.yaml#L197>), ending at line 197.

```text
23 Schlüssel mit Wortlaut
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## 24103c87f5c1: /namensraum/ALPHA_RA/kopfform

Source: [01_erkennung.yaml, line 198](<../../../../Schema/01_erkennung.yaml#L198>), ending at line 198.

```text
C_motorleistung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/ALPHA_RA/kopfform

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/ALPHA_RA/kopfform before declaring full closure.

**SQLite targets:** No direct data-field target.

## db7089f6cb7e: /namensraum/bekannte_kollisionen/0/code

Source: [01_erkennung.yaml, line 200](<../../../../Schema/01_erkennung.yaml#L200>), ending at line 200.

```text
A10
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/0/code

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/0/code before declaring full closure.

**SQLite targets:** No direct data-field target.

## 363fcd90d480: /namensraum/bekannte_kollisionen/0/ALPHA_RHEINLAND

Source: [01_erkennung.yaml, line 201](<../../../../Schema/01_erkennung.yaml#L201>), ending at line 201.

```text
nur feingliedrige Schneeketten zulässig
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/0/ALPHA_RHEINLAND

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/0/ALPHA_RHEINLAND before declaring full closure.

**SQLite targets:** No direct data-field target.

## 390a5fe09788: /namensraum/bekannte_kollisionen/0/ALPHA_RA

Source: [01_erkennung.yaml, line 202](<../../../../Schema/01_erkennung.yaml#L202>), ending at line 202.

```text
Räder nur an der Innenseite mit Klebegewichten auswuchten
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/0/ALPHA_RA

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/0/ALPHA_RA before declaring full closure.

**SQLite targets:** No direct data-field target.

## eb4e47a81153: /namensraum/bekannte_kollisionen/1/code

Source: [01_erkennung.yaml, line 203](<../../../../Schema/01_erkennung.yaml#L203>), ending at line 203.

```text
A06
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/1/code

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/1/code before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8c3a57eb412f: /namensraum/bekannte_kollisionen/1/ALPHA_RHEINLAND

Source: [01_erkennung.yaml, line 204](<../../../../Schema/01_erkennung.yaml#L204>), ending at line 204.

```text
Mindesteinschraubtiefen der Radschrauben
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/1/ALPHA_RHEINLAND

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/1/ALPHA_RHEINLAND before declaring full closure.

**SQLite targets:** No direct data-field target.

## 806fffd8f548: /namensraum/bekannte_kollisionen/1/ALPHA_RA

Source: [01_erkennung.yaml, line 205](<../../../../Schema/01_erkennung.yaml#L205>), ending at line 205.

```text
bei Ersatz-/Notrad die serienmässigen Befestigungsteile
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/1/ALPHA_RA

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/1/ALPHA_RA before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6bcd9fcca44d: /namensraum/bekannte_kollisionen/2/code

Source: [01_erkennung.yaml, line 206](<../../../../Schema/01_erkennung.yaml#L206>), ending at line 206.

```text
A07
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/2/code

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/2/code before declaring full closure.

**SQLite targets:** No direct data-field target.

## 5dba59022280: /namensraum/bekannte_kollisionen/2/ALPHA_RHEINLAND

Source: [01_erkennung.yaml, line 207](<../../../../Schema/01_erkennung.yaml#L207>), ending at line 207.

```text
nur die Befestigungsmittel aus der Tabelle
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/2/ALPHA_RHEINLAND

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/2/ALPHA_RHEINLAND before declaring full closure.

**SQLite targets:** No direct data-field target.

## 698d08a1659f: /namensraum/bekannte_kollisionen/2/ALPHA_RA

Source: [01_erkennung.yaml, line 208](<../../../../Schema/01_erkennung.yaml#L208>), ending at line 208.

```text
Hinweis auf den vorgeschriebenen Reifendruck
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/2/ALPHA_RA

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/2/ALPHA_RA before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8edc8020b2d9: /namensraum/bekannte_kollisionen/3/code

Source: [01_erkennung.yaml, line 209](<../../../../Schema/01_erkennung.yaml#L209>), ending at line 209.

```text
A11
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/3/code

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/3/code before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7193e813cc16: /namensraum/bekannte_kollisionen/3/ALPHA_RHEINLAND

Source: [01_erkennung.yaml, line 210](<../../../../Schema/01_erkennung.yaml#L210>), ending at line 210.

```text
nur feingliedrige Schneeketten
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/3/ALPHA_RHEINLAND

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/3/ALPHA_RHEINLAND before declaring full closure.

**SQLite targets:** No direct data-field target.

## ed3621dd5167: /namensraum/bekannte_kollisionen/3/ALPHA_RA

Source: [01_erkennung.yaml, line 211](<../../../../Schema/01_erkennung.yaml#L211>), ending at line 211.

```text
auch zulässig an Fahrzeugen mit Hybridantrieb
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/3/ALPHA_RA

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/3/ALPHA_RA before declaring full closure.

**SQLite targets:** No direct data-field target.

## fdf4d9656963: /namensraum/bekannte_kollisionen/4/code

Source: [01_erkennung.yaml, line 212](<../../../../Schema/01_erkennung.yaml#L212>), ending at line 212.

```text
T98
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/4/code

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/4/code before declaring full closure.

**SQLite targets:** No direct data-field target.

## 44cec030919c: /namensraum/bekannte_kollisionen/4/ALPHA_RHEINLAND

Source: [01_erkennung.yaml, line 213](<../../../../Schema/01_erkennung.yaml#L213>), ending at line 213.

```text
Reifen (LI 98) nur bis zul. Achslast 1500 kg
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/4/ALPHA_RHEINLAND

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/4/ALPHA_RHEINLAND before declaring full closure.

**SQLite targets:** No direct data-field target.

## 69bc3409070b: /namensraum/bekannte_kollisionen/4/ALPHA_RA

Source: [01_erkennung.yaml, line 214](<../../../../Schema/01_erkennung.yaml#L214>), ending at line 214.

```text
nur bis max. Achslast 1500 kg bei LI 98
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/4/ALPHA_RA

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/4/ALPHA_RA before declaring full closure.

**SQLite targets:** No direct data-field target.

## 70052a14b5f2: /namensraum/bekannte_kollisionen/4/hinweis

Source: [01_erkennung.yaml, line 215](<../../../../Schema/01_erkennung.yaml#L215>), ending at line 215.

```text
hier dieselbe Sache, anders formuliert — aber nicht verlassen darauf
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/bekannte_kollisionen/4/hinweis

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/bekannte_kollisionen/4/hinweis before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2e50369d072b: /namensraum/im_bestand_falsch_geschnitten/PSA_ALPHA/befund

Source: [01_erkennung.yaml, line 218](<../../../../Schema/01_erkennung.yaml#L218>), ending at line 221.

```text
2 Gutachten. 92 Schlüssel mit ALPHA_RHEINLAND gemeinsam, 82 davon wortgleich, 8 blosse Formulierungsvarianten (`Räder`/`Sonderräder`), 2 Varianten derselben Regel.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/im_bestand_falsch_geschnitten/PSA_ALPHA/befund

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/im_bestand_falsch_geschnitten/PSA_ALPHA/befund before declaring full closure.

**SQLite targets:** No direct data-field target.

## b0caa314a533: /namensraum/im_bestand_falsch_geschnitten/PSA_ALPHA/urteil

Source: [01_erkennung.yaml, line 222](<../../../../Schema/01_erkennung.yaml#L222>), ending at line 222.

```text
IST ALPHA_RHEINLAND — zusammenlegen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/im_bestand_falsch_geschnitten/PSA_ALPHA/urteil

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/im_bestand_falsch_geschnitten/PSA_ALPHA/urteil before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2acaff041a6a: /namensraum/im_bestand_falsch_geschnitten/UNKNOWN/befund

Source: [01_erkennung.yaml, line 224](<../../../../Schema/01_erkennung.yaml#L224>), ending at line 227.

```text
4 Gutachten. Mischt zwei Räume: `11B`, `11G` stimmen mit NUMERISCH überein (32 von 57 wortgleich), `A01`, `A06` mit ALPHA_RA (8 von 10 wortgleich).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/im_bestand_falsch_geschnitten/UNKNOWN/befund

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/im_bestand_falsch_geschnitten/UNKNOWN/befund before declaring full closure.

**SQLite targets:** No direct data-field target.

## 489a03552ff2: /namensraum/im_bestand_falsch_geschnitten/UNKNOWN/urteil

Source: [01_erkennung.yaml, line 228](<../../../../Schema/01_erkennung.yaml#L228>), ending at line 228.

```text
je Gutachten auflösen, nicht als eigener Raum führen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /namensraum/im_bestand_falsch_geschnitten/UNKNOWN/urteil

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /namensraum/im_bestand_falsch_geschnitten/UNKNOWN/urteil before declaring full closure.

**SQLite targets:** No direct data-field target.

## cfec6c1d0202: /@comment/230

Source: [01_erkennung.yaml, line 230](<../../../../Schema/01_erkennung.yaml#L230>), ending at line 232.

```text
---------------------------------------------------------------------
Achse 4: Prüfstelle
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 99fd9b11626a: /pruefstelle/hinweis

Source: [01_erkennung.yaml, line 234](<../../../../Schema/01_erkennung.yaml#L234>), ending at line 238.

```text
Nur in 229 von 1.133 Gutachten im Text genannt. Als alleiniges Merkmal untauglich, als Bestätigung nützlich — und für die Frage, wessen Namensraum gilt, entscheidend, wenn Kopfform und Codeform sich widersprechen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /pruefstelle/hinweis

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /pruefstelle/hinweis before declaring full closure.

**SQLite targets:** No direct data-field target.

## fefb075734de: /pruefstelle/erkennung/TÜV Austria

Source: [01_erkennung.yaml, line 240](<../../../../Schema/01_erkennung.yaml#L240>), ending at line 240.

```text
T[ÜU]V\s*AUSTRIA
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /pruefstelle/erkennung/TÜV Austria

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /pruefstelle/erkennung/TÜV Austria before declaring full closure.

**SQLite targets:** No direct data-field target.

## 245edfecb30d: /pruefstelle/erkennung/TÜV Rheinland

Source: [01_erkennung.yaml, line 241](<../../../../Schema/01_erkennung.yaml#L241>), ending at line 241.

```text
T[ÜU]V\s*Rheinland
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /pruefstelle/erkennung/TÜV Rheinland

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /pruefstelle/erkennung/TÜV Rheinland before declaring full closure.

**SQLite targets:** No direct data-field target.

## c8dca52c3b6b: /pruefstelle/erkennung/TZT Lambsheim

Source: [01_erkennung.yaml, line 242](<../../../../Schema/01_erkennung.yaml#L242>), ending at line 242.

```text
TZT\s*Lambsheim
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /pruefstelle/erkennung/TZT Lambsheim

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /pruefstelle/erkennung/TZT Lambsheim before declaring full closure.

**SQLite targets:** No direct data-field target.

## f2b0476af175: /pruefstelle/erkennung/TÜV SÜD

Source: [01_erkennung.yaml, line 243](<../../../../Schema/01_erkennung.yaml#L243>), ending at line 243.

```text
T[ÜU]V\s*S[ÜU]D
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /pruefstelle/erkennung/TÜV SÜD

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /pruefstelle/erkennung/TÜV SÜD before declaring full closure.

**SQLite targets:** No direct data-field target.

## 193ffee54d3d: /pruefstelle/erkennung/DEKRA

Source: [01_erkennung.yaml, line 244](<../../../../Schema/01_erkennung.yaml#L244>), ending at line 244.

```text
\bDEKRA\b
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /pruefstelle/erkennung/DEKRA

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /pruefstelle/erkennung/DEKRA before declaring full closure.

**SQLite targets:** No direct data-field target.

## 1d3bb2dda91c: /pruefstelle/gemessen/nicht_genannt

Source: [01_erkennung.yaml, line 246](<../../../../Schema/01_erkennung.yaml#L246>), ending at line 246.

```text
904
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 86a12d66e3b6: /pruefstelle/gemessen/TÜV Rheinland

Source: [01_erkennung.yaml, line 247](<../../../../Schema/01_erkennung.yaml#L247>), ending at line 247.

```text
175
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 910af5f71808: /pruefstelle/gemessen/TÜV Austria

Source: [01_erkennung.yaml, line 248](<../../../../Schema/01_erkennung.yaml#L248>), ending at line 248.

```text
41
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 8cbbc52f2a94: /pruefstelle/gemessen/beide

Source: [01_erkennung.yaml, line 249](<../../../../Schema/01_erkennung.yaml#L249>), ending at line 249.

```text
11
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## e63dc1cda502: /pruefstelle/gemessen/sonstige

Source: [01_erkennung.yaml, line 250](<../../../../Schema/01_erkennung.yaml#L250>), ending at line 250.

```text
2
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## c42221fa5637: /@comment/252

Source: [01_erkennung.yaml, line 252](<../../../../Schema/01_erkennung.yaml#L252>), ending at line 254.

```text
---------------------------------------------------------------------
Eine neue Familie aufnehmen
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 06fae423f69c: /neue_familie/wann

Source: [01_erkennung.yaml, line 256](<../../../../Schema/01_erkennung.yaml#L256>), ending at line 259.

```text
Ein Gutachten trägt Reifengrössen in einer Tabelle, aber keine der drei Kopfzeilen trifft — UND es ist nach `rolle` weder allgemeiner Teil noch reine ABE noch fremd.

```

**Status:** Manual new-family workflow not triggered.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** The 54 sources use already known families. The six-step visual/new-family admission workflow is recorded; no new family is promoted by this run.

**Required next action:** Require the named page-image reviews and Schema update before accepting a genuinely new family.

**SQLite targets:** No direct data-field target.

## 9ac27537c936: /neue_familie/schritte/0/1

Source: [01_erkennung.yaml, line 261](<../../../../Schema/01_erkennung.yaml#L261>), ending at line 264.

```text
Seitenbild der Tabellenseite ansehen. Der Textauszug verliert die Linien, die die Zugehörigkeit tragen; welcher Wert zu welcher Zelle gehört, steht NUR im Bild.

```

**Status:** Manual new-family workflow not triggered.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** The 54 sources use already known families. The six-step visual/new-family admission workflow is recorded; no new family is promoted by this run.

**Required next action:** Require the named page-image reviews and Schema update before accepting a genuinely new family.

**SQLite targets:** No direct data-field target.

## 99349a2ec051: /neue_familie/schritte/1/2

Source: [01_erkennung.yaml, line 265](<../../../../Schema/01_erkennung.yaml#L265>), ending at line 268.

```text
Prüfen, ob es wirklich eine neue Form ist oder nur eine umgebrochene Kopfzeile einer bekannten. Das war bei 13 von 41 Gutachten der Fall — sie sahen wie eine vierte Familie aus.

```

**Status:** Manual new-family workflow not triggered.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** The 54 sources use already known families. The six-step visual/new-family admission workflow is recorded; no new family is promoted by this run.

**Required next action:** Require the named page-image reviews and Schema update before accepting a genuinely new family.

**SQLite targets:** No direct data-field target.

## b8a66dfee647: /neue_familie/schritte/2/3

Source: [01_erkennung.yaml, line 269](<../../../../Schema/01_erkennung.yaml#L269>), ending at line 269.

```text
Kopfzeile als Muster aufnehmen, mit benannten Spaltengruppen.
```

**Status:** Manual new-family workflow not triggered.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** The 54 sources use already known families. The six-step visual/new-family admission workflow is recorded; no new family is promoted by this run.

**Required next action:** Require the named page-image reviews and Schema update before accepting a genuinely new family.

**SQLite targets:** No direct data-field target.

## cf52b379cb53: /neue_familie/schritte/3/4

Source: [01_erkennung.yaml, line 270](<../../../../Schema/01_erkennung.yaml#L270>), ending at line 273.

```text
Codeform bestimmen und PRÜFEN, ob ihre Schlüssel mit einem bestehenden Namensraum kollidieren. Gleiche Schreibweise heisst NICHT gleiche Bedeutung.

```

**Status:** Manual new-family workflow not triggered.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** The 54 sources use already known families. The six-step visual/new-family admission workflow is recorded; no new family is promoted by this run.

**Required next action:** Require the named page-image reviews and Schema update before accepting a genuinely new family.

**SQLite targets:** No direct data-field target.

## 9aa3410f3955: /neue_familie/schritte/4/5

Source: [01_erkennung.yaml, line 274](<../../../../Schema/01_erkennung.yaml#L274>), ending at line 276.

```text
Teil 2 dieses Schemas je Angabe ergänzen: Ort, Vorkommen, Schreibweise, Fallstricke.

```

**Status:** Manual new-family workflow not triggered.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** The 54 sources use already known families. The six-step visual/new-family admission workflow is recorded; no new family is promoted by this run.

**Required next action:** Require the named page-image reviews and Schema update before accepting a genuinely new family.

**SQLite targets:** No direct data-field target.

## ad505005ea82: /neue_familie/schritte/5/6

Source: [01_erkennung.yaml, line 277](<../../../../Schema/01_erkennung.yaml#L277>), ending at line 280.

```text
An mindestens zwei Seitenbildern gegenprüfen, bevor die Regel gilt.

```

**Status:** Manual new-family workflow not triggered.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** The 54 sources use already known families. The six-step visual/new-family admission workflow is recorded; no new family is promoted by this run.

**Required next action:** Require the named page-image reviews and Schema update before accepting a genuinely new family.

**SQLite targets:** No direct data-field target.

## 08eed836edfc: /@comment/281

Source: [01_erkennung.yaml, line 281](<../../../../Schema/01_erkennung.yaml#L281>), ending at line 292.

```text
=====================================================================
UMBROCHENE KOPFZEILEN — gilt für ALLE Familien

Der häufigste Grund, eine Familie nicht zu erkennen, ist kein neues
Format, sondern eine Überschrift, die über zwei Zeilen läuft. Die
PDF-Textschicht gibt jede Zeile für sich aus; was im Bild EIN
Spaltenkopf ist, sind im Text zwei Zeilen.

GEMESSEN über 1.133 Gutachten: 8 Schreibweisen in Familie A,
8 in Familie B, 3 in Familie C. Alle sind unten aufgeführt; der
Leser muss jede treffen.
=====================================================================
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 5517907c4fbe: /umbrochene_kopfzeilen/grundsatz

Source: [01_erkennung.yaml, line 295](<../../../../Schema/01_erkennung.yaml#L295>), ending at line 299.

```text
Ein Muster für eine Kopfzeile wird NIE auf den genauen Wortlaut gebaut, sondern auf die Spaltennamen mit nachgiebigem Zwischenraum. Jedes Wort, das umbrechen kann, wird im Muster als trennbar behandelt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/grundsatz

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/grundsatz before declaring full closure.

**SQLite targets:** No direct data-field target.

## b09d36bb2261: /umbrochene_kopfzeilen/warum_das_zaehlt

Source: [01_erkennung.yaml, line 300](<../../../../Schema/01_erkennung.yaml#L300>), ending at line 304.

```text
13 Gutachten galten als vierte Familie, weil `kW-Bereich` zwischen die beiden Kopfzeilen umbrach. Eines davon trägt 71 Reifengrössen. Ein Zeichen Unterschied im Muster, 95 Fahrzeugzeilen Verlust.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/warum_das_zaehlt

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/warum_das_zaehlt before declaring full closure.

**SQLite targets:** No direct data-field target.

## c2f037fc0352: /umbrochene_kopfzeilen/A_fahrzeugtyp/gemessene_schreibweisen/0

Source: [01_erkennung.yaml, line 307](<../../../../Schema/01_erkennung.yaml#L307>), ending at line 307.

```text
Fahrzeugtyp Betriebserlaubnis | kW | Reifen | Auflagen zu Reifen | Auflagen   (13.963×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 840c66272574: /umbrochene_kopfzeilen/A_fahrzeugtyp/gemessene_schreibweisen/1

Source: [01_erkennung.yaml, line 308](<../../../../Schema/01_erkennung.yaml#L308>), ending at line 308.

```text
Fahrzeugtyp | Betriebserlaubnis | kW | Reifen | Auflagen | zu Reifen | Auflagen   (351×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 7d81563a80ba: /umbrochene_kopfzeilen/A_fahrzeugtyp/gemessene_schreibweisen/2

Source: [01_erkennung.yaml, line 309](<../../../../Schema/01_erkennung.yaml#L309>), ending at line 309.

```text
Fahrzeugtyp Betriebserlaubnis | kW | Reifen | Auflagen zu Reifen Auflagen   (165×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## e930b3596b5e: /umbrochene_kopfzeilen/A_fahrzeugtyp/gemessene_schreibweisen/3

Source: [01_erkennung.yaml, line 310](<../../../../Schema/01_erkennung.yaml#L310>), ending at line 310.

```text
Fahrzeugtyp Betriebserlaubnis kW | Reifen | Auflagen zu Reifen | Auflagen   (56×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## b457c3dae8f4: /umbrochene_kopfzeilen/A_fahrzeugtyp/gemessene_schreibweisen/4

Source: [01_erkennung.yaml, line 311](<../../../../Schema/01_erkennung.yaml#L311>), ending at line 311.

```text
Fahrzeugtyp Betriebserlaubnis | kW | Reifen | Auflagen   (11×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 3b4802cc0e66: /umbrochene_kopfzeilen/A_fahrzeugtyp/gemessene_schreibweisen/5

Source: [01_erkennung.yaml, line 312](<../../../../Schema/01_erkennung.yaml#L312>), ending at line 312.

```text
Fahrzeugtyp Betriebserlaubnis | kW | Reifen | Auflagen zu ReifenAuflagen   (8×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## d3a159242262: /umbrochene_kopfzeilen/A_fahrzeugtyp/gemessene_schreibweisen/6

Source: [01_erkennung.yaml, line 313](<../../../../Schema/01_erkennung.yaml#L313>), ending at line 313.

```text
Fahrzeugtyp Betriebserlaubnis kW | Reifen | Radgröße | Radaus- Hinweise   (6×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## dd2b7c0fb243: /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/0/was

Source: [01_erkennung.yaml, line 315](<../../../../Schema/01_erkennung.yaml#L315>), ending at line 315.

```text
`Auflagen zu Reifen` bricht zwischen `Auflagen` und `zu Reifen`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/0/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/0/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## 9de234c2b2dc: /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/0/folge

Source: [01_erkennung.yaml, line 316](<../../../../Schema/01_erkennung.yaml#L316>), ending at line 316.

```text
die Spaltenkante verschiebt sich, das kW-Fenster wird falsch begrenzt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/0/folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/0/folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2fdf8390b394: /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/1/was

Source: [01_erkennung.yaml, line 317](<../../../../Schema/01_erkennung.yaml#L317>), ending at line 317.

```text
`Auflagen zu ReifenAuflagen` — zwei Spaltennamen ohne Trennzeichen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/1/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/1/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## 10cae87659cd: /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/1/folge

Source: [01_erkennung.yaml, line 318](<../../../../Schema/01_erkennung.yaml#L318>), ending at line 318.

```text
die letzte Spaltenkante ist aus dem Kopf nicht ablesbar
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/1/folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/umbrueche/1/folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## a45fa5ac55a8: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/betrifft

Source: [01_erkennung.yaml, line 320](<../../../../Schema/01_erkennung.yaml#L320>), ending at line 320.

```text
2 Gutachten (575125101, 575125170)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/betrifft

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/betrifft before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2deca076fab8: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/kopf

Source: [01_erkennung.yaml, line 321](<../../../../Schema/01_erkennung.yaml#L321>), ending at line 321.

```text
Fahrzeugtyp | Betriebserlaubnis | kW | Reifen | Radgröße | Radausführung | Hinweise
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/kopf

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/kopf before declaring full closure.

**SQLite targets:** No direct data-field target.

## 66786fe85c57: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/am_seitenbild_geklaert

Source: [01_erkennung.yaml, line 322](<../../../../Schema/01_erkennung.yaml#L322>), ending at line 328.

```text
HIER STAND EINE FEHLDEUTUNG. Aus der Textschicht las ich `205/65R15 ab  6 J X 15` als „diese Reifengrösse ab dieser Felgenbreite" und nannte die verlorene „Felgenbindung" einen offenen Punkt. Das Seitenbild (575125101, Seite 1) zeigt etwas anderes: die Spalten liegen so nebeneinander, dass die Textschicht zwei Zellen in eine Zeile legt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/am_seitenbild_geklaert

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/am_seitenbild_geklaert before declaring full closure.

**SQLite targets:** No direct data-field target.

## 95558a1139dd: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Radgröße

Source: [01_erkennung.yaml, line 330](<../../../../Schema/01_erkennung.yaml#L330>), ending at line 332.

```text
`6 J X 15` — dieselbe Angabe wie im Raddaten-Block oben, je Zeile wiederholt. KEINE Bindung je Reifen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Radgröße

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Radgröße before declaring full closure.

**SQLite targets:** No direct data-field target.

## cd3e08798ee1: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Radausführung

Source: [01_erkennung.yaml, line 333](<../../../../Schema/01_erkennung.yaml#L333>), ending at line 335.

```text
`8125` — die Anlagennummer der Radausführung, kein Auflagenschlüssel.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Radausführung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Radausführung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 954c8c3d7a63: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Hinweise

Source: [01_erkennung.yaml, line 336](<../../../../Schema/01_erkennung.yaml#L336>), ending at line 336.

```text
`1); 2); 33)` — Verweise ins Hinweisverzeichnis.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Hinweise

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/spalten/Hinweise before declaring full closure.

**SQLite targets:** No direct data-field target.

## b158f76d7a04: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/die_echte_besonderheit

Source: [01_erkennung.yaml, line 337](<../../../../Schema/01_erkennung.yaml#L337>), ending at line 344.

```text
In der REIFEN-Zelle steht ein Gültigkeitsfenster auf die Genehmigungsnummer: `205/65R15 ab e4*98/14*0032*04` und darunter `205/60R15 nur bis e4*98/14*0032*03`. Dasselbe Fahrzeug darf je nach Nachtragsstand seiner Betriebserlaubnis die eine Grösse und die andere NICHT. Siehe `genehmigungsfenster` in Teil 3 — das betrifft nicht zwei Gutachten, sondern 186.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/die_echte_besonderheit

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/A_fahrzeugtyp/eigene_spalten_variante/die_echte_besonderheit before declaring full closure.

**SQLite targets:** No direct data-field target.

## 77dedaeb7fa4: /umbrochene_kopfzeilen/B_handelsbezeichnung/gemessene_schreibweisen/0

Source: [01_erkennung.yaml, line 347](<../../../../Schema/01_erkennung.yaml#L347>), ending at line 347.

```text
Handelsbezeichnung | kW-Bereich | Reifen | Reifenbezogene Auflagen und | Auflagen und   (1.089×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## db8b5c969230: /umbrochene_kopfzeilen/B_handelsbezeichnung/gemessene_schreibweisen/1

Source: [01_erkennung.yaml, line 348](<../../../../Schema/01_erkennung.yaml#L348>), ending at line 348.

```text
Handelsbezeichnung | kW-Bereich | Reifen | Reifenbezogene Auflagen und Hin- | Auflagen und   (114×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 96b21ffe7d07: /umbrochene_kopfzeilen/B_handelsbezeichnung/gemessene_schreibweisen/2

Source: [01_erkennung.yaml, line 349](<../../../../Schema/01_erkennung.yaml#L349>), ending at line 349.

```text
Handelsbezeichnung | kW Bereich | Reifen/ | Reifenbezogene Auflagen | Allgemeine   (12×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 243e4aa86a37: /umbrochene_kopfzeilen/B_handelsbezeichnung/gemessene_schreibweisen/3

Source: [01_erkennung.yaml, line 350](<../../../../Schema/01_erkennung.yaml#L350>), ending at line 350.

```text
Handelsbezeichnung | kW- | Reifen | Reifenbezogene | Auflagen und Hinweise   (7×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 05eadbd5aafd: /umbrochene_kopfzeilen/B_handelsbezeichnung/gemessene_schreibweisen/4

Source: [01_erkennung.yaml, line 351](<../../../../Schema/01_erkennung.yaml#L351>), ending at line 351.

```text
Handelsbezeichnung | kW-Bereich Reifen | Reifenbezogene Auflagen und Hinweise   (6×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## b9dab45dabd0: /umbrochene_kopfzeilen/B_handelsbezeichnung/gemessene_schreibweisen/5

Source: [01_erkennung.yaml, line 352](<../../../../Schema/01_erkennung.yaml#L352>), ending at line 352.

```text
Handelsbezeichnung kW-Bereich | Reifen | Reifenbezogene Auflagen und   (4×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 7b3bcf7ae483: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/was

Source: [01_erkennung.yaml, line 354](<../../../../Schema/01_erkennung.yaml#L354>), ending at line 354.

```text
`kW-Bereich` bricht in `kW-` (Zeile 1) und `Bereich` (Zeile 2)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## fd0e4d155e22: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/folge

Source: [01_erkennung.yaml, line 355](<../../../../Schema/01_erkennung.yaml#L355>), ending at line 355.

```text
13 Gutachten galten als unbekannte Familie
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## af7fa05e05c7: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/behoben

Source: [01_erkennung.yaml, line 356](<../../../../Schema/01_erkennung.yaml#L356>), ending at line 356.

```text
im Muster als `kW(?:[-\s]*Bereich)?-?`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/behoben

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/0/behoben before declaring full closure.

**SQLite targets:** No direct data-field target.

## c94731f3dbdc: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/1/was

Source: [01_erkennung.yaml, line 357](<../../../../Schema/01_erkennung.yaml#L357>), ending at line 357.

```text
`kW Bereich` mit Leerzeichen statt Bindestrich
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/1/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/1/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## cf7b401a46cc: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/1/behoben

Source: [01_erkennung.yaml, line 358](<../../../../Schema/01_erkennung.yaml#L358>), ending at line 358.

```text
dasselbe Muster
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/1/behoben

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/1/behoben before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3f06c20e38ad: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/2/was

Source: [01_erkennung.yaml, line 359](<../../../../Schema/01_erkennung.yaml#L359>), ending at line 359.

```text
`Hinweise` bricht in `Hin-` und `weise`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/2/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/2/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## a6b3aab48ac5: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/2/folge

Source: [01_erkennung.yaml, line 360](<../../../../Schema/01_erkennung.yaml#L360>), ending at line 364.

```text
Die Folgezeile `weise` wurde zur DATENzeile. Sie steht in der Auflagenspalte, nicht in der Identitätsspalte — deshalb blieb es folgenlos. Im Muster für die Kopf-Folgezeilen trotzdem aufgenommen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/2/folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/umbrueche/2/folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## d94b67e35968: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/betrifft

Source: [01_erkennung.yaml, line 366](<../../../../Schema/01_erkennung.yaml#L366>), ending at line 366.

```text
6 Gutachten
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/betrifft

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/betrifft before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3735f5203af1: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/kopfzeilen

Source: [01_erkennung.yaml, line 367](<../../../../Schema/01_erkennung.yaml#L367>), ending at line 367.

```text
6 statt 3
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/kopfzeilen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/kopfzeilen before declaring full closure.

**SQLite targets:** No direct data-field target.

## 5fbdcaedf37a: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/aufbau

Source: [01_erkennung.yaml, line 368](<../../../../Schema/01_erkennung.yaml#L368>), ending at line 374.

```text
Handelsbezeichnung   kW-Bereich Reifen   Reifenbezogene Auflagen und Hinweise
Fahrzeug-Typ         Power range Tire size  Tire-referenced stipulations and notes
ABE/EWG-Nr.                                 Additional
Vehicle manufacturer/                       stipulations and
model name/ type/                           notes
approval number

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/aufbau

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/aufbau before declaring full closure.

**SQLite targets:** No direct data-field target.

## 5e57c67437b3: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/folge

Source: [01_erkennung.yaml, line 375](<../../../../Schema/01_erkennung.yaml#L375>), ending at line 379.

```text
Ohne die englischen Zeilen wurden `Vehicle manufacturer/`, `model name/ type/` und `approval number` zu Datenzeilen: der erste Stapel bekam sie als Handelsbezeichnung. Statt Dutzender Zeilen gaben die Gutachten zwei her.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## a206d4645e1b: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/behoben

Source: [01_erkennung.yaml, line 380](<../../../../Schema/01_erkennung.yaml#L380>), ending at line 383.

```text
Das Muster für die Kopf-Folgezeilen kennt jetzt die englischen Namen. Siehe `KOPF_LAMB_ZEILE` in db/fahrzeugtabelle.py.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/behoben

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/B_handelsbezeichnung/zweisprachige_fassung/behoben before declaring full closure.

**SQLite targets:** No direct data-field target.

## 5764ad8e5982: /umbrochene_kopfzeilen/C_motorleistung/gemessene_schreibweisen/0

Source: [01_erkennung.yaml, line 386](<../../../../Schema/01_erkennung.yaml#L386>), ending at line 386.

```text
Motorleistung | Handelsbezeichnungen zulässige Reifengrößen | Auflagen und Hinweise   (44×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 977f7181e593: /umbrochene_kopfzeilen/C_motorleistung/gemessene_schreibweisen/1

Source: [01_erkennung.yaml, line 387](<../../../../Schema/01_erkennung.yaml#L387>), ending at line 387.

```text
Motorleistung Handelsbezeichnungen zulässige Reifengrößen | Auflagen und Hinweise   (4×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## dad224916481: /umbrochene_kopfzeilen/C_motorleistung/gemessene_schreibweisen/2

Source: [01_erkennung.yaml, line 388](<../../../../Schema/01_erkennung.yaml#L388>), ending at line 388.

```text
Motorleistung | Handelsbezeichnungen | zulässige Reifengrößen | Auflagen und Hinweise   (2×)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 6d78212fc84d: /umbrochene_kopfzeilen/C_motorleistung/umbrueche/0/was

Source: [01_erkennung.yaml, line 390](<../../../../Schema/01_erkennung.yaml#L390>), ending at line 390.

```text
die zweite Kopfzeile `(kW) | vorne und hinten, ggf. Auflagen`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/C_motorleistung/umbrueche/0/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/C_motorleistung/umbrueche/0/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## 12d64dcbf0d0: /umbrochene_kopfzeilen/C_motorleistung/umbrueche/0/folge

Source: [01_erkennung.yaml, line 391](<../../../../Schema/01_erkennung.yaml#L391>), ending at line 394.

```text
Sie fehlt manchmal, und dann folgt direkt eine Datenzeile. Der Leser darf NICHT blind zwei Kopfzeilen überspringen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/C_motorleistung/umbrueche/0/folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/C_motorleistung/umbrueche/0/folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## 28c22fb0996d: /umbrochene_kopfzeilen/pruefregel

Source: [01_erkennung.yaml, line 395](<../../../../Schema/01_erkennung.yaml#L395>), ending at line 399.

```text
Wer ein Muster ändert, misst danach die Zahl der erkannten Gutachten je Familie. Sie darf nur STEIGEN. Gemessen am 26.10.: A 888, B 206, C 11, ohne Tabelle 27.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /umbrochene_kopfzeilen/pruefregel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /umbrochene_kopfzeilen/pruefregel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2bcb0ac3b503: /@comment/400

Source: [01_erkennung.yaml, line 400](<../../../../Schema/01_erkennung.yaml#L400>), ending at line 406.

```text
=====================================================================
DOKUMENTE OHNE FAHRZEUGTABELLE — und wie sie zusammenhängen

27 Dateien tragen keine Tabelle. Sie sind trotzdem Teil des
Gutachtens und tragen Angaben, die in den Anlagen NICHT stehen.
Heute werden sie als `status != ok` abgelegt und nicht ausgewertet.
=====================================================================
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 39d4c0a54f0f: /dokumente_ohne_tabelle/bestand

Source: [01_erkennung.yaml, line 409](<../../../../Schema/01_erkennung.yaml#L409>), ending at line 409.

```text
27
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 6ffe4beb1e19: /dokumente_ohne_tabelle/warum_sie_zaehlen

Source: [01_erkennung.yaml, line 410](<../../../../Schema/01_erkennung.yaml#L410>), ending at line 414.

```text
Der allgemeine Teil trägt die Raddaten, die Ausführungstabelle, die allgemeinen Hinweise und die Prüfungen — und die gelten für ALLE Anlagen desselben Gutachtens. Wer ihn verwirft, verliert sie.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/warum_sie_zaehlen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/warum_sie_zaehlen before declaring full closure.

**SQLite targets:** No direct data-field target.

## 49a134e7b731: /dokumente_ohne_tabelle/allgemeiner_teil/anzahl

Source: [01_erkennung.yaml, line 416](<../../../../Schema/01_erkennung.yaml#L416>), ending at line 416.

```text
26
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## ba952bc11d86: /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/0

Source: [01_erkennung.yaml, line 418](<../../../../Schema/01_erkennung.yaml#L418>), ending at line 418.

```text
keine der drei Kopfzeilen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 68dd09819530: /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/1

Source: [01_erkennung.yaml, line 419](<../../../../Schema/01_erkennung.yaml#L419>), ending at line 419.

```text
Raddaten-Block oder Ausführungstabelle vorhanden
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## db6f69c08f47: /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/2

Source: [01_erkennung.yaml, line 420](<../../../../Schema/01_erkennung.yaml#L420>), ending at line 420.

```text
höchstens drei Reifengrössen im ganzen Text
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/erkennung/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## e4f65f60a1f7: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/0

Source: [01_erkennung.yaml, line 422](<../../../../Schema/01_erkennung.yaml#L422>), ending at line 422.

```text
Radgrösse, Einpresstiefe, Lochkreis, Zentrierart
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/traegt/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## d72ce17795ef: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/1

Source: [01_erkennung.yaml, line 423](<../../../../Schema/01_erkennung.yaml#L423>), ending at line 423.

```text
Ausführungstabelle mit Radlast, Abrollumfang, gültig ab Fertigdatum
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/traegt/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7389e6fab233: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/2

Source: [01_erkennung.yaml, line 424](<../../../../Schema/01_erkennung.yaml#L424>), ending at line 424.

```text
allgemeine Hinweise (TPMS, Nachziehen nach 50 km)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/traegt/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4794819585b2: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/3

Source: [01_erkennung.yaml, line 425](<../../../../Schema/01_erkennung.yaml#L425>), ending at line 425.

```text
Befestigungsteile und Anzugsmoment
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/traegt/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3260244c376a: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/4

Source: [01_erkennung.yaml, line 426](<../../../../Schema/01_erkennung.yaml#L426>), ending at line 426.

```text
KBA-P Benennungsstelle
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/traegt/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/traegt/4 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 568937e600ee: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/schluessel

Source: [01_erkennung.yaml, line 428](<../../../../Schema/01_erkennung.yaml#L428>), ending at line 431.

```text
Die Anlagen desselben Gutachtens teilen den STAMM des Dateinamens: `64396100` ist der allgemeine Teil zu `64396545`, `64396589`, `64396507` … — die ersten fünf Stellen sind gleich.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/schluessel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/schluessel before declaring full closure.

**SQLite targets:** No direct data-field target.

## edfff3de464c: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/gemessene_staemme/0

Source: [01_erkennung.yaml, line 432](<../../../../Schema/01_erkennung.yaml#L432>), ending at line 432.

```text
64396
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 82b98f11d4ed: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/gemessene_staemme/1

Source: [01_erkennung.yaml, line 432](<../../../../Schema/01_erkennung.yaml#L432>), ending at line 432.

```text
66364
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 6ff5b899235a: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/gemessene_staemme/2

Source: [01_erkennung.yaml, line 432](<../../../../Schema/01_erkennung.yaml#L432>), ending at line 432.

```text
66365
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 74593ffbd81b: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/gemessene_staemme/3

Source: [01_erkennung.yaml, line 432](<../../../../Schema/01_erkennung.yaml#L432>), ending at line 432.

```text
67884
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## ed7abe9998db: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/gemessene_staemme/4

Source: [01_erkennung.yaml, line 432](<../../../../Schema/01_erkennung.yaml#L432>), ending at line 432.

```text
68764
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 60b09c719873: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/zweiter_beleg

Source: [01_erkennung.yaml, line 433](<../../../../Schema/01_erkennung.yaml#L433>), ending at line 437.

```text
Die Fussmarke `§22 <ABE>*<Nachtrag>` ist in allen Teilen desselben Gutachtens dieselbe. Wo beide Wege zum selben Ergebnis führen, ist die Zuordnung sicher; wo sie auseinandergehen, wird gemeldet, nicht geraten.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/zweiter_beleg

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/zweiter_beleg before declaring full closure.

**SQLite targets:** No direct data-field target.

## c5956b317676: /dokumente_ohne_tabelle/allgemeiner_teil/verknuepfung/heute

Source: [01_erkennung.yaml, line 438](<../../../../Schema/01_erkennung.yaml#L438>), ending at line 441.

```text
Die Spalte `document.bundle_key` ist dafür vorgesehen und zu 72 % (ALCAR) bzw. 75 % (W366) gefüllt, bei Lambsheim und RA/RZ zu 0 %.

```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 193eb9bb46bc: /dokumente_ohne_tabelle/allgemeiner_teil/offen

Source: [01_erkennung.yaml, line 442](<../../../../Schema/01_erkennung.yaml#L442>), ending at line 447.

```text
Die Angaben des allgemeinen Teils werden heute NICHT auf seine Anlagen übertragen. Jede Anlage trägt ihre eigenen Raddaten, aber die allgemeinen Hinweise stehen nur im allgemeinen Teil — und der ist nicht ausgewertet.

```

**Status:** Historical open flag reassessed.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** The source flag describes the old extractor. Current implementation/checks are recorded separately; a historic true flag is neither deleted nor counted as a present defect by itself.

**Required next action:** Use current field/condition findings rather than the historical flag as completion evidence.

**SQLite targets:** No direct data-field target.

## 96b512309e8d: /dokumente_ohne_tabelle/reine_abe/anzahl

Source: [01_erkennung.yaml, line 449](<../../../../Schema/01_erkennung.yaml#L449>), ending at line 449.

```text
1
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## b95b8fe2e784: /dokumente_ohne_tabelle/reine_abe/erkennung

Source: [01_erkennung.yaml, line 450](<../../../../Schema/01_erkennung.yaml#L450>), ending at line 450.

```text
Text enthält `Verwendungsbereichsgutachten zu entnehmen`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/reine_abe/erkennung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/reine_abe/erkennung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 1f742ce10c01: /dokumente_ohne_tabelle/reine_abe/traegt/0

Source: [01_erkennung.yaml, line 452](<../../../../Schema/01_erkennung.yaml#L452>), ending at line 452.

```text
die ABE-Nummer selbst
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/reine_abe/traegt/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/reine_abe/traegt/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 68a473985ba0: /dokumente_ohne_tabelle/reine_abe/traegt/1

Source: [01_erkennung.yaml, line 453](<../../../../Schema/01_erkennung.yaml#L453>), ending at line 453.

```text
Impact-Prüfdaten (Radlast, Reifengrösse, Datum, Ort)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/reine_abe/traegt/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/reine_abe/traegt/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 89f190e49c4e: /dokumente_ohne_tabelle/reine_abe/traegt/2

Source: [01_erkennung.yaml, line 454](<../../../../Schema/01_erkennung.yaml#L454>), ending at line 454.

```text
Kennzeichnungsvorschriften
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/reine_abe/traegt/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/reine_abe/traegt/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 76016076033e: /dokumente_ohne_tabelle/reine_abe/falle

Source: [01_erkennung.yaml, line 455](<../../../../Schema/01_erkennung.yaml#L455>), ending at line 459.

```text
Die Impact-Prüftabelle trägt Reifengrössen in der Form `W1  5/108  45  785  215/45R20  11/2023  TZT Lambsheim`. Das ist KEINE Freigabe, sondern die Prüfbedingung. Ein Leser, der die Zeile nach Reifengrössen absucht, erfindet Freigaben.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/reine_abe/falle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/reine_abe/falle before declaring full closure.

**SQLite targets:** No direct data-field target.

## c87f632cc247: /dokumente_ohne_tabelle/reine_abe/verknuepfung

Source: [01_erkennung.yaml, line 460](<../../../../Schema/01_erkennung.yaml#L460>), ending at line 460.

```text
über die ABE-Nummer zu allen Gutachten, die sie nennen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/reine_abe/verknuepfung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/reine_abe/verknuepfung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 91907bb0c50d: /dokumente_ohne_tabelle/fremd/anzahl

Source: [01_erkennung.yaml, line 463](<../../../../Schema/01_erkennung.yaml#L463>), ending at line 463.

```text
0
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 8b28346541b4: /dokumente_ohne_tabelle/fremd/erkennung

Source: [01_erkennung.yaml, line 464](<../../../../Schema/01_erkennung.yaml#L464>), ending at line 464.

```text
siehe db/einlass.py
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/fremd/erkennung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/fremd/erkennung before declaring full closure.

**SQLite targets:** No direct data-field target.

## da071b6898b7: /dokumente_ohne_tabelle/fremd/regel

Source: [01_erkennung.yaml, line 465](<../../../../Schema/01_erkennung.yaml#L465>), ending at line 467.

```text
Wird vor dem Einlesen ausgesondert, nicht als Gutachten geführt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /dokumente_ohne_tabelle/fremd/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /dokumente_ohne_tabelle/fremd/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 9ddaa0e05cb7: /@comment/468

Source: [01_erkennung.yaml, line 468](<../../../../Schema/01_erkennung.yaml#L468>), ending at line 482.

```text
=====================================================================
EINLASS — ist die Datei überhaupt ein Gutachten?

Im Bestand lag eine Datei, die WIR erzeugt haben: ein Werkstattblatt
als PDF. Wer sie ausliest, extrahiert die eigene Ausgabe und nennt es
Prüfung — ein Kreis, der sich selbst bestätigt und wie eine Quelle
aussieht.

Gefunden wurde sie nur, weil der Leser in ihr keine Fahrzeugtabelle
fand. Darauf ist kein Verlass: ein Werkstattblatt TRÄGT eine
Fahrzeugzeile, eine Reifengrösse und eine Betriebserlaubnis — es
sieht einem Gutachten ähnlicher als jede andere Datei.

Ausgeführt von `db/einlass.py`, VOR dem Einlesen.
=====================================================================
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 9c902439a2fe: /einlass/reihenfolge/0

Source: [01_erkennung.yaml, line 485](<../../../../Schema/01_erkennung.yaml#L485>), ending at line 485.

```text
eigene_ausgabe
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/reihenfolge/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/reihenfolge/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 9f7995191f8b: /einlass/reihenfolge/1

Source: [01_erkennung.yaml, line 485](<../../../../Schema/01_erkennung.yaml#L485>), ending at line 485.

```text
gutachten_merkmale
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/reihenfolge/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/reihenfolge/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 95998d806842: /einlass/reihenfolge/2

Source: [01_erkennung.yaml, line 485](<../../../../Schema/01_erkennung.yaml#L485>), ending at line 485.

```text
innere_stimmigkeit
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/reihenfolge/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/reihenfolge/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 55f94233f0ea: /einlass/reihenfolge/3

Source: [01_erkennung.yaml, line 485](<../../../../Schema/01_erkennung.yaml#L485>), ending at line 485.

```text
rolle
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/reihenfolge/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/reihenfolge/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## caf51908b557: /einlass/eigene_ausgabe/regel

Source: [01_erkennung.yaml, line 488](<../../../../Schema/01_erkennung.yaml#L488>), ending at line 490.

```text
Trägt die Datei eine unserer Marken, wird sie ohne weitere Prüfung abgewiesen. Eine eigene Ausgabe kann keine Quelle sein.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## c94916361182: /einlass/eigene_ausgabe/marken/0/muster

Source: [01_erkennung.yaml, line 492](<../../../../Schema/01_erkennung.yaml#L492>), ending at line 492.

```text
Eintragbar\s*[·|]\s*Auftragsblatt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/marken/0/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/marken/0/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## 754e0b7e616d: /einlass/eigene_ausgabe/marken/0/was

Source: [01_erkennung.yaml, line 493](<../../../../Schema/01_erkennung.yaml#L493>), ending at line 493.

```text
Kopfzeile des Werkstattblatts
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/marken/0/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/marken/0/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## 529174df5abe: /einlass/eigene_ausgabe/marken/1/muster

Source: [01_erkennung.yaml, line 494](<../../../../Schema/01_erkennung.yaml#L494>), ending at line 494.

```text
\beintragbar\.de\b
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/marken/1/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/marken/1/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7ac1a74b7e5c: /einlass/eigene_ausgabe/marken/1/was

Source: [01_erkennung.yaml, line 495](<../../../../Schema/01_erkennung.yaml#L495>), ending at line 495.

```text
unsere Netzadresse
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/marken/1/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/marken/1/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## 573e634425dc: /einlass/eigene_ausgabe/marken/2/muster

Source: [01_erkennung.yaml, line 496](<../../../../Schema/01_erkennung.yaml#L496>), ending at line 496.

```text
Datenstand\s+\d{4}-\d{2}-\d{2}
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/marken/2/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/marken/2/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## e43ff7a3e68a: /einlass/eigene_ausgabe/marken/2/was

Source: [01_erkennung.yaml, line 497](<../../../../Schema/01_erkennung.yaml#L497>), ending at line 497.

```text
unsere Datenstandsmarke
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/marken/2/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/marken/2/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## 52f3aa86f317: /einlass/eigene_ausgabe/marken/3/muster

Source: [01_erkennung.yaml, line 498](<../../../../Schema/01_erkennung.yaml#L498>), ending at line 498.

```text
Erfasst sind zurzeit die Räder von
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/marken/3/muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/marken/3/muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## abfb254fd47a: /einlass/eigene_ausgabe/marken/3/was

Source: [01_erkennung.yaml, line 499](<../../../../Schema/01_erkennung.yaml#L499>), ending at line 499.

```text
unser Einleitungstext
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/marken/3/was

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/marken/3/was before declaring full closure.

**SQLite targets:** No direct data-field target.

## af2149ee7ebc: /einlass/eigene_ausgabe/pflege

Source: [01_erkennung.yaml, line 500](<../../../../Schema/01_erkennung.yaml#L500>), ending at line 503.

```text
Wird die Ausgabe geändert, gehört die neue Marke HIER hinzu. Eine Ausgabe ohne Marke ist von einer Quelle nicht zu unterscheiden.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/eigene_ausgabe/pflege

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/eigene_ausgabe/pflege before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6a801c8770af: /einlass/gutachten_merkmale/regel

Source: [01_erkennung.yaml, line 505](<../../../../Schema/01_erkennung.yaml#L505>), ending at line 508.

```text
Ein Gutachten nennt seine Rechtsgrundlage, seinen Prüfgegenstand und seinen Hersteller oder Auftraggeber. Fehlen ALLE drei, ist es keines. Fehlt eines, wird es angenommen und der Mangel vermerkt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/gutachten_merkmale/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/gutachten_merkmale/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8c6e0f9bc549: /einlass/gutachten_merkmale/merkmale/0

Source: [01_erkennung.yaml, line 510](<../../../../Schema/01_erkennung.yaml#L510>), ending at line 510.

```text
Rechtsgrundlage: §22 oder §19 StVZO, oder die Fussmarke §22 <ABE>*<Nachtrag>
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/gutachten_merkmale/merkmale/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/gutachten_merkmale/merkmale/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 67a1f3989a33: /einlass/gutachten_merkmale/merkmale/1

Source: [01_erkennung.yaml, line 511](<../../../../Schema/01_erkennung.yaml#L511>), ending at line 511.

```text
Prüfgegenstand: Prüfgegenstand, Teilegutachten, Sonderrad, Radtyp
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/gutachten_merkmale/merkmale/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/gutachten_merkmale/merkmale/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## e617ceed4cf4: /einlass/gutachten_merkmale/merkmale/2

Source: [01_erkennung.yaml, line 512](<../../../../Schema/01_erkennung.yaml#L512>), ending at line 512.

```text
Urheber: Hersteller, Auftraggeber, Fertiger
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/gutachten_merkmale/merkmale/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/gutachten_merkmale/merkmale/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 30e3c0d8bdde: /einlass/innere_stimmigkeit/regel

Source: [01_erkennung.yaml, line 515](<../../../../Schema/01_erkennung.yaml#L515>), ending at line 517.

```text
Nennt die Datei die ABE-Nummer zweimal — im Kopf und in der Fussmarke —, müssen beide dieselbe sein.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/innere_stimmigkeit/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/innere_stimmigkeit/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 424191d8a8ca: /einlass/innere_stimmigkeit/gemessen

Source: [01_erkennung.yaml, line 518](<../../../../Schema/01_erkennung.yaml#L518>), ending at line 521.

```text
Über 1.132 Gutachten: 379 tragen beide Angaben, und in ALLEN 379 stimmen sie überein. Null Abweichungen. Eine Abweichung ist deshalb ein Befund, kein Rauschen.

```

**Status:** Historical reference or example.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 9574f70d102c: /einlass/innere_stimmigkeit/beispiel

Source: [01_erkennung.yaml, line 522](<../../../../Schema/01_erkennung.yaml#L522>), ending at line 522.

```text
Kopf „zur Erteilung eines Nachtrags zur ABE 53344" / Fuss „§22 53344*07"
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/innere_stimmigkeit/beispiel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/innere_stimmigkeit/beispiel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 23e6129d4164: /einlass/grenze/was_es_nicht_kann

Source: [01_erkennung.yaml, line 525](<../../../../Schema/01_erkennung.yaml#L525>), ending at line 529.

```text
Eine FÄLSCHUNG erkennt dieser Schritt nicht. Wer ein echtes Gutachten nachbaut und die Nummern stimmig setzt, kommt durch. Dagegen hilft nur der Abgleich mit der Quelle beim Hersteller, und den kann kein Skript leisten.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/grenze/was_es_nicht_kann

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/grenze/was_es_nicht_kann before declaring full closure.

**SQLite targets:** No direct data-field target.

## 715b307038ec: /einlass/grenze/was_es_leistet

Source: [01_erkennung.yaml, line 530](<../../../../Schema/01_erkennung.yaml#L530>), ending at line 532.

```text
Nichts gelangt in den Bestand, von dem nicht feststeht, dass es die Form eines Gutachtens hat und sich nicht selbst widerspricht.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /einlass/grenze/was_es_leistet

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einlass/grenze/was_es_leistet before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4c7dd3681944: /einlass/grenze/naechster_schritt_offen

Source: [01_erkennung.yaml, line 533](<../../../../Schema/01_erkennung.yaml#L533>), ending at line 536.

```text
Ein Abgleich der ABE-Nummer gegen das KBA-Verzeichnis wäre der erste echte Echtheitsnachweis. Noch nicht gebaut.

```

**Status:** External authority integration not implemented.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** No KBA-directory authenticity integration is implemented. Source hashes, internal ABE equality and manufacturer labels do not establish authenticity.

**Required next action:** Add an independently sourced KBA verification integration and tests; do not label the current gate an authenticity check.

**SQLite targets:** No direct data-field target.

## 56fd823afd78: /@comment/537

Source: [01_erkennung.yaml, line 537](<../../../../Schema/01_erkennung.yaml#L537>), ending at line 544.

```text
=====================================================================
WIE EINE NICHT GEFÜHRTE ANGABE AUSGEGEBEN WIRD

Eine Angabe, die das Gutachten nicht macht, wird NICHT als leeres
Feld ausgegeben. Ein leeres Feld liest sich als „wir wissen es
nicht"; die Wahrheit ist „das Gutachten sagt dazu nichts", und das
ist eine Angabe.
=====================================================================
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 6be1587bdd0f: /nicht_gefuehrt/grundsatz

Source: [01_erkennung.yaml, line 547](<../../../../Schema/01_erkennung.yaml#L547>), ending at line 550.

```text
`vorkommen: nie` erzeugt im Blatt einen SATZ, kein leeres Feld. Die Werkstatt erfährt damit, dass sie nicht weitersuchen muss — und wir sagen nichts, was im Gutachten nicht steht.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Linked checks verify the named implementation domain on fixtures and/or this corpus, but do not independently prove every assertion in this complete clause. Rule: /nicht_gefuehrt/grundsatz

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nicht_gefuehrt/grundsatz before declaring full closure.

**SQLite targets:** No direct data-field target.

## 09b7be892df2: /nicht_gefuehrt/unterscheidung/nie

Source: [01_erkennung.yaml, line 552](<../../../../Schema/01_erkennung.yaml#L552>), ending at line 555.

```text
Diese Familie führt die Angabe nicht. Der Satz steht im Blatt, das Feld bleibt in der Datenbank leer, und die Familie gehört NICHT in den Nenner einer Kennzahl für diese Angabe.

```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 43ca0909d104: /nicht_gefuehrt/unterscheidung/meist_aber_hier_leer

Source: [01_erkennung.yaml, line 556](<../../../../Schema/01_erkennung.yaml#L556>), ending at line 559.

```text
Die Familie führt die Angabe, dieses Gutachten aber nicht. Ein ANDERER Satz: „im Gutachten nicht angegeben" — und die Zeile zählt sehr wohl in den Nenner.

```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 03392368c43c: /nicht_gefuehrt/wortlaut/lastindex/nie

Source: [01_erkennung.yaml, line 562](<../../../../Schema/01_erkennung.yaml#L562>), ending at line 562.

```text
Dieses Gutachten führt keine Tragfähigkeitsindizes.
```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## de29b206ca4f: /nicht_gefuehrt/wortlaut/lastindex/leer

Source: [01_erkennung.yaml, line 563](<../../../../Schema/01_erkennung.yaml#L563>), ending at line 563.

```text
Tragfähigkeitsindex im Gutachten nicht angegeben.
```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 4b54a42c5ec2: /nicht_gefuehrt/wortlaut/geschwindigkeitsindex/nie

Source: [01_erkennung.yaml, line 565](<../../../../Schema/01_erkennung.yaml#L565>), ending at line 565.

```text
Dieses Gutachten führt keine Geschwindigkeitsindizes.
```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 6ed7798bc781: /nicht_gefuehrt/wortlaut/geschwindigkeitsindex/leer

Source: [01_erkennung.yaml, line 566](<../../../../Schema/01_erkennung.yaml#L566>), ending at line 566.

```text
Geschwindigkeitsindex im Gutachten nicht angegeben.
```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 64a9d68c3aa3: /nicht_gefuehrt/wortlaut/nacharbeit/nie

Source: [01_erkennung.yaml, line 568](<../../../../Schema/01_erkennung.yaml#L568>), ending at line 570.

```text
Dieses Gutachten beschreibt die Nacharbeit als Auflage, nicht als Masstabelle — siehe die Auflagen zu dieser Zeile.

```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 3811fa81a768: /nicht_gefuehrt/wortlaut/nacharbeit/leer

Source: [01_erkennung.yaml, line 571](<../../../../Schema/01_erkennung.yaml#L571>), ending at line 571.

```text
Keine Nacharbeit erforderlich.
```

**Status:** Schema/source conflict remains open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** An empty profile field does not prove no bodywork; the configured sentence conflicts with source-condition preservation. A conservative sentence is used by the extractor contract.

**Required next action:** Retain the source value and both competing rules; update the Schema only after explicitly resolving the contradiction.

**SQLite targets:** No direct data-field target.

## ff5b95a6e02d: /nicht_gefuehrt/wortlaut/gueltig_ab_fertigdatum/nie

Source: [01_erkennung.yaml, line 573](<../../../../Schema/01_erkennung.yaml#L573>), ending at line 573.

```text
Dieses Gutachten nennt kein Fertigungsdatum.
```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 0b37c3dcf7a4: /nicht_gefuehrt/wortlaut/gueltig_ab_fertigdatum/leer

Source: [01_erkennung.yaml, line 574](<../../../../Schema/01_erkennung.yaml#L574>), ending at line 574.

```text
Fertigungsdatum im Gutachten nicht angegeben.
```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 765241f5069f: /nicht_gefuehrt/wortlaut/benennungsstelle/nie

Source: [01_erkennung.yaml, line 576](<../../../../Schema/01_erkennung.yaml#L576>), ending at line 576.

```text
Dieses Gutachten nennt keine Benennungsstelle.
```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## cac7c638c369: /nicht_gefuehrt/wortlaut/benennungsstelle/leer

Source: [01_erkennung.yaml, line 577](<../../../../Schema/01_erkennung.yaml#L577>), ending at line 577.

```text
Benennungsstelle im Gutachten nicht angegeben.
```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 4462c3bce2b1: /nicht_gefuehrt/regel_fuer_den_export

Source: [01_erkennung.yaml, line 578](<../../../../Schema/01_erkennung.yaml#L578>), ending at line 583.

```text
Der Wortlaut steht HIER, nicht im Blatt und nicht im Export. Wer ihn ändert, ändert ihn an einer Stelle. Ein Feld ohne Eintrag in dieser Liste wird bei `nie` NICHT ausgegeben — stillschweigend wegzulassen ist besser als einen Satz zu erfinden.

```

**Status:** Extraction contract ready; display integration open.

**Implementation references:**

- [missing_message](<../../schema_rules_runtime.py#L56>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** absence.no_false_bodywork, absence.unknown_sentence

**Result / reason still open:** Configured messages and absence/occurrence logic are executable, but current legacy worksheet templates are not all generated from this centralized table.

**Required next action:** A later explicitly scoped presentation integration must consume this configuration; this rule is not marked complete now.

**SQLite targets:** No direct data-field target.

## 9839fab92f7c: /@comment/584

Source: [01_erkennung.yaml, line 584](<../../../../Schema/01_erkennung.yaml#L584>), ending at line 597.

```text
=====================================================================
DIE ABNAHME — JEDES DOKUMENT DURCH JEDE PRÜFUNG

Dieses Schema beschreibt, was in den Gutachten steht. Es kann nicht
beschreiben, was darin steht und uns UNBEKANNT ist. Genau dort lagen
bisher alle teuren Funde, und gefunden wurden sie durch Zufall: die
Radgrössen-Spalte, weil ein Auszug bei Spalte 100 abgeschnitten war;
die eigene Ausgabe im Quellordner, weil der Leser in ihr keine
Tabelle fand.

`werkzeug/abnahme.py` macht daraus ein Verfahren. Es misst nicht nur
das Gelesene, sondern den REST — und der Rest ist die einzige Stelle,
an der sich Unbekanntes zeigen kann.
=====================================================================
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 01fe205d6f12: /abnahme/werkzeug

Source: [01_erkennung.yaml, line 600](<../../../../Schema/01_erkennung.yaml#L600>), ending at line 600.

```text
werkzeug/abnahme.py
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/werkzeug

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/werkzeug before declaring full closure.

**SQLite targets:** No direct data-field target.

## d832b78e401a: /abnahme/befehle/pruefen

Source: [01_erkennung.yaml, line 602](<../../../../Schema/01_erkennung.yaml#L602>), ending at line 602.

```text
alle Dokumente eines Ordners, Bericht
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/befehle/pruefen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/befehle/pruefen before declaring full closure.

**SQLite targets:** No direct data-field target.

## c9cca3614f8d: /abnahme/befehle/zeigen

Source: [01_erkennung.yaml, line 603](<../../../../Schema/01_erkennung.yaml#L603>), ending at line 603.

```text
ein Dokument, alle ZEHN Prüfungen ausführlich
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/befehle/zeigen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/befehle/zeigen before declaring full closure.

**SQLite targets:** No direct data-field target.

## 096519639be0: /abnahme/befehle/lernen

Source: [01_erkennung.yaml, line 604](<../../../../Schema/01_erkennung.yaml#L604>), ending at line 604.

```text
schreibt den Formenkatalog 04_abnahme.yaml aus dem Bestand
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/befehle/lernen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/befehle/lernen before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0c3ef49f88d0: /abnahme/schweren/FEHLER

Source: [01_erkennung.yaml, line 606](<../../../../Schema/01_erkennung.yaml#L606>), ending at line 606.

```text
Ein Widerspruch. Etwas ist falsch.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/schweren/FEHLER

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/schweren/FEHLER before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4738f875af12: /abnahme/schweren/FUND

Source: [01_erkennung.yaml, line 607](<../../../../Schema/01_erkennung.yaml#L607>), ending at line 610.

```text
Etwas, das dieses Schema nicht erklärt. NICHT falsch — unbekannt. Jeder Fund gehört danach entweder ins Schema oder in die Liste der offenen Punkte, aber nicht ins Schweigen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/schweren/FUND

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/schweren/FUND before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8734a73d2b43: /abnahme/schweren/HINWEIS

Source: [01_erkennung.yaml, line 611](<../../../../Schema/01_erkennung.yaml#L611>), ending at line 611.

```text
bekannt, benannt, offen.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/schweren/HINWEIS

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/schweren/HINWEIS before declaring full closure.

**SQLite targets:** No direct data-field target.

## 347bc4df5659: /@comment/613

Source: [01_erkennung.yaml, line 613](<../../../../Schema/01_erkennung.yaml#L613>), ending at line 615.

```text
Die Einstufung ist Prüfung 1 (Abschnitt `einstufung` weiter unten).
Sie kam am 26.10. dazu; die Nummern hier waren seitdem um eins
verschoben und sind am 29.10. richtiggestellt.
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## f7269d3f69ab: /abnahme/pruefungen/2_einlass/frage

Source: [01_erkennung.yaml, line 617](<../../../../Schema/01_erkennung.yaml#L617>), ending at line 617.

```text
Ist es ein Gutachten — oder unsere eigene Ausgabe?
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## 4d04b660f978: /abnahme/pruefungen/2_einlass/quelle

Source: [01_erkennung.yaml, line 618](<../../../../Schema/01_erkennung.yaml#L618>), ending at line 618.

```text
db/einlass.py
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/pruefungen/2_einlass/quelle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/2_einlass/quelle before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2c62a8177f39: /abnahme/pruefungen/3_zuordnung/frage

Source: [01_erkennung.yaml, line 620](<../../../../Schema/01_erkennung.yaml#L620>), ending at line 620.

```text
Familie bestimmbar, Rolle stimmig mit dem Befund?
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## af2623581dcc: /abnahme/pruefungen/3_zuordnung/meldet/0

Source: [01_erkennung.yaml, line 622](<../../../../Schema/01_erkennung.yaml#L622>), ending at line 622.

```text
Tabelle gelesen, aber keine Kopfform bestimmt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/pruefungen/3_zuordnung/meldet/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/3_zuordnung/meldet/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 20a0a32d1b4c: /abnahme/pruefungen/3_zuordnung/meldet/1

Source: [01_erkennung.yaml, line 623](<../../../../Schema/01_erkennung.yaml#L623>), ending at line 623.

```text
zwei Kopfformen in einem Dokument
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/pruefungen/3_zuordnung/meldet/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/3_zuordnung/meldet/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 284ab42c497c: /abnahme/pruefungen/3_zuordnung/meldet/2

Source: [01_erkennung.yaml, line 624](<../../../../Schema/01_erkennung.yaml#L624>), ending at line 624.

```text
als Anlage erkannt, aber keine Tabelle gelesen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/pruefungen/3_zuordnung/meldet/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/3_zuordnung/meldet/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## d883c9388ec2: /abnahme/pruefungen/3_zuordnung/meldet/3

Source: [01_erkennung.yaml, line 625](<../../../../Schema/01_erkennung.yaml#L625>), ending at line 625.

```text
Blöcke gefunden, aber keine einzige Zeile daraus
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/pruefungen/3_zuordnung/meldet/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/3_zuordnung/meldet/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 1cfdc5538035: /abnahme/pruefungen/4_kopfzone/frage

Source: [01_erkennung.yaml, line 627](<../../../../Schema/01_erkennung.yaml#L627>), ending at line 627.

```text
Steht diese Kopfschreibweise im Katalog?
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## d73a5ad12d0c: /abnahme/pruefungen/4_kopfzone/hinweis

Source: [01_erkennung.yaml, line 628](<../../../../Schema/01_erkennung.yaml#L628>), ending at line 631.

```text
Die Kopfzone ist Kopfzeile PLUS Fortsetzungen — Familie B schreibt sie dreizeilig, sechs Gutachten zweisprachig auf sechs Zeilen, die Radgrössen-Variante bricht `Radaus-/führung` um.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /abnahme/pruefungen/4_kopfzone/hinweis

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/4_kopfzone/hinweis before declaring full closure.

**SQLite targets:** No direct data-field target.

## d7096cca8393: /abnahme/pruefungen/4_kopfzone/gemessen

Source: [01_erkennung.yaml, line 632](<../../../../Schema/01_erkennung.yaml#L632>), ending at line 632.

```text
15 Kopfzonen über 1.132 Dateien (A 5, B 8, C 2)
```

**Status:** Historical reference or example.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 30fc19ec03e2: /abnahme/pruefungen/5_wortschatz/frage

Source: [01_erkennung.yaml, line 634](<../../../../Schema/01_erkennung.yaml#L634>), ending at line 634.

```text
Trägt der Kopf ein Wort, das die Familie nicht kennt?
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## ca1dca06b76b: /abnahme/pruefungen/5_wortschatz/grund

Source: [01_erkennung.yaml, line 635](<../../../../Schema/01_erkennung.yaml#L635>), ending at line 640.

```text
Eine neue SPALTE bringt fast immer ein neues Wort. Das ist das Netz, das die Radgrössen-Variante gefangen hätte: lernt man den Katalog ohne sie und prüft sie dann, meldet die Abnahme `Radgröße, Radaus-, führung` als unbekannt. Nachgestellt und belegt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [header_role](<../../schema_rules_runtime.py#L23>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [header_decision](<../../schema_rules_runtime.py#L36>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [classify](<../../schema_alignment.py#L85>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** header.A, header.A_wrap, header.A_wheel, header.B_wrap, header.B_space, header.B_bilingual, header.C, header.quarantine_two, header.quarantine_zero, corpus.header_roles

**Result / reason still open:** Known headers and explicit wrap/bilingual fixtures are tested; a named historic header absent from the 54 sources has not been visually rechecked. Rule: /abnahme/pruefungen/5_wortschatz/grund

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/5_wortschatz/grund before declaring full closure.

**SQLite targets:** No direct data-field target.

## 12ec1c8577cd: /abnahme/pruefungen/6_tabellenrest/frage

Source: [01_erkennung.yaml, line 642](<../../../../Schema/01_erkennung.yaml#L642>), ending at line 644.

```text
Steht in der Reifenspalte eines Blocks eine Grösse, zu der keine Zeile entstanden ist?

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## 26f569ab75df: /abnahme/pruefungen/6_tabellenrest/schranke

Source: [01_erkennung.yaml, line 645](<../../../../Schema/01_erkennung.yaml#L645>), ending at line 649.

```text
Nur die ERSTE Grösse ab `Reifenspalte - 6` zählt, genau wie beim Leser. Über die ganze Zeilenbreite gesucht, meldete die Prüfung 14 Verluste, die keine waren: rechts in der Auflagenspalte stehen Reifengrössen im WORTLAUT einer Auflage.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abnahme/pruefungen/6_tabellenrest/schranke

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/6_tabellenrest/schranke before declaring full closure.

**SQLite targets:** No direct data-field target.

## e0266cd32e99: /abnahme/pruefungen/6_tabellenrest/stand

Source: [01_erkennung.yaml, line 650](<../../../../Schema/01_erkennung.yaml#L650>), ending at line 653.

```text
27 Vorkommen in 11 Dokumenten bei der ersten Messung; nach zwei Berichtigungen am Leser 5 in 3 Dokumenten; seit dem 26.10. abends, mit den elf Seitenbildern, **0** (STAND 2j).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abnahme/pruefungen/6_tabellenrest/stand

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/6_tabellenrest/stand before declaring full closure.

**SQLite targets:** No direct data-field target.

## 219aafa1ea25: /abnahme/pruefungen/7_textrest/frage

Source: [01_erkennung.yaml, line 655](<../../../../Schema/01_erkennung.yaml#L655>), ending at line 655.

```text
Stehen geordnete Daten AUSSERHALB jeder gelesenen Tabelle?
```

**Status:** Residual-text semantic scope remains open.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** All 24,585 native inventory lines now have ordered source accounting and an explicit state/reason. Physical membership and an index of existing field references still do not prove complete semantic assignment of text outside tables.

**Required next action:** Resolve remaining semantic text-rest items in schema_rule_text_accounting from source evidence; preserve the recorded reasons instead of treating inventory coverage as semantic completion.

**SQLite targets:** No direct data-field target.

## cf0f1ea26a79: /abnahme/pruefungen/7_textrest/grund

Source: [01_erkennung.yaml, line 656](<../../../../Schema/01_erkennung.yaml#L656>), ending at line 659.

```text
Ein Leser, der eine ganze Tabelle nicht betritt, meldet keinen Fehler — er schweigt, und der Bestand ist zu 100 % korrekt in dem, was er zeigt. Diese Prüfung ist die einzige, die das sieht.

```

**Status:** Residual-text semantic scope remains open.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** All 24,585 native inventory lines now have ordered source accounting and an explicit state/reason. Physical membership and an index of existing field references still do not prove complete semantic assignment of text outside tables.

**Required next action:** Resolve remaining semantic text-rest items in schema_rule_text_accounting from source evidence; preserve the recorded reasons instead of treating inventory coverage as semantic completion.

**SQLite targets:** No direct data-field target.

## a4e48d209ec8: /abnahme/pruefungen/7_textrest/fund

Source: [01_erkennung.yaml, line 660](<../../../../Schema/01_erkennung.yaml#L660>), ending at line 663.

```text
Die Mischbereifungstabellen. 154 Gutachten, 3.408 Achspaarzeilen, alle in Familie B — siehe `03_felder_familienabhaengig.yaml`, `mischbereifung`.

```

**Status:** Residual-text semantic scope remains open.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** All 24,585 native inventory lines now have ordered source accounting and an explicit state/reason. Physical membership and an index of existing field references still do not prove complete semantic assignment of text outside tables.

**Required next action:** Resolve remaining semantic text-rest items in schema_rule_text_accounting from source evidence; preserve the recorded reasons instead of treating inventory coverage as semantic completion.

**SQLite targets:** No direct data-field target.

## 1541c83f3ec9: /abnahme/pruefungen/8_plausibel/frage

Source: [01_erkennung.yaml, line 665](<../../../../Schema/01_erkennung.yaml#L665>), ending at line 665.

```text
Liegt ein Wert ausserhalb des physikalisch Möglichen?
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## 1ff7b1a3723e: /abnahme/pruefungen/8_plausibel/grenzen/kW

Source: [01_erkennung.yaml, line 667](<../../../../Schema/01_erkennung.yaml#L667>), ending at line 667.

```text
15 bis 700
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /abnahme/pruefungen/8_plausibel/grenzen/kW

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/8_plausibel/grenzen/kW before declaring full closure.

**SQLite targets:** No direct data-field target.

## d4002993e6c3: /abnahme/pruefungen/8_plausibel/grenzen/Lastindex

Source: [01_erkennung.yaml, line 668](<../../../../Schema/01_erkennung.yaml#L668>), ending at line 668.

```text
50 bis 130
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /abnahme/pruefungen/8_plausibel/grenzen/Lastindex

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/8_plausibel/grenzen/Lastindex before declaring full closure.

**SQLite targets:** No direct data-field target.

## 21c38262448f: /abnahme/pruefungen/8_plausibel/grenzen/Reifenbreite

Source: [01_erkennung.yaml, line 669](<../../../../Schema/01_erkennung.yaml#L669>), ending at line 669.

```text
125 bis 355
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /abnahme/pruefungen/8_plausibel/grenzen/Reifenbreite

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/8_plausibel/grenzen/Reifenbreite before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6f61deb3ac8e: /abnahme/pruefungen/8_plausibel/grenzen/Querschnitt

Source: [01_erkennung.yaml, line 670](<../../../../Schema/01_erkennung.yaml#L670>), ending at line 670.

```text
20 bis 85
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /abnahme/pruefungen/8_plausibel/grenzen/Querschnitt

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/8_plausibel/grenzen/Querschnitt before declaring full closure.

**SQLite targets:** No direct data-field target.

## e27b7b7fd551: /abnahme/pruefungen/8_plausibel/grenzen/Felgenzoll

Source: [01_erkennung.yaml, line 671](<../../../../Schema/01_erkennung.yaml#L671>), ending at line 671.

```text
10 bis 24
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /abnahme/pruefungen/8_plausibel/grenzen/Felgenzoll

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/8_plausibel/grenzen/Felgenzoll before declaring full closure.

**SQLite targets:** No direct data-field target.

## a93ba01c794e: /abnahme/pruefungen/8_plausibel/grund

Source: [01_erkennung.yaml, line 672](<../../../../Schema/01_erkennung.yaml#L672>), ending at line 677.

```text
Die Grenzen kommen aus der Sache, nicht aus dem Bestand — sonst bestätigt die Prüfung den Fehler, den sie finden soll. Sie hat zwei Spaltenfenster-Fehler aufgedeckt, die keine Vergleichsmessung sah, weil beide Seiten dieselbe Quelle falsch lasen (FALLSTRICKE 6.51).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /abnahme/pruefungen/8_plausibel/grund

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/8_plausibel/grund before declaring full closure.

**SQLite targets:** No direct data-field target.

## a02705a4d982: /abnahme/pruefungen/9_stimmigkeit/frage

Source: [01_erkennung.yaml, line 679](<../../../../Schema/01_erkennung.yaml#L679>), ending at line 679.

```text
ABE-Nummer im Kopf gegen die Fussmarke `§22 …*…`
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## 08c83e3a0ed7: /abnahme/pruefungen/9_stimmigkeit/quelle

Source: [01_erkennung.yaml, line 680](<../../../../Schema/01_erkennung.yaml#L680>), ending at line 680.

```text
db/einlass.py
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.
- [margin_approval](<../../schema_rules_runtime.py#L69>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [identity_consistency](<../../schema_rules_runtime.py#L87>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** admission.own_0, admission.own_1, admission.own_2, admission.own_3, admission.no_features, admission.partial_features, admission.any_conflict, admission.identity_match, admission.no_identity, corpus.admission_and_footer

**Result / reason still open:** Own markers, footer identities and classification gates are checked; shape checks do not establish authenticity. Rule: /abnahme/pruefungen/9_stimmigkeit/quelle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/pruefungen/9_stimmigkeit/quelle before declaring full closure.

**SQLite targets:** No direct data-field target.

## 17a0983fee01: /abnahme/pruefungen/10_nie_treue/frage

Source: [01_erkennung.yaml, line 682](<../../../../Schema/01_erkennung.yaml#L682>), ending at line 684.

```text
Ist eine Angabe, die das Schema für diese Familie ausschliesst, im Text doch belegt?

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [occurrence_metric](<../../schema_rules_runtime.py#L64>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** metrics.rare_excluded, metrics.rare_included, metrics.never, corpus.c_manufacturing_date_counterexample

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## cd6526ee7c91: /abnahme/pruefungen/10_nie_treue/gemessen_am

Source: [01_erkennung.yaml, line 685](<../../../../Schema/01_erkennung.yaml#L685>), ending at line 688.

```text
TEXT, nicht am Bestand. Ein `nie`, das nur die 414 geladenen Gutachten kennt, ist kein `nie` — drei Einträge sind daran gefallen (siehe `02_felder_pflicht.yaml`, Kopf).

```

**Status:** Historical reference or example.

**Implementation references:**

- [occurrence_metric](<../../schema_rules_runtime.py#L64>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** metrics.rare_excluded, metrics.rare_included, metrics.never, corpus.c_manufacturing_date_counterexample

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## da903853e018: /abnahme/katalog/datei

Source: [01_erkennung.yaml, line 690](<../../../../Schema/01_erkennung.yaml#L690>), ending at line 690.

```text
schema/04_abnahme.yaml
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/katalog/datei

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/katalog/datei before declaring full closure.

**SQLite targets:** No direct data-field target.

## 87a78939935f: /abnahme/katalog/inhalt

Source: [01_erkennung.yaml, line 691](<../../../../Schema/01_erkennung.yaml#L691>), ending at line 691.

```text
Kopfzonen und Kopfwortschatz je Familie, gelernt aus dem Bestand
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/katalog/inhalt

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/katalog/inhalt before declaring full closure.

**SQLite targets:** No direct data-field target.

## 31c22be5698f: /abnahme/katalog/grenze

Source: [01_erkennung.yaml, line 692](<../../../../Schema/01_erkennung.yaml#L692>), ending at line 696.

```text
Gelernt wird aus dem Bestand. Ein Mangel, den ALLE 888 Dokumente einer Familie teilen, steht damit als Normalform im Katalog. Die Abnahme findet das ABWEICHENDE, nicht das Falsche. Gegen einen einheitlichen Irrtum hilft nur das Seitenbild.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/katalog/grenze

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/katalog/grenze before declaring full closure.

**SQLite targets:** No direct data-field target.

## 098526a5fd8e: /abnahme/wenn_eine_neue_datei_kommt/0

Source: [01_erkennung.yaml, line 698](<../../../../Schema/01_erkennung.yaml#L698>), ending at line 698.

```text
1. `abnahme.py zeigen <datei>` — neun Prüfungen, bevor etwas geladen wird.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/wenn_eine_neue_datei_kommt/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/wenn_eine_neue_datei_kommt/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## cb1406443db3: /abnahme/wenn_eine_neue_datei_kommt/1

Source: [01_erkennung.yaml, line 699](<../../../../Schema/01_erkennung.yaml#L699>), ending at line 699.

```text
2. Kein Befund: laden.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/wenn_eine_neue_datei_kommt/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/wenn_eine_neue_datei_kommt/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0348c3d273d7: /abnahme/wenn_eine_neue_datei_kommt/2

Source: [01_erkennung.yaml, line 700](<../../../../Schema/01_erkennung.yaml#L700>), ending at line 703.

```text
3. [FUND] Kopfzone oder Wortschatz: entweder eine bekannte Familie mit neuer Schreibweise — dann die Kopfzone in den Katalog — oder eine neue Familie, dann `neue_familie` oben folgen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/wenn_eine_neue_datei_kommt/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/wenn_eine_neue_datei_kommt/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## ac497a573bfe: /abnahme/wenn_eine_neue_datei_kommt/3

Source: [01_erkennung.yaml, line 704](<../../../../Schema/01_erkennung.yaml#L704>), ending at line 706.

```text
4. [FUND] Textrest: eine Struktur, die der Leser nicht betritt. Erst ins Schema beschreiben, dann lesen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/wenn_eine_neue_datei_kommt/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/wenn_eine_neue_datei_kommt/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 22d6d7ad0008: /abnahme/wenn_eine_neue_datei_kommt/4

Source: [01_erkennung.yaml, line 707](<../../../../Schema/01_erkennung.yaml#L707>), ending at line 710.

```text
5. [FEHLER]: nicht laden, bis die Ursache benannt ist. Ein Fehler, der mitgeladen wird, ist hinterher nicht mehr von den Daten zu unterscheiden.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/wenn_eine_neue_datei_kommt/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/wenn_eine_neue_datei_kommt/4 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 78529c1aa2da: /abnahme/offene_funde/tabellenrest_familie_b/stand

Source: [01_erkennung.yaml, line 713](<../../../../Schema/01_erkennung.yaml#L713>), ending at line 713.

```text
GESCHLOSSEN am 26.10. — 0 Vorkommen. Der Eintrag bleibt als Beleg stehen.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/offene_funde/tabellenrest_familie_b/stand

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/offene_funde/tabellenrest_familie_b/stand before declaring full closure.

**SQLite targets:** No direct data-field target.

## 141673743b90: /abnahme/offene_funde/tabellenrest_familie_b/stand_vorher

Source: [01_erkennung.yaml, line 714](<../../../../Schema/01_erkennung.yaml#L714>), ending at line 714.

```text
5 Vorkommen in 3 Dokumenten
```

**Status:** Historical reference or example.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## d52c61c5dcbc: /abnahme/offene_funde/tabellenrest_familie_b/dokumente/0

Source: [01_erkennung.yaml, line 715](<../../../../Schema/01_erkennung.yaml#L715>), ending at line 715.

```text
09-TAAP-2257-CIN-BU-OA
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/offene_funde/tabellenrest_familie_b/dokumente/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/offene_funde/tabellenrest_familie_b/dokumente/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 39772b80ba45: /abnahme/offene_funde/tabellenrest_familie_b/dokumente/1

Source: [01_erkennung.yaml, line 715](<../../../../Schema/01_erkennung.yaml#L715>), ending at line 715.

```text
13-TAAP-1843-CIN-OA
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/offene_funde/tabellenrest_familie_b/dokumente/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/offene_funde/tabellenrest_familie_b/dokumente/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 602d5948076a: /abnahme/offene_funde/tabellenrest_familie_b/dokumente/2

Source: [01_erkennung.yaml, line 715](<../../../../Schema/01_erkennung.yaml#L715>), ending at line 715.

```text
14-TARR-0275-CIN-4
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/offene_funde/tabellenrest_familie_b/dokumente/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/offene_funde/tabellenrest_familie_b/dokumente/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 63f65bb8e890: /abnahme/offene_funde/tabellenrest_familie_b/form

Source: [01_erkennung.yaml, line 716](<../../../../Schema/01_erkennung.yaml#L716>), ending at line 721.

```text
Der Handelsname steht auf Zeile 1, der Fahrzeugtyp erst auf Zeile 3 oder 4, und zwischen Typ und ABE-Nummer liegt eine LEERE Zeile. Der Stapel ist an der ABE-Nummer verankert und liest die Zeile darüber als Typ — dort steht nichts. Die Reifen auf Höhe des Handelsnamens entstehen dadurch zu keiner Zeile.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** No direct data-field target.

## c3d63edabb1b: /abnahme/offene_funde/tabellenrest_familie_b/warum_offen

Source: [01_erkennung.yaml, line 722](<../../../../Schema/01_erkennung.yaml#L722>), ending at line 727.

```text
Die Ankerregel zu ändern heisst, den Kern des Lambsheimer Lesers zu ändern. Dieselbe Stelle hat schon einmal 30 Paare gekostet. Fünf benannte Verluste sind besser als eine ungemessene Umstellung — berichtigt wird mit dem Seitenbild in der Hand.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_rule_audit.py#L407>), file SHA256 bfdde58f4795b4317c4f1413cd6ad2fc6c586ca1e43f80713c7f8c0dd81391d0.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. The requested CLI contracts are separately exercised; the human new-family review/adoption actions are not automatically performed. Rule: /abnahme/offene_funde/tabellenrest_familie_b/warum_offen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abnahme/offene_funde/tabellenrest_familie_b/warum_offen before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8ada917b35d6: /@comment/728

Source: [01_erkennung.yaml, line 728](<../../../../Schema/01_erkennung.yaml#L728>), ending at line 735.

```text
=====================================================================
DIE EINSTUFUNG — die erste Frage, vor allem Lesen

Der Extraktor darf aus keinem Blatt etwas holen, dessen Bauart er
nicht benannt hat. Sonst wendet er die Regeln einer Familie auf eine
andere an — und genau das hat in Familie B 30 Paare gekostet
(FALLSTRICKE 6.49).
=====================================================================
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## b35db0955d2e: /einstufung/werkzeug

Source: [01_erkennung.yaml, line 738](<../../../../Schema/01_erkennung.yaml#L738>), ending at line 738.

```text
werkzeug/abnahme.py, Funktion `einstufen` — Prüfung 1
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /einstufung/werkzeug

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einstufung/werkzeug before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6ddbb62a91e7: /einstufung/ausgaenge/familie

Source: [01_erkennung.yaml, line 740](<../../../../Schema/01_erkennung.yaml#L740>), ending at line 740.

```text
bekannte Bauart, bekannte Regeln (A, B oder C)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /einstufung/ausgaenge/familie

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einstufung/ausgaenge/familie before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0afd6c1a2a11: /einstufung/ausgaenge/sonderfall

Source: [01_erkennung.yaml, line 741](<../../../../Schema/01_erkennung.yaml#L741>), ending at line 744.

```text
bekannte ABWEICHUNG, einzeln benannt und gemessen. Ein Sonderfall wird NICHT ausgeschlossen: er wird gezählt und mit seinen eigenen Regeln gelesen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /einstufung/ausgaenge/sonderfall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einstufung/ausgaenge/sonderfall before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8d498d815a14: /einstufung/ausgaenge/unbestimmt

Source: [01_erkennung.yaml, line 745](<../../../../Schema/01_erkennung.yaml#L745>), ending at line 748.

```text
nicht einzuordnen. NICHT laden. Auf die Liste, vor ein menschliches Auge — und das Ergebnis ist entweder eine neue Familie oder ein neuer Sonderfall.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /einstufung/ausgaenge/unbestimmt

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einstufung/ausgaenge/unbestimmt before declaring full closure.

**SQLite targets:** No direct data-field target.

## b4f423dc8b6d: /einstufung/warum_nicht_ausschliessen

Source: [01_erkennung.yaml, line 749](<../../../../Schema/01_erkennung.yaml#L749>), ending at line 753.

```text
Was ausgeschlossen wird, verschwindet aus jeder Kennzahl und damit aus dem Blick. Genau so sind die 27 Dateien ohne Tabelle und die eigene Ausgabe im Quellordner lange unbemerkt geblieben. Ein Sonderfall ist eine BENANNTE Abweichung, kein Abfall.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /einstufung/warum_nicht_ausschliessen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /einstufung/warum_nicht_ausschliessen before declaring full closure.

**SQLite targets:** No direct data-field target.

## f7d8bc65c336: /einstufung/gemessen_ueber_1132_dateien/familie:A_fahrzeugtyp

Source: [01_erkennung.yaml, line 755](<../../../../Schema/01_erkennung.yaml#L755>), ending at line 755.

```text
886
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 9bbd8474b2af: /einstufung/gemessen_ueber_1132_dateien/familie:B_handelsbezeichnung

Source: [01_erkennung.yaml, line 756](<../../../../Schema/01_erkennung.yaml#L756>), ending at line 756.

```text
200
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 87bb7212c015: /einstufung/gemessen_ueber_1132_dateien/familie:C_motorleistung

Source: [01_erkennung.yaml, line 757](<../../../../Schema/01_erkennung.yaml#L757>), ending at line 757.

```text
11
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## ab4341f20d10: /einstufung/gemessen_ueber_1132_dateien/sonderfall:ohne_tabelle_allgemeiner_teil

Source: [01_erkennung.yaml, line 758](<../../../../Schema/01_erkennung.yaml#L758>), ending at line 758.

```text
26
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 9e33bade23b4: /einstufung/gemessen_ueber_1132_dateien/sonderfall:B_zweisprachig

Source: [01_erkennung.yaml, line 759](<../../../../Schema/01_erkennung.yaml#L759>), ending at line 759.

```text
6
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 58a9b821b250: /einstufung/gemessen_ueber_1132_dateien/sonderfall:A_mit_radgroesse

Source: [01_erkennung.yaml, line 760](<../../../../Schema/01_erkennung.yaml#L760>), ending at line 760.

```text
2
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 89eccd873421: /einstufung/gemessen_ueber_1132_dateien/sonderfall:ohne_tabelle_reine_abe

Source: [01_erkennung.yaml, line 761](<../../../../Schema/01_erkennung.yaml#L761>), ending at line 761.

```text
1
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## a14cb42dc633: /einstufung/gemessen_ueber_1132_dateien/unbestimmt

Source: [01_erkennung.yaml, line 762](<../../../../Schema/01_erkennung.yaml#L762>), ending at line 762.

```text
0
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 9f6fdeb1ab8d: /sonderfaelle/A_mit_radgroesse/anzahl

Source: [01_erkennung.yaml, line 766](<../../../../Schema/01_erkennung.yaml#L766>), ending at line 766.

```text
2
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 46aaf94dbb30: /sonderfaelle/A_mit_radgroesse/dateien/0

Source: [01_erkennung.yaml, line 767](<../../../../Schema/01_erkennung.yaml#L767>), ending at line 767.

```text
575125101
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/A_mit_radgroesse/dateien/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/A_mit_radgroesse/dateien/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## fb27d0183625: /sonderfaelle/A_mit_radgroesse/dateien/1

Source: [01_erkennung.yaml, line 767](<../../../../Schema/01_erkennung.yaml#L767>), ending at line 767.

```text
575125170
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/A_mit_radgroesse/dateien/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/A_mit_radgroesse/dateien/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## b43c2afa71d2: /sonderfaelle/A_mit_radgroesse/erkannt_an

Source: [01_erkennung.yaml, line 768](<../../../../Schema/01_erkennung.yaml#L768>), ending at line 768.

```text
Kopfwörter `Radgröße` UND `Radaus-`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/A_mit_radgroesse/erkannt_an

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/A_mit_radgroesse/erkannt_an before declaring full closure.

**SQLite targets:** No direct data-field target.

## e0c2e114b52f: /sonderfaelle/A_mit_radgroesse/was_anders_ist

Source: [01_erkennung.yaml, line 769](<../../../../Schema/01_erkennung.yaml#L769>), ending at line 772.

```text
Statt der beiden Auflagenspalten stehen `Radgröße`, `Radausführung` und `Hinweise`. In der REIFEN-Zelle steht ein Genehmigungsfenster (`205/65R15 ab e4*98/14*0032*04`).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/A_mit_radgroesse/was_anders_ist

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/A_mit_radgroesse/was_anders_ist before declaring full closure.

**SQLite targets:** No direct data-field target.

## bc17dbc7cfd4: /sonderfaelle/A_mit_radgroesse/regeln

Source: [01_erkennung.yaml, line 773](<../../../../Schema/01_erkennung.yaml#L773>), ending at line 773.

```text
wie Familie A, zusätzlich `genehmigungsfenster` aus Teil 3
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/A_mit_radgroesse/regeln

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/A_mit_radgroesse/regeln before declaring full closure.

**SQLite targets:** No direct data-field target.

## 1982a667e78e: /sonderfaelle/B_zweisprachig/anzahl

Source: [01_erkennung.yaml, line 775](<../../../../Schema/01_erkennung.yaml#L775>), ending at line 775.

```text
6
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 742b8d581bd5: /sonderfaelle/B_zweisprachig/erkannt_an

Source: [01_erkennung.yaml, line 776](<../../../../Schema/01_erkennung.yaml#L776>), ending at line 776.

```text
Kopfwörter `Vehicle manufacturer/` oder `Power range`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/B_zweisprachig/erkannt_an

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/B_zweisprachig/erkannt_an before declaring full closure.

**SQLite targets:** No direct data-field target.

## a3dfcce70809: /sonderfaelle/B_zweisprachig/was_anders_ist

Source: [01_erkennung.yaml, line 777](<../../../../Schema/01_erkennung.yaml#L777>), ending at line 780.

```text
Der Kopf hat SECHS Zeilen statt drei: unter jeder deutschen Überschrift steht die englische. Wer sie für Daten hält, bekommt aus dem Gutachten zwei Fahrzeugzeilen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/B_zweisprachig/was_anders_ist

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/B_zweisprachig/was_anders_ist before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3d9fb04524d7: /sonderfaelle/B_zweisprachig/regeln

Source: [01_erkennung.yaml, line 781](<../../../../Schema/01_erkennung.yaml#L781>), ending at line 781.

```text
wie Familie B; die englischen Zeilen gehören zum Kopf
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/B_zweisprachig/regeln

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/B_zweisprachig/regeln before declaring full closure.

**SQLite targets:** No direct data-field target.

## 702757f83ade: /sonderfaelle/ohne_tabelle_allgemeiner_teil/anzahl

Source: [01_erkennung.yaml, line 783](<../../../../Schema/01_erkennung.yaml#L783>), ending at line 783.

```text
26
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## bba7026bd401: /sonderfaelle/ohne_tabelle_allgemeiner_teil/erkannt_an

Source: [01_erkennung.yaml, line 784](<../../../../Schema/01_erkennung.yaml#L784>), ending at line 784.

```text
keine Fahrzeugtabelle und kein Verweis auf ein Verwendungsbereichsgutachten
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/ohne_tabelle_allgemeiner_teil/erkannt_an

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/ohne_tabelle_allgemeiner_teil/erkannt_an before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3fb3240467e3: /sonderfaelle/ohne_tabelle_allgemeiner_teil/was_anders_ist

Source: [01_erkennung.yaml, line 785](<../../../../Schema/01_erkennung.yaml#L785>), ending at line 788.

```text
Der allgemeine Teil einer mehrteiligen Unterlage. Die Tabelle steht in den Anlagen; hier stehen Raddaten, Ausführungen, Benennungsstelle und die allgemeinen Hinweise.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/ohne_tabelle_allgemeiner_teil/was_anders_ist

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/ohne_tabelle_allgemeiner_teil/was_anders_ist before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6828e500bb36: /sonderfaelle/ohne_tabelle_allgemeiner_teil/regeln

Source: [01_erkennung.yaml, line 789](<../../../../Schema/01_erkennung.yaml#L789>), ending at line 789.

```text
siehe `dokumente_ohne_tabelle` weiter oben
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/ohne_tabelle_allgemeiner_teil/regeln

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/ohne_tabelle_allgemeiner_teil/regeln before declaring full closure.

**SQLite targets:** No direct data-field target.

## bc234efb18c7: /sonderfaelle/ohne_tabelle_reine_abe/anzahl

Source: [01_erkennung.yaml, line 791](<../../../../Schema/01_erkennung.yaml#L791>), ending at line 791.

```text
1
```

**Status:** Historical reference or example.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 0cb5d180de77: /sonderfaelle/ohne_tabelle_reine_abe/erkannt_an

Source: [01_erkennung.yaml, line 792](<../../../../Schema/01_erkennung.yaml#L792>), ending at line 792.

```text
`Verwendungsbereichsgutachten zu entnehmen`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/ohne_tabelle_reine_abe/erkannt_an

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/ohne_tabelle_reine_abe/erkannt_an before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8032df7358ca: /sonderfaelle/ohne_tabelle_reine_abe/regeln

Source: [01_erkennung.yaml, line 793](<../../../../Schema/01_erkennung.yaml#L793>), ending at line 793.

```text
kein Fahrzeugteil; verweist auf ein anderes Dokument
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/ohne_tabelle_reine_abe/regeln

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/ohne_tabelle_reine_abe/regeln before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7c6e101a2993: /sonderfaelle/regel_fuer_einen_neuen_sonderfall

Source: [01_erkennung.yaml, line 795](<../../../../Schema/01_erkennung.yaml#L795>), ending at line 801.

```text
Kommt eine Datei als `unbestimmt` zurück, wird sie von Hand angesehen und entweder einer Familie zugeschlagen (dann die Kopfzone in `04_abnahme.yaml` lernen) oder als Sonderfall hier eingetragen — mit Anzahl, Erkennungsmerkmal, dem was anders ist, und den Regeln, die dafür gelten. Erst danach darf sie in den Bestand.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [classifier_guard](<../../schema_rules_runtime.py#L99>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [check_all](<../../schema_source_admission.py#L19>), file SHA256 29254810629ad5705f005841680f943f169e2fcfa56aeb5e40c9bad8a4c29c80.

**Related tests:** role.abe_impact, role.general, role.unknown, corpus.no_mixed_family

**Result / reason still open:** Source-shape/classification fixtures are tested; every historical role exception is not represented in this small corpus. Rule: /sonderfaelle/regel_fuer_einen_neuen_sonderfall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /sonderfaelle/regel_fuer_einen_neuen_sonderfall before declaring full closure.

**SQLite targets:** No direct data-field target.
