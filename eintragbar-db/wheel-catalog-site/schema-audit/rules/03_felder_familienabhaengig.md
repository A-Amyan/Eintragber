# Item-by-item audit: 03_felder_familienabhaengig.yaml

German source quotations are retained verbatim. Related tests are evidence for their stated scope, not automatic proof of every sentence in a clause.

## c9a17bd0993d: /@comment/1

Source: [03_felder_familienabhaengig.yaml, line 1](<../../../../Schema/03_felder_familienabhaengig.yaml#L1>), ending at line 12.

```text
=====================================================================
Teil 3 von 3: FAMILIENABHÄNGIGE UND GELEGENTLICHE ANGABEN

Hier steht, was NICHT jede Familie führt. Der Wert `nie` ist eine
Aussage über das Gutachten, nicht über den Leser: wo er steht, ist
0 % das richtige Ergebnis, und eine Deckungszahl, die diese Familie
im Nenner führt, misst das Falsche.

`kunde: nein` heisst: wird erfasst, aber nicht auf dem
Werkstattblatt gezeigt. Erfasst wird trotzdem — damit eine spätere
Verwendung kein erneutes Auslesen der Gutachten braucht.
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

## a2f3ed5e86cd: /lastindex/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 15](<../../../../Schema/03_felder_familienabhaengig.yaml#L15>), ending at line 15.

```text
Tragfähigkeitsindex des Reifens (LI 50 bis 130).
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 498925922cf1: /lastindex/ziel

Source: [03_felder_familienabhaengig.yaml, line 16](<../../../../Schema/03_felder_familienabhaengig.yaml#L16>), ending at line 16.

```text
vehicle_row.load_index
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## aade1bc09143: /lastindex/kunde

Source: [03_felder_familienabhaengig.yaml, line 17](<../../../../Schema/03_felder_familienabhaengig.yaml#L17>), ending at line 17.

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

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 1b592a86c0bf: /lastindex/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 20](<../../../../Schema/03_felder_familienabhaengig.yaml#L20>), ending at line 20.

```text
unmittelbar hinter der Reifengrösse in derselben Spalte
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## 5e6c54b68e70: /lastindex/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 21](<../../../../Schema/03_felder_familienabhaengig.yaml#L21>), ending at line 21.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## a7dd7cf23dcc: /lastindex/je_familie/A_fahrzeugtyp/gemessen

Source: [03_felder_familienabhaengig.yaml, line 22](<../../../../Schema/03_felder_familienabhaengig.yaml#L22>), ending at line 22.

```text
89 % der Quellzeilen
```

**Status:** Historical reference or example.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## bf0cdbaa12a1: /lastindex/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 24](<../../../../Schema/03_felder_familienabhaengig.yaml#L24>), ending at line 24.

```text
215/50R17 91
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /lastindex/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /lastindex/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## 83cbea77b093: /lastindex/je_familie/A_fahrzeugtyp/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 25](<../../../../Schema/03_felder_familienabhaengig.yaml#L25>), ending at line 25.

```text
mit Geschwindigkeitsindex: 225/35R18 87W
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /lastindex/je_familie/A_fahrzeugtyp/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /lastindex/je_familie/A_fahrzeugtyp/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## 6dd3bc4f89cf: /lastindex/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 27](<../../../../Schema/03_felder_familienabhaengig.yaml#L27>), ending at line 30.

```text
Zwei Spalten weiter stehen die Auflagenschlüssel in derselben Form (11A, 247, 684). Zwei Schranken nötig: höchstens zwei Leerzeichen Abstand UND Wert zwischen 50 und 130.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /lastindex/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /lastindex/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## b65fd028b653: /lastindex/je_familie/A_fahrzeugtyp/fallstricke/1

Source: [03_felder_familienabhaengig.yaml, line 31](<../../../../Schema/03_felder_familienabhaengig.yaml#L31>), ending at line 34.

```text
Im Bestand steckt er in 386 Zeilen IM Reifenfeld (tire_size = '215/60R17 96', load_index leer), und in 46 Zeilen ist er ein Auflagenschlüssel (11 statt 91).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /lastindex/je_familie/A_fahrzeugtyp/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /lastindex/je_familie/A_fahrzeugtyp/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## 532b9a62b8af: /lastindex/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 36](<../../../../Schema/03_felder_familienabhaengig.yaml#L36>), ending at line 36.

```text
unmittelbar hinter der Reifengrösse — aber nur in zwei Gutachten
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |

## b89c81062556: /lastindex/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 37](<../../../../Schema/03_felder_familienabhaengig.yaml#L37>), ending at line 37.

```text
selten
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |

## 7c4fb4ae1fc2: /lastindex/je_familie/B_handelsbezeichnung/beleg

Source: [03_felder_familienabhaengig.yaml, line 38](<../../../../Schema/03_felder_familienabhaengig.yaml#L38>), ending at line 42.

```text
14 Zeilen in 2 von 206 Gutachten, über alle 1.132 Dateien gemessen: 09-TAAP-0606-CIN-AB_1K-OA und 10-TAAP-2200-CIN-AB-2. Dort steht `235/30ZR20 88Y`, `245/30R20 90Y` — also die volle Schreibweise der Familie A in einer Lambsheimer Tabelle.

```

**Status:** Historical reference or example.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |

## 1bfa18baf998: /lastindex/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 44](<../../../../Schema/03_felder_familienabhaengig.yaml#L44>), ending at line 48.

```text
FRÜHER STAND HIER `nie`, mit dem Beleg „0 von 6.246 Quellzeilen". Diese 6.246 waren die Zeilen der 414 GELADENEN Gutachten; die beiden Ausnahmen liegen ausserhalb. Ein `nie`, das nur am geladenen Teil gemessen ist, ist kein `nie`.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Common and legacy suffix fixtures and all frozen tyre cells are checked; examples outside the frozen corpus have no independent visual source annotation. Rule: /lastindex/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /lastindex/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |

## 33e807432176: /lastindex/je_familie/B_handelsbezeichnung/regel

Source: [03_felder_familienabhaengig.yaml, line 49](<../../../../Schema/03_felder_familienabhaengig.yaml#L49>), ending at line 52.

```text
Diese Familie gehört in den Nenner — mit der Erwartung, dass das Feld fast immer leer ist. Leer heisst hier NICHT „die Familie führt es nicht", sondern „dieses Gutachten führt es nicht".

```

**Status:** Schema/source conflict remains open.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** This clause includes rare B in the denominator; the 02 header excludes selten. Both metrics are retained and tested instead of silently choosing one.

**Required next action:** Retain the source value and both competing rules; update the Schema only after explicitly resolving the contradiction.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |

## 3f4a2ac217b4: /lastindex/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 54](<../../../../Schema/03_felder_familienabhaengig.yaml#L54>), ending at line 54.

```text
—
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 54a943010bbd: /lastindex/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 55](<../../../../Schema/03_felder_familienabhaengig.yaml#L55>), ending at line 55.

```text
nie
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## adad40eb0dcc: /lastindex/je_familie/C_motorleistung/beleg

Source: [03_felder_familienabhaengig.yaml, line 56](<../../../../Schema/03_felder_familienabhaengig.yaml#L56>), ending at line 56.

```text
0 von 57 Quellzeilen
```

**Status:** Historical reference or example.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:tire_specification.load_index

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## cb403810c5ff: /geschwindigkeitsindex/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 59](<../../../../Schema/03_felder_familienabhaengig.yaml#L59>), ending at line 59.

```text
Geschwindigkeitssymbol des Reifens (W, Y, ZR).
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## bb98b1fce7d6: /geschwindigkeitsindex/ziel

Source: [03_felder_familienabhaengig.yaml, line 60](<../../../../Schema/03_felder_familienabhaengig.yaml#L60>), ending at line 60.

```text
noch kein Feld — wird gelesen, aber nicht abgelegt
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 3386dce278a6: /geschwindigkeitsindex/kunde

Source: [03_felder_familienabhaengig.yaml, line 61](<../../../../Schema/03_felder_familienabhaengig.yaml#L61>), ending at line 61.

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

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## be3bf0931718: /geschwindigkeitsindex/offen

Source: [03_felder_familienabhaengig.yaml, line 62](<../../../../Schema/03_felder_familienabhaengig.yaml#L62>), ending at line 62.

```text
true
```

**Status:** Historical open flag reassessed.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** The source flag describes the old extractor. Current implementation/checks are recorded separately; a historic true flag is neither deleted nor counted as a present defect by itself.

**Required next action:** Use current field/condition findings rather than the historical flag as completion evidence.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 645c2c481616: /geschwindigkeitsindex/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 65](<../../../../Schema/03_felder_familienabhaengig.yaml#L65>), ending at line 65.

```text
als Buchstabe am Lastindex (`225/35R18 87W`)
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## ab0c6f9667b4: /geschwindigkeitsindex/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 66](<../../../../Schema/03_felder_familienabhaengig.yaml#L66>), ending at line 66.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## f00ff9c0916c: /geschwindigkeitsindex/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 68](<../../../../Schema/03_felder_familienabhaengig.yaml#L68>), ending at line 68.

```text
am Lastindex — in denselben 2 Gutachten wie dieser
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |

## 4bc731692a26: /geschwindigkeitsindex/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 69](<../../../../Schema/03_felder_familienabhaengig.yaml#L69>), ending at line 69.

```text
selten
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |

## d09d2ec616a2: /geschwindigkeitsindex/je_familie/B_handelsbezeichnung/beleg

Source: [03_felder_familienabhaengig.yaml, line 70](<../../../../Schema/03_felder_familienabhaengig.yaml#L70>), ending at line 70.

```text
14 Zeilen in 2 von 206 Gutachten (`235/30ZR20 88Y`)
```

**Status:** Historical reference or example.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | selten | sample_presence_recorded |

## 98703d08a742: /geschwindigkeitsindex/je_familie/C_motorleistung/beleg

Source: [03_felder_familienabhaengig.yaml, line 71](<../../../../Schema/03_felder_familienabhaengig.yaml#L71>), ending at line 71.

```text
0 von 416 Quellzeilen
```

**Status:** Historical reference or example.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 888e4154f53c: /geschwindigkeitsindex/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 71](<../../../../Schema/03_felder_familienabhaengig.yaml#L71>), ending at line 71.

```text
—
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## bc5c9243c17d: /geschwindigkeitsindex/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 71](<../../../../Schema/03_felder_familienabhaengig.yaml#L71>), ending at line 71.

```text
nie
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [parse_tire](<../../schema_alignment.py#L155>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.
- [refresh_tires_power](<../../schema_rule_complete_fields.py#L135>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** tyre.load, tyre.load_speed, tyre.dash, tyre.zr, tyre.legacy_hr, tyre.code_not_li, tyre.winter_not_shared, tyre.commercial, tyre.highload, corpus.tyre_values

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:tire_specification.speed, schema_value:tire_specification.construction

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 951d4249ce9e: /nacharbeit/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 74](<../../../../Schema/03_felder_familienabhaengig.yaml#L74>), ending at line 76.

```text
Welche Karosseriearbeit nötig ist, damit die Kombination zulässig wird — Radlaufkante ausstellen, aufweiten, Verbreiterung.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 42e62489071d: /nacharbeit/ziel

Source: [03_felder_familienabhaengig.yaml, line 77](<../../../../Schema/03_felder_familienabhaengig.yaml#L77>), ending at line 77.

```text
rework_profile ODER row_code + code_definition
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 3aea217ad252: /nacharbeit/kunde

Source: [03_felder_familienabhaengig.yaml, line 78](<../../../../Schema/03_felder_familienabhaengig.yaml#L78>), ending at line 78.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## cea867ecde85: /nacharbeit/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 81](<../../../../Schema/03_felder_familienabhaengig.yaml#L81>), ending at line 86.

```text
Eigene Blöcke `Nacharbeitsprofile Fahrzeug` hinter den Tabellen, je Fahrzeug mit Hersteller / Fahrzeugtyp / Genehm.Nr. / Handelsbez. / Variante(n), darunter die Tabellen `Nacharbeit Radhausausschnittkantenbereich` und `Aufweiten Radhausausschnittkantenbereich`

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## d775288f21de: /nacharbeit/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 87](<../../../../Schema/03_felder_familienabhaengig.yaml#L87>), ending at line 87.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## fa21e49e57c1: /nacharbeit/je_familie/A_fahrzeugtyp/gemessen

Source: [03_felder_familienabhaengig.yaml, line 88](<../../../../Schema/03_felder_familienabhaengig.yaml#L88>), ending at line 88.

```text
58 % der Gutachten
```

**Status:** Historical reference or example.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## cf1ba579a4ca: /nacharbeit/je_familie/A_fahrzeugtyp/spalten/0

Source: [03_felder_familienabhaengig.yaml, line 89](<../../../../Schema/03_felder_familienabhaengig.yaml#L89>), ending at line 89.

```text
Auflagen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Printed profile values retain sources; all manufacturer/profile and actual-size restriction combinations in the historic clause are not independently annotated. Rule: /nacharbeit/je_familie/A_fahrzeugtyp/spalten/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nacharbeit/je_familie/A_fahrzeugtyp/spalten/0 before declaring full closure.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## 750c9ad51309: /nacharbeit/je_familie/A_fahrzeugtyp/spalten/1

Source: [03_felder_familienabhaengig.yaml, line 89](<../../../../Schema/03_felder_familienabhaengig.yaml#L89>), ending at line 89.

```text
von [mm]
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Printed profile values retain sources; all manufacturer/profile and actual-size restriction combinations in the historic clause are not independently annotated. Rule: /nacharbeit/je_familie/A_fahrzeugtyp/spalten/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nacharbeit/je_familie/A_fahrzeugtyp/spalten/1 before declaring full closure.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## 3e647f9b9216: /nacharbeit/je_familie/A_fahrzeugtyp/spalten/2

Source: [03_felder_familienabhaengig.yaml, line 89](<../../../../Schema/03_felder_familienabhaengig.yaml#L89>), ending at line 89.

```text
bis [mm]
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Printed profile values retain sources; all manufacturer/profile and actual-size restriction combinations in the historic clause are not independently annotated. Rule: /nacharbeit/je_familie/A_fahrzeugtyp/spalten/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nacharbeit/je_familie/A_fahrzeugtyp/spalten/2 before declaring full closure.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## 8705ca149154: /nacharbeit/je_familie/A_fahrzeugtyp/spalten/3

Source: [03_felder_familienabhaengig.yaml, line 89](<../../../../Schema/03_felder_familienabhaengig.yaml#L89>), ending at line 89.

```text
Achse
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Printed profile values retain sources; all manufacturer/profile and actual-size restriction combinations in the historic clause are not independently annotated. Rule: /nacharbeit/je_familie/A_fahrzeugtyp/spalten/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nacharbeit/je_familie/A_fahrzeugtyp/spalten/3 before declaring full closure.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## c3536915bc90: /nacharbeit/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 91](<../../../../Schema/03_felder_familienabhaengig.yaml#L91>), ending at line 91.

```text
Masse als x = 320 / y = 230
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Printed profile values retain sources; all manufacturer/profile and actual-size restriction combinations in the historic clause are not independently annotated. Rule: /nacharbeit/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nacharbeit/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## 4d64e8415b2a: /nacharbeit/je_familie/A_fahrzeugtyp/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 92](<../../../../Schema/03_felder_familienabhaengig.yaml#L92>), ending at line 92.

```text
Achse als VA oder HA
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Printed profile values retain sources; all manufacturer/profile and actual-size restriction combinations in the historic clause are not independently annotated. Rule: /nacharbeit/je_familie/A_fahrzeugtyp/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nacharbeit/je_familie/A_fahrzeugtyp/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 14 | 24 | meist | sample_presence_recorded |

## f06dd3bc396b: /nacharbeit/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 94](<../../../../Schema/03_felder_familienabhaengig.yaml#L94>), ending at line 94.

```text
NUR als Auflagenschlüssel, Wortlaut im Verzeichnis
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## 0cf5b4e965f6: /nacharbeit/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 95](<../../../../Schema/03_felder_familienabhaengig.yaml#L95>), ending at line 95.

```text
nie
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## ab8d300782f8: /nacharbeit/je_familie/B_handelsbezeichnung/beleg

Source: [03_felder_familienabhaengig.yaml, line 96](<../../../../Schema/03_felder_familienabhaengig.yaml#L96>), ending at line 101.

```text
0 % der Gutachten haben einen Nacharbeitsblock. Stattdessen tragen 6.020 von 6.280 Fahrzeugzeilen Codes wie `K1a`, deren Wortlaut die Arbeit beschreibt: 5.754 Zeilen hängen an der Definition „Die Radabdeckung an Achse 2 ist durch Ausstellen der Heckschürze und des Kotflügels ...".

```

**Status:** Historical reference or example.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## e413326dc37a: /nacharbeit/je_familie/B_handelsbezeichnung/regel

Source: [03_felder_familienabhaengig.yaml, line 102](<../../../../Schema/03_felder_familienabhaengig.yaml#L102>), ending at line 104.

```text
Hier ist `rework_profile = 0` RICHTIG. Die Angabe steht in code_definition, Kategorie bodywork_modification.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Printed profile values retain sources; all manufacturer/profile and actual-size restriction combinations in the historic clause are not independently annotated. Rule: /nacharbeit/je_familie/B_handelsbezeichnung/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nacharbeit/je_familie/B_handelsbezeichnung/regel before declaring full closure.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## e65e30676df6: /nacharbeit/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 106](<../../../../Schema/03_felder_familienabhaengig.yaml#L106>), ending at line 106.

```text
als Auflagenschlüssel
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## e508ee5eadb8: /nacharbeit/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 107](<../../../../Schema/03_felder_familienabhaengig.yaml#L107>), ending at line 107.

```text
nie
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [profiles](<../../schema_complete_relations.py#L141>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [profile_issues](<../../schema_finalize_review.py#L27>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.

**Related tests:** corpus.profile_links

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_profile_value, schema_profile_link, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## b4b682d6895a: /radlast/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 110](<../../../../Schema/03_felder_familienabhaengig.yaml#L110>), ending at line 110.

```text
Die zulässige bzw. geprüfte Radlast in kg.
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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d51e5e8d9bfb: /radlast/ziel

Source: [03_felder_familienabhaengig.yaml, line 111](<../../../../Schema/03_felder_familienabhaengig.yaml#L111>), ending at line 111.

```text
wheel_variant.wheel_load_kg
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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## ec966286f5ca: /radlast/kunde

Source: [03_felder_familienabhaengig.yaml, line 112](<../../../../Schema/03_felder_familienabhaengig.yaml#L112>), ending at line 112.

```text
nein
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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 1e0ef05f2022: /radlast/verwendung

Source: [03_felder_familienabhaengig.yaml, line 113](<../../../../Schema/03_felder_familienabhaengig.yaml#L113>), ending at line 116.

```text
Noch nicht auf dem Blatt. Nötig, sobald die Achslast des Fahrzeugs gegen die Radlast geprüft werden soll — eine Frage, die bei Nutzfahrzeugen und schweren SUV regelmässig auftritt.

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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## b6cb3078aaa9: /radlast/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 119](<../../../../Schema/03_felder_familienabhaengig.yaml#L119>), ending at line 119.

```text
Ausführungstabelle, Spalte `zul. Rad-last in kg`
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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 16dd7a4ff7e5: /radlast/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 120](<../../../../Schema/03_felder_familienabhaengig.yaml#L120>), ending at line 120.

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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 0931864a8d00: /radlast/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 122](<../../../../Schema/03_felder_familienabhaengig.yaml#L122>), ending at line 127.

```text
Die Spalte steht ganz rechts, hinter `Zentrierringwerkstoff`, und die Überschrift bricht über vier Zeilen um. Wer die Tabelle an einer schmalen Stelle ansieht, hält die Angabe für nicht vorhanden — mir beim Aufstellen dieses Schemas passiert; `schema_pruefen.py` hat es gemeldet (FALLSTRICKE 6.46).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /radlast/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /radlast/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 3b4a63e45647: /radlast/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 129](<../../../../Schema/03_felder_familienabhaengig.yaml#L129>), ending at line 129.

```text
Ausführungstabelle, Spalte `Rad-last (kg)`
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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 8a41f2008070: /radlast/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 130](<../../../../Schema/03_felder_familienabhaengig.yaml#L130>), ending at line 130.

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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## a09e461d2acd: /radlast/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 132](<../../../../Schema/03_felder_familienabhaengig.yaml#L132>), ending at line 132.

```text
Raddaten, Zeile `geprüfte Radlast: *) 1250 kg`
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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## c3b3880e68a0: /radlast/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 133](<../../../../Schema/03_felder_familienabhaengig.yaml#L133>), ending at line 133.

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

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 1fe6686982b0: /radlast/je_familie/C_motorleistung/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 135](<../../../../Schema/03_felder_familienabhaengig.yaml#L135>), ending at line 140.

```text
Die Fussnote `*)` sagt: „Die zulässige Radlast kann je nach Reifengrösse vom angegebenen Wert abweichen." Der Wert ist also eine Prüfangabe, keine Freigabe. Er gehört MIT der Fussnote abgelegt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /radlast/je_familie/C_motorleistung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /radlast/je_familie/C_motorleistung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_technical_value:wheel_load, schema_technical_value:tested_wheel_load

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 20fa686d9e0a: /abrollumfang/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 142](<../../../../Schema/03_felder_familienabhaengig.yaml#L142>), ending at line 142.

```text
Reifenabrollumfang in mm — Grundlage der Tachoprüfung.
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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## ee84ae892997: /abrollumfang/ziel

Source: [03_felder_familienabhaengig.yaml, line 143](<../../../../Schema/03_felder_familienabhaengig.yaml#L143>), ending at line 143.

```text
wheel_variant.rolling_circumference_mm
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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 6a0657debeb2: /abrollumfang/kunde

Source: [03_felder_familienabhaengig.yaml, line 144](<../../../../Schema/03_felder_familienabhaengig.yaml#L144>), ending at line 144.

```text
nein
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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 5b761d9820ab: /abrollumfang/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 147](<../../../../Schema/03_felder_familienabhaengig.yaml#L147>), ending at line 147.

```text
Ausführungstabelle, Spalte `zul. Abroll umf. in mm`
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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## eb250cbdb68c: /abrollumfang/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 148](<../../../../Schema/03_felder_familienabhaengig.yaml#L148>), ending at line 148.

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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## d298730c61c5: /abrollumfang/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 150](<../../../../Schema/03_felder_familienabhaengig.yaml#L150>), ending at line 150.

```text
Ausführungstabelle, Spalte `Abrollumfang (mm)`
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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 6fca6338928a: /abrollumfang/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 151](<../../../../Schema/03_felder_familienabhaengig.yaml#L151>), ending at line 151.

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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 2e7bf38e8b65: /abrollumfang/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 153](<../../../../Schema/03_felder_familienabhaengig.yaml#L153>), ending at line 153.

```text
Raddaten, `Reifenabrollumfang: 2115 mm`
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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 562b2af9f2e5: /abrollumfang/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 154](<../../../../Schema/03_felder_familienabhaengig.yaml#L154>), ending at line 154.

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

**SQLite targets:** schema_technical_value:rolling_circumference, schema_technical_value:test_rolling_circumference

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 9a8aa1f27f1f: /gueltig_ab_fertigdatum/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 157](<../../../../Schema/03_felder_familienabhaengig.yaml#L157>), ending at line 159.

```text
Ab welchem Fertigungsdatum des Rades die Ausführung gilt. Eine Freigabe, die für ein älteres Rad NICHT gilt.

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

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 1 | 2 | nie | source_counterexample_to_never |

## ad2991a873bf: /gueltig_ab_fertigdatum/ziel

Source: [03_felder_familienabhaengig.yaml, line 160](<../../../../Schema/03_felder_familienabhaengig.yaml#L160>), ending at line 160.

```text
wheel_variant.valid_from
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

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 1 | 2 | nie | source_counterexample_to_never |

## 73db852b6181: /gueltig_ab_fertigdatum/kunde

Source: [03_felder_familienabhaengig.yaml, line 161](<../../../../Schema/03_felder_familienabhaengig.yaml#L161>), ending at line 161.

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

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 1 | 2 | nie | source_counterexample_to_never |

## 3f0da480fda3: /gueltig_ab_fertigdatum/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 164](<../../../../Schema/03_felder_familienabhaengig.yaml#L164>), ending at line 164.

```text
Ausführungstabelle, letzte Spalte `gültig ab Fertigdatum`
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

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## d78b0e99eaf1: /gueltig_ab_fertigdatum/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 165](<../../../../Schema/03_felder_familienabhaengig.yaml#L165>), ending at line 165.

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

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## c597d9b70011: /gueltig_ab_fertigdatum/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 167](<../../../../Schema/03_felder_familienabhaengig.yaml#L167>), ending at line 167.

```text
Monat/Jahr zweistellig: 08/20, 01/16
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /gueltig_ab_fertigdatum/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /gueltig_ab_fertigdatum/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 54acc72b135a: /gueltig_ab_fertigdatum/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 169](<../../../../Schema/03_felder_familienabhaengig.yaml#L169>), ending at line 169.

```text
—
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

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## 2aeb49ab333f: /gueltig_ab_fertigdatum/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 170](<../../../../Schema/03_felder_familienabhaengig.yaml#L170>), ending at line 170.

```text
nie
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

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## 8a64117f136a: /gueltig_ab_fertigdatum/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 172](<../../../../Schema/03_felder_familienabhaengig.yaml#L172>), ending at line 172.

```text
—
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

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | nie | source_counterexample_to_never |

## 3497078b1932: /gueltig_ab_fertigdatum/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 173](<../../../../Schema/03_felder_familienabhaengig.yaml#L173>), ending at line 173.

```text
nie
```

**Status:** Schema/source conflict remains open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Typed source presence contradicts the family never expectation.

**Required next action:** Inspect the named typed source target and source literal before closing this occurrence rule.

**SQLite targets:** schema_technical_value:manufacturing_date, schema_rule_technical_cell:manufacturing_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | nie | source_counterexample_to_never |

## c29b0c30a077: /zentrierring/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 176](<../../../../Schema/03_felder_familienabhaengig.yaml#L176>), ending at line 176.

```text
Kennzeichnung und Werkstoff des Zentrierrings.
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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 0e12dc3e96ff: /zentrierring/ziel

Source: [03_felder_familienabhaengig.yaml, line 177](<../../../../Schema/03_felder_familienabhaengig.yaml#L177>), ending at line 177.

```text
wheel_variant.centring_ring, centre_bore_mm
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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 906a9be5792c: /zentrierring/kunde

Source: [03_felder_familienabhaengig.yaml, line 178](<../../../../Schema/03_felder_familienabhaengig.yaml#L178>), ending at line 178.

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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 4099a81b336d: /zentrierring/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 181](<../../../../Schema/03_felder_familienabhaengig.yaml#L181>), ending at line 181.

```text
Ausführungstabelle: `Kennzeichnung Zentrierring`, `Mittenloch in mm`, `Zentrierringwerkstoff`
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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 315586287e12: /zentrierring/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 182](<../../../../Schema/03_felder_familienabhaengig.yaml#L182>), ending at line 182.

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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 9068054c739b: /zentrierring/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 184](<../../../../Schema/03_felder_familienabhaengig.yaml#L184>), ending at line 184.

```text
Ø 64.1/Ø 71.6 — Mittenloch / Aussendurchmesser
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /zentrierring/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zentrierring/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 1dab23f54cba: /zentrierring/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 186](<../../../../Schema/03_felder_familienabhaengig.yaml#L186>), ending at line 186.

```text
Ausführungstabelle, zusammen mit Lochkreis: `5/112/57,1` plus `Ø66,6x57,1`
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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 808c33060e80: /zentrierring/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 187](<../../../../Schema/03_felder_familienabhaengig.yaml#L187>), ending at line 187.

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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## dc6884d54bd6: /zentrierring/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 189](<../../../../Schema/03_felder_familienabhaengig.yaml#L189>), ending at line 189.

```text
Raddaten, eigene Zeilen `Mittenlochdurchmesser:` und `Zentrierring:`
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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## d527a30c222f: /zentrierring/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 190](<../../../../Schema/03_felder_familienabhaengig.yaml#L190>), ending at line 190.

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

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 17fbf5c17bee: /zentrierring/je_familie/C_motorleistung/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 192](<../../../../Schema/03_felder_familienabhaengig.yaml#L192>), ending at line 192.

```text
`ohne Ring` ist ein gültiger Wert
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /zentrierring/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zentrierring/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## fbbf11d4e534: /zentrierring/je_familie/C_motorleistung/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 193](<../../../../Schema/03_felder_familienabhaengig.yaml#L193>), ending at line 193.

```text
keine Lücke
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /zentrierring/je_familie/C_motorleistung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zentrierring/je_familie/C_motorleistung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_technical_value:centring_ring, schema_rule_technical_cell:centring_ring

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## b615b549e197: /montageposition/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 196](<../../../../Schema/03_felder_familienabhaengig.yaml#L196>), ending at line 196.

```text
An welcher Achse das Rad zulässig ist.
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.

**Required next action:** Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 3 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 570c8a1fa7b2: /montageposition/ziel

Source: [03_felder_familienabhaengig.yaml, line 197](<../../../../Schema/03_felder_familienabhaengig.yaml#L197>), ending at line 197.

```text
noch kein Feld
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.

**Required next action:** Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 3 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## cf4136b3e2b0: /montageposition/kunde

Source: [03_felder_familienabhaengig.yaml, line 198](<../../../../Schema/03_felder_familienabhaengig.yaml#L198>), ending at line 198.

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

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 3 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 02be62cfc473: /montageposition/offen

Source: [03_felder_familienabhaengig.yaml, line 199](<../../../../Schema/03_felder_familienabhaengig.yaml#L199>), ending at line 199.

```text
true
```

**Status:** Historical open flag reassessed.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** The source flag describes the old extractor. Current implementation/checks are recorded separately; a historic true flag is neither deleted nor counted as a present defect by itself.

**Required next action:** Use current field/condition findings rather than the historical flag as completion evidence.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 3 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 818a932dc00d: /montageposition/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 202](<../../../../Schema/03_felder_familienabhaengig.yaml#L202>), ending at line 202.

```text
als Auflagenschlüssel und im Auflagentext
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.

**Required next action:** Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 3 | 24 | meist | sample_presence_recorded |

## 13da01eead6c: /montageposition/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 203](<../../../../Schema/03_felder_familienabhaengig.yaml#L203>), ending at line 203.

```text
meist
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.

**Required next action:** Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 3 | 24 | meist | sample_presence_recorded |

## 96af600b15a1: /montageposition/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 205](<../../../../Schema/03_felder_familienabhaengig.yaml#L205>), ending at line 205.

```text
als Auflagenschlüssel
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.

**Required next action:** Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |

## 2888ab89e0a5: /montageposition/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 206](<../../../../Schema/03_felder_familienabhaengig.yaml#L206>), ending at line 206.

```text
meist
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.

**Required next action:** Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |

## e830299bc841: /montageposition/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 208](<../../../../Schema/03_felder_familienabhaengig.yaml#L208>), ending at line 208.

```text
Raddaten, `Montageposition: Vorder-und Hinterachse`, und Spalte `Achse` der Radbefestigung
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.

**Required next action:** Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 375da322ff17: /montageposition/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 209](<../../../../Schema/03_felder_familienabhaengig.yaml#L209>), ending at line 209.

```text
immer
```

**Status:** Implemented mechanism; source scope open.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Explicit axle statements and fastening-axis bindings are retained separately; an unspecified mounting axle is not inferred from bodywork or paired-tyre drawings.

**Required next action:** Keep the per-case source uncertainty until a document explicitly establishes the mounting scope.

**SQLite targets:** schema_value:mounting_position_statement, application_scope_recheck:mounting_axle, schema_rule_c_fastener:axles

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 95e052f53da5: /mischbereifung/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 212](<../../../../Schema/03_felder_familienabhaengig.yaml#L212>), ending at line 214.

```text
Welche Grösse vorn und welche hinten gefahren werden darf, wenn sie verschieden sind.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 9fc677bd55bd: /mischbereifung/ziel

Source: [03_felder_familienabhaengig.yaml, line 215](<../../../../Schema/03_felder_familienabhaengig.yaml#L215>), ending at line 215.

```text
noch kein Feld — die Paartabelle wird NICHT gelesen
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## b71f2f0a7536: /mischbereifung/kunde

Source: [03_felder_familienabhaengig.yaml, line 216](<../../../../Schema/03_felder_familienabhaengig.yaml#L216>), ending at line 216.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 198765edd3b2: /mischbereifung/offen

Source: [03_felder_familienabhaengig.yaml, line 217](<../../../../Schema/03_felder_familienabhaengig.yaml#L217>), ending at line 217.

```text
true
```

**Status:** Historical open flag reassessed.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** The source flag describes the old extractor. Current implementation/checks are recorded separately; a historic true flag is neither deleted nor counted as a present defect by itself.

**Required next action:** Use current field/condition findings rather than the historical flag as completion evidence.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## bb3b0ac45199: /mischbereifung/gefunden_durch

Source: [03_felder_familienabhaengig.yaml, line 218](<../../../../Schema/03_felder_familienabhaengig.yaml#L218>), ending at line 218.

```text
werkzeug/abnahme.py, Prüfung 6 (Textrest)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/gefunden_durch

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/gefunden_durch before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## c640cedc4297: /mischbereifung/zwei_formen/tabelle_familie_B

Source: [03_felder_familienabhaengig.yaml, line 220](<../../../../Schema/03_felder_familienabhaengig.yaml#L220>), ending at line 220.

```text
`Nr. 1  <vorn>  <hinten>` — 154 Dokumente, 3.408 Zeilen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/zwei_formen/tabelle_familie_B

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/zwei_formen/tabelle_familie_B before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## a45c1e1318e8: /mischbereifung/zwei_formen/vertikal_familie_A

Source: [03_felder_familienabhaengig.yaml, line 221](<../../../../Schema/03_felder_familienabhaengig.yaml#L221>), ending at line 221.

```text
`Vorderachse: <x>` / `Hinterachse: <y>` — 418 Dokumente, 2.826 Paare
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/zwei_formen/vertikal_familie_A

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/zwei_formen/vertikal_familie_A before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## f949072fbedc: /mischbereifung/zwei_formen/ueberschneidung

Source: [03_felder_familienabhaengig.yaml, line 222](<../../../../Schema/03_felder_familienabhaengig.yaml#L222>), ending at line 222.

```text
0 Dokumente tragen beide Formen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/zwei_formen/ueberschneidung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/zwei_formen/ueberschneidung before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 1453bcd107b4: /mischbereifung/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 225](<../../../../Schema/03_felder_familienabhaengig.yaml#L225>), ending at line 228.

```text
VERTIKAL im Auflagen- oder Hinweisteil, nicht als Tabelle: `Vorderachse:  225/45R17` und darunter `Hinterachse:  245/40R17`, je Paar zwei Zeilen.

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## a813056466e8: /mischbereifung/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 229](<../../../../Schema/03_felder_familienabhaengig.yaml#L229>), ending at line 229.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## 721bca7abe1f: /mischbereifung/je_familie/A_fahrzeugtyp/beleg

Source: [03_felder_familienabhaengig.yaml, line 230](<../../../../Schema/03_felder_familienabhaengig.yaml#L230>), ending at line 232.

```text
418 von 888 Gutachten, 2.826 Paare, über alle 1.132 Dateien gemessen.

```

**Status:** Historical reference or example.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## cb18e9e2d3d0: /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 234](<../../../../Schema/03_felder_familienabhaengig.yaml#L234>), ending at line 241.

```text
HIER STAND ZWEIMAL ETWAS FALSCHES. Zuerst `meist` ohne Messung; dann `nie` mit dem Beleg „0 von 888" — und dieser Beleg war am `Nr. 1 …`-Muster der Familie B gemessen, das diese Familie nicht benutzt. Gemessen wurde also mein Muster, nicht das Gutachten. Aufgefallen ist es erst beim Testen der Kombinationsseite: sie zeigt für den Mercedes W204 eine Paarung, die mein Schema für unmöglich erklärte.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## 6e7e9ecccf6b: /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/1

Source: [03_felder_familienabhaengig.yaml, line 242](<../../../../Schema/03_felder_familienabhaengig.yaml#L242>), ending at line 245.

```text
Die beiden Formen schliessen einander AUS: kein einziges Dokument trägt beide. Wer eine Form sucht, muss die andere mitsuchen, sonst meldet er für die halbe Welt `nie`.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## cf5a13048c87: /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/2

Source: [03_felder_familienabhaengig.yaml, line 246](<../../../../Schema/03_felder_familienabhaengig.yaml#L246>), ending at line 251.

```text
`57F` ist der Schlüssel, der die Hinterachsgrösse begründet: „Die Verwendung der angegebenen Reifengrösse ist auf dieser Radgrösse nur an der HINTERACHSE zulässig. Sie kann jedoch im Einzelfall auf einer anderen Radgrösse an der Vorderachse kombiniert werden."

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/A_fahrzeugtyp/fallstricke/2 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## 7b947a7dc3c6: /mischbereifung/je_familie/A_fahrzeugtyp/gegenprobe

Source: [03_felder_familienabhaengig.yaml, line 252](<../../../../Schema/03_felder_familienabhaengig.yaml#L252>), ending at line 256.

```text
66365550.pdf: `Vorderachse: 225/45R17` / `Hinterachse: 245/40R17` steht dreimal im Blatt. Die Paarung ist gedruckt, nicht aus einer Vorderachs- und einer Hinterachszeile zusammengesetzt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/A_fahrzeugtyp/gegenprobe

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/A_fahrzeugtyp/gegenprobe before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## 2264e729fb88: /mischbereifung/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 258](<../../../../Schema/03_felder_familienabhaengig.yaml#L258>), ending at line 262.

```text
EIGENE Tabelle im Auflagenverzeichnis, AUSSERHALB der Fahrzeugtabelle. Eingeleitet vom Wortlaut einer Auflage; die Zeilen der Fahrzeugtabelle verweisen nur über deren Schlüssel darauf.

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 28370aa62b96: /mischbereifung/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 263](<../../../../Schema/03_felder_familienabhaengig.yaml#L263>), ending at line 263.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 78ad83b4eeaf: /mischbereifung/je_familie/B_handelsbezeichnung/beleg

Source: [03_felder_familienabhaengig.yaml, line 264](<../../../../Schema/03_felder_familienabhaengig.yaml#L264>), ending at line 268.

```text
154 von 206 Gutachten, 3.408 Achspaarzeilen, 185 Tabellen — über alle 1.132 Dateien gemessen. Ein Gutachten kann MEHRERE solcher Tabellen führen, jede mit eigenem Schlüssel (Seite 7 von 09-0358: `V18` mit 20 Zeilen und darunter `VL8` mit 2).

```

**Status:** Historical reference or example.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 88766d5e35e7: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/gemessen

Source: [03_felder_familienabhaengig.yaml, line 270](<../../../../Schema/03_felder_familienabhaengig.yaml#L270>), ending at line 273.

```text
20 Schlüssel, 185 Tabellen in 154 Gutachten. Jede Tabelle wird von einer Auflagenzeile eingeleitet; jedes dieser 154 Gutachten hat für jede seiner Tabellen eine.

```

**Status:** Historical reference or example.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## e8fa8387979e: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/0

Source: [03_felder_familienabhaengig.yaml, line 274](<../../../../Schema/03_felder_familienabhaengig.yaml#L274>), ending at line 274.

```text
AV9
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/0 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 315b6ca7abf0: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/1

Source: [03_felder_familienabhaengig.yaml, line 274](<../../../../Schema/03_felder_familienabhaengig.yaml#L274>), ending at line 274.

```text
V15
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/1 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## e507fc5d0fb3: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/2

Source: [03_felder_familienabhaengig.yaml, line 274](<../../../../Schema/03_felder_familienabhaengig.yaml#L274>), ending at line 274.

```text
V16
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/2 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 33d400c7a638: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/3

Source: [03_felder_familienabhaengig.yaml, line 274](<../../../../Schema/03_felder_familienabhaengig.yaml#L274>), ending at line 274.

```text
V17
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/3 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 27a7a779e14c: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/4

Source: [03_felder_familienabhaengig.yaml, line 274](<../../../../Schema/03_felder_familienabhaengig.yaml#L274>), ending at line 274.

```text
V18
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/4 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## f13f5d667c30: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/5

Source: [03_felder_familienabhaengig.yaml, line 274](<../../../../Schema/03_felder_familienabhaengig.yaml#L274>), ending at line 274.

```text
V19
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/5

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/5 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 5296b02df6ab: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/6

Source: [03_felder_familienabhaengig.yaml, line 274](<../../../../Schema/03_felder_familienabhaengig.yaml#L274>), ending at line 274.

```text
V20
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/6

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/6 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 24d1aa959cbb: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/7

Source: [03_felder_familienabhaengig.yaml, line 274](<../../../../Schema/03_felder_familienabhaengig.yaml#L274>), ending at line 274.

```text
V21
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/7

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/7 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 7947a78cfa3a: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/10

Source: [03_felder_familienabhaengig.yaml, line 275](<../../../../Schema/03_felder_familienabhaengig.yaml#L275>), ending at line 275.

```text
V9B
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/10

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/10 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 4f36a8bf9077: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/11

Source: [03_felder_familienabhaengig.yaml, line 275](<../../../../Schema/03_felder_familienabhaengig.yaml#L275>), ending at line 275.

```text
VB9
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/11

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/11 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## d2108a5656ec: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/12

Source: [03_felder_familienabhaengig.yaml, line 275](<../../../../Schema/03_felder_familienabhaengig.yaml#L275>), ending at line 275.

```text
VJ8
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/12

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/12 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 78432703e307: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/13

Source: [03_felder_familienabhaengig.yaml, line 275](<../../../../Schema/03_felder_familienabhaengig.yaml#L275>), ending at line 275.

```text
VL0
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/13

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/13 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 6417f9384833: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/14

Source: [03_felder_familienabhaengig.yaml, line 275](<../../../../Schema/03_felder_familienabhaengig.yaml#L275>), ending at line 275.

```text
VL7
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/14

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/14 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## ceacf068a604: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/15

Source: [03_felder_familienabhaengig.yaml, line 275](<../../../../Schema/03_felder_familienabhaengig.yaml#L275>), ending at line 275.

```text
VL8
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/15

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/15 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 1ba749014f29: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/8

Source: [03_felder_familienabhaengig.yaml, line 275](<../../../../Schema/03_felder_familienabhaengig.yaml#L275>), ending at line 275.

```text
V22
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/8

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/8 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 91bedb71b89d: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/9

Source: [03_felder_familienabhaengig.yaml, line 275](<../../../../Schema/03_felder_familienabhaengig.yaml#L275>), ending at line 275.

```text
V9A
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/9

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/9 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## c1cbe480e362: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/16

Source: [03_felder_familienabhaengig.yaml, line 276](<../../../../Schema/03_felder_familienabhaengig.yaml#L276>), ending at line 276.

```text
VL9
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/16

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/16 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 85872d6263ae: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/17

Source: [03_felder_familienabhaengig.yaml, line 276](<../../../../Schema/03_felder_familienabhaengig.yaml#L276>), ending at line 276.

```text
VM9
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/17

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/17 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 5d322882aa4c: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/18

Source: [03_felder_familienabhaengig.yaml, line 276](<../../../../Schema/03_felder_familienabhaengig.yaml#L276>), ending at line 276.

```text
VP0
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/18

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/18 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 578c1368a012: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/19

Source: [03_felder_familienabhaengig.yaml, line 276](<../../../../Schema/03_felder_familienabhaengig.yaml#L276>), ending at line 276.

```text
VS9
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/19

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/liste/19 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 2e959bedea9f: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/zwei_wortlaute/0

Source: [03_felder_familienabhaengig.yaml, line 278](<../../../../Schema/03_felder_familienabhaengig.yaml#L278>), ending at line 278.

```text
<S>  Bei Verwendung verschiedener Reifengrössen an Vorder- und Hinterachse sind folgende Reifenkombinationen … möglich:
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/zwei_wortlaute/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/zwei_wortlaute/0 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## fb7fd32ebc4b: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/zwei_wortlaute/1

Source: [03_felder_familienabhaengig.yaml, line 279](<../../../../Schema/03_felder_familienabhaengig.yaml#L279>), ending at line 279.

```text
<S>  Folgende Reifenkombinationen sind, sofern die Reifengrössen in der Spalte "Reifen" aufgeführt sind, möglich:
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/zwei_wortlaute/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/zwei_wortlaute/1 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 2157bae0dc0f: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/warnung

Source: [03_felder_familienabhaengig.yaml, line 280](<../../../../Schema/03_felder_familienabhaengig.yaml#L280>), ending at line 288.

```text
Diese Liste ist zweimal zu kurz gewesen. Von Hand zusammengestellt hatte sie SECHS Schlüssel; am ersten Wortlaut gemessen SIEBZEHN; erst der zweite Wortlaut brachte `V9B`, `VB9`, `VP0` dazu — 20. Wer die LISTE pflegt statt das MUSTER, verliert Zeilen, ohne es zu merken. Und wer am SATZ verankert, verliert den Schlüssel, der ihn anders schreibt. Der verlässliche Anker ist die Kopfzeile `Vorderachse … Hinterachse`.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/warnung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/einleitende_schluessel/warnung before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 428527b165b4: /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 290](<../../../../Schema/03_felder_familienabhaengig.yaml#L290>), ending at line 290.

```text
V18  Bei Verwendung verschiedener Reifengrössen an Vorder- und Hinterachse sind folgende Reifenkombinationen … möglich:
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 64f8073116e0: /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 291](<../../../../Schema/03_felder_familienabhaengig.yaml#L291>), ending at line 291.

```text
         Vorderachse    Hinterachse
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 3af0b72898d9: /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/2

Source: [03_felder_familienabhaengig.yaml, line 292](<../../../../Schema/03_felder_familienabhaengig.yaml#L292>), ending at line 292.

```text
Nr. 1    205/45R18      225/40R18
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/2 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 726085d17dc3: /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/3

Source: [03_felder_familienabhaengig.yaml, line 293](<../../../../Schema/03_felder_familienabhaengig.yaml#L293>), ending at line 293.

```text
Nr. 2    215/35R18      245/30R18, 255/30R18
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/schreibweise/3 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 4473fd28d001: /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 295](<../../../../Schema/03_felder_familienabhaengig.yaml#L295>), ending at line 297.

```text
Die HINTERE Zelle kann MEHRERE Grössen führen, durch Komma getrennt — ein `Nr.` ist dann nicht ein Paar, sondern mehrere.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 609852aab284: /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/1

Source: [03_felder_familienabhaengig.yaml, line 298](<../../../../Schema/03_felder_familienabhaengig.yaml#L298>), ending at line 305.

```text
HIER STAND EIN FEHLER: „24 der 154 Gutachten tragen die Kopfzeile `Vorderachse  Hinterachse` nicht". Das war kein Befund am Blatt, sondern an meinem Muster: es verlangte ZWEI Leerzeichen zwischen den beiden Wörtern, und in diesen 24 steht eines. Am Seitenbild (55-040924, Seite 21) steht die Kopfzeile sehr wohl. Mit `\s+` gemessen: 0 Gutachten ohne Kopfzeile. Die Variante gibt es nicht.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/1 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 5e9e1c8134cc: /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/2

Source: [03_felder_familienabhaengig.yaml, line 306](<../../../../Schema/03_felder_familienabhaengig.yaml#L306>), ending at line 310.

```text
Der Wortlaut nennt einen Vorbehalt, den die Tabelle nicht wiedergibt: die Kombination gilt nur, „sofern die Reifengrössen in der Spalte Reifen aufgeführt sind". Eine ausgewertete Paarliste ersetzt den Wortlaut also NICHT.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/fallstricke/2 before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## e2014bfeb272: /mischbereifung/je_familie/B_handelsbezeichnung/wirkung

Source: [03_felder_familienabhaengig.yaml, line 311](<../../../../Schema/03_felder_familienabhaengig.yaml#L311>), ending at line 316.

```text
1.705 von 26.837 Bestandszeilen (6,4 %) in 19 Dokumenten tragen einen dieser Schlüssel — mit der vollen Liste gemessen; mit der ersten, von Hand zusammengestellten waren es 1.626 in 14. Für sie beantwortet das Blatt die Frage „vorn 225/35R19, hinten 245/30R19 — erlaubt?" heute nicht, ohne das zu sagen.

```

**Status:** Historical reference or example.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## f40f1cba0e69: /mischbereifung/je_familie/B_handelsbezeichnung/vorbehalt_im_wortlaut

Source: [03_felder_familienabhaengig.yaml, line 317](<../../../../Schema/03_felder_familienabhaengig.yaml#L317>), ending at line 323.

```text
Unter jeder Tabelle steht derselbe Satz: „Es sind nur Reifen EINES Herstellers und achsweise EINES Profiltyps zulässig, für die der Reifen- oder Fahrzeughersteller die Eignung für das jeweilige Fahrzeug bestätigt." Diese Bestätigung ist mitzuführen. Eine ausgewertete Paarliste ohne diesen Satz behauptet mehr, als das Gutachten erlaubt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** Stored pair links retain source evidence; the 54-document corpus does not prove all historic table/stack forms or complete pair-only restriction propagation. Rule: /mischbereifung/je_familie/B_handelsbezeichnung/vorbehalt_im_wortlaut

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /mischbereifung/je_familie/B_handelsbezeichnung/vorbehalt_im_wortlaut before declaring full closure.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## a75ee6df7503: /mischbereifung/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 325](<../../../../Schema/03_felder_familienabhaengig.yaml#L325>), ending at line 325.

```text
Spaltentitel `vorne und hinten, ggf. Auflagen` — keine eigene Tabelle
```

**Status:** Schema/source conflict remains open.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** A vorne-und-hinten header describes both axles with size-specific conditions; by itself it does not prove different front/rear sizes. No staggered pair is invented.

**Required next action:** Retain the source value and both competing rules; update the Schema only after explicitly resolving the contradiction.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 3c070e4b2ab0: /mischbereifung/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 326](<../../../../Schema/03_felder_familienabhaengig.yaml#L326>), ending at line 326.

```text
immer
```

**Status:** Schema/source conflict remains open.

**Implementation references:**

- [pairs](<../../schema_complete_relations.py#L235>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.

**Related tests:** corpus.pair_link_provenance

**Result / reason still open:** A vorne-und-hinten header describes both axles with size-specific conditions; by itself it does not prove different front/rear sizes. No staggered pair is invented.

**Required next action:** Retain the source value and both competing rules; update the Schema only after explicitly resolving the contradiction.

**SQLite targets:** schema_pair_link, staggered_tire_row, labelled_tire_pair, schema_inline_tire

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 7c4ae004ea31: /genehmigungsfenster/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 329](<../../../../Schema/03_felder_familienabhaengig.yaml#L329>), ending at line 334.

```text
Ab oder bis zu welchem NACHTRAGSSTAND der Betriebserlaubnis eine Reifengrösse gilt. `205/65R15 ab e4*98/14*0032*04` neben `205/60R15 nur bis e4*98/14*0032*03`: dasselbe Fahrzeug darf je nach Stand seiner Betriebserlaubnis die eine Grösse und die andere nicht.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## c1e92c2d8c4f: /genehmigungsfenster/ziel

Source: [03_felder_familienabhaengig.yaml, line 335](<../../../../Schema/03_felder_familienabhaengig.yaml#L335>), ending at line 335.

```text
kein eigenes Feld — liegt als Freitext in row_qualifier
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## a67dc1978cbc: /genehmigungsfenster/kunde

Source: [03_felder_familienabhaengig.yaml, line 336](<../../../../Schema/03_felder_familienabhaengig.yaml#L336>), ending at line 336.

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

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## e812b914eab3: /genehmigungsfenster/offen

Source: [03_felder_familienabhaengig.yaml, line 337](<../../../../Schema/03_felder_familienabhaengig.yaml#L337>), ending at line 337.

```text
true
```

**Status:** Historical open flag reassessed.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** The source flag describes the old extractor. Current implementation/checks are recorded separately; a historic true flag is neither deleted nor counted as a present defect by itself.

**Required next action:** Use current field/condition findings rather than the historical flag as completion evidence.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 9431cb27fd36: /genehmigungsfenster/gefunden_durch

Source: [03_felder_familienabhaengig.yaml, line 338](<../../../../Schema/03_felder_familienabhaengig.yaml#L338>), ending at line 338.

```text
Seitenbild 575125101 S. 1, danach über den Vorrat gemessen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /genehmigungsfenster/gefunden_durch

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /genehmigungsfenster/gefunden_durch before declaring full closure.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 9219d8fdda73: /genehmigungsfenster/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 341](<../../../../Schema/03_felder_familienabhaengig.yaml#L341>), ending at line 341.

```text
in der Reifen- oder in der Hinweisspalte, am Zeilenende
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |

## 3a49f3a626d8: /genehmigungsfenster/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 342](<../../../../Schema/03_felder_familienabhaengig.yaml#L342>), ending at line 342.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |

## e1a856bad69f: /genehmigungsfenster/je_familie/A_fahrzeugtyp/beleg

Source: [03_felder_familienabhaengig.yaml, line 343](<../../../../Schema/03_felder_familienabhaengig.yaml#L343>), ending at line 346.

```text
306 Zeilen in 186 von 888 Gutachten tragen `ab e…*` oder `nur bis e…*`. Es ist also keine Eigenheit der beiden Radgrössen-Gutachten, sondern ein Merkmal der Familie.

```

**Status:** Historical reference or example.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |

## d39b558cd1c1: /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 348](<../../../../Schema/03_felder_familienabhaengig.yaml#L348>), ending at line 348.

```text
205/65R15 ab e4*98/14*0032*04
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |

## 01e0ad38aa0d: /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 349](<../../../../Schema/03_felder_familienabhaengig.yaml#L349>), ending at line 349.

```text
205/60R15 nur bis e4*98/14*0032*03
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |

## 619fb0d69480: /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/2

Source: [03_felder_familienabhaengig.yaml, line 350](<../../../../Schema/03_felder_familienabhaengig.yaml#L350>), ending at line 350.

```text
ab e1*2001/116*0151*10;
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /genehmigungsfenster/je_familie/A_fahrzeugtyp/schreibweise/2 before declaring full closure.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |

## 2037c6915d3f: /genehmigungsfenster/je_familie/B_handelsbezeichnung/beleg

Source: [03_felder_familienabhaengig.yaml, line 351](<../../../../Schema/03_felder_familienabhaengig.yaml#L351>), ending at line 351.

```text
0 Zeilen gemessen
```

**Status:** Historical reference or example.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## 420946341cf7: /genehmigungsfenster/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 351](<../../../../Schema/03_felder_familienabhaengig.yaml#L351>), ending at line 351.

```text
—
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## 8dcac806a9a7: /genehmigungsfenster/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 351](<../../../../Schema/03_felder_familienabhaengig.yaml#L351>), ending at line 351.

```text
nie
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |

## 7c0c182162e6: /genehmigungsfenster/je_familie/C_motorleistung/beleg

Source: [03_felder_familienabhaengig.yaml, line 352](<../../../../Schema/03_felder_familienabhaengig.yaml#L352>), ending at line 352.

```text
0 Zeilen gemessen
```

**Status:** Historical reference or example.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 4d5626072d81: /genehmigungsfenster/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 352](<../../../../Schema/03_felder_familienabhaengig.yaml#L352>), ending at line 352.

```text
—
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## ce77b9d04a64: /genehmigungsfenster/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 352](<../../../../Schema/03_felder_familienabhaengig.yaml#L352>), ending at line 352.

```text
nie
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 4059ac5d6676: /genehmigungsfenster/stand_im_bestand

Source: [03_felder_familienabhaengig.yaml, line 353](<../../../../Schema/03_felder_familienabhaengig.yaml#L353>), ending at line 359.

```text
269 Zeilen in 25 Dokumenten tragen den Text — aber als FREITEXT in `row_qualifier`, und in 159 Fällen in demselben Text mit Karosserieformen und Auflagenschlüsseln zusammen (`ab e1*2001/116*0369*17; Allradantrieb; Frontantrieb; TT; TTS; 10B; 11B; …`). Daraus kann nichts entscheiden, ob der Nachtragsstand eines bestimmten Fahrzeugs im Fenster liegt.

```

**Status:** Historical reference or example.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## 8a8a60c88888: /genehmigungsfenster/was_fehlt

Source: [03_felder_familienabhaengig.yaml, line 360](<../../../../Schema/03_felder_familienabhaengig.yaml#L360>), ending at line 365.

```text
Zwei Felder je Zeile — `gueltig_ab_genehmigung` und `gueltig_bis_genehmigung` — und die Trennung des Freitexts. Solange sie fehlen, darf das Blatt den Zusatz nicht verschweigen: er gehört im Wortlaut neben die Reifengrösse.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [approvals](<../../schema_rules_runtime.py#L5>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [refresh_approvals](<../../schema_rule_complete_fields.py#L113>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** approval.wrap, approval.shared, approval.five_digit, approval.ks, approval.national, approval.retain_bad_d, approval.followed_qualifier, approval.open_then_qualifier, approval.ks_directive, approval.open_extension, approval.single_dot, corpus.approval_sets

**Result / reason still open:** Printed same-cell approval sets and named wrap/national fixtures are checked; one-to-one pairing and every local shorthand scope require the separate source relation. Rule: /genehmigungsfenster/was_fehlt

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /genehmigungsfenster/was_fehlt before declaring full closure.

**SQLite targets:** schema_value:approval_extension_window

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 11 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | nie | sample_presence_recorded |
| C_motorleistung | 0 | 2 | nie | sample_presence_recorded |

## ec4b8b72a878: /fahrzeughersteller/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 367](<../../../../Schema/03_felder_familienabhaengig.yaml#L367>), ending at line 367.

```text
Die Marke, nach der die Werkstatt zuerst sucht.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## a47436f4ae9b: /fahrzeughersteller/ziel

Source: [03_felder_familienabhaengig.yaml, line 368](<../../../../Schema/03_felder_familienabhaengig.yaml#L368>), ending at line 368.

```text
vehicle_row.raw_make, make_id, document_manufacturer
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 39991a561c51: /fahrzeughersteller/kunde

Source: [03_felder_familienabhaengig.yaml, line 369](<../../../../Schema/03_felder_familienabhaengig.yaml#L369>), ending at line 369.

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

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 73f458dedc92: /fahrzeughersteller/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 372](<../../../../Schema/03_felder_familienabhaengig.yaml#L372>), ending at line 374.

```text
Blocküberschrift `Verwendungsbereich/Fz-Hersteller : HONDA` und Kopfzeile `ANLAGE: 89 HONDA`

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 27ffaea268cc: /fahrzeughersteller/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 375](<../../../../Schema/03_felder_familienabhaengig.yaml#L375>), ending at line 375.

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

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 6a9de21633dd: /fahrzeughersteller/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 377](<../../../../Schema/03_felder_familienabhaengig.yaml#L377>), ending at line 379.

```text
Abschnittsüberschrift `Hersteller  Audi` über der Tabelle, sonst aus der Handelsbezeichnung ableitbar (`VW Golf (VII)`)

```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |

## 805c5f113439: /fahrzeughersteller/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 380](<../../../../Schema/03_felder_familienabhaengig.yaml#L380>), ending at line 380.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |

## fadeeeca4e2f: /fahrzeughersteller/je_familie/B_handelsbezeichnung/gemessen

Source: [03_felder_familienabhaengig.yaml, line 381](<../../../../Schema/03_felder_familienabhaengig.yaml#L381>), ending at line 381.

```text
25 % erreichen document_manufacturer
```

**Status:** Historical reference or example.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |

## 6e9189921df7: /fahrzeughersteller/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 383](<../../../../Schema/03_felder_familienabhaengig.yaml#L383>), ending at line 386.

```text
Die Marke wird heute zu 99 % erschlossen statt gelesen. Das funktioniert, ist aber eine Ableitung — bei einem neuen Handelsnamen ohne Vorbild fällt sie aus.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Covers printed true-type blocks and common separators; does not independently prove every wrapped vehicle name, parenthesized trade name and cross-page identity variant named here. Rule: /fahrzeughersteller/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /fahrzeughersteller/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |

## 8fad0e7c5631: /fahrzeughersteller/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 388](<../../../../Schema/03_felder_familienabhaengig.yaml#L388>), ending at line 388.

```text
`Verwendungsbereich / Fahrzeughersteller oder Marke: FORD`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [split_printed_types](<../../schema_complete_relations.py#L81>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [type_set](<../../schema_complete_relations.py#L104>), file SHA256 e636b423e1d1db86262ed64fb4babb74ab060860e71b239030047009360ab6a4.
- [c_types](<../../schema_alignment.py#L177>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** type.unbalanced_parentheses, type.comma, type.slash_is_not_alias, type.stack_extras, type.stack_trailing_name, type.stack_blank, corpus.c_true_types

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 66f9b6fd81ae: /fahrzeughersteller/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 389](<../../../../Schema/03_felder_familienabhaengig.yaml#L389>), ending at line 389.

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

**SQLite targets:** schema_value:vehicle_make, schema_case:make

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 2df60a59e574: /gutachten_nummer/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 392](<../../../../Schema/03_felder_familienabhaengig.yaml#L392>), ending at line 392.

```text
Die Nummer, unter der das Gutachten zitiert wird.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 81cb429f4a08: /gutachten_nummer/ziel

Source: [03_felder_familienabhaengig.yaml, line 393](<../../../../Schema/03_felder_familienabhaengig.yaml#L393>), ending at line 393.

```text
document.gutachten_number
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## ddd41e08ce1d: /gutachten_nummer/kunde

Source: [03_felder_familienabhaengig.yaml, line 394](<../../../../Schema/03_felder_familienabhaengig.yaml#L394>), ending at line 394.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 84284b3c9bb8: /gutachten_nummer/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 397](<../../../../Schema/03_felder_familienabhaengig.yaml#L397>), ending at line 397.

```text
erste Zeile, `Gutachten 366-0042-20-WIRD/N7`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 6331d0e904e9: /gutachten_nummer/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 398](<../../../../Schema/03_felder_familienabhaengig.yaml#L398>), ending at line 398.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 7e9ebd4bbe96: /gutachten_nummer/je_familie/A_fahrzeugtyp/gemessen

Source: [03_felder_familienabhaengig.yaml, line 399](<../../../../Schema/03_felder_familienabhaengig.yaml#L399>), ending at line 399.

```text
99 % ALCAR, 87 % W366
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## ac59a4ef7796: /gutachten_nummer/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 401](<../../../../Schema/03_felder_familienabhaengig.yaml#L401>), ending at line 401.

```text
dritte Zeile, `Anlage 22 zum Prüfbericht Nr. 55060624 (1. Ausfertigung)`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 00cebdb7860b: /gutachten_nummer/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 402](<../../../../Schema/03_felder_familienabhaengig.yaml#L402>), ending at line 402.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 97899e43bff1: /gutachten_nummer/je_familie/B_handelsbezeichnung/gemessen

Source: [03_felder_familienabhaengig.yaml, line 403](<../../../../Schema/03_felder_familienabhaengig.yaml#L403>), ending at line 403.

```text
0 % erreichen das Feld
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## dfe1046bc5b9: /gutachten_nummer/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 405](<../../../../Schema/03_felder_familienabhaengig.yaml#L405>), ending at line 407.

```text
Steht da und kommt nicht an. Über alle Familien: 30 Gutachten nennen die Nummer im Kopftext bei leerem Feld.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /gutachten_nummer/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /gutachten_nummer/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 242fa79de3c4: /gutachten_nummer/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 409](<../../../../Schema/03_felder_familienabhaengig.yaml#L409>), ending at line 409.

```text
zweite Zeile, `Nr. : RA-001413-B0-473`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 9bc6f9b21e93: /gutachten_nummer/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 410](<../../../../Schema/03_felder_familienabhaengig.yaml#L410>), ending at line 410.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 4707b735f7c9: /gutachten_nummer/je_familie/C_motorleistung/gemessen

Source: [03_felder_familienabhaengig.yaml, line 411](<../../../../Schema/03_felder_familienabhaengig.yaml#L411>), ending at line 411.

```text
0 % erreichen das Feld
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_rule_document_metadata:report_number

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 93840dc2ac45: /abe_nummer/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 414](<../../../../Schema/03_felder_familienabhaengig.yaml#L414>), ending at line 414.

```text
Die ABE, zu der dieses Gutachten ein Nachtrag ist.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## a33364ffcd2c: /abe_nummer/ziel

Source: [03_felder_familienabhaengig.yaml, line 415](<../../../../Schema/03_felder_familienabhaengig.yaml#L415>), ending at line 415.

```text
document.approval_number, approval_type
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 0ef8f384ab7d: /abe_nummer/kunde

Source: [03_felder_familienabhaengig.yaml, line 416](<../../../../Schema/03_felder_familienabhaengig.yaml#L416>), ending at line 416.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## dd97dc939dfb: /abe_nummer/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 419](<../../../../Schema/03_felder_familienabhaengig.yaml#L419>), ending at line 419.

```text
zweite Zeile `zur Erteilung eines Nachtrags zur ABE 53344`, bestätigt durch die Fussmarke `§22 53344*07`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## d9f807c4a430: /abe_nummer/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 420](<../../../../Schema/03_felder_familienabhaengig.yaml#L420>), ending at line 420.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 4d3375655ebf: /abe_nummer/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 422](<../../../../Schema/03_felder_familienabhaengig.yaml#L422>), ending at line 422.

```text
erste Zeile `GUTACHTEN zur ABE Nr. 55749 nach §22 StVZO`, zusätzlich `KBA-Nummer 55749` im Kennzeichnungsblock
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 5c7f227fb9d1: /abe_nummer/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 423](<../../../../Schema/03_felder_familienabhaengig.yaml#L423>), ending at line 423.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 78d33b9d7d3e: /abe_nummer/je_familie/B_handelsbezeichnung/gemessen

Source: [03_felder_familienabhaengig.yaml, line 424](<../../../../Schema/03_felder_familienabhaengig.yaml#L424>), ending at line 424.

```text
0 % erreichen das Feld
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 2d5bd9de8ac1: /abe_nummer/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 426](<../../../../Schema/03_felder_familienabhaengig.yaml#L426>), ending at line 426.

```text
erste Zeile `zur Erteilung des Nachtrags 1 zur ABE-Nr. 55752`, Fussmarke `§22 55752*01`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 7e4531eaacf8: /abe_nummer/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 427](<../../../../Schema/03_felder_familienabhaengig.yaml#L427>), ending at line 427.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 71551cda217a: /abe_nummer/je_familie/C_motorleistung/gemessen

Source: [03_felder_familienabhaengig.yaml, line 428](<../../../../Schema/03_felder_familienabhaengig.yaml#L428>), ending at line 428.

```text
0 % erreichen das Feld
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_rule_document_metadata:wheel_approval_number, schema_document_admission

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 6a6f4cc21dde: /benennungsstelle/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 431](<../../../../Schema/03_felder_familienabhaengig.yaml#L431>), ending at line 431.

```text
Die Registriernummer der benennenden Stelle (KBA-P).
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## e6bf8c948ae7: /benennungsstelle/ziel

Source: [03_felder_familienabhaengig.yaml, line 432](<../../../../Schema/03_felder_familienabhaengig.yaml#L432>), ending at line 432.

```text
document.kba_p_registration
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## 634f240206f8: /benennungsstelle/kunde

Source: [03_felder_familienabhaengig.yaml, line 433](<../../../../Schema/03_felder_familienabhaengig.yaml#L433>), ending at line 433.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## f4aa07d531b3: /benennungsstelle/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 436](<../../../../Schema/03_felder_familienabhaengig.yaml#L436>), ending at line 436.

```text
Fusszeile `Benannt unter der Registriernummer KBA-P 00126-00`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## e34626fabb74: /benennungsstelle/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 437](<../../../../Schema/03_felder_familienabhaengig.yaml#L437>), ending at line 437.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 682c0735677a: /benennungsstelle/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 439](<../../../../Schema/03_felder_familienabhaengig.yaml#L439>), ending at line 439.

```text
Kennzeichnungsblock oder Fussbereich
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |

## d4e882c366c2: /benennungsstelle/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 440](<../../../../Schema/03_felder_familienabhaengig.yaml#L440>), ending at line 440.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |

## e5715df6a8ab: /benennungsstelle/je_familie/B_handelsbezeichnung/gemessen

Source: [03_felder_familienabhaengig.yaml, line 441](<../../../../Schema/03_felder_familienabhaengig.yaml#L441>), ending at line 441.

```text
100 % der eingespielten
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | meist | sample_presence_recorded |

## 8ebadddb1fb6: /benennungsstelle/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 443](<../../../../Schema/03_felder_familienabhaengig.yaml#L443>), ending at line 443.

```text
Fussbereich — aber nur in einem Gutachten
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## c1b252272067: /benennungsstelle/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 444](<../../../../Schema/03_felder_familienabhaengig.yaml#L444>), ending at line 444.

```text
selten
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## a0ab1129a2c7: /benennungsstelle/je_familie/C_motorleistung/beleg

Source: [03_felder_familienabhaengig.yaml, line 445](<../../../../Schema/03_felder_familienabhaengig.yaml#L445>), ending at line 450.

```text
1 von 11 Gutachten nennt eine Benennungsstelle (RZ-066314-473-A0-OA). Die übrigen 10 (alle `RA-*`) nennen nachgeprüft KEINE — weder `KBA` noch `benannt` noch `Technischer Dienst` steht in ihrem Text. Über alle 1.132 Dateien gemessen; vorher stand hier `nie`.

```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## 516aa7795bab: /benennungsstelle/je_familie/C_motorleistung/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 452](<../../../../Schema/03_felder_familienabhaengig.yaml#L452>), ending at line 452.

```text
Technischer Dienst: KBA – P 00004-96
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /benennungsstelle/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /benennungsstelle/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## 2bf5936bea59: /benennungsstelle/je_familie/C_motorleistung/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 453](<../../../../Schema/03_felder_familienabhaengig.yaml#L453>), ending at line 453.

```text
Benannt als Technischer Dienst vom Kraftfahrt Bundesamt: KBA – P 00004-96
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /benennungsstelle/je_familie/C_motorleistung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /benennungsstelle/je_familie/C_motorleistung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## 39d411e35a81: /benennungsstelle/je_familie/C_motorleistung/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 455](<../../../../Schema/03_felder_familienabhaengig.yaml#L455>), ending at line 461.

```text
ANDERE SCHREIBWEISE ALS IN FAMILIE A. Dort steht `Benannt unter der Registriernummer KBA-P 00126-00` mit Bindestrich; hier `KBA – P` mit GEDANKENSTRICH und Leerzeichen. Ein Muster, das nur `KBA-P` kennt, findet diese Stelle nicht und meldet die Angabe als fehlend.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /benennungsstelle/je_familie/C_motorleistung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /benennungsstelle/je_familie/C_motorleistung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_rule_document_metadata:kba_p_registration

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | selten | sample_presence_recorded |

## 80f22433343d: /stand/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 463](<../../../../Schema/03_felder_familienabhaengig.yaml#L463>), ending at line 463.

```text
Datum des Gutachtenstands.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## b8fa9fdda86c: /stand/ziel

Source: [03_felder_familienabhaengig.yaml, line 464](<../../../../Schema/03_felder_familienabhaengig.yaml#L464>), ending at line 464.

```text
document.document_date
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## 15b383eb8398: /stand/kunde

Source: [03_felder_familienabhaengig.yaml, line 465](<../../../../Schema/03_felder_familienabhaengig.yaml#L465>), ending at line 465.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## d952750396fe: /stand/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 467](<../../../../Schema/03_felder_familienabhaengig.yaml#L467>), ending at line 467.

```text
Kopfzeile `Stand: 20.08.2024`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## e079dacf40c7: /stand/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 467](<../../../../Schema/03_felder_familienabhaengig.yaml#L467>), ending at line 467.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## fddfa3d4c031: /stand/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 469](<../../../../Schema/03_felder_familienabhaengig.yaml#L469>), ending at line 469.

```text
nicht im Kopf; nur über die Ausfertigungsnummer datierbar
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |

## 21d144d8c54e: /stand/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 470](<../../../../Schema/03_felder_familienabhaengig.yaml#L470>), ending at line 470.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |

## 2ce1b4ae5ec5: /stand/je_familie/B_handelsbezeichnung/gemessen

Source: [03_felder_familienabhaengig.yaml, line 471](<../../../../Schema/03_felder_familienabhaengig.yaml#L471>), ending at line 471.

```text
0 % erreichen das Feld, 25 von 48 tragen es auch im Text nicht
```

**Status:** Historical reference or example.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |

## 15fefa771d4b: /stand/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 472](<../../../../Schema/03_felder_familienabhaengig.yaml#L472>), ending at line 472.

```text
nicht im Kopf
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## 110c5d310742: /stand/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 472](<../../../../Schema/03_felder_familienabhaengig.yaml#L472>), ending at line 472.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:report_date, schema_document_fact:report_date

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## 855705e3ee5e: /zubehoer/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 475](<../../../../Schema/03_felder_familienabhaengig.yaml#L475>), ending at line 475.

```text
Artikelnummer eines nötigen Zubehörteils (Zentrierring-Kit).
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 00818f48b32e: /zubehoer/ziel

Source: [03_felder_familienabhaengig.yaml, line 476](<../../../../Schema/03_felder_familienabhaengig.yaml#L476>), ending at line 476.

```text
code_definition.part_number
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 56930dadfc8f: /zubehoer/kunde

Source: [03_felder_familienabhaengig.yaml, line 477](<../../../../Schema/03_felder_familienabhaengig.yaml#L477>), ending at line 477.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 1a97f927cf92: /zubehoer/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 479](<../../../../Schema/03_felder_familienabhaengig.yaml#L479>), ending at line 479.

```text
`Zubehör : AEZ Artikel-Nr. ZJH5`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## 3fc3759b2888: /zubehoer/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 479](<../../../../Schema/03_felder_familienabhaengig.yaml#L479>), ending at line 479.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 23 | 24 | meist | sample_presence_recorded |

## 560f25afa056: /zubehoer/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 480](<../../../../Schema/03_felder_familienabhaengig.yaml#L480>), ending at line 480.

```text
im Auflagentext
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |

## ec4bdfc278a4: /zubehoer/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 480](<../../../../Schema/03_felder_familienabhaengig.yaml#L480>), ending at line 480.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 0 | 4 | meist | sample_presence_recorded |

## 085d0ffe8822: /zubehoer/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 481](<../../../../Schema/03_felder_familienabhaengig.yaml#L481>), ending at line 481.

```text
Spalte `Zubehör-Kit` der Radbefestigung
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 5afcc2a82a77: /zubehoer/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 481](<../../../../Schema/03_felder_familienabhaengig.yaml#L481>), ending at line 481.

```text
immer
```

**Status:** Expected field needs source or mapping review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** The source target is not populated for every expected document. This is an explicit open extraction/field-mapping item, not silently treated as absence.

**Required next action:** Inspect the named typed source target and source literal before closing this occurrence rule.

**SQLite targets:** schema_rule_document_metadata:accessory_statement, schema_rule_c_fastener:kit, schema_condition

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## b4633833fa67: /allgemeine_hinweise/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 484](<../../../../Schema/03_felder_familienabhaengig.yaml#L484>), ending at line 486.

```text
Text, der für das ganze Gutachten gilt — TPMS-Funktionsfähigkeit, Nachziehen nach 50 km, Hinweispflicht an den Halter.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 2 | 4 | immer | required_field_coverage_gap |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## a7d2bf505c28: /allgemeine_hinweise/ziel

Source: [03_felder_familienabhaengig.yaml, line 487](<../../../../Schema/03_felder_familienabhaengig.yaml#L487>), ending at line 487.

```text
general_note
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 2 | 4 | immer | required_field_coverage_gap |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 771646e3d32e: /allgemeine_hinweise/kunde

Source: [03_felder_familienabhaengig.yaml, line 488](<../../../../Schema/03_felder_familienabhaengig.yaml#L488>), ending at line 488.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 2 | 4 | immer | required_field_coverage_gap |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 1f5713b653f0: /allgemeine_hinweise/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 491](<../../../../Schema/03_felder_familienabhaengig.yaml#L491>), ending at line 491.

```text
zwischen Raddaten und erstem Verwendungsbereich
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## e1df7d2dd797: /allgemeine_hinweise/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 492](<../../../../Schema/03_felder_familienabhaengig.yaml#L492>), ending at line 492.

```text
immer
```

**Status:** Expected field needs source or mapping review.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** The source target is not populated for every expected document. This is an explicit open extraction/field-mapping item, not silently treated as absence.

**Required next action:** Inspect the named typed source target and source literal before closing this occurrence rule.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 9c6b8a18c187: /allgemeine_hinweise/je_familie/A_fahrzeugtyp/gemessen

Source: [03_felder_familienabhaengig.yaml, line 493](<../../../../Schema/03_felder_familienabhaengig.yaml#L493>), ending at line 493.

```text
1 % erreichen general_note
```

**Status:** Historical reference or example.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## 3f0f917312e3: /allgemeine_hinweise/je_familie/A_fahrzeugtyp/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 495](<../../../../Schema/03_felder_familienabhaengig.yaml#L495>), ending at line 497.

```text
Praktisch vollständig unerfasst. Der Text ist für die Werkstatt bindend und steht heute nirgends.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Explicit sections and existing general-note reviews are preserved; source absence or an unlabelled continuation is not converted into an unconditional general rule. Rule: /allgemeine_hinweise/je_familie/A_fahrzeugtyp/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /allgemeine_hinweise/je_familie/A_fahrzeugtyp/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 22 | 24 | immer | required_field_coverage_gap |

## c131b38d7c3a: /allgemeine_hinweise/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 498](<../../../../Schema/03_felder_familienabhaengig.yaml#L498>), ending at line 498.

```text
Abschnitt `Prüfungen` und Kopfbereich
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 2 | 4 | immer | required_field_coverage_gap |

## 90accdb3cce0: /allgemeine_hinweise/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 498](<../../../../Schema/03_felder_familienabhaengig.yaml#L498>), ending at line 498.

```text
immer
```

**Status:** Expected field needs source or mapping review.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** The source target is not populated for every expected document. This is an explicit open extraction/field-mapping item, not silently treated as absence.

**Required next action:** Inspect the named typed source target and source literal before closing this occurrence rule.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 2 | 4 | immer | required_field_coverage_gap |

## 7aa121cdd783: /allgemeine_hinweise/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 499](<../../../../Schema/03_felder_familienabhaengig.yaml#L499>), ending at line 499.

```text
Abschnitt `Allgemeine Anforderungen`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 4c827d465e90: /allgemeine_hinweise/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 499](<../../../../Schema/03_felder_familienabhaengig.yaml#L499>), ending at line 499.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [note_records](<../../schema_finalize_review.py#L65>), file SHA256 73171de38c6171ed41c2eddc9472821bf17de87e1f83d1ad87a66e04c15e2a3d.
- [native_sections](<../../schema_rule_native_text.py#L22>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.
- [unlabelled_safety_paragraphs](<../../schema_rule_native_text.py#L62>), file SHA256 2e532310f6dc2c305441f84db6eb1bb0b005dc15e136e15b0a4e77a26bb7b118.

**Related tests:** corpus.explicit_general_sections, corpus.report_section_compatibility

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_general_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## e55351a7b77b: /modelljahr/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 502](<../../../../Schema/03_felder_familienabhaengig.yaml#L502>), ending at line 502.

```text
Ab welchem Baujahr oder Facelift die Zeile gilt.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | meist | sample_presence_recorded |

## 5fb9796f5fa2: /modelljahr/ziel

Source: [03_felder_familienabhaengig.yaml, line 503](<../../../../Schema/03_felder_familienabhaengig.yaml#L503>), ending at line 503.

```text
vehicle_row.year_from / row_qualifier kind=note
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | meist | sample_presence_recorded |

## 24391c3eb3c9: /modelljahr/kunde

Source: [03_felder_familienabhaengig.yaml, line 504](<../../../../Schema/03_felder_familienabhaengig.yaml#L504>), ending at line 504.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |
| C_motorleistung | 1 | 2 | meist | sample_presence_recorded |

## cf2e36000fa4: /modelljahr/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 507](<../../../../Schema/03_felder_familienabhaengig.yaml#L507>), ending at line 507.

```text
im Auflagentext der Zeile
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## 1f512fdfa92f: /modelljahr/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 508](<../../../../Schema/03_felder_familienabhaengig.yaml#L508>), ending at line 508.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## b5e9dfa4fb51: /modelljahr/je_familie/A_fahrzeugtyp/gemessen

Source: [03_felder_familienabhaengig.yaml, line 509](<../../../../Schema/03_felder_familienabhaengig.yaml#L509>), ending at line 509.

```text
10 % der Gutachten nennen eines
```

**Status:** Historical reference or example.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## 427b1e7548c9: /modelljahr/je_familie/A_fahrzeugtyp/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 511](<../../../../Schema/03_felder_familienabhaengig.yaml#L511>), ending at line 511.

```text
`auch Facelift 2013`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. Year qualifiers are separate from power; not every historic facelift/body-year combination has an independently annotated expected scope. Rule: /modelljahr/je_familie/A_fahrzeugtyp/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /modelljahr/je_familie/A_fahrzeugtyp/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## d11802b8be1e: /modelljahr/je_familie/A_fahrzeugtyp/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 512](<../../../../Schema/03_felder_familienabhaengig.yaml#L512>), ending at line 512.

```text
`ab MJ 2015 (8S)`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. Year qualifiers are separate from power; not every historic facelift/body-year combination has an independently annotated expected scope. Rule: /modelljahr/je_familie/A_fahrzeugtyp/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /modelljahr/je_familie/A_fahrzeugtyp/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 6 | 24 | meist | sample_presence_recorded |

## 3ff72642f10e: /modelljahr/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 514](<../../../../Schema/03_felder_familienabhaengig.yaml#L514>), ending at line 514.

```text
als Stapelzeile unter dem Fahrzeug-Typ
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## a154f8e82a01: /modelljahr/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 515](<../../../../Schema/03_felder_familienabhaengig.yaml#L515>), ending at line 515.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 2c17f117cde9: /modelljahr/je_familie/B_handelsbezeichnung/gemessen

Source: [03_felder_familienabhaengig.yaml, line 516](<../../../../Schema/03_felder_familienabhaengig.yaml#L516>), ending at line 516.

```text
80 % der Gutachten
```

**Status:** Historical reference or example.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 085edb1ae766: /modelljahr/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 518](<../../../../Schema/03_felder_familienabhaengig.yaml#L518>), ending at line 518.

```text
`- incl. Facelift 2016`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. Year qualifiers are separate from power; not every historic facelift/body-year combination has an independently annotated expected scope. Rule: /modelljahr/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /modelljahr/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## d0636d3ee4c4: /modelljahr/je_familie/B_handelsbezeichnung/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 519](<../../../../Schema/03_felder_familienabhaengig.yaml#L519>), ending at line 519.

```text
`- Limousine / Cabrio`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. Year qualifiers are separate from power; not every historic facelift/body-year combination has an independently annotated expected scope. Rule: /modelljahr/je_familie/B_handelsbezeichnung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /modelljahr/je_familie/B_handelsbezeichnung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 918431ee486c: /modelljahr/je_familie/B_handelsbezeichnung/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 521](<../../../../Schema/03_felder_familienabhaengig.yaml#L521>), ending at line 524.

```text
Diese Zeilen stehen in der Identitätsspalte und sehen aus wie Fahrzeugtypen. Sie beginnen meist mit `-`, aber nicht immer (`Variant`, `Alltrack`, `Verbreiterungen`).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. Year qualifiers are separate from power; not every historic facelift/body-year combination has an independently annotated expected scope. Rule: /modelljahr/je_familie/B_handelsbezeichnung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /modelljahr/je_familie/B_handelsbezeichnung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 3 | 4 | meist | sample_presence_recorded |

## 55a919b96847: /modelljahr/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 526](<../../../../Schema/03_felder_familienabhaengig.yaml#L526>), ending at line 526.

```text
in Klammern in der Handelsbezeichnung
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | meist | sample_presence_recorded |

## 55dc34d13b8f: /modelljahr/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 527](<../../../../Schema/03_felder_familienabhaengig.yaml#L527>), ending at line 527.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | meist | sample_presence_recorded |

## c3ff76d6ddc6: /modelljahr/je_familie/C_motorleistung/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 529](<../../../../Schema/03_felder_familienabhaengig.yaml#L529>), ending at line 529.

```text
`(Baureihe W906, Modelljahr 2006-2017)`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. Year qualifiers are separate from power; not every historic facelift/body-year combination has an independently annotated expected scope. Rule: /modelljahr/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /modelljahr/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | meist | sample_presence_recorded |

## b3b3d0c82f3b: /modelljahr/je_familie/C_motorleistung/fallstricke/0

Source: [03_felder_familienabhaengig.yaml, line 531](<../../../../Schema/03_felder_familienabhaengig.yaml#L531>), ending at line 534.

```text
`2006-2017` sieht aus wie eine kW-Spanne. Ein Muster ohne Ziffernschranken liest daraus 6 bis 201 kW.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [main](<../../schema_alignment.py#L279>), file SHA256 023e033b7ca4630aebb3d3c886c9520d1beb0b54e1571b0f9438edc1a0385f41.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. Year qualifiers are separate from power; not every historic facelift/body-year combination has an independently annotated expected scope. Rule: /modelljahr/je_familie/C_motorleistung/fallstricke/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /modelljahr/je_familie/C_motorleistung/fallstricke/0 before declaring full closure.

**SQLite targets:** schema_value:model_year_qualifier

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | meist | sample_presence_recorded |

## 3a6880a07cc6: /antriebsart/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 536](<../../../../Schema/03_felder_familienabhaengig.yaml#L536>), ending at line 536.

```text
Allrad, Front- oder Heckantrieb.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 18 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 1 | 4 | immer | required_field_coverage_gap |
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## d9c5824fbf42: /antriebsart/ziel

Source: [03_felder_familienabhaengig.yaml, line 537](<../../../../Schema/03_felder_familienabhaengig.yaml#L537>), ending at line 537.

```text
row_qualifier kind=body
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 18 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 1 | 4 | immer | required_field_coverage_gap |
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## 37de212659fd: /antriebsart/kunde

Source: [03_felder_familienabhaengig.yaml, line 538](<../../../../Schema/03_felder_familienabhaengig.yaml#L538>), ending at line 538.

```text
ja
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 18 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 1 | 4 | immer | required_field_coverage_gap |
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## f19851c7ccf5: /antriebsart/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 540](<../../../../Schema/03_felder_familienabhaengig.yaml#L540>), ending at line 540.

```text
Auflagenspalte rechts
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 18 | 24 | immer | required_field_coverage_gap |

## 3ffe2f2bc40e: /antriebsart/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 540](<../../../../Schema/03_felder_familienabhaengig.yaml#L540>), ending at line 540.

```text
immer
```

**Status:** Expected field needs source or mapping review.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** The source target is not populated for every expected document. This is an explicit open extraction/field-mapping item, not silently treated as absence.

**Required next action:** Inspect the named typed source target and source literal before closing this occurrence rule.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 18 | 24 | immer | required_field_coverage_gap |

## 899ad7075975: /antriebsart/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 541](<../../../../Schema/03_felder_familienabhaengig.yaml#L541>), ending at line 541.

```text
Auflagenspalte rechts
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 1 | 4 | immer | required_field_coverage_gap |

## eac0ba6d79d0: /antriebsart/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 541](<../../../../Schema/03_felder_familienabhaengig.yaml#L541>), ending at line 541.

```text
immer
```

**Status:** Expected field needs source or mapping review.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** The source target is not populated for every expected document. This is an explicit open extraction/field-mapping item, not silently treated as absence.

**Required next action:** Inspect the named typed source target and source literal before closing this occurrence rule.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 1 | 4 | immer | required_field_coverage_gap |

## 481868d27ef5: /antriebsart/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 542](<../../../../Schema/03_felder_familienabhaengig.yaml#L542>), ending at line 542.

```text
Spalte `Auflagen und Hinweise`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## a4673a450370: /antriebsart/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 542](<../../../../Schema/03_felder_familienabhaengig.yaml#L542>), ending at line 542.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## b6f27c909380: /antriebsart/hinweis

Source: [03_felder_familienabhaengig.yaml, line 543](<../../../../Schema/03_felder_familienabhaengig.yaml#L543>), ending at line 547.

```text
Die Spalte diff_condition trägt etwas ANDERES als ihr Name sagt: `mit Radhausverbreiterung (Flap) Serie`, `M+S`, `nicht für TDI V6` — Ausstattungsvorbehalte. Die Antriebsart steht in row_qualifier.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [drives](<../../schema_document_sections.py#L62>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** No executable test is linked.

**Result / reason still open:** No executable test currently proves this complete clause. Literal drive mentions are indexed with the whole qualifier; negation and model-version eligibility cannot be inferred from token occurrence. Rule: /antriebsart/hinweis

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /antriebsart/hinweis before declaring full closure.

**SQLite targets:** schema_drive_note

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 18 | 24 | immer | required_field_coverage_gap |
| B_handelsbezeichnung | 1 | 4 | immer | required_field_coverage_gap |
| C_motorleistung | 0 | 2 | meist | sample_presence_recorded |

## f9e69a7be740: /ausfuehrungen/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 549](<../../../../Schema/03_felder_familienabhaengig.yaml#L549>), ending at line 551.

```text
Die Radvarianten eines Gutachtens (Farbe, Zentrierring, ET), jede mit eigener Kennzeichnung.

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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 6b78ff1c4582: /ausfuehrungen/ziel

Source: [03_felder_familienabhaengig.yaml, line 552](<../../../../Schema/03_felder_familienabhaengig.yaml#L552>), ending at line 552.

```text
wheel_variant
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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 4a9e11e6b205: /ausfuehrungen/kunde

Source: [03_felder_familienabhaengig.yaml, line 553](<../../../../Schema/03_felder_familienabhaengig.yaml#L553>), ending at line 553.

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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 5ad447ab97b6: /ausfuehrungen/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 556](<../../../../Schema/03_felder_familienabhaengig.yaml#L556>), ending at line 556.

```text
Tabelle `Technische Daten, Kurzfassung`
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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 1e9e6afcb279: /ausfuehrungen/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 557](<../../../../Schema/03_felder_familienabhaengig.yaml#L557>), ending at line 557.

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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 02c98a26c41e: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/0

Source: [03_felder_familienabhaengig.yaml, line 559](<../../../../Schema/03_felder_familienabhaengig.yaml#L559>), ending at line 559.

```text
Ausführung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/0 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 3a8a6b221378: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/1

Source: [03_felder_familienabhaengig.yaml, line 560](<../../../../Schema/03_felder_familienabhaengig.yaml#L560>), ending at line 560.

```text
Ausführungsbezeichnung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/1 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 0689aeca9418: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/2

Source: [03_felder_familienabhaengig.yaml, line 561](<../../../../Schema/03_felder_familienabhaengig.yaml#L561>), ending at line 561.

```text
Kennzeichnung Rad
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/2 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## eb52e1a30d87: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/3

Source: [03_felder_familienabhaengig.yaml, line 562](<../../../../Schema/03_felder_familienabhaengig.yaml#L562>), ending at line 562.

```text
Kennzeichnung Zentrierring
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/3 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## e4880e5141a5: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/4

Source: [03_felder_familienabhaengig.yaml, line 563](<../../../../Schema/03_felder_familienabhaengig.yaml#L563>), ending at line 563.

```text
Mittenloch in mm
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/4 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## b65bc63bd49e: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/5

Source: [03_felder_familienabhaengig.yaml, line 564](<../../../../Schema/03_felder_familienabhaengig.yaml#L564>), ending at line 564.

```text
Zentrierringwerkstoff
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/5

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/A_fahrzeugtyp/spalten/5 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## 1c70d906b375: /ausfuehrungen/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 566](<../../../../Schema/03_felder_familienabhaengig.yaml#L566>), ending at line 566.

```text
Tabelle nach dem Kopfblock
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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 3b7d9f896df9: /ausfuehrungen/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 567](<../../../../Schema/03_felder_familienabhaengig.yaml#L567>), ending at line 567.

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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 96f057725185: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/0

Source: [03_felder_familienabhaengig.yaml, line 569](<../../../../Schema/03_felder_familienabhaengig.yaml#L569>), ending at line 569.

```text
Ausführung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/0 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 527f7b67cb06: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/1

Source: [03_felder_familienabhaengig.yaml, line 570](<../../../../Schema/03_felder_familienabhaengig.yaml#L570>), ending at line 570.

```text
Kennzeichnung Rad/Zentrierring
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/1 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## c28594d79501: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/2

Source: [03_felder_familienabhaengig.yaml, line 571](<../../../../Schema/03_felder_familienabhaengig.yaml#L571>), ending at line 571.

```text
Lochzahl/Lochkreis/Mittenloch-ø
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/2 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 2f160ad8418f: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/3

Source: [03_felder_familienabhaengig.yaml, line 572](<../../../../Schema/03_felder_familienabhaengig.yaml#L572>), ending at line 572.

```text
Einpresstiefe
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/3 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## f31846cbf1da: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/4

Source: [03_felder_familienabhaengig.yaml, line 573](<../../../../Schema/03_felder_familienabhaengig.yaml#L573>), ending at line 573.

```text
Radlast
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/4 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## aac5219ae635: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/5

Source: [03_felder_familienabhaengig.yaml, line 574](<../../../../Schema/03_felder_familienabhaengig.yaml#L574>), ending at line 574.

```text
Abrollumfang
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/5

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/B_handelsbezeichnung/spalten/5 before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## fd9db2fa3703: /ausfuehrungen/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 576](<../../../../Schema/03_felder_familienabhaengig.yaml#L576>), ending at line 576.

```text
Raddaten, Zeilen `Radausführung:` und `Radausführungskennz.:`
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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 7518b32519fd: /ausfuehrungen/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 577](<../../../../Schema/03_felder_familienabhaengig.yaml#L577>), ending at line 577.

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

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 987508c69c46: /ausfuehrungen/je_familie/C_motorleistung/hinweis

Source: [03_felder_familienabhaengig.yaml, line 578](<../../../../Schema/03_felder_familienabhaengig.yaml#L578>), ending at line 578.

```text
keine Tabelle — je Gutachten genau eine Ausführung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [parse_hardware](<../../schema_structured_values.py#L60>), file SHA256 507af8f264c6fa030f5c045b72122c8ba59216f6d5e6d492c754ca44ca4b273d.
- [c_fields](<../../schema_rule_complete_fields.py#L53>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [manufacturing_date](<../../schema_rules_runtime.py#L106>), file SHA256 8f46157911b25ae5b21276d6712b78ddc5eb4b3c7fa5a99b65f0f2b9fd435833.
- [complete_physical_fields](<../../schema_rule_complete_fields.py#L164>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.

**Related tests:** date.no_18th_month, date.year_not_guessed, date.full_year, hardware.unf, hardware.suspect_preserved, hardware.radius, corpus.c_fastener_axes, corpus.steel_technical_rows, corpus.b_combined_rings, corpus.hardware_statements

**Result / reason still open:** Physical technical cells and selected hardware/date fixtures are tested; all variant expansions and application-specific selectors described by this clause are not independently resolved. Rule: /ausfuehrungen/je_familie/C_motorleistung/hinweis

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /ausfuehrungen/je_familie/C_motorleistung/hinweis before declaring full closure.

**SQLite targets:** schema_technical_value, schema_rule_technical_cell, schema_value:source_wheel_variant

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 343e7f7beec3: /pruefungen/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 581](<../../../../Schema/03_felder_familienabhaengig.yaml#L581>), ending at line 581.

```text
Welche Prüfungen durchgeführt wurden und nach welcher Vorschrift.
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 0 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 54bc396b059b: /pruefungen/ziel

Source: [03_felder_familienabhaengig.yaml, line 582](<../../../../Schema/03_felder_familienabhaengig.yaml#L582>), ending at line 582.

```text
noch kein Feld
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 0 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## f212afa663b9: /pruefungen/kunde

Source: [03_felder_familienabhaengig.yaml, line 583](<../../../../Schema/03_felder_familienabhaengig.yaml#L583>), ending at line 583.

```text
nein
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 0 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 0053ea5a2589: /pruefungen/offen

Source: [03_felder_familienabhaengig.yaml, line 584](<../../../../Schema/03_felder_familienabhaengig.yaml#L584>), ending at line 584.

```text
true
```

**Status:** Historical open flag reassessed.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** The source flag describes the old extractor. Current implementation/checks are recorded separately; a historic true flag is neither deleted nor counted as a present defect by itself.

**Required next action:** Use current field/condition findings rather than the historical flag as completion evidence.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 0 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 331c170c7567: /pruefungen/verwendung

Source: [03_felder_familienabhaengig.yaml, line 585](<../../../../Schema/03_felder_familienabhaengig.yaml#L585>), ending at line 587.

```text
Für den Nachweis gegenüber einer Prüforganisation, und als Beleg des Gutachtenstands bei einem Streitfall.

```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 0 | 24 | meist | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 0cd3fce15097: /pruefungen/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 589](<../../../../Schema/03_felder_familienabhaengig.yaml#L589>), ending at line 589.

```text
knapp im Kopfbereich
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 0 | 24 | meist | sample_presence_recorded |

## d2637a9f79a4: /pruefungen/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 589](<../../../../Schema/03_felder_familienabhaengig.yaml#L589>), ending at line 589.

```text
meist
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 0 | 24 | meist | sample_presence_recorded |

## c063c4431458: /pruefungen/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 590](<../../../../Schema/03_felder_familienabhaengig.yaml#L590>), ending at line 590.

```text
eigener Abschnitt `Prüfungen`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## eabbdadbcb16: /pruefungen/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 590](<../../../../Schema/03_felder_familienabhaengig.yaml#L590>), ending at line 590.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## afe3c8bac30c: /pruefungen/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 592](<../../../../Schema/03_felder_familienabhaengig.yaml#L592>), ending at line 592.

```text
Abschnitte `Durchgeführte Prüfungen` und `Fahrwerksfestigkeit`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 78b93b54996e: /pruefungen/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 593](<../../../../Schema/03_felder_familienabhaengig.yaml#L593>), ending at line 593.

```text
immer
```

**Status:** Expected field needs source or mapping review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** The source target is not populated for every expected document. This is an explicit open extraction/field-mapping item, not silently treated as absence.

**Required next action:** Inspect the named typed source target and source literal before closing this occurrence rule.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 6f55f76a4657: /pruefungen/je_familie/C_motorleistung/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 595](<../../../../Schema/03_felder_familienabhaengig.yaml#L595>), ending at line 595.

```text
nennt Merkblatt und Fassung: `VdTÜV Merkblatt 751 Anhang I, Fassung 01.2018`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /pruefungen/je_familie/C_motorleistung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /pruefungen/je_familie/C_motorleistung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_document_section:performed_tests, schema_document_section:chassis_strength_tests, schema_rule_document_metadata:test_standard_statement

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 1 | 2 | immer | required_field_coverage_gap |

## 7260e72983ad: /auftraggeber/bedeutung

Source: [03_felder_familienabhaengig.yaml, line 598](<../../../../Schema/03_felder_familienabhaengig.yaml#L598>), ending at line 598.

```text
Wer das Gutachten beauftragt hat (Radhersteller oder Händler).
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 40eceb993f63: /auftraggeber/ziel

Source: [03_felder_familienabhaengig.yaml, line 599](<../../../../Schema/03_felder_familienabhaengig.yaml#L599>), ending at line 599.

```text
noch kein Feld
```

**Status:** Definition mapped to code and data.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Meaning/target/notation is mapped to actual SQLite fields and code. This is a mapping result, not a claim that every source application is semantically resolved.

**Required next action:** See field observations and linked open source findings for completeness limits.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## f47967506cfd: /auftraggeber/kunde

Source: [03_felder_familienabhaengig.yaml, line 600](<../../../../Schema/03_felder_familienabhaengig.yaml#L600>), ending at line 600.

```text
nein
```

**Status:** Presentation contract outside this extraction review.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Customer-display intent is recorded. This requested phase changes extractor/SQLite; it does not overwrite earlier explicit user requests about the worksheet.

**Required next action:** Reconcile presentation intent against those user requests before any later UI change.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 775e5545b462: /auftraggeber/offen

Source: [03_felder_familienabhaengig.yaml, line 601](<../../../../Schema/03_felder_familienabhaengig.yaml#L601>), ending at line 601.

```text
true
```

**Status:** Historical open flag reassessed.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** The source flag describes the old extractor. Current implementation/checks are recorded separately; a historic true flag is neither deleted nor counted as a present defect by itself.

**Required next action:** Use current field/condition findings rather than the historical flag as completion evidence.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## a0bafb463035: /auftraggeber/je_familie/A_fahrzeugtyp/ort

Source: [03_felder_familienabhaengig.yaml, line 603](<../../../../Schema/03_felder_familienabhaengig.yaml#L603>), ending at line 603.

```text
`Hersteller: ALCAR WHEELS GmbH`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## f9a1ed054bfa: /auftraggeber/je_familie/A_fahrzeugtyp/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 603](<../../../../Schema/03_felder_familienabhaengig.yaml#L603>), ending at line 603.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| A_fahrzeugtyp | 24 | 24 | immer | sample_presence_recorded |

## c9b199618489: /auftraggeber/je_familie/B_handelsbezeichnung/ort

Source: [03_felder_familienabhaengig.yaml, line 605](<../../../../Schema/03_felder_familienabhaengig.yaml#L605>), ending at line 605.

```text
Block `Auftraggeber` mit Anschrift und QM-Nr.
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## d3f86143af0d: /auftraggeber/je_familie/B_handelsbezeichnung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 606](<../../../../Schema/03_felder_familienabhaengig.yaml#L606>), ending at line 606.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 15ca734d6863: /auftraggeber/je_familie/B_handelsbezeichnung/schreibweise/0

Source: [03_felder_familienabhaengig.yaml, line 608](<../../../../Schema/03_felder_familienabhaengig.yaml#L608>), ending at line 608.

```text
mehrzeilig
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /auftraggeber/je_familie/B_handelsbezeichnung/schreibweise/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auftraggeber/je_familie/B_handelsbezeichnung/schreibweise/0 before declaring full closure.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## 1c2d54d97ca1: /auftraggeber/je_familie/B_handelsbezeichnung/schreibweise/1

Source: [03_felder_familienabhaengig.yaml, line 609](<../../../../Schema/03_felder_familienabhaengig.yaml#L609>), ending at line 609.

```text
mit `QM-Nr.: 20110008817`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Explicit native labels and names are indexed; a full independently annotated expected-value set for every metadata spelling in this clause is not available. Rule: /auftraggeber/je_familie/B_handelsbezeichnung/schreibweise/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /auftraggeber/je_familie/B_handelsbezeichnung/schreibweise/1 before declaring full closure.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| B_handelsbezeichnung | 4 | 4 | immer | sample_presence_recorded |

## a84745ac402f: /auftraggeber/je_familie/C_motorleistung/ort

Source: [03_felder_familienabhaengig.yaml, line 610](<../../../../Schema/03_felder_familienabhaengig.yaml#L610>), ending at line 610.

```text
`Auftraggeber : AD Vimotion GmbH`
```

**Status:** Source-location contract checked within this corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Physical cell/source-role checks establish the recorded location and namespace on the frozen corpus. Named examples outside that corpus are not claimed visually rechecked.

**Required next action:** Re-test a new source layout before admitting it.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |

## 46f287fa9b4f: /auftraggeber/je_familie/C_motorleistung/vorkommen

Source: [03_felder_familienabhaengig.yaml, line 610](<../../../../Schema/03_felder_familienabhaengig.yaml#L610>), ending at line 610.

```text
immer
```

**Status:** Field occurrence measured in the frozen corpus.

**Implementation references:**

- [metadata](<../../schema_rule_complete_fields.py#L25>), file SHA256 a762e2196822bbfe783d0d58666f32237695d924a3db8f1861d6488e141a7be3.
- [report_sections](<../../schema_document_sections.py#L19>), file SHA256 55bb33376d56bd02a302fab8c162a362eee46a8bd2aead4e1ebfb8c3a8f3e9ac.

**Related tests:** corpus.typed_document_metadata, corpus.kba_en_dash

**Result / reason still open:** Expected family occurrence is retained and the 54-document sample is counted separately; rare policies remain explicit and source counterexamples are not erased.

**Required next action:** Do not extrapolate this sample to the full historical inventory.

**SQLite targets:** schema_document_section:commissioning_party, schema_document_section:manufacturer_label, schema_rule_document_metadata:commissioning_party, schema_rule_document_metadata:wheel_manufacturer_label

| Family | Present in | Documents | Schema expectation | Measurement |
|---|---:|---:|---|---|
| C_motorleistung | 2 | 2 | immer | sample_presence_recorded |
