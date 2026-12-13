# Item-by-item audit: 05_abstand_und_versatz.yaml

German source quotations are retained verbatim. Related tests are evidence for their stated scope, not automatic proof of every sentence in a clause.

## 803dbaf83b30: /@comment/1

Source: [05_abstand_und_versatz.yaml, line 1](<../../../../Schema/05_abstand_und_versatz.yaml#L1>), ending at line 11.

```text
=====================================================================
Teil 5 von 5: ABSTAND UND VERSATZ

Dieser Teil gehört zu KEINER Angabe und zu ALLEN. Er beschreibt
nicht, WAS im Gutachten steht, sondern was die Textschicht aus dem
Gedruckten macht — und was sie dabei verliert.

Jede Angabe in Teil 2 und 3 wird aus einer Textzeile geholt, und
jede dieser Zeilen ist durch dieselbe Enge gegangen. Wer eine Angabe
liest, ohne diesen Teil gelesen zu haben, liest sie auf Verdacht.
=====================================================================
```

**Status:** Comment contract retained.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## e7f5e55039e0: /grundsatz/was_pdftotext_liefert

Source: [05_abstand_und_versatz.yaml, line 14](<../../../../Schema/05_abstand_und_versatz.yaml#L14>), ending at line 16.

```text
`pdftotext -layout` legt Zeichen auf Spalten eines Rasters. Es liefert Buchstaben an Positionen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /grundsatz/was_pdftotext_liefert

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /grundsatz/was_pdftotext_liefert before declaring full closure.

**SQLite targets:** No direct data-field target.

## c986509933e0: /grundsatz/was_es_nicht_liefert

Source: [05_abstand_und_versatz.yaml, line 17](<../../../../Schema/05_abstand_und_versatz.yaml#L17>), ending at line 20.

```text
Die LINIEN des Gedruckten. Rahmen, Zellgrenzen und Spaltenstriche sind im Text nicht vorhanden — an ihrer Stelle steht Leerraum, und derselbe Leerraum entsteht auch INNERHALB einer Zelle.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /grundsatz/was_es_nicht_liefert

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /grundsatz/was_es_nicht_liefert before declaring full closure.

**SQLite targets:** No direct data-field target.

## e485b498b9b6: /grundsatz/folge

Source: [05_abstand_und_versatz.yaml, line 21](<../../../../Schema/05_abstand_und_versatz.yaml#L21>), ending at line 25.

```text
Ein Leerraum ist zweideutig, und zwar jedes Mal. Der Leser muss sich entscheiden, und jede Entscheidung ist eine BEHAUPTUNG über das Blatt — keine Ablesung. Welche Lesart stimmt, sagt allein das Seitenbild.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /grundsatz/folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /grundsatz/folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## 78b33042e952: /grundsatz/regel

Source: [05_abstand_und_versatz.yaml, line 26](<../../../../Schema/05_abstand_und_versatz.yaml#L26>), ending at line 32.

```text
Jede Regel, die an Leerraum hängt, gehört hier beschrieben, im Leser als SCHALTER geführt (`db/fahrzeugtabelle.py`, `ZWEIFELSSCHALTER`) und von `werkzeug/zweifel.py` gemessen. Was nicht als Schalter geführt wird, lässt sich später nicht mehr befragen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /grundsatz/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /grundsatz/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4c50c340d5a7: /@comment/33

Source: [05_abstand_und_versatz.yaml, line 33](<../../../../Schema/05_abstand_und_versatz.yaml#L33>), ending at line 35.

```text
---------------------------------------------------------------------
A. ABSTAND — wie viel Leerraum eine Grenze ist
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 3b9a480c4664: /abstand/frage

Source: [05_abstand_und_versatz.yaml, line 38](<../../../../Schema/05_abstand_und_versatz.yaml#L38>), ending at line 38.

```text
Ab wie vielen Leerzeichen beginnt eine neue Spalte?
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

## 180bd78a1f37: /abstand/antwort

Source: [05_abstand_und_versatz.yaml, line 39](<../../../../Schema/05_abstand_und_versatz.yaml#L39>), ending at line 41.

```text
Es gibt keine feste Zahl. Derselbe Spaltenstrich erscheint je nach Satzspiegel mit einem, zwei oder zehn Leerzeichen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/antwort

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/antwort before declaring full closure.

**SQLite targets:** No direct data-field target.

## db56d247ffb2: /abstand/gemessene_faelle/0/fall

Source: [05_abstand_und_versatz.yaml, line 43](<../../../../Schema/05_abstand_und_versatz.yaml#L43>), ending at line 43.

```text
`Vorderachse  Hinterachse` in der Mischbereifungstabelle
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/0/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/0/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## f82408b7d509: /abstand/gemessene_faelle/0/muster_war

Source: [05_abstand_und_versatz.yaml, line 44](<../../../../Schema/05_abstand_und_versatz.yaml#L44>), ending at line 44.

```text
`Vorderachse\s{2,}Hinterachse`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/0/muster_war

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/0/muster_war before declaring full closure.

**SQLite targets:** No direct data-field target.

## 783a91ef5a85: /abstand/gemessene_faelle/0/meldete

Source: [05_abstand_und_versatz.yaml, line 45](<../../../../Schema/05_abstand_und_versatz.yaml#L45>), ending at line 45.

```text
24 Gutachten ohne diese Kopfzeile
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/0/meldete

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/0/meldete before declaring full closure.

**SQLite targets:** No direct data-field target.

## be62bad5f739: /abstand/gemessene_faelle/0/am_blatt

Source: [05_abstand_und_versatz.yaml, line 46](<../../../../Schema/05_abstand_und_versatz.yaml#L46>), ending at line 48.

```text
55-040924, Seite 21 — die Kopfzeile steht dort. In der Textschicht dieser 24 trennt sie EIN Leerzeichen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/0/am_blatt

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/0/am_blatt before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7f4d31ec5116: /abstand/gemessene_faelle/0/wahrheit

Source: [05_abstand_und_versatz.yaml, line 49](<../../../../Schema/05_abstand_und_versatz.yaml#L49>), ending at line 49.

```text
0 Gutachten ohne Kopfzeile. Die Variante gibt es nicht.
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/0/wahrheit

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/0/wahrheit before declaring full closure.

**SQLite targets:** No direct data-field target.

## 55c77c6148cd: /abstand/gemessene_faelle/0/lehre

Source: [05_abstand_und_versatz.yaml, line 50](<../../../../Schema/05_abstand_und_versatz.yaml#L50>), ending at line 52.

```text
Ein zu enges Abstandsmuster ERFINDET eine Dokumentenvariante. Sie wäre beinahe ins Schema gekommen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/0/lehre

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/0/lehre before declaring full closure.

**SQLite targets:** No direct data-field target.

## 684b30c1a9a7: /abstand/gemessene_faelle/1/fall

Source: [05_abstand_und_versatz.yaml, line 53](<../../../../Schema/05_abstand_und_versatz.yaml#L53>), ending at line 53.

```text
`Auflagen zu ReifenAuflagen` — zwei Spaltennamen ohne Abstand
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/1/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/1/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## dc356d2a6880: /abstand/gemessene_faelle/1/meldete

Source: [05_abstand_und_versatz.yaml, line 54](<../../../../Schema/05_abstand_und_versatz.yaml#L54>), ending at line 54.

```text
die letzte Spaltenkante ist aus dem Kopf nicht ablesbar
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/1/meldete

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/1/meldete before declaring full closure.

**SQLite targets:** No direct data-field target.

## 064092a3b7a0: /abstand/gemessene_faelle/1/betrifft

Source: [05_abstand_und_versatz.yaml, line 55](<../../../../Schema/05_abstand_und_versatz.yaml#L55>), ending at line 55.

```text
8 Gutachten der Familie A
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/1/betrifft

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/1/betrifft before declaring full closure.

**SQLite targets:** No direct data-field target.

## 632985b03810: /abstand/gemessene_faelle/1/umgang

Source: [05_abstand_und_versatz.yaml, line 56](<../../../../Schema/05_abstand_und_versatz.yaml#L56>), ending at line 57.

```text
Die Kante wird aus den DATEN genommen, nicht aus dem Kopf.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/1/umgang

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/1/umgang before declaring full closure.

**SQLite targets:** No direct data-field target.

## 099f869c7b31: /abstand/gemessene_faelle/2/fall

Source: [05_abstand_und_versatz.yaml, line 58](<../../../../Schema/05_abstand_und_versatz.yaml#L58>), ending at line 58.

```text
Lastindex gegen Auflagenschlüssel
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/2/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/2/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7d845fa291f0: /abstand/gemessene_faelle/2/beschreibung

Source: [05_abstand_und_versatz.yaml, line 59](<../../../../Schema/05_abstand_und_versatz.yaml#L59>), ending at line 61.

```text
`215/50R17 91` und zwei Spalten weiter `11A; 247; 684` — beide zwei- bis dreistellig, beide hinter der Reifengrösse.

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

## b951a91afe5c: /abstand/gemessene_faelle/2/umgang

Source: [05_abstand_und_versatz.yaml, line 62](<../../../../Schema/05_abstand_und_versatz.yaml#L62>), ending at line 64.

```text
ZWEI Schranken: höchstens zwei Leerzeichen Abstand UND Wert zwischen 50 und 130. Eine allein genügt nicht.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/gemessene_faelle/2/umgang

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/gemessene_faelle/2/umgang before declaring full closure.

**SQLite targets:** No direct data-field target.

## 81313534877d: /abstand/regel_fuer_neue_muster

Source: [05_abstand_und_versatz.yaml, line 65](<../../../../Schema/05_abstand_und_versatz.yaml#L65>), ending at line 70.

```text
Ein Abstandsmuster wird nie enger geschrieben als nötig, und sein Ergebnis gilt erst, wenn EIN Seitenbild es bestätigt hat. Eine Zahl, die aus einem selbstgeschriebenen Muster kommt, ist eine Aussage über das Muster.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /abstand/regel_fuer_neue_muster

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /abstand/regel_fuer_neue_muster before declaring full closure.

**SQLite targets:** No direct data-field target.

## 48319855758f: /@comment/71

Source: [05_abstand_und_versatz.yaml, line 71](<../../../../Schema/05_abstand_und_versatz.yaml#L71>), ending at line 73.

```text
---------------------------------------------------------------------
B. VERSATZ — Werte stehen nicht an ihrer Überschrift
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## df4a88730980: /versatz/frage

Source: [05_abstand_und_versatz.yaml, line 76](<../../../../Schema/05_abstand_und_versatz.yaml#L76>), ending at line 76.

```text
Steht ein Wert in der Spalte seines Spaltennamens?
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

## ea334bbd644f: /versatz/antwort

Source: [05_abstand_und_versatz.yaml, line 77](<../../../../Schema/05_abstand_und_versatz.yaml#L77>), ending at line 81.

```text
Nein. Werte sind in ihrer Zelle rechtsbündig, zentriert oder eingerückt gesetzt; `81-110` beginnt zwei Zeichen links von `kW-Bereich`. Gemessen über den Vorrat: bis zu ACHT Zeichen Abweichung in beide Richtungen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/antwort

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/antwort before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0680f9424294: /versatz/folge

Source: [05_abstand_und_versatz.yaml, line 82](<../../../../Schema/05_abstand_und_versatz.yaml#L82>), ending at line 84.

```text
Jedes Spaltenfenster muss breiter sein als die Spalte — und ragt damit in die Nachbarn.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## 03b7dbafeac2: /versatz/gemessene_faelle/0/fall

Source: [05_abstand_und_versatz.yaml, line 86](<../../../../Schema/05_abstand_und_versatz.yaml#L86>), ending at line 86.

```text
`GA` wurde `GA                    8`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/0/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/0/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7f9588c075a3: /versatz/gemessene_faelle/0/ursache

Source: [05_abstand_und_versatz.yaml, line 87](<../../../../Schema/05_abstand_und_versatz.yaml#L87>), ending at line 87.

```text
das Identitätsfenster nahm den Anfang der kW-Zelle mit
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/0/ursache

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/0/ursache before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7a3341fcad91: /versatz/gemessene_faelle/0/beleg

Source: [05_abstand_und_versatz.yaml, line 88](<../../../../Schema/05_abstand_und_versatz.yaml#L88>), ending at line 88.

```text
55037924-1N-6-3-001
```

**Status:** Historical reference or example.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 1715b88df8dd: /versatz/gemessene_faelle/1/fall

Source: [05_abstand_und_versatz.yaml, line 89](<../../../../Schema/05_abstand_und_versatz.yaml#L89>), ending at line 89.

```text
`245G AMG` wurde `245G AMG e1`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/1/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/1/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## 5abd19886e90: /versatz/gemessene_faelle/1/ursache

Source: [05_abstand_und_versatz.yaml, line 90](<../../../../Schema/05_abstand_und_versatz.yaml#L90>), ending at line 90.

```text
das Identitätsfenster nahm den Anfang der Genehmigung mit
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/1/ursache

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/1/ursache before declaring full closure.

**SQLite targets:** No direct data-field target.

## 318050ffb8dd: /versatz/gemessene_faelle/2/fall

Source: [05_abstand_und_versatz.yaml, line 91](<../../../../Schema/05_abstand_und_versatz.yaml#L91>), ending at line 91.

```text
`32` verschwand hinter `2*..`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/2/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/2/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## 16240cac42e3: /versatz/gemessene_faelle/2/ursache

Source: [05_abstand_und_versatz.yaml, line 92](<../../../../Schema/05_abstand_und_versatz.yaml#L92>), ending at line 94.

```text
das kW-Fenster enthielt den Rest der Genehmigungsnummer, und die Erkennung eines einzelnen Wertes verlangt ein leeres Umfeld

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/2/ursache

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/2/ursache before declaring full closure.

**SQLite targets:** No direct data-field target.

## ce5ca4d9738a: /versatz/gemessene_faelle/2/beleg

Source: [05_abstand_und_versatz.yaml, line 95](<../../../../Schema/05_abstand_und_versatz.yaml#L95>), ending at line 95.

```text
366-0028-16, NEXO
```

**Status:** Historical reference or example.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 59ea4c493941: /versatz/gemessene_faelle/3/fall

Source: [05_abstand_und_versatz.yaml, line 96](<../../../../Schema/05_abstand_und_versatz.yaml#L96>), ending at line 96.

```text
`46` aus `2007/46` wurde eine Leistung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/3/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/3/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## f25ca61c2d17: /versatz/gemessene_faelle/3/umgang

Source: [05_abstand_und_versatz.yaml, line 97](<../../../../Schema/05_abstand_und_versatz.yaml#L97>), ending at line 97.

```text
`RE_GEN_REST` wirft weg, was Stern oder Schrägstrich trägt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/3/umgang

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/3/umgang before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3d7ec507d46d: /versatz/gemessene_faelle/4/fall

Source: [05_abstand_und_versatz.yaml, line 98](<../../../../Schema/05_abstand_und_versatz.yaml#L98>), ending at line 98.

```text
`247` aus der Auflagenspalte wurde eine Leistung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/4/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/4/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## a4f2f2157a39: /versatz/gemessene_faelle/4/ursache

Source: [05_abstand_und_versatz.yaml, line 99](<../../../../Schema/05_abstand_und_versatz.yaml#L99>), ending at line 101.

```text
ohne Reifen auf der Zeile reichte das kW-Fenster bis ans Zeilenende

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/4/ursache

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/4/ursache before declaring full closure.

**SQLite targets:** No direct data-field target.

## cff560f64ffd: /versatz/gemessene_faelle/4/umgang

Source: [05_abstand_und_versatz.yaml, line 102](<../../../../Schema/05_abstand_und_versatz.yaml#L102>), ending at line 102.

```text
das Fenster endet bei `Reifenspalte + 6`
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /versatz/gemessene_faelle/4/umgang

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /versatz/gemessene_faelle/4/umgang before declaring full closure.

**SQLite targets:** No direct data-field target.

## bc352761a03a: /versatz/gemessene_faelle/4/beleg

Source: [05_abstand_und_versatz.yaml, line 103](<../../../../Schema/05_abstand_und_versatz.yaml#L103>), ending at line 103.

```text
366-0028-16, MITSUBISHI ASX
```

**Status:** Historical reference or example.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 1ad4a53c37fc: /@comment/105

Source: [05_abstand_und_versatz.yaml, line 105](<../../../../Schema/05_abstand_und_versatz.yaml#L105>), ending at line 107.

```text
---------------------------------------------------------------------
C. DER SCHNITT — ein Fenster, das ein Wort zerteilt
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 1f1b6bceca7f: /schnitt/grundsatz

Source: [05_abstand_und_versatz.yaml, line 110](<../../../../Schema/05_abstand_und_versatz.yaml#L110>), ending at line 112.

```text
Ein Fenster, das ein Wort zerschneidet, liest das Wort des NACHBARN. Lieber keine Angabe als eine halbe.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/grundsatz

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/grundsatz before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3765d80f15a2: /schnitt/gemessene_faelle/0/fall

Source: [05_abstand_und_versatz.yaml, line 114](<../../../../Schema/05_abstand_und_versatz.yaml#L114>), ending at line 114.

```text
`101W` wurde `10` kW
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/gemessene_faelle/0/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/gemessene_faelle/0/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## da95b795ba66: /schnitt/gemessene_faelle/0/wie

Source: [05_abstand_und_versatz.yaml, line 115](<../../../../Schema/05_abstand_und_versatz.yaml#L115>), ending at line 118.

```text
Der Lastindex bricht auf die nächste Zeile um; diese Zeile trägt keine Reifengrösse, das kW-Fenster endet daher bei `Reifenspalte + 6` — und das liegt zwischen `10` und `1W`.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/gemessene_faelle/0/wie

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/gemessene_faelle/0/wie before declaring full closure.

**SQLite targets:** No direct data-field target.

## 290b6d560536: /schnitt/gemessene_faelle/0/zweite_folge

Source: [05_abstand_und_versatz.yaml, line 119](<../../../../Schema/05_abstand_und_versatz.yaml#L119>), ending at line 121.

```text
Eine neue kW-Angabe eröffnet eine neue Zelle. Die Zelle zerfiel zusätzlich in zwei.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/gemessene_faelle/0/zweite_folge

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/gemessene_faelle/0/zweite_folge before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0a4c4060653f: /schnitt/gemessene_faelle/0/betraf

Source: [05_abstand_und_versatz.yaml, line 122](<../../../../Schema/05_abstand_und_versatz.yaml#L122>), ending at line 122.

```text
10 Dokumente
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/gemessene_faelle/0/betraf

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/gemessene_faelle/0/betraf before declaring full closure.

**SQLite targets:** No direct data-field target.

## 9e97ffb31327: /schnitt/gemessene_faelle/0/beleg

Source: [05_abstand_und_versatz.yaml, line 123](<../../../../Schema/05_abstand_und_versatz.yaml#L123>), ending at line 123.

```text
366-0062-14-WIRD-TG-N5-1
```

**Status:** Historical reference or example.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## a704cfb14ee3: /schnitt/gemessene_faelle/1/fall

Source: [05_abstand_und_versatz.yaml, line 124](<../../../../Schema/05_abstand_und_versatz.yaml#L124>), ending at line 124.

```text
`03-` wurde die Untergrenze einer Spanne 3 bis 85 kW
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/gemessene_faelle/1/fall

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/gemessene_faelle/1/fall before declaring full closure.

**SQLite targets:** No direct data-field target.

## b75527f1e29e: /schnitt/gemessene_faelle/1/wie

Source: [05_abstand_und_versatz.yaml, line 125](<../../../../Schema/05_abstand_und_versatz.yaml#L125>), ending at line 128.

```text
Die acht Zeichen nach links holten das Ende von `e24*2007/46*0022*03-` herein. `RE_GEN_REST` greift nicht: es sucht Stern oder Schrägstrich, der Schnitt liegt hinter beiden.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/gemessene_faelle/1/wie

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/gemessene_faelle/1/wie before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0d04b2b80b69: /schnitt/gemessene_faelle/1/betraf

Source: [05_abstand_und_versatz.yaml, line 129](<../../../../Schema/05_abstand_und_versatz.yaml#L129>), ending at line 129.

```text
1 Dokument
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/gemessene_faelle/1/betraf

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/gemessene_faelle/1/betraf before declaring full closure.

**SQLite targets:** No direct data-field target.

## 58152200e112: /schnitt/gemessene_faelle/1/beleg

Source: [05_abstand_und_versatz.yaml, line 130](<../../../../Schema/05_abstand_und_versatz.yaml#L130>), ending at line 130.

```text
55056224-1N-19-3-001
```

**Status:** Historical reference or example.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## e592a987c777: /schnitt/umgang

Source: [05_abstand_und_versatz.yaml, line 131](<../../../../Schema/05_abstand_und_versatz.yaml#L131>), ending at line 134.

```text
Das Fenster wird an beiden Enden aus dem Wort herausgeschoben: beginnt es zwischen zwei Nicht-Leerzeichen, rückt der Anfang nach rechts; endet es dort, rückt das Ende nach links.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/umgang

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/umgang before declaring full closure.

**SQLite targets:** No direct data-field target.

## bc63a12b7509: /schnitt/schalter

Source: [05_abstand_und_versatz.yaml, line 135](<../../../../Schema/05_abstand_und_versatz.yaml#L135>), ending at line 135.

```text
FENSTER_SCHNEIDET
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/schalter

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/schalter before declaring full closure.

**SQLite targets:** No direct data-field target.

## bc6395a5b315: /schnitt/gefunden_durch

Source: [05_abstand_und_versatz.yaml, line 136](<../../../../Schema/05_abstand_und_versatz.yaml#L136>), ending at line 140.

```text
Keine Vergleichsmessung. Der Vergleich stellt Quelle und Bestand gegenüber — und hier lasen BEIDE SEITEN dieselbe Stelle gleich falsch. Gefunden hat es die Plausibilitätsprobe der Abnahme: 10 kW fährt kein Serienwagen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /schnitt/gefunden_durch

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /schnitt/gefunden_durch before declaring full closure.

**SQLite targets:** No direct data-field target.

## 3399acb0cc75: /schnitt/wirkung

Source: [05_abstand_und_versatz.yaml, line 141](<../../../../Schema/05_abstand_und_versatz.yaml#L141>), ending at line 144.

```text
deckungsgleiche Paare 92,3 % -> 93,3 %, Familie Lambsheim 91,1 % -> 96,0 %, erfundene Paare in `kw_pruefen` 35 -> 11.

```

**Status:** Historical reference or example.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## 013c2000d264: /@comment/145

Source: [05_abstand_und_versatz.yaml, line 145](<../../../../Schema/05_abstand_und_versatz.yaml#L145>), ending at line 147.

```text
---------------------------------------------------------------------
D. DIE LÜCKE — Weissraum in der Zelle oder Zellgrenze?
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## c5767cab9cd9: /luecke/frage

Source: [05_abstand_und_versatz.yaml, line 150](<../../../../Schema/05_abstand_und_versatz.yaml#L150>), ending at line 152.

```text
Eine leere Identitätszelle zwischen zwei gefüllten: Grenze oder Weissraum?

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

## 885b925bf4b1: /luecke/am_blatt_entschieden/beleg

Source: [05_abstand_und_versatz.yaml, line 154](<../../../../Schema/05_abstand_und_versatz.yaml#L154>), ending at line 154.

```text
13-TAAP-1843, Seite 6 (dazu 09-TAAP-2257 S. 6, 14-TARR-0275 S. 7)
```

**Status:** Historical reference or example.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Historical census, example or learned template preserved byte-for-byte. It is not treated as a target count or as independent truth for the 54-document corpus.

**Required next action:** No extraction correction follows from a historical number alone.

**SQLite targets:** No direct data-field target.

## f880f052debe: /luecke/am_blatt_entschieden/was_dort_steht

Source: [05_abstand_und_versatz.yaml, line 155](<../../../../Schema/05_abstand_und_versatz.yaml#L155>), ending at line 161.

```text
NISSAN                 243   235/30R20
                             245/30R20
370Z                         305/25R20
Z34

e13*2001/116*1006*..

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /luecke/am_blatt_entschieden/was_dort_steht

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /luecke/am_blatt_entschieden/was_dort_steht before declaring full closure.

**SQLite targets:** No direct data-field target.

## cf28f9a48a34: /luecke/am_blatt_entschieden/deutung

Source: [05_abstand_und_versatz.yaml, line 162](<../../../../Schema/05_abstand_und_versatz.yaml#L162>), ending at line 166.

```text
EINE Identitätszelle, EINE kW-Zelle, DREI Reifenzeilen. Die Leerzeilen stehen INNERHALB der Zelle und trennen dort Handelsbezeichnung, Fahrzeug-Typ und ABE-Nummer — genau wie der dreistöckige Spaltenkopf es ansagt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /luecke/am_blatt_entschieden/deutung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /luecke/am_blatt_entschieden/deutung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2db10688ab61: /luecke/falsche_lesart_kostete

Source: [05_abstand_und_versatz.yaml, line 167](<../../../../Schema/05_abstand_und_versatz.yaml#L167>), ending at line 170.

```text
Der Typ wurde als leer gelesen, und die Reifen auf Höhe des Handelsnamens entstanden zu keiner Zeile. 5 Verluste in 3 Gutachten, gefunden von `abnahme.py`, Prüfung Tabellenrest.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /luecke/falsche_lesart_kostete

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /luecke/falsche_lesart_kostete before declaring full closure.

**SQLite targets:** No direct data-field target.

## 35dff53b2cd4: /luecke/schalter

Source: [05_abstand_und_versatz.yaml, line 171](<../../../../Schema/05_abstand_und_versatz.yaml#L171>), ending at line 171.

```text
LUECKE_TRENNT
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /luecke/schalter

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /luecke/schalter before declaring full closure.

**SQLite targets:** No direct data-field target.

## 48fa1460dd90: /luecke/preis_der_berichtigung

Source: [05_abstand_und_versatz.yaml, line 172](<../../../../Schema/05_abstand_und_versatz.yaml#L172>), ending at line 178.

```text
Gegen den Bestand gemessen kostete die Umstellung 3 Paare (Lambsheim 96,0 % -> 95,6 % deckungsgleich), brachte aber gleichzeitig weniger erfundene Paare (`kw_pruefen` 35 -> 11) und schloss den Tabellenrest auf 0. Die drei Paare sind NICHT erklärt und stehen auf der Liste zum Nachsehen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /luecke/preis_der_berichtigung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /luecke/preis_der_berichtigung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2db74ff2045a: /@comment/179

Source: [05_abstand_und_versatz.yaml, line 179](<../../../../Schema/05_abstand_und_versatz.yaml#L179>), ending at line 181.

```text
---------------------------------------------------------------------
E. DIE LISTE ZUM NACHSEHEN
---------------------------------------------------------------------
```

**Status:** Comment contract retained.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Full comment instructions are retained with source lines. Related executable checks are linked; this block is not declared wholly implemented merely because the YAML parsed.

**Required next action:** Use the explicit conflicts/open clauses below when this comment contains a normative exception.

**SQLite targets:** No direct data-field target.

## 2ddefb48d35d: /nachsehen/werkzeug

Source: [05_abstand_und_versatz.yaml, line 184](<../../../../Schema/05_abstand_und_versatz.yaml#L184>), ending at line 184.

```text
werkzeug/zweifel.py
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /nachsehen/werkzeug

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nachsehen/werkzeug before declaring full closure.

**SQLite targets:** No direct data-field target.

## 89de27c09b4b: /nachsehen/verfahren

Source: [05_abstand_und_versatz.yaml, line 185](<../../../../Schema/05_abstand_und_versatz.yaml#L185>), ending at line 191.

```text
Die Mehrdeutigkeit zu ZÄHLEN hilft nicht: leere Zellen stehen in 381 Dokumenten, am Fensterrand geschnittene Wörter in 1.097. Eine Liste mit 1.097 Einträgen ist keine Liste. Darum wird VERGLICHEN: der Vorrat wird einmal je Lesart gelesen, gemeldet wird nur, wo die beiden auseinandergehen. Nur dort hat die Mehrdeutigkeit eine Folge.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /nachsehen/verfahren

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nachsehen/verfahren before declaring full closure.

**SQLite targets:** No direct data-field target.

## 2df30cd57eb8: /nachsehen/ergebnis/LUECKE_TRENNT

Source: [05_abstand_und_versatz.yaml, line 193](<../../../../Schema/05_abstand_und_versatz.yaml#L193>), ending at line 193.

```text
77 Dokumente lesen sich verschieden
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /nachsehen/ergebnis/LUECKE_TRENNT

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nachsehen/ergebnis/LUECKE_TRENNT before declaring full closure.

**SQLite targets:** No direct data-field target.

## e0bac64be40c: /nachsehen/ergebnis/FENSTER_SCHNEIDET

Source: [05_abstand_und_versatz.yaml, line 194](<../../../../Schema/05_abstand_und_versatz.yaml#L194>), ending at line 194.

```text
157 Dokumente lesen sich verschieden
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /nachsehen/ergebnis/FENSTER_SCHNEIDET

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nachsehen/ergebnis/FENSTER_SCHNEIDET before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6b32742f7829: /nachsehen/ergebnis/zusammen

Source: [05_abstand_und_versatz.yaml, line 195](<../../../../Schema/05_abstand_und_versatz.yaml#L195>), ending at line 195.

```text
171 Dokumente, 15,1 % des Vorrats
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /nachsehen/ergebnis/zusammen

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nachsehen/ergebnis/zusammen before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6f0f49d49c9f: /nachsehen/ausgabe

Source: [05_abstand_und_versatz.yaml, line 196](<../../../../Schema/05_abstand_und_versatz.yaml#L196>), ending at line 200.

```text
`nachsehen.tsv` — Datei, Frage, SEITENZAHLEN, wie viele Paare weg/neu/anders, ein Beispiel und der Satz, was am Blatt zu prüfen ist. Sie entsteht bei jedem Lauf neu und gehört NICHT ins Archiv (FALLSTRICKE 4.6).

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /nachsehen/ausgabe

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nachsehen/ausgabe before declaring full closure.

**SQLite targets:** No direct data-field target.

## 96624bb56833: /nachsehen/pflicht

Source: [05_abstand_und_versatz.yaml, line 201](<../../../../Schema/05_abstand_und_versatz.yaml#L201>), ending at line 204.

```text
Eine Angabe aus einem Dokument dieser Liste wird ausgeliefert, aber sie ist nicht nachgeprüft. Wer die Liste führt und nicht abarbeitet, hat die Unsicherheit nur umbenannt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /nachsehen/pflicht

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /nachsehen/pflicht before declaring full closure.

**SQLite targets:** No direct data-field target.
