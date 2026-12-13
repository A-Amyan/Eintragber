# Item-by-item audit: 02_felder_pflicht.yaml

German source quotations are retained verbatim. Related tests are evidence for their stated scope, not automatic proof of every sentence in a clause.

## 1e168889221b: /@comment/1

Source: [02_felder_pflicht.yaml, line 1](<../../../../Schema/02_felder_pflicht.yaml#L1>), ending at line 38.

```text
=====================================================================
Teil 2 von 3: PFLICHTANGABEN
Angaben, die JEDE Familie trägt. Der Ort ist je Familie verschieden,
die Angabe selbst nicht.

Felder je Angabe:
bedeutung   — wofür die Werkstatt sie braucht
ziel        — Tabelle.Spalte im Bestand
kunde       — steht sie auf dem Werkstattblatt?
je_familie  — ort / vorkommen / schreibweise / fallstricke

`vorkommen` kennt genau VIER Werte:
immer      — in jedem Gutachten dieser Familie vorhanden
meist      — vorhanden, Ausnahmen gemessen und benannt
selten     — die Familie führt die Angabe, aber in einer Handvoll
Gutachten; die Ausnahmen sind EINZELN benannt.
Zwei Werkzeuge behandeln `selten` verschieden, und
das ist Absicht:
schema_pruefen.py  — NICHT in den Nenner. Die
Angabe ist hier nicht erwartet; 204 Gutachten
mitzuzählen machte aus 91,9 % Lastindex 69,9 %
und meldete einen Fehler, wo keiner ist. Belegte
Werte bekommen eine eigene Hinweiszeile.
nicht_gefuehrt.py  — wie `meist`. Bei leerem Feld
gilt „dieses Gutachten nennt es nicht", nicht
„diese Familie führt es nicht" — denn sie kann.
nie        — diese Familie führt die Angabe NICHT; 0 % ist hier
das richtige Ergebnis und keine Lücke

WARUM ES `selten` GIBT. Drei Einträge standen hier auf `nie`, gemessen
an den 414 geladenen Gutachten. Über alle 1.132 gemessen stimmte das
nicht: zwei Lambsheimer Gutachten führen sehr wohl einen Lastindex.
`nie` ist die stärkste Aussage im Schema — sie nimmt eine Familie aus
dem Nenner und setzt einen Satz ins Werkstattblatt. Sie darf nur
stehen, wo über den GANZEN Vorrat gemessen wurde, nicht über den
geladenen Teil. Gefunden hat den Widerspruch `werkzeug/abnahme.py`,
Prüfung 9.
=====================================================================
```

**Status:** Schema/source conflict remains open.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** The selten denominator policy in this comment conflicts with 03 lastindex/B/regel. The API exposes include/exclude policies explicitly.

**Required next action:** Retain the source value and both competing rules; update the Schema only after explicitly resolving the contradiction.

**SQLite targets:** No direct data-field target.

## 4b335994dc42: /fahrzeugtyp/bedeutung

Source: [02_felder_pflicht.yaml, line 41](<../../../../Schema/02_felder_pflicht.yaml#L41>), ending at line 44.

```text
Das Kurzzeichen des Fahrzeugs (`8V`, `JC`, `CW1`). Die Frage der Werkstatt lautet immer „darf dieses Rad an DIESEN Typ" — ohne ihn ist die Zeile wertlos.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## de577147a884: /fahrzeugtyp/ziel

Source: [02_felder_pflicht.yaml, line 45](<../../../../Schema/02_felder_pflicht.yaml#L45>), ending at line 45.

```text
vehicle_row.chassis_types (JSON-Liste)
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 6d877c50fd40: /fahrzeugtyp/kunde

Source: [02_felder_pflicht.yaml, line 46](<../../../../Schema/02_felder_pflicht.yaml#L46>), ending at line 46.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 0698724f1441: /fahrzeugtyp/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 49](<../../../../Schema/02_felder_pflicht.yaml#L49>), ending at line 49.

```text
Tabellenspalte 1
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## aaea35f8daaa: /fahrzeugtyp/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 50](<../../../../Schema/02_felder_pflicht.yaml#L50>), ending at line 50.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 9d827e20c4c9: /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [02_felder_pflicht.yaml, line 52](<../../../../Schema/02_felder_pflicht.yaml#L52>), ending at line 52.

```text
Eine Zelle kann MEHRERE Typen führen, untereinander ohne Trennstrich
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 6b02e9ff72c3: /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/1

Source: [02_felder_pflicht.yaml, line 53](<../../../../Schema/02_felder_pflicht.yaml#L53>), ending at line 53.

```text
Komma trennt zwei Typen in einer Zeile (`164, 164 AMG`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 08c8c5882bfc: /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/2

Source: [02_felder_pflicht.yaml, line 54](<../../../../Schema/02_felder_pflicht.yaml#L54>), ending at line 54.

```text
Schrägstrich kann trennen (`GG/GY`) ODER zum Namen gehören (`A-H/Monocab/V`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/A_fahrzeugtyp/schreibweise/2 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## dcf97d5cf19c: /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [02_felder_pflicht.yaml, line 56](<../../../../Schema/02_felder_pflicht.yaml#L56>), ending at line 60.

```text
SAMMELZELLE: stehen zwei Typen ohne Trennstrich in einer Zelle und reicht die kW-Zelle über alle Reifenzeilen, gilt JEDER Typ für JEDEN Reifen. Am Seitenbild belegt (366-0028-16 S. 5: `JC`/`JC-HME`, `57-94` über acht Reifenzeilen).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 8bd30d6a3b27: /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/1

Source: [02_felder_pflicht.yaml, line 61](<../../../../Schema/02_felder_pflicht.yaml#L61>), ending at line 65.

```text
UMBRUCH: ein zu langer Name läuft auf der nächsten Zeile weiter (`AX1T(EU,` + `M)`). Kennzeichen: unpaarige Klammer, ein Schlusszeichen das nichts abschliesst, oder Text bis an die Kante des auf JENER Zeile verfügbaren Platzes.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 059001ebf0c2: /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/2

Source: [02_felder_pflicht.yaml, line 66](<../../../../Schema/02_felder_pflicht.yaml#L66>), ending at line 69.

```text
Die Spalte reicht bis an die Genehmigungsspalte, und die beginnt links ihrer Überschrift — `245G AMG` wurde `245G AMG e1`.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/2 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 2877e2835b6f: /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/3

Source: [02_felder_pflicht.yaml, line 70](<../../../../Schema/02_felder_pflicht.yaml#L70>), ending at line 82.

```text
NACHBARZELLE: zwei untereinanderstehende Zellen können denselben Typ ANFÜHREN und sich nur im Zusatz unterscheiden — oben `BL` allein, darunter `BL` + `BLE`. Sie haben eigene kW-Bereiche (74-121 / 76-136), eigene Genehmigungen und eigene Reifen. Belegt am Seitenbild (67884556 S. 3, Tabelle MAZDA 3). Wer die Typlisten vereinigt, gibt dem Zusatztyp die Reifen der anderen Zelle — eine Freigabe, die das Gutachten nicht erteilt. Von 109 nachgesehenen Abweichungen gingen sechs auf diese Verschmelzung zurück; es ist die einzige Fehlerart, die zu einem Rad führen kann, das kein Gutachten deckt. Unterscheidungsmerkmal ist nicht der Typname, sondern die Zellgrenze (Teil 6) zusammen mit kW-Bereich und Genehmigung.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/A_fahrzeugtyp/fallstricke/3 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 6c1ab50f34c7: /fahrzeugtyp/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 84](<../../../../Schema/02_felder_pflicht.yaml#L84>), ending at line 87.

```text
Identitätsspalte, die Zeile DIREKT ÜBER der ABE-Nummer. Der Stapel ist Handelsbezeichnung / (Motorisierung) / Fahrzeug-Typ / ABE-Nr.

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## ea0017686b01: /fahrzeugtyp/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 88](<../../../../Schema/02_felder_pflicht.yaml#L88>), ending at line 88.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## ecd48c3170f1: /fahrzeugtyp/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 90](<../../../../Schema/02_felder_pflicht.yaml#L90>), ending at line 90.

```text
Komma trennt mehrere Typen (`4F, 4F1`, `8P, 8PA, 8PB`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 0d4f83464507: /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [02_felder_pflicht.yaml, line 92](<../../../../Schema/02_felder_pflicht.yaml#L92>), ending at line 95.

```text
Vom Stapelanfang zu zählen trägt nicht: manche Stapel schieben Zusätze dazwischen (`1,5TSI`, `PHEV`, `- incl. Facelift 2016`). Nur die Zeile über der ABE-Nummer ist der Typ.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 7b633485dd4f: /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/1

Source: [02_felder_pflicht.yaml, line 96](<../../../../Schema/02_felder_pflicht.yaml#L96>), ending at line 100.

```text
Zwei Stapel folgen ohne Leerzeile aufeinander. Grenze ist die kW-Angabe — ABER sie darf innerhalb eines Stapels wechseln (`Audi A6 -/Avant` 89-140 über `4F, 4F1` 89-257). Ein Handelsname eröffnet den Stapel, ein Zusatz nicht.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## daf7508ab65d: /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/2

Source: [02_felder_pflicht.yaml, line 101](<../../../../Schema/02_felder_pflicht.yaml#L101>), ending at line 103.

```text
Die erste Ziffer der kW-Spalte ragt ins Identitätsfenster: `GA` wurde `GA   8`.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/B_handelsbezeichnung/fallstricke/2 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## c37461eafd3d: /fahrzeugtyp/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 105](<../../../../Schema/02_felder_pflicht.yaml#L105>), ending at line 107.

```text
NICHT in der Tabelle. Eigener Block `Typ(en):` über dem Tabellenkopf, linke Spalte; rechts daneben die Genehmigung.

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 10703048cffc: /fahrzeugtyp/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 108](<../../../../Schema/02_felder_pflicht.yaml#L108>), ending at line 108.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## f829280407c6: /fahrzeugtyp/je_familie/C_motorleistung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 110](<../../../../Schema/02_felder_pflicht.yaml#L110>), ending at line 110.

```text
ein Typ je Zeile
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 6d8579631dbf: /fahrzeugtyp/je_familie/C_motorleistung/fallstricke/0

Source: [02_felder_pflicht.yaml, line 112](<../../../../Schema/02_felder_pflicht.yaml#L112>), ending at line 114.

```text
Alle Typen des Blocks gelten für alle Reifen der folgenden Tabelle — es gibt keine Zuordnung je Zeile.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/C_motorleistung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/C_motorleistung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## e887166e24c5: /fahrzeugtyp/je_familie/C_motorleistung/fallstricke/1

Source: [02_felder_pflicht.yaml, line 115](<../../../../Schema/02_felder_pflicht.yaml#L115>), ending at line 119.

```text
Manche Typen tragen statt einer EG-Nummer eine nationale (`906 KA 30` / `L765`). Ein Muster, das nur `e\d+\*` kennt, verliert sie.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeugtyp/je_familie/C_motorleistung/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeugtyp/je_familie/C_motorleistung/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:vehicle_type_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## f52573d93d9e: /reifengroesse/bedeutung

Source: [02_felder_pflicht.yaml, line 121](<../../../../Schema/02_felder_pflicht.yaml#L121>), ending at line 121.

```text
Die Grösse, für die die Freigabe gilt.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d90e108fb6fd: /reifengroesse/ziel

Source: [02_felder_pflicht.yaml, line 122](<../../../../Schema/02_felder_pflicht.yaml#L122>), ending at line 122.

```text
vehicle_row.tire_size, tire_width, tire_ratio, tire_diameter
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## f6affe6f99fd: /reifengroesse/kunde

Source: [02_felder_pflicht.yaml, line 123](<../../../../Schema/02_felder_pflicht.yaml#L123>), ending at line 123.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 25d0a045afc3: /reifengroesse/form

Source: [02_felder_pflicht.yaml, line 124](<../../../../Schema/02_felder_pflicht.yaml#L124>), ending at line 124.

```text
\d{3}/\d{2}[RZ]{1,2}\d{2}C?
```

**Status:** Schema/source conflict remains open.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** The printed 185/65HR15 case is not covered by the narrow [RZ] pattern. The reader preserves HR/VR forms and separates their speed prefix.

**Required next action:** Retain the source value and both competing rules; update the Schema only after explicitly resolving the contradiction.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 5f5ba84ae9cc: /reifengroesse/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 127](<../../../../Schema/02_felder_pflicht.yaml#L127>), ending at line 127.

```text
Tabellenspalte 4
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## c0b218894676: /reifengroesse/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 128](<../../../../Schema/02_felder_pflicht.yaml#L128>), ending at line 128.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## b5206f067158: /reifengroesse/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [02_felder_pflicht.yaml, line 130](<../../../../Schema/02_felder_pflicht.yaml#L130>), ending at line 130.

```text
Lastindex schliesst unmittelbar an (`215/50R17 91`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /reifengroesse/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /reifengroesse/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## f966c985b427: /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [02_felder_pflicht.yaml, line 132](<../../../../Schema/02_felder_pflicht.yaml#L132>), ending at line 134.

```text
Die Spalte rutscht auf Fortsetzungszeilen nach rechts; ein Fenster, das am Zeilenende endet, holt Auflagenschlüssel.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 3856586ea63b: /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/1

Source: [02_felder_pflicht.yaml, line 135](<../../../../Schema/02_felder_pflicht.yaml#L135>), ending at line 147.

```text
GEFÄHRLICH, dieselbe Gefahr wie bei C_motorleistung, nur an anderer Stelle: die Spalte `Auflagen` ganz rechts trägt EBENFALLS eine Reifengrösse — die Erstausrüstung, als BEDINGUNG an das Fahrzeug: `nur Ausführung mit 215/50R17 OE`. Sie wählt die Fahrzeugvariante aus und erlaubt nichts. Zwei Zellen desselben Typs unterscheiden sich oft NUR hierin. Gemessen über alle 1.130 Gutachten: 12 Stellen in drei Dokumenten (66364505, 66365504, 68764518), alle Familie A. Selten, aber folgenschwer: die Grösse ist dem Fahrzeug plausibel — sie liegt ja ab Werk darauf —, und der Griff „Felgen tauschen, Reifen behalten" ist der naheliegendste in der Werkstatt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 7aee91ae96b7: /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/2

Source: [02_felder_pflicht.yaml, line 148](<../../../../Schema/02_felder_pflicht.yaml#L148>), ending at line 153.

```text
`OE` heisst NICHT überall dasselbe. Weit häufiger steht es beim Befestigungsmittel (`OE-Schraube`, `OE-Mutter`: 55 bzw. 46 Stellen) und meint dort das Serienteil. Nur in Verbindung mit einer Reifengrösse ist es die Ausrüstungsbedingung oben. Wer auf das Wort allein prüft, trifft das Falsche.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /reifengroesse/je_familie/A_fahrzeugtyp/fallstricke/2 before declaring full closure.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 945460edf104: /reifengroesse/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 155](<../../../../Schema/02_felder_pflicht.yaml#L155>), ending at line 155.

```text
Tabellenspalte 3
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 6f1574cffd39: /reifengroesse/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 156](<../../../../Schema/02_felder_pflicht.yaml#L156>), ending at line 156.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 1b136b1d0869: /reifengroesse/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 158](<../../../../Schema/02_felder_pflicht.yaml#L158>), ending at line 158.

```text
ohne Lastindex
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /reifengroesse/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /reifengroesse/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 937454311d2f: /reifengroesse/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 160](<../../../../Schema/02_felder_pflicht.yaml#L160>), ending at line 160.

```text
Spalte `zulässige Reifengrößen`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 88a55b52d86f: /reifengroesse/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 161](<../../../../Schema/02_felder_pflicht.yaml#L161>), ending at line 161.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 0b0709aeb519: /reifengroesse/je_familie/C_motorleistung/fallstricke/0

Source: [02_felder_pflicht.yaml, line 163](<../../../../Schema/02_felder_pflicht.yaml#L163>), ending at line 168.

```text
GEFÄHRLICH: die Spalte `Handelsbezeichnungen` daneben trägt EBENFALLS Reifengrössen — die SERIENbereifung („mit 215/65R16C oder 215/60R17C Serienreifen"). Wer die Zeile als Ganzes absucht, macht aus einer Bedingung eine Freigabe. Die Spaltengrenze ist hier Pflicht, nicht Feinschliff.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /reifengroesse/je_familie/C_motorleistung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /reifengroesse/je_familie/C_motorleistung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d0b9587dddca: /reifengroesse/je_familie/C_motorleistung/fallstricke/1

Source: [02_felder_pflicht.yaml, line 169](<../../../../Schema/02_felder_pflicht.yaml#L169>), ending at line 169.

```text
Unter jeder Grösse steht ihre eigene Auflagenzeile (`A93) T98)`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /reifengroesse/je_familie/C_motorleistung/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /reifengroesse/je_familie/C_motorleistung/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:tire_specification

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## b5c78945e31d: /betriebserlaubnis/bedeutung

Source: [02_felder_pflicht.yaml, line 172](<../../../../Schema/02_felder_pflicht.yaml#L172>), ending at line 174.

```text
Die EG-Typgenehmigung des Fahrzeugs. Sie unterscheidet Baustände, die denselben Typ tragen.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 994aca48c3ef: /betriebserlaubnis/ziel

Source: [02_felder_pflicht.yaml, line 175](<../../../../Schema/02_felder_pflicht.yaml#L175>), ending at line 175.

```text
vehicle_row.type_approvals (JSON-Liste), row_approval
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 949ce17de434: /betriebserlaubnis/kunde

Source: [02_felder_pflicht.yaml, line 176](<../../../../Schema/02_felder_pflicht.yaml#L176>), ending at line 176.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 44b718639274: /betriebserlaubnis/form

Source: [02_felder_pflicht.yaml, line 177](<../../../../Schema/02_felder_pflicht.yaml#L177>), ending at line 177.

```text
e\d{1,2}\*<Vorschrift>\*<Nummer>\*<Nachtrag>
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 83012d1a5529: /betriebserlaubnis/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 180](<../../../../Schema/02_felder_pflicht.yaml#L180>), ending at line 180.

```text
Tabellenspalte 2
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## cdf019d53ea5: /betriebserlaubnis/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 181](<../../../../Schema/02_felder_pflicht.yaml#L181>), ending at line 181.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## dfc1304a602c: /betriebserlaubnis/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [02_felder_pflicht.yaml, line 183](<../../../../Schema/02_felder_pflicht.yaml#L183>), ending at line 183.

```text
Nachtrag oft als `..` abgekürzt (`e6*2001/116*0120*..`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 6364faf5575d: /betriebserlaubnis/je_familie/A_fahrzeugtyp/schreibweise/1

Source: [02_felder_pflicht.yaml, line 184](<../../../../Schema/02_felder_pflicht.yaml#L184>), ending at line 184.

```text
Mehrere Nummern untereinander in EINER Zelle
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/A_fahrzeugtyp/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/A_fahrzeugtyp/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 30ad3ffbfa0c: /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [02_felder_pflicht.yaml, line 186](<../../../../Schema/02_felder_pflicht.yaml#L186>), ending at line 190.

```text
Die Nummern gehören der ZELLE, nicht der Zeile. Seitenbild 366-0028-16 S. 9: Typzelle `YN`/`YNS`, Genehmigungszelle mit vier Nummern, KEIN Trennstrich dazwischen. Eine Zuordnung je Zeile zu lesen heisst, eine Angabe zu erfinden.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 85c2d031b038: /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/1

Source: [02_felder_pflicht.yaml, line 191](<../../../../Schema/02_felder_pflicht.yaml#L191>), ending at line 193.

```text
Steht oft nur einmal über dem Block und gilt für die folgenden kW-Zellen mit (66365524).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## ad6d52ec3bec: /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/2

Source: [02_felder_pflicht.yaml, line 194](<../../../../Schema/02_felder_pflicht.yaml#L194>), ending at line 194.

```text
Ragt über die Spaltenkante hinaus — `*0091*..` wurde `*009`.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/A_fahrzeugtyp/fallstricke/2 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## b8fc0ee2bfcc: /betriebserlaubnis/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 196](<../../../../Schema/02_felder_pflicht.yaml#L196>), ending at line 196.

```text
Identitätsspalte, Zeile unter dem Fahrzeug-Typ
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## ac25d1c9490c: /betriebserlaubnis/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 197](<../../../../Schema/02_felder_pflicht.yaml#L197>), ending at line 197.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 5aa7c0ccac37: /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 199](<../../../../Schema/02_felder_pflicht.yaml#L199>), ending at line 199.

```text
Mehrere Nummern je eine Zeile, durch `;` getrennt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 72bb33adbbc4: /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/1

Source: [02_felder_pflicht.yaml, line 200](<../../../../Schema/02_felder_pflicht.yaml#L200>), ending at line 201.

```text
Die Nummer selbst bricht um: `e6*2001/116*` / `0103*00-05`

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 1352c1de1caa: /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/2

Source: [02_felder_pflicht.yaml, line 202](<../../../../Schema/02_felder_pflicht.yaml#L202>), ending at line 204.

```text
Mehrere Nummern unter EINEM Kopf: `e1*2001/116*` / `0369*00-16;` / `0374*00-01;` / `0375*00`

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/B_handelsbezeichnung/schreibweise/2 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 60d43fe60d63: /betriebserlaubnis/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [02_felder_pflicht.yaml, line 206](<../../../../Schema/02_felder_pflicht.yaml#L206>), ending at line 208.

```text
Beim Zusammensetzen darf die Fortsetzungszeile NICHT geleert werden: die Stapelgrenzen werden an derselben Spalte abgelesen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 14a24effb309: /betriebserlaubnis/je_familie/B_handelsbezeichnung/fallstricke/1

Source: [02_felder_pflicht.yaml, line 209](<../../../../Schema/02_felder_pflicht.yaml#L209>), ending at line 211.

```text
Seit 2018/858 sind die laufenden Nummern fünfstellig (`00270*..`).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /betriebserlaubnis/je_familie/B_handelsbezeichnung/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /betriebserlaubnis/je_familie/B_handelsbezeichnung/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## be385e401ca4: /betriebserlaubnis/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 213](<../../../../Schema/02_felder_pflicht.yaml#L213>), ending at line 213.

```text
Block `Typ(en): / ABE / EG-Genehmigung(en):`, rechte Spalte
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 316f96278dab: /betriebserlaubnis/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 214](<../../../../Schema/02_felder_pflicht.yaml#L214>), ending at line 214.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:approval_set, schema_type_approval

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d1741a7da81c: /verkaufsbezeichnung/bedeutung

Source: [02_felder_pflicht.yaml, line 217](<../../../../Schema/02_felder_pflicht.yaml#L217>), ending at line 219.

```text
Der Name, unter dem die Werkstatt das Fahrzeug sucht (`CIVIC`, `Audi A3`). Ohne sie kommt die Zeile nicht in den Index.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 8eab4e9ec4c1: /verkaufsbezeichnung/ziel

Source: [02_felder_pflicht.yaml, line 220](<../../../../Schema/02_felder_pflicht.yaml#L220>), ending at line 220.

```text
vehicle_row.designation, designation_norm
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 2e5f35bd40fc: /verkaufsbezeichnung/kunde

Source: [02_felder_pflicht.yaml, line 221](<../../../../Schema/02_felder_pflicht.yaml#L221>), ending at line 221.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 53cae2464d42: /verkaufsbezeichnung/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 224](<../../../../Schema/02_felder_pflicht.yaml#L224>), ending at line 224.

```text
Zeile `Verkaufsbezeichnung:` unmittelbar über dem Tabellenkopf
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 506788bac14e: /verkaufsbezeichnung/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 225](<../../../../Schema/02_felder_pflicht.yaml#L225>), ending at line 225.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 51e42c737e30: /verkaufsbezeichnung/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [02_felder_pflicht.yaml, line 227](<../../../../Schema/02_felder_pflicht.yaml#L227>), ending at line 227.

```text
mehrere durch Komma (`MAZDA 6, MAZDA CX-5`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /verkaufsbezeichnung/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /verkaufsbezeichnung/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## f92f7a24958f: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 229](<../../../../Schema/02_felder_pflicht.yaml#L229>), ending at line 229.

```text
erste Zeile des Identitätsstapels
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 256d63ec7f56: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 230](<../../../../Schema/02_felder_pflicht.yaml#L230>), ending at line 230.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 206360f15621: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 232](<../../../../Schema/02_felder_pflicht.yaml#L232>), ending at line 232.

```text
`VW Golf (VII) /-Variant`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 3348ce291ff2: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/schreibweise/1

Source: [02_felder_pflicht.yaml, line 233](<../../../../Schema/02_felder_pflicht.yaml#L233>), ending at line 233.

```text
`Skoda Octavia (III)`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## bb21004c6846: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [02_felder_pflicht.yaml, line 235](<../../../../Schema/02_felder_pflicht.yaml#L235>), ending at line 237.

```text
Derselbe Fahrzeugtyp trägt mehrere Handelsnamen, die sich erst an der kW-Angabe unterscheiden (`VW Golf (VII) R` vs `GTE`).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 4c4dc5f5d52b: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/fallstricke/1

Source: [02_felder_pflicht.yaml, line 238](<../../../../Schema/02_felder_pflicht.yaml#L238>), ending at line 241.

```text
In der Stapelzeile können Reste einer Nummernzeile stehen (`98/14,2001/116`) — ein Handelsname trägt Buchstaben und beginnt nicht mit einer Ziffer.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /verkaufsbezeichnung/je_familie/B_handelsbezeichnung/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 294853d10450: /verkaufsbezeichnung/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 243](<../../../../Schema/02_felder_pflicht.yaml#L243>), ending at line 243.

```text
Tabellenspalte `Handelsbezeichnungen`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 9393fbd05bde: /verkaufsbezeichnung/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 244](<../../../../Schema/02_felder_pflicht.yaml#L244>), ending at line 244.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 717092e904f0: /verkaufsbezeichnung/je_familie/C_motorleistung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 246](<../../../../Schema/02_felder_pflicht.yaml#L246>), ending at line 250.

```text
Mit Zusatz in Klammern über mehrere Zeilen: `Ford Transit Custom (geschlossener Kasten, Baureihe W906, Modelljahr 2006-2017)`

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /verkaufsbezeichnung/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /verkaufsbezeichnung/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:trade_name, schema_case:model

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 86fbe12afe9e: /leistung/bedeutung

Source: [02_felder_pflicht.yaml, line 252](<../../../../Schema/02_felder_pflicht.yaml#L252>), ending at line 255.

```text
Der Motorleistungsbereich in kW, für den die Freigabe gilt. Eine leere Zelle unter einem NEUEN Typ heisst „keine Einschränkung"; auf einer Fortsetzungszeile heisst sie „gilt weiter".

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 7f240e4668c0: /leistung/ziel

Source: [02_felder_pflicht.yaml, line 256](<../../../../Schema/02_felder_pflicht.yaml#L256>), ending at line 256.

```text
vehicle_row.power_kw_min, power_kw_max
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## dbeb04b5e47b: /leistung/kunde

Source: [02_felder_pflicht.yaml, line 257](<../../../../Schema/02_felder_pflicht.yaml#L257>), ending at line 257.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 465035b7af78: /leistung/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 260](<../../../../Schema/02_felder_pflicht.yaml#L260>), ending at line 260.

```text
Tabellenspalte 3
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## a22d8eaabb54: /leistung/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 261](<../../../../Schema/02_felder_pflicht.yaml#L261>), ending at line 261.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## f911a8b1d47b: /leistung/je_familie/A_fahrzeugtyp/ausnahmen

Source: [02_felder_pflicht.yaml, line 262](<../../../../Schema/02_felder_pflicht.yaml#L262>), ending at line 262.

```text
2,6 % der Zeilen ohne Angabe
```

**Status:** Historical reference or example.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## f40e2c1d6029: /leistung/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [02_felder_pflicht.yaml, line 264](<../../../../Schema/02_felder_pflicht.yaml#L264>), ending at line 264.

```text
Spanne `85 - 135`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## 45c6eca28d2e: /leistung/je_familie/A_fahrzeugtyp/schreibweise/1

Source: [02_felder_pflicht.yaml, line 265](<../../../../Schema/02_felder_pflicht.yaml#L265>), ending at line 265.

```text
Einzelwert `32`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/A_fahrzeugtyp/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/A_fahrzeugtyp/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## ef1e33505501: /leistung/je_familie/A_fahrzeugtyp/schreibweise/2

Source: [02_felder_pflicht.yaml, line 266](<../../../../Schema/02_felder_pflicht.yaml#L266>), ending at line 266.

```text
Liste `55, 60`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/A_fahrzeugtyp/schreibweise/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/A_fahrzeugtyp/schreibweise/2 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## 4b7f155106e7: /leistung/je_familie/A_fahrzeugtyp/schreibweise/3

Source: [02_felder_pflicht.yaml, line 267](<../../../../Schema/02_felder_pflicht.yaml#L267>), ending at line 267.

```text
Klammer `65 (130)` — der Wert in Klammern ist die obere Grenze
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/A_fahrzeugtyp/schreibweise/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/A_fahrzeugtyp/schreibweise/3 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## 4734b01bd80d: /leistung/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [02_felder_pflicht.yaml, line 269](<../../../../Schema/02_felder_pflicht.yaml#L269>), ending at line 272.

```text
Das Fenster reicht links in die Genehmigung (`2*..    32`) und rechts in die Auflagen (`247` wurde zu 247 kW). Beidseitig begrenzen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## 6603f1eef55f: /leistung/je_familie/A_fahrzeugtyp/fallstricke/1

Source: [02_felder_pflicht.yaml, line 273](<../../../../Schema/02_felder_pflicht.yaml#L273>), ending at line 275.

```text
Eine neue kW-Zelle eröffnet eine neue Gruppe; die Typen laufen weiter, wenn die Zeile keinen neuen nennt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/A_fahrzeugtyp/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/A_fahrzeugtyp/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | meist | sample_presence_recorded |

## 7d06934e47a8: /leistung/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 277](<../../../../Schema/02_felder_pflicht.yaml#L277>), ending at line 277.

```text
Tabellenspalte 2, auf JEDER Zeile wiederholt
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 8e282fd0d43a: /leistung/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 278](<../../../../Schema/02_felder_pflicht.yaml#L278>), ending at line 278.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 06acc7b2f594: /leistung/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 280](<../../../../Schema/02_felder_pflicht.yaml#L280>), ending at line 280.

```text
`66-147`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## e8b6b89302f0: /leistung/je_familie/B_handelsbezeichnung/schreibweise/1

Source: [02_felder_pflicht.yaml, line 281](<../../../../Schema/02_felder_pflicht.yaml#L281>), ending at line 281.

```text
`180,228`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/B_handelsbezeichnung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/B_handelsbezeichnung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 33db2922a73d: /leistung/je_familie/B_handelsbezeichnung/schreibweise/2

Source: [02_felder_pflicht.yaml, line 282](<../../../../Schema/02_felder_pflicht.yaml#L282>), ending at line 282.

```text
`221`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/B_handelsbezeichnung/schreibweise/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/B_handelsbezeichnung/schreibweise/2 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 4d67ded6b4ed: /leistung/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 284](<../../../../Schema/02_felder_pflicht.yaml#L284>), ending at line 284.

```text
Tabellenspalte 1
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## b6193d9d6f87: /leistung/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 285](<../../../../Schema/02_felder_pflicht.yaml#L285>), ending at line 285.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## dfba4c190210: /leistung/je_familie/C_motorleistung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 287](<../../../../Schema/02_felder_pflicht.yaml#L287>), ending at line 287.

```text
`81 bis 125` — ausgeschrieben
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 5d5b74c36dff: /leistung/je_familie/C_motorleistung/schreibweise/1

Source: [02_felder_pflicht.yaml, line 288](<../../../../Schema/02_felder_pflicht.yaml#L288>), ending at line 288.

```text
nicht mit Bindestrich
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/C_motorleistung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/C_motorleistung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## bc5972e65561: /leistung/je_familie/C_motorleistung/fallstricke/0

Source: [02_felder_pflicht.yaml, line 290](<../../../../Schema/02_felder_pflicht.yaml#L290>), ending at line 294.

```text
Das Fenster darf NUR bis zur Spalte `Handelsbezeichnungen` reichen: "dort steht `Modelljahr 2006-2017`, und ein Muster ohne" Ziffernschranken liest daraus 6 bis 201 kW.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [power](<../../schema_rules_runtime.py#L46>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** power.range, power.single, power.list, power.parenthesis, power.written, power.engine_list, power.year_not_plausible, power.no_approval_fragment, power.empty, corpus.power_values

**Result / reason still open:** Numeric list/range/parenthesis fixtures and frozen cells are tested; unrepresented layout variants still require a separately annotated source. Rule: /leistung/je_familie/C_motorleistung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /leistung/je_familie/C_motorleistung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:engine_power_kw

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 6c2611fa1b27: /auflagen/bedeutung

Source: [02_felder_pflicht.yaml, line 296](<../../../../Schema/02_felder_pflicht.yaml#L296>), ending at line 298.

```text
Die Bedingungen, unter denen die Kombination zulässig ist. Sie tragen den eigentlichen Inhalt der Freigabe.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d6976ea738f9: /auflagen/ziel

Source: [02_felder_pflicht.yaml, line 299](<../../../../Schema/02_felder_pflicht.yaml#L299>), ending at line 299.

```text
row_code (Verweis), code_definition (Wortlaut)
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d2878142b8e6: /auflagen/kunde

Source: [02_felder_pflicht.yaml, line 300](<../../../../Schema/02_felder_pflicht.yaml#L300>), ending at line 300.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 3664b758f88e: /@comment/302

Source: [02_felder_pflicht.yaml, line 302](<../../../../Schema/02_felder_pflicht.yaml#L302>), ending at line 322.

```text
-------------------------------------------------------------------
WARNUNG — gilt für jede Familie und steht deshalb bei jeder noch
einmal: EIN CODE OHNE SEINEN NAMENSRAUM IST WERTLOS.

Derselbe Schlüssel trägt in zwei Räumen zwei verschiedene Regeln.
Gemessen an den Wortlauten im Bestand:

A06  RHEINLAND Mindesteinschraubtiefen der Radschrauben
RA        bei Ersatz-/Notrad die serienmässigen Befestigungsteile
A07  RHEINLAND nur die Befestigungsmittel aus der Tabelle
RA        Hinweis auf den vorgeschriebenen Reifendruck
A10  RHEINLAND nur feingliedrige Schneeketten zulässig
RA        Räder nur an der Innenseite auswuchten
A11  RHEINLAND nur feingliedrige Schneeketten
RA        auch zulässig an Fahrzeugen mit Hybridantrieb

Sieben Codes teilen sich die beiden Räume, SECHS davon mit völlig
verschiedener Bedeutung. Ein verwechselter Raum druckt eine
Auflage auf das Werkstattblatt, die das Gutachten nicht erteilt
hat.
-------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [corpus](<../../schema_rule_checks.py#L101>), file SHA256 eb11a3a5bd3ff2b9754e6f546a6375d98ad82147def4aee27f4010a2108facb0.
- [text_accounting](<../../schema_rule_native_text.py#L106>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.source_hashes, corpus.field_table_integrity, corpus.ordered_text_accounting, corpus.unparsed_values_retained

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## d94810350612: /auflagen/namensraum_pflicht

Source: [02_felder_pflicht.yaml, line 323](<../../../../Schema/02_felder_pflicht.yaml#L323>), ending at line 326.

```text
Jeder gelesene Code wird MIT seinem Namensraum abgelegt. Ein Code ohne Raum wird nicht aufgelöst, sondern als unaufgelöst gemeldet.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/namensraum_pflicht

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/namensraum_pflicht before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 5d91a5b0b4d3: /auflagen/je_familie/A_fahrzeugtyp/namensraum

Source: [02_felder_pflicht.yaml, line 329](<../../../../Schema/02_felder_pflicht.yaml#L329>), ending at line 329.

```text
NUMERISCH
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 9fb390bb69e5: /auflagen/je_familie/A_fahrzeugtyp/kollision

Source: [02_felder_pflicht.yaml, line 330](<../../../../Schema/02_felder_pflicht.yaml#L330>), ending at line 331.

```text
Keine bekannte Kollision: die numerischen Schlüssel (10B, 11A, 247)\n          kommen in keinem anderen Raum vor.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/A_fahrzeugtyp/kollision

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/A_fahrzeugtyp/kollision before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 3f41534586ad: /auflagen/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 332](<../../../../Schema/02_felder_pflicht.yaml#L332>), ending at line 334.

```text
Zwei Spalten: `Auflagen zu Reifen` (gilt für DIESE Reifengrösse) und `Auflagen` (gilt für den ganzen Block)

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## b29e6e5e6528: /auflagen/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 335](<../../../../Schema/02_felder_pflicht.yaml#L335>), ending at line 335.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 7f338a90a964: /auflagen/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [02_felder_pflicht.yaml, line 337](<../../../../Schema/02_felder_pflicht.yaml#L337>), ending at line 337.

```text
`11A; 24J; 51J` — Semikolon getrennt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 19deb4ec9c32: /auflagen/je_familie/A_fahrzeugtyp/verzeichnis

Source: [02_felder_pflicht.yaml, line 338](<../../../../Schema/02_felder_pflicht.yaml#L338>), ending at line 338.

```text
unter der Tabelle, `10B) Die mit ...`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/A_fahrzeugtyp/verzeichnis

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/A_fahrzeugtyp/verzeichnis before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## bcddd23309cb: /auflagen/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [02_felder_pflicht.yaml, line 340](<../../../../Schema/02_felder_pflicht.yaml#L340>), ending at line 343.

```text
Das Verzeichnis beginnt in derselben Spalte wie die Fahrzeugtypen und wurde als Typ gelesen — 4.000 erfundene Paare in einem Durchgang.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 0840ad451080: /auflagen/je_familie/B_handelsbezeichnung/namensraum

Source: [02_felder_pflicht.yaml, line 345](<../../../../Schema/02_felder_pflicht.yaml#L345>), ending at line 345.

```text
ALPHA_RHEINLAND
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 83acb685d196: /auflagen/je_familie/B_handelsbezeichnung/kollision

Source: [02_felder_pflicht.yaml, line 346](<../../../../Schema/02_felder_pflicht.yaml#L346>), ending at line 347.

```text
KOLLIDIERT mit ALPHA_RA (Familie C) in A06, A07, A10, A11, G01,\n          T98, T99 — sechs davon mit verschiedener Bedeutung. Ein Code\n          dieser Familie darf NIE gegen das Verzeichnis der Familie C\n          aufgelöst werden.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/B_handelsbezeichnung/kollision

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/B_handelsbezeichnung/kollision before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 4875bce3e089: /auflagen/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 348](<../../../../Schema/02_felder_pflicht.yaml#L348>), ending at line 350.

```text
Zwei Spalten: `Reifenbezogene Auflagen und Hinweise` und `Auflagen und Hinweise`

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 7e6405e13f96: /auflagen/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 351](<../../../../Schema/02_felder_pflicht.yaml#L351>), ending at line 351.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## a0d27287ae80: /auflagen/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 353](<../../../../Schema/02_felder_pflicht.yaml#L353>), ending at line 353.

```text
`A01 K2b T89 T93` — durch Leerzeichen getrennt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## a6f725cab49f: /auflagen/je_familie/B_handelsbezeichnung/verzeichnis

Source: [02_felder_pflicht.yaml, line 354](<../../../../Schema/02_felder_pflicht.yaml#L354>), ending at line 354.

```text
eigener Abschnitt, `K1a Die Radabdeckung ...`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/B_handelsbezeichnung/verzeichnis

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/B_handelsbezeichnung/verzeichnis before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 4e7e51467f63: /auflagen/je_familie/C_motorleistung/namensraum

Source: [02_felder_pflicht.yaml, line 356](<../../../../Schema/02_felder_pflicht.yaml#L356>), ending at line 356.

```text
ALPHA_RA
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## be94e129c554: /auflagen/je_familie/C_motorleistung/kollision

Source: [02_felder_pflicht.yaml, line 357](<../../../../Schema/02_felder_pflicht.yaml#L357>), ending at line 358.

```text
KOLLIDIERT mit ALPHA_RHEINLAND (Familie B), siehe dort. Der Raum\n          ist der kleinste (23 Schlüssel) und deshalb am ehesten\n          unvollständig — ein unbekannter Code wird gemeldet, nicht\n          gegen einen anderen Raum aufgelöst.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/C_motorleistung/kollision

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/C_motorleistung/kollision before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 09fd2352fee2: /auflagen/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 359](<../../../../Schema/02_felder_pflicht.yaml#L359>), ending at line 361.

```text
Unter jeder Reifengrösse in DERSELBEN Spalte, plus eine Spalte `Auflagen und Hinweise` rechts

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 8442e2cb28df: /auflagen/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 362](<../../../../Schema/02_felder_pflicht.yaml#L362>), ending at line 362.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 92de216dee77: /auflagen/je_familie/C_motorleistung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 364](<../../../../Schema/02_felder_pflicht.yaml#L364>), ending at line 364.

```text
`A93a) T99)` — mit schliessender Klammer
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [role_scope](<../../schema_complete_relations.py#L65>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [source_fragments](<../../schema_alignment.py#L125>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [namespace_contract](<../../schema_rules_runtime.py#L122>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.

**Related tests:** namespace.same_code_different_family, namespace.numeric_does_not_override, namespace.numbered_local, namespace.unknown_family, namespace.verified_issuer_conflict, corpus.document_local_namespace

**Result / reason still open:** Same-document namespace and definition links are checked; semantic meaning, negation and every illustrated code/footnote scope are not independently proven by those link checks. Rule: /auflagen/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auflagen/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## c10bab7d39d4: /radgroesse/bedeutung

Source: [02_felder_pflicht.yaml, line 367](<../../../../Schema/02_felder_pflicht.yaml#L367>), ending at line 367.

```text
Felgenmass des Sonderrades.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## b7c901673e9e: /radgroesse/ziel

Source: [02_felder_pflicht.yaml, line 368](<../../../../Schema/02_felder_pflicht.yaml#L368>), ending at line 368.

```text
document.rim_size, rim_width_in, rim_diameter_in
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 7c42c2523921: /radgroesse/kunde

Source: [02_felder_pflicht.yaml, line 369](<../../../../Schema/02_felder_pflicht.yaml#L369>), ending at line 369.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 574e5c511239: /radgroesse/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 372](<../../../../Schema/02_felder_pflicht.yaml#L372>), ending at line 372.

```text
Raddaten-Block, `Radgröße nach Norm : 7 1/2 J X 17 H2`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 65ce8b2bd295: /radgroesse/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 373](<../../../../Schema/02_felder_pflicht.yaml#L373>), ending at line 373.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 6b8c860e32cc: /radgroesse/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [02_felder_pflicht.yaml, line 375](<../../../../Schema/02_felder_pflicht.yaml#L375>), ending at line 375.

```text
Zoll als Bruch mit Leerzeichen (`7 1/2 J X 17 H2`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /radgroesse/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /radgroesse/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 388665efdbd6: /radgroesse/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 377](<../../../../Schema/02_felder_pflicht.yaml#L377>), ending at line 377.

```text
Kopfblock, `Radgröße   7.0Jx17H2`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 8274b69e4965: /radgroesse/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 378](<../../../../Schema/02_felder_pflicht.yaml#L378>), ending at line 378.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 6a30eb885e0a: /radgroesse/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 380](<../../../../Schema/02_felder_pflicht.yaml#L380>), ending at line 380.

```text
Dezimalpunkt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /radgroesse/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /radgroesse/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 60174d052493: /radgroesse/je_familie/B_handelsbezeichnung/schreibweise/1

Source: [02_felder_pflicht.yaml, line 381](<../../../../Schema/02_felder_pflicht.yaml#L381>), ending at line 381.

```text
ohne Leerzeichen (`7.0Jx17H2`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /radgroesse/je_familie/B_handelsbezeichnung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /radgroesse/je_familie/B_handelsbezeichnung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## dd5aefd11631: /radgroesse/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 383](<../../../../Schema/02_felder_pflicht.yaml#L383>), ending at line 383.

```text
Raddaten, `Radgröße: 7½Jx18H2`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d1fc2f3a6050: /radgroesse/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 384](<../../../../Schema/02_felder_pflicht.yaml#L384>), ending at line 384.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## e817b0c5d760: /radgroesse/je_familie/C_motorleistung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 386](<../../../../Schema/02_felder_pflicht.yaml#L386>), ending at line 386.

```text
Bruchzeichen ½ statt 1/2
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /radgroesse/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /radgroesse/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_document_dimension:rim_dimensions, schema_technical_value:rim_size

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## bc043f45fc3d: /einpresstiefe/bedeutung

Source: [02_felder_pflicht.yaml, line 389](<../../../../Schema/02_felder_pflicht.yaml#L389>), ending at line 389.

```text
ET in mm — entscheidet über die Spurweite.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 5ab2b7bb802a: /einpresstiefe/ziel

Source: [02_felder_pflicht.yaml, line 390](<../../../../Schema/02_felder_pflicht.yaml#L390>), ending at line 390.

```text
document.offset_et, wheel_variant.offset_et
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 9ad234ffe4e1: /einpresstiefe/kunde

Source: [02_felder_pflicht.yaml, line 391](<../../../../Schema/02_felder_pflicht.yaml#L391>), ending at line 391.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d3c762538b5c: /einpresstiefe/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 393](<../../../../Schema/02_felder_pflicht.yaml#L393>), ending at line 393.

```text
Raddaten `Einpreßtiefe (mm) : 38`, je Ausführung in der Tabelle
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## fbf24ee2b5d2: /einpresstiefe/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 393](<../../../../Schema/02_felder_pflicht.yaml#L393>), ending at line 393.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 8464e22da11a: /einpresstiefe/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 394](<../../../../Schema/02_felder_pflicht.yaml#L394>), ending at line 394.

```text
Ausführungstabelle Spalte `Einpresstiefe (mm)`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 18353c64da6e: /einpresstiefe/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 394](<../../../../Schema/02_felder_pflicht.yaml#L394>), ending at line 394.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 30eea46af7c7: /einpresstiefe/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 395](<../../../../Schema/02_felder_pflicht.yaml#L395>), ending at line 395.

```text
Raddaten `Rad-Einpresstiefe: 49 mm`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## a5f1a960622b: /einpresstiefe/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 395](<../../../../Schema/02_felder_pflicht.yaml#L395>), ending at line 395.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:offset_mm, schema_technical_value:offset

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 119f2f84088f: /lochkreis/bedeutung

Source: [02_felder_pflicht.yaml, line 398](<../../../../Schema/02_felder_pflicht.yaml#L398>), ending at line 398.

```text
Lochkreisdurchmesser und Lochzahl.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 957f717e8188: /lochkreis/ziel

Source: [02_felder_pflicht.yaml, line 399](<../../../../Schema/02_felder_pflicht.yaml#L399>), ending at line 399.

```text
document.bolt_pattern, wheel_variant.bolt_pattern
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## dfa2d463d236: /lochkreis/kunde

Source: [02_felder_pflicht.yaml, line 400](<../../../../Schema/02_felder_pflicht.yaml#L400>), ending at line 400.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 693628577a84: /lochkreis/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 402](<../../../../Schema/02_felder_pflicht.yaml#L402>), ending at line 402.

```text
Raddaten `Lochkreis (mm)/Lochzahl : 114,3/5`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## fbb8061b50de: /lochkreis/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 402](<../../../../Schema/02_felder_pflicht.yaml#L402>), ending at line 402.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 546e7239047e: /lochkreis/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 403](<../../../../Schema/02_felder_pflicht.yaml#L403>), ending at line 403.

```text
Ausführungstabelle `Lochzahl/Lochkreis-(mm)/Mittenloch-ø`, z.B. `5/112/57,1`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 4d00f30f7011: /lochkreis/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 403](<../../../../Schema/02_felder_pflicht.yaml#L403>), ending at line 403.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## f7518fb7f6d7: /lochkreis/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 404](<../../../../Schema/02_felder_pflicht.yaml#L404>), ending at line 404.

```text
Raddaten, ZWEI Zeilen: `Lochkreisdurchmesser: 120 mm` und `Lochzahl: 6`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## ae9e9d145bde: /lochkreis/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 404](<../../../../Schema/02_felder_pflicht.yaml#L404>), ending at line 404.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_dimension:bolt_pattern, schema_technical_value:wheel_pcd, schema_technical_value:wheel_pcd_bore

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 62fee12109a6: /befestigungsmittel/bedeutung

Source: [02_felder_pflicht.yaml, line 407](<../../../../Schema/02_felder_pflicht.yaml#L407>), ending at line 409.

```text
Welche Schraube oder Mutter, mit welchem Sitz und welcher Schaftlänge. Sicherheitsrelevant.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 42c1fc71fab4: /befestigungsmittel/ziel

Source: [02_felder_pflicht.yaml, line 410](<../../../../Schema/02_felder_pflicht.yaml#L410>), ending at line 410.

```text
document.fastener_text, document_fastener
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## dcc979fdf50e: /befestigungsmittel/kunde

Source: [02_felder_pflicht.yaml, line 411](<../../../../Schema/02_felder_pflicht.yaml#L411>), ending at line 411.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## f823e6f092c4: /befestigungsmittel/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 414](<../../../../Schema/02_felder_pflicht.yaml#L414>), ending at line 414.

```text
eine Textzeile `Befestigungsteile : Kegelbundmuttern M12x1,5, Kegelw. 60 Grad`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 15ba86949818: /befestigungsmittel/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 415](<../../../../Schema/02_felder_pflicht.yaml#L415>), ending at line 415.

```text
immer
```

**Status:** Expected field needs source or mapping review.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** The source target is not populated for every expected document. This is an explicit open extraction/field-mapping item, not silently treated as absence.

**Required next action:** Inspect the named typed source target and source literal before closing this occurrence rule.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## a152e09815db: /befestigungsmittel/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [02_felder_pflicht.yaml, line 417](<../../../../Schema/02_felder_pflicht.yaml#L417>), ending at line 417.

```text
Gewinde metrisch (`M14x1,5`) ODER in Zoll (`1/2" UNF`)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /befestigungsmittel/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /befestigungsmittel/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 7a1c9955e322: /befestigungsmittel/je_familie/A_fahrzeugtyp/schreibweise/1

Source: [02_felder_pflicht.yaml, line 418](<../../../../Schema/02_felder_pflicht.yaml#L418>), ending at line 418.

```text
Sitz als `Kegelw. 60 Grad` oder `Kugel R13`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /befestigungsmittel/je_familie/A_fahrzeugtyp/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /befestigungsmittel/je_familie/A_fahrzeugtyp/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 36546c772d8f: /befestigungsmittel/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [02_felder_pflicht.yaml, line 420](<../../../../Schema/02_felder_pflicht.yaml#L420>), ending at line 423.

```text
Unmögliche Werte kommen vor und werden NICHT berichtigt: `Kugelbundschrauben M14x1,5, Durchm. 60 mm` — eine Kugel von 60 mm gibt es nicht. Zeigen und kennzeichnen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /befestigungsmittel/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /befestigungsmittel/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 5c8279965098: /befestigungsmittel/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 425](<../../../../Schema/02_felder_pflicht.yaml#L425>), ending at line 425.

```text
eigene Tabelle `Nr. | Art der Befestigungsmittel | Bund | Anzugsmoment (Nm) | Schaftlänge (mm)`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 15fb8b271f77: /befestigungsmittel/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 426](<../../../../Schema/02_felder_pflicht.yaml#L426>), ending at line 426.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 62f3d55d0556: /befestigungsmittel/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [02_felder_pflicht.yaml, line 428](<../../../../Schema/02_felder_pflicht.yaml#L428>), ending at line 428.

```text
nummeriert `S01`…`S05`; die Nummer ist die Identität
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /befestigungsmittel/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /befestigungsmittel/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## c85b2458a5ac: /befestigungsmittel/je_familie/B_handelsbezeichnung/schreibweise/1

Source: [02_felder_pflicht.yaml, line 429](<../../../../Schema/02_felder_pflicht.yaml#L429>), ending at line 429.

```text
nicht die Schraube
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /befestigungsmittel/je_familie/B_handelsbezeichnung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /befestigungsmittel/je_familie/B_handelsbezeichnung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 2cdc4512f076: /befestigungsmittel/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [02_felder_pflicht.yaml, line 431](<../../../../Schema/02_felder_pflicht.yaml#L431>), ending at line 433.

```text
`S01` und `S02` können dieselbe Schraube sein und sich NUR im Anzugsmoment unterscheiden.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /befestigungsmittel/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /befestigungsmittel/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 0c062ba7fc60: /befestigungsmittel/je_familie/B_handelsbezeichnung/fallstricke/1

Source: [02_felder_pflicht.yaml, line 434](<../../../../Schema/02_felder_pflicht.yaml#L434>), ending at line 434.

```text
Drei Tabellenformen: Fortsetzungszeilen mit `d=28mm`, kollabierte Spalten
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /befestigungsmittel/je_familie/B_handelsbezeichnung/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /befestigungsmittel/je_familie/B_handelsbezeichnung/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## bdf8d62028f1: /befestigungsmittel/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 436](<../../../../Schema/02_felder_pflicht.yaml#L436>), ending at line 436.

```text
Tabelle `Radbefestigung`: Auflagen-Kürzel | Achse | Beschreibung | Zubehör-Kit | Anzugsmoment
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 16feadcc9f26: /befestigungsmittel/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 437](<../../../../Schema/02_felder_pflicht.yaml#L437>), ending at line 437.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 9ec8f94eddea: /befestigungsmittel/je_familie/C_motorleistung/besonderheit

Source: [02_felder_pflicht.yaml, line 438](<../../../../Schema/02_felder_pflicht.yaml#L438>), ending at line 442.

```text
EINZIGE Familie, die das Befestigungsmittel an einen Auflagenschlüssel UND eine Achse bindet (`BF1  1+2  Serien- Radmutter, Kegel 60°, M14x1,5  204 Nm`).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /befestigungsmittel/je_familie/C_motorleistung/besonderheit

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /befestigungsmittel/je_familie/C_motorleistung/besonderheit before declaring full closure.

**SQLite targets:** schema_fastener_option, schema_rule_c_fastener, schema_rule_hardware_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## b686471d7859: /anzugsmoment/bedeutung

Source: [02_felder_pflicht.yaml, line 444](<../../../../Schema/02_felder_pflicht.yaml#L444>), ending at line 444.

```text
Nm, mit dem die Räder angezogen werden.
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 21 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## a96fdbc3f6e6: /anzugsmoment/ziel

Source: [02_felder_pflicht.yaml, line 445](<../../../../Schema/02_felder_pflicht.yaml#L445>), ending at line 445.

```text
document.torque_nm, document_torque, document_fastener.moment_nm
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 21 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 828f808ce1b8: /anzugsmoment/kunde

Source: [02_felder_pflicht.yaml, line 446](<../../../../Schema/02_felder_pflicht.yaml#L446>), ending at line 446.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 21 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 62de40233e64: /anzugsmoment/je_familie/A_fahrzeugtyp/ort

Source: [02_felder_pflicht.yaml, line 449](<../../../../Schema/02_felder_pflicht.yaml#L449>), ending at line 451.

```text
Block `Anzugsmoment der Befestigungsteile : 108 Nm für Typ : BE1; BE3; ...` — JE FAHRZEUGTYP, nicht je Dokument

```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 21 | 24 | meist | sample_presence_recorded |

## 5bb344915a5d: /anzugsmoment/je_familie/A_fahrzeugtyp/vorkommen

Source: [02_felder_pflicht.yaml, line 452](<../../../../Schema/02_felder_pflicht.yaml#L452>), ending at line 452.

```text
meist
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 21 | 24 | meist | sample_presence_recorded |

## f197a9a30f70: /anzugsmoment/je_familie/A_fahrzeugtyp/ausnahmen

Source: [02_felder_pflicht.yaml, line 453](<../../../../Schema/02_felder_pflicht.yaml#L453>), ending at line 453.

```text
7 % der Gutachten ohne Angabe
```

**Status:** Historical reference or example.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 21 | 24 | meist | sample_presence_recorded |

## 3939213dfbb1: /anzugsmoment/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [02_felder_pflicht.yaml, line 455](<../../../../Schema/02_felder_pflicht.yaml#L455>), ending at line 459.

```text
Die Typliste bricht um, und der Umbruch kann mitten durch den Zusatz `erhöhtes Anzugsmoment` gehen — zwei Folgezeilen beginnen dann mit dem Wort `Anzugsmoment`. Der EINZUG entscheidet, nicht das Wort.

```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 21 | 24 | meist | sample_presence_recorded |

## 4a009c956b66: /anzugsmoment/je_familie/A_fahrzeugtyp/fallstricke/1

Source: [02_felder_pflicht.yaml, line 460](<../../../../Schema/02_felder_pflicht.yaml#L460>), ending at line 462.

```text
Ein Typ kann unter ZWEI Momenten stehen. Das ist eine Angabe der Quelle, kein Fehler — nicht auflösen, vermerken.

```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 21 | 24 | meist | sample_presence_recorded |

## f1ee7f077ceb: /anzugsmoment/je_familie/B_handelsbezeichnung/ort

Source: [02_felder_pflicht.yaml, line 464](<../../../../Schema/02_felder_pflicht.yaml#L464>), ending at line 464.

```text
Spalte `Anzugsmoment (Nm)` der Befestigungsmitteltabelle
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 42b62767d73b: /anzugsmoment/je_familie/B_handelsbezeichnung/vorkommen

Source: [02_felder_pflicht.yaml, line 465](<../../../../Schema/02_felder_pflicht.yaml#L465>), ending at line 465.

```text
immer
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 61efdbc95455: /anzugsmoment/je_familie/C_motorleistung/ort

Source: [02_felder_pflicht.yaml, line 467](<../../../../Schema/02_felder_pflicht.yaml#L467>), ending at line 467.

```text
Spalte `Anzugsmoment` der Radbefestigungstabelle
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 1c1d39c5e831: /anzugsmoment/je_familie/C_motorleistung/vorkommen

Source: [02_felder_pflicht.yaml, line 468](<../../../../Schema/02_felder_pflicht.yaml#L468>), ending at line 468.

```text
immer
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [choose_case](<../../review_torque_followup.py#L83>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.
- [screen_conditions](<../../review_torque_followup.py#L175>), file SHA256 9c71fd123978d26f45eeee51fee8a6d3033e91b75f9b36abcb2896099069135c.

**Related tests:** No executable test is linked.

**Result / reason still open:** Values, printed type/condition/hardware relations and follow-up checks are implemented. 187 source-dependent torque worksheets remain unresolved with per-case reasons.

**Required next action:** Resolve remaining cases only from explicit vehicle/manual/hardware evidence, retaining contradictions.

**SQLite targets:** torque_followup_review, schema_torque_candidate, schema_fastener_option, schema_rule_c_fastener, full_mounting_torque, schema_exact_torque, application_type_torque, manufacturer_torque_review

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |
