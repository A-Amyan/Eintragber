# Item-by-item audit: 06_raster.yaml

German source quotations are retained verbatim. Related tests are evidence for their stated scope, not automatic proof of every sentence in a clause.

## 85bd055de67e: /@comment/1

Source: [06_raster.yaml, line 1](<../../../../Schema/06_raster.yaml#L1>), ending at line 17.

```text
=====================================================================
Teil 6 von 6: DAS GEZEICHNETE RASTER

Die Teile 1 bis 5 beschreiben, was im Gutachten STEHT, und sie
mussten dabei eine Schwäche hinnehmen: `pdftotext -layout` liefert
Buchstaben an Spalten, aber nicht die LINIEN des Gedruckten. Zwischen
„Zellgrenze" und „Weissraum in der Zelle" steht im Text dasselbe —
nichts. Daran hängen 171 Dokumente auf der Zweifelsliste und zwei
Schalter im Leser (Teil 5).

Gemessen am 28.10.2026: die Linien SIND im PDF. Nicht als `lines`,
sondern als sehr flache bzw. sehr schmale `rects`. Damit wird eine
Zelle nicht mehr geraten, sondern von vier Strichen begrenzt.

Dieser Teil beschreibt deshalb nicht den TEXT, sondern die GEOMETRIE
— und er ersetzt Teil 5 nicht, sondern beantwortet dessen Fragen.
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

## 50d76f596b95: /zensus/frage

Source: [06_raster.yaml, line 20](<../../../../Schema/06_raster.yaml#L20>), ending at line 20.

```text
Hat jede Seite mit einem Tabellenkopf ein gezeichnetes Raster?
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

## f00c01ba5655: /zensus/werkzeug

Source: [06_raster.yaml, line 21](<../../../../Schema/06_raster.yaml#L21>), ending at line 21.

```text
Extractor/abdeckung.py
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

## 31b4e3fbe2c3: /zensus/gemessen_am

Source: [06_raster.yaml, line 22](<../../../../Schema/06_raster.yaml#L22>), ending at line 22.

```text
2026-10-29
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

## e388d4ec3feb: /zensus/vorrat

Source: [06_raster.yaml, line 23](<../../../../Schema/06_raster.yaml#L23>), ending at line 23.

```text
1130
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

## c84a02b83c2e: /zensus/seiten_mit_tabellenkopf

Source: [06_raster.yaml, line 24](<../../../../Schema/06_raster.yaml#L24>), ending at line 24.

```text
7273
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

## b78b7af22c12: /zensus/davon_mit_raster

Source: [06_raster.yaml, line 25](<../../../../Schema/06_raster.yaml#L25>), ending at line 25.

```text
7273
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

## ea9f5ef7cd99: /zensus/anteil

Source: [06_raster.yaml, line 26](<../../../../Schema/06_raster.yaml#L26>), ending at line 26.

```text
100.00 %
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

## 9682b4460ac4: /zensus/ohne_raster

Source: [06_raster.yaml, line 27](<../../../../Schema/06_raster.yaml#L27>), ending at line 27.

```text
0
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

## accb6b37f0f5: /@inline_comment/28

Source: [06_raster.yaml, line 28](<../../../../Schema/06_raster.yaml#L28>), ending at line 28.

```text
die allgemeinen Teile — richtig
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

## 7b9fd862487f: /zensus/dokumente_ohne_kopfseite

Source: [06_raster.yaml, line 28](<../../../../Schema/06_raster.yaml#L28>), ending at line 28.

```text
26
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

## 332b99677603: /zensus/je_familie/A_fahrzeugtyp/dokumente

Source: [06_raster.yaml, line 30](<../../../../Schema/06_raster.yaml#L30>), ending at line 30.

```text
887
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

## f7cd1b508971: /zensus/je_familie/A_fahrzeugtyp/kopfseiten

Source: [06_raster.yaml, line 30](<../../../../Schema/06_raster.yaml#L30>), ending at line 30.

```text
5883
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

## 62afb3d9461b: /zensus/je_familie/A_fahrzeugtyp/ohne_raster

Source: [06_raster.yaml, line 30](<../../../../Schema/06_raster.yaml#L30>), ending at line 30.

```text
0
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

## 618dc57bed32: /zensus/je_familie/B_handelsbezeichnung/dokumente

Source: [06_raster.yaml, line 31](<../../../../Schema/06_raster.yaml#L31>), ending at line 31.

```text
206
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

## b110d364efd3: /zensus/je_familie/B_handelsbezeichnung/kopfseiten

Source: [06_raster.yaml, line 31](<../../../../Schema/06_raster.yaml#L31>), ending at line 31.

```text
1227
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

## fe0ebd8f46a3: /zensus/je_familie/B_handelsbezeichnung/ohne_raster

Source: [06_raster.yaml, line 31](<../../../../Schema/06_raster.yaml#L31>), ending at line 31.

```text
0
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

## bbf45a1ab224: /zensus/je_familie/C_motorleistung/dokumente

Source: [06_raster.yaml, line 32](<../../../../Schema/06_raster.yaml#L32>), ending at line 32.

```text
11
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

## f6f864743bdf: /zensus/je_familie/C_motorleistung/kopfseiten

Source: [06_raster.yaml, line 32](<../../../../Schema/06_raster.yaml#L32>), ending at line 32.

```text
23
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

## 0ca4d92e3254: /zensus/je_familie/C_motorleistung/ohne_raster

Source: [06_raster.yaml, line 32](<../../../../Schema/06_raster.yaml#L32>), ending at line 32.

```text
0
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

## 493592d912b4: /zensus/gegenprobe

Source: [06_raster.yaml, line 33](<../../../../Schema/06_raster.yaml#L33>), ending at line 36.

```text
Die Aufteilung deckt sich mit der Einstufung der Abnahme: 885 + 2 (`A_mit_radgroesse`) = 887; 200 + 6 (`B_zweisprachig`) = 206; 11; 26. Zwei Werkzeuge, zwei Wege, dieselbe Aufteilung des Vorrats.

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

## 10f30d77bd6e: /zensus/warnung

Source: [06_raster.yaml, line 37](<../../../../Schema/06_raster.yaml#L37>), ending at line 44.

```text
Ein Zensus beschreibt nur, was er betreten hat. Der erste vollständige Lauf meldete 100 % von 7.133 Seiten und hatte SIEBEN Dokumente nie angesehen — die mit der verschobenen Zeichentabelle, weil zwei Werkzeuge desselben Ordners je eine eigene Fassung der Entzifferung hatten und nur eine `(cid:43)` kannte. FALLSTRICKE 6.60. Zu jedem Zensus gehört die Frage, wer mit NULL dasteht.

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

## 235953baaac7: /striche/erkennung/waagerecht

Source: [06_raster.yaml, line 47](<../../../../Schema/06_raster.yaml#L47>), ending at line 47.

```text
rect mit height < 1.5 Punkt (gemessen: 0.72)
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /striche/erkennung/waagerecht

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /striche/erkennung/waagerecht before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4772127cbedf: /striche/erkennung/senkrecht

Source: [06_raster.yaml, line 48](<../../../../Schema/06_raster.yaml#L48>), ending at line 48.

```text
rect mit width < 1.5 Punkt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /striche/erkennung/senkrecht

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /striche/erkennung/senkrecht before declaring full closure.

**SQLite targets:** No direct data-field target.

## e086ff926354: /striche/erkennung/dazu

Source: [06_raster.yaml, line 49](<../../../../Schema/06_raster.yaml#L49>), ending at line 49.

```text
echte `lines`, wo ein Erzeuger sie benutzt
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /striche/erkennung/dazu

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /striche/erkennung/dazu before declaring full closure.

**SQLite targets:** No direct data-field target.

## 6f34bb5197f2: /striche/buendeln

Source: [06_raster.yaml, line 50](<../../../../Schema/06_raster.yaml#L50>), ending at line 52.

```text
Dieselbe Linie kommt als mehrere Segmente mit gleichem y. Werte, die weniger als 1.5 Punkt auseinanderliegen, sind derselbe Strich.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /striche/buendeln

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /striche/buendeln before declaring full closure.

**SQLite targets:** No direct data-field target.

## a08b99b4ba6b: /striche/zelle

Source: [06_raster.yaml, line 53](<../../../../Schema/06_raster.yaml#L53>), ending at line 57.

```text
Die vier Striche, die einen Punkt einschliessen — wobei ein Strich nur zählt, wenn er den Punkt in seiner LÄNGE überdeckt. Sonst gehörte ein Zeichen zu einem Rahmen, der ganz woanders liegt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /striche/zelle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /striche/zelle before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0cccd4740a30: /zeilenmodell/regel

Source: [06_raster.yaml, line 59](<../../../../Schema/06_raster.yaml#L59>), ending at line 62.

```text
JEDE ZELLE DER REIFENSPALTE IST EINE ZEILE. Was in den anderen Spalten gilt, ist die Zelle, deren Höhenbereich den der Reifenzelle ÜBERDECKT.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /zeilenmodell/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zeilenmodell/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 85b6548670c6: /zeilenmodell/warum_keine_vermutung

Source: [06_raster.yaml, line 63](<../../../../Schema/06_raster.yaml#L63>), ending at line 66.

```text
Zwölf Zeilenmodelle sind vorher gescheitert (STAND 2b, 2c), alle waren Vermutungen über den Aufbau. Dieses hier ist keine: die Überdeckung steht als gezeichneter Rahmen im PDF.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /zeilenmodell/warum_keine_vermutung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zeilenmodell/warum_keine_vermutung before declaring full closure.

**SQLite targets:** No direct data-field target.

## d1ff211decf7: /zeilenmodell/damit_beantwortet/LUECKE_TRENNT

Source: [06_raster.yaml, line 68](<../../../../Schema/06_raster.yaml#L68>), ending at line 70.

```text
Liegt ein Strich zwischen zwei Textzeilen? Dann sind es zwei Zellen, sonst eine. 77 Zeilen der Zweifelsliste.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /zeilenmodell/damit_beantwortet/LUECKE_TRENNT

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zeilenmodell/damit_beantwortet/LUECKE_TRENNT before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4ce653fdf8a8: /zeilenmodell/damit_beantwortet/FENSTER_SCHNEIDET

Source: [06_raster.yaml, line 71](<../../../../Schema/06_raster.yaml#L71>), ending at line 73.

```text
Entfällt. Es gibt kein Spaltenfenster mehr; jedes Zeichen fällt über sein x in genau eine Spalte. 157 Zeilen der Zweifelsliste.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /zeilenmodell/damit_beantwortet/FENSTER_SCHNEIDET

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zeilenmodell/damit_beantwortet/FENSTER_SCHNEIDET before declaring full closure.

**SQLite targets:** No direct data-field target.

## 73fddd862cb3: /zeilenmodell/damit_beantwortet/sammelzelle

Source: [06_raster.yaml, line 74](<../../../../Schema/06_raster.yaml#L74>), ending at line 78.

```text
Eine Identitätszelle ohne inneren Strich neben mehreren Reifenzeilen gilt für sie alle (Teil 2, `fahrzeugtyp`, FALLSTRICKE 6.29). 959 Paare in 115 Dokumenten, dreizehn davon am Seitenbild geprüft und dreizehn bestätigt.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /zeilenmodell/damit_beantwortet/sammelzelle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zeilenmodell/damit_beantwortet/sammelzelle before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4cfde9e71af8: /zeilenmodell/grenze

Source: [06_raster.yaml, line 79](<../../../../Schema/06_raster.yaml#L79>), ending at line 86.

```text
Das Raster sagt, WO etwas steht — nicht, was es bedeutet. Und es nimmt dem Block nicht seine Feinheit: in `366-0028-16` S. 3 wechselt die kW-Spalte INNERHALB eines Blocks (`91` über zwei Reifenzeilen, `145` über die dritte). Eine Regel „was oben im Block steht, gilt für den ganzen Block" hätte 91 kW an ein 145-kW-Fahrzeug gegeben. Die Überdeckung trifft es, der Block nicht.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /zeilenmodell/grenze

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /zeilenmodell/grenze before declaring full closure.

**SQLite targets:** No direct data-field target.

## 1c0f749a23b7: /spaltenzuordnung/regel

Source: [06_raster.yaml, line 88](<../../../../Schema/06_raster.yaml#L88>), ending at line 91.

```text
Die Rolle einer Spalte kommt aus dem Text ihrer KOPFZELLE. Die Reihenfolge der Prüfung ist die eigentliche Regel, weil mehrere Spaltennamen dasselbe Wort enthalten.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/regel

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/regel before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7d1a1c13284c: /spaltenzuordnung/reihenfolge/0

Source: [06_raster.yaml, line 92](<../../../../Schema/06_raster.yaml#L92>), ending at line 92.

```text
auflagen_reifen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/reihenfolge/0

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/reihenfolge/0 before declaring full closure.

**SQLite targets:** No direct data-field target.

## dd213c47dac7: /spaltenzuordnung/reihenfolge/1

Source: [06_raster.yaml, line 92](<../../../../Schema/06_raster.yaml#L92>), ending at line 92.

```text
radgroesse
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/reihenfolge/1

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/reihenfolge/1 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8c7c03661115: /spaltenzuordnung/reihenfolge/2

Source: [06_raster.yaml, line 92](<../../../../Schema/06_raster.yaml#L92>), ending at line 92.

```text
leistung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/reihenfolge/2

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/reihenfolge/2 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 7345667faf6d: /spaltenzuordnung/reihenfolge/3

Source: [06_raster.yaml, line 92](<../../../../Schema/06_raster.yaml#L92>), ending at line 92.

```text
genehmigung
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/reihenfolge/3

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/reihenfolge/3 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 039e32be0946: /spaltenzuordnung/reihenfolge/4

Source: [06_raster.yaml, line 92](<../../../../Schema/06_raster.yaml#L92>), ending at line 92.

```text
identitaet
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/reihenfolge/4

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/reihenfolge/4 before declaring full closure.

**SQLite targets:** No direct data-field target.

## a40f1e8c4147: /spaltenzuordnung/reihenfolge/5

Source: [06_raster.yaml, line 92](<../../../../Schema/06_raster.yaml#L92>), ending at line 92.

```text
reifen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/reihenfolge/5

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/reihenfolge/5 before declaring full closure.

**SQLite targets:** No direct data-field target.

## a552943996cf: /spaltenzuordnung/reihenfolge/6

Source: [06_raster.yaml, line 92](<../../../../Schema/06_raster.yaml#L92>), ending at line 92.

```text
auflagen
```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/reihenfolge/6

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/reihenfolge/6 before declaring full closure.

**SQLite targets:** No direct data-field target.

## 729f8672e8b1: /spaltenzuordnung/falle

Source: [06_raster.yaml, line 93](<../../../../Schema/06_raster.yaml#L93>), ending at line 96.

```text
`Reifenbezogene Auflagen und Hinweise` ist NICHT die Reifenspalte, `Auflagen zu Reifen` NICHT die Auflagenspalte. Stand `reifen` oben, gab Familie B vier Zeilen je Seite statt der ganzen Seite.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/falle

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/falle before declaring full closure.

**SQLite targets:** No direct data-field target.

## 4c22806a66aa: /spaltenzuordnung/zwei_reifenspalten

Source: [06_raster.yaml, line 97](<../../../../Schema/06_raster.yaml#L97>), ending at line 101.

```text
Keine oder zwei Reifenspalten heisst: nicht raten, melden. Die Tabelle wird NICHT gelesen (vgl. `einstufung`, FALLSTRICKE 6.56). Über 426 Dokumente: 2 Tabellen.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /spaltenzuordnung/zwei_reifenspalten

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /spaltenzuordnung/zwei_reifenspalten before declaring full closure.

**SQLite targets:** No direct data-field target.

## 8174375ce758: /identitaetszelle/A_fahrzeugtyp

Source: [06_raster.yaml, line 103](<../../../../Schema/06_raster.yaml#L103>), ending at line 108.

```text
Die Tabelle hat eine EIGENE Genehmigungsspalte; die Identitätszelle trägt daher nur Fahrzeugtypen, und zwar ALLE ihre Zeilen. `JC` über `JC-HME` sind zwei Typen, und beide gelten für jede Reifenzeile der Zelle. Nur die letzte Zeile zu nehmen verliert den ersten Typ — genau die falsche Verneinung, die behoben werden soll.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /identitaetszelle/A_fahrzeugtyp

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /identitaetszelle/A_fahrzeugtyp before declaring full closure.

**SQLite targets:** No direct data-field target.

## 0c23ce9e1b33: /identitaetszelle/B_handelsbezeichnung

Source: [06_raster.yaml, line 109](<../../../../Schema/06_raster.yaml#L109>), ending at line 115.

```text
Handelsbezeichnung, Fahrzeug-Typ und ABE-Nummern stehen UNTEREINANDER. Der Typ ist die letzte Zeile VOR der ersten ABE-Nummer — nicht die letzte überhaupt: unter dem ABE-Block steht oft eine Fortsetzung des Handelsnamens (`Kia cee'd / ED / e4*… / e4*… / - pro_cee'd /-SW`). Mit „letzte Zeile" wurde `- pro_cee'd /-SW` zum Fahrzeugtyp und `ED` fiel aus.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /identitaetszelle/B_handelsbezeichnung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /identitaetszelle/B_handelsbezeichnung before declaring full closure.

**SQLite targets:** No direct data-field target.

## 217871a330a2: /identitaetszelle/C_motorleistung

Source: [06_raster.yaml, line 116](<../../../../Schema/06_raster.yaml#L116>), ending at line 119.

```text
Die Identitätsspalte trägt nur den Handelsnamen. Die Typen stehen im Block `Typ(en):` — siehe `01_erkennung.yaml`, `typ_block`.

```

**Status:** Related tests do not prove the entire clause.

**Implementation references:**

- [segments](<../../schema_rules_geometry.py#L9>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [enclosing](<../../schema_rules_geometry.py#L31>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.
- [validate_application_cells](<../../schema_rules_geometry.py#L58>), file SHA256 538b4d0738912661c22c0e7813459866313224db12ac3ba9cff5919309414103.

**Related tests:** geometry.native_segments_fixtures, corpus.physical_source_cells, corpus.table_glyph_rest, corpus.native_application_geometry

**Result / reason still open:** Finite-segment native geometry is checked separately; the historic whitespace-window operation in this clause is not an executable equivalent and is not silently claimed implemented. Rule: /identitaetszelle/C_motorleistung

**Required next action:** Keep this specific assertion open; supply an independent expected source/fixture for /identitaetszelle/C_motorleistung before declaring full closure.

**SQLite targets:** No direct data-field target.

## f0046bd4acb6: /messung_gegen_den_bestand/werkzeuge/0

Source: [06_raster.yaml, line 121](<../../../../Schema/06_raster.yaml#L121>), ending at line 121.

```text
Extractor/vergleich.py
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

## 6a2d4b01592b: /messung_gegen_den_bestand/werkzeuge/1

Source: [06_raster.yaml, line 121](<../../../../Schema/06_raster.yaml#L121>), ending at line 121.

```text
Extractor/unterschiede.py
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

## adf451ccd795: /messung_gegen_den_bestand/stand

Source: [06_raster.yaml, line 122](<../../../../Schema/06_raster.yaml#L122>), ending at line 122.

```text
2026-10-29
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

## a9db6ebf0673: /messung_gegen_den_bestand/dokumente

Source: [06_raster.yaml, line 123](<../../../../Schema/06_raster.yaml#L123>), ending at line 123.

```text
426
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

## b9a3758da5d3: /messung_gegen_den_bestand/paare/bestand

Source: [06_raster.yaml, line 124](<../../../../Schema/06_raster.yaml#L124>), ending at line 124.

```text
16813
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

## 4c1b3981995a: /messung_gegen_den_bestand/paare/gemeinsam

Source: [06_raster.yaml, line 124](<../../../../Schema/06_raster.yaml#L124>), ending at line 124.

```text
16265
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

## b60b4e322f4c: /messung_gegen_den_bestand/paare/raster

Source: [06_raster.yaml, line 124](<../../../../Schema/06_raster.yaml#L124>), ending at line 124.

```text
18623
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

## 825f3773e09b: /messung_gegen_den_bestand/kw/gleich

Source: [06_raster.yaml, line 125](<../../../../Schema/06_raster.yaml#L125>), ending at line 125.

```text
93.3 %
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

## db83650c7a42: /messung_gegen_den_bestand/kw/nur_bestand

Source: [06_raster.yaml, line 125](<../../../../Schema/06_raster.yaml#L125>), ending at line 125.

```text
0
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

## 3cf62a5685ee: /messung_gegen_den_bestand/kw/widerspruch

Source: [06_raster.yaml, line 125](<../../../../Schema/06_raster.yaml#L125>), ending at line 125.

```text
47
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

## 9ffd0a38a93b: /messung_gegen_den_bestand/unterschiede/nur_raster/typ_neu

Source: [06_raster.yaml, line 128](<../../../../Schema/06_raster.yaml#L128>), ending at line 128.

```text
1438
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

## 2e64f17a5330: /messung_gegen_den_bestand/unterschiede/nur_raster/sammelzelle

Source: [06_raster.yaml, line 129](<../../../../Schema/06_raster.yaml#L129>), ending at line 129.

```text
959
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

## fd7a0be8d957: /@inline_comment/131

Source: [06_raster.yaml, line 131](<../../../../Schema/06_raster.yaml#L131>), ending at line 131.

```text
`4F`/`4F1` — kein Urteil, das sagt das Blatt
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

## 1e6b9eb40639: /messung_gegen_den_bestand/unterschiede/nur_bestand/anhang

Source: [06_raster.yaml, line 131](<../../../../Schema/06_raster.yaml#L131>), ending at line 131.

```text
480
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

## c1d01bb5ffa9: /@inline_comment/132

Source: [06_raster.yaml, line 132](<../../../../Schema/06_raster.yaml#L132>), ending at line 132.

```text
geprüft: KEIN Leseverlust, siehe unten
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

## 24da720a8653: /messung_gegen_den_bestand/unterschiede/nur_bestand/fehlt

Source: [06_raster.yaml, line 132](<../../../../Schema/06_raster.yaml#L132>), ending at line 132.

```text
58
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

## 3a299b509fda: /messung_gegen_den_bestand/unterschiede/nur_bestand/schreibweise

Source: [06_raster.yaml, line 133](<../../../../Schema/06_raster.yaml#L133>), ending at line 133.

```text
10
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

## 283fe7f48d2e: /@inline_comment/135

Source: [06_raster.yaml, line 135](<../../../../Schema/06_raster.yaml#L135>), ending at line 135.

```text
L320, G363, G517, F772 — vom Bestand zum Typ gemacht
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

## a7fa3b4dffd5: /messung_gegen_den_bestand/fehlt_aufgeloest/genehmigungsspalte

Source: [06_raster.yaml, line 135](<../../../../Schema/06_raster.yaml#L135>), ending at line 135.

```text
15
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

## bd0aa2cb2a45: /@inline_comment/136

Source: [06_raster.yaml, line 136](<../../../../Schema/06_raster.yaml#L136>), ending at line 136.

```text
77E, SB7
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

## 2d1924ae7277: /messung_gegen_den_bestand/fehlt_aufgeloest/auflagenschluessel

Source: [06_raster.yaml, line 136](<../../../../Schema/06_raster.yaml#L136>), ending at line 136.

```text
2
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

## 739bbc106857: /@inline_comment/137

Source: [06_raster.yaml, line 137](<../../../../Schema/06_raster.yaml#L137>), ending at line 137.

```text
GY in GG/GY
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

## 9b8775c4b539: /messung_gegen_den_bestand/fehlt_aufgeloest/teil_eines_namens

Source: [06_raster.yaml, line 137](<../../../../Schema/06_raster.yaml#L137>), ending at line 137.

```text
10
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

## 54d6b15f472e: /@inline_comment/138

Source: [06_raster.yaml, line 138](<../../../../Schema/06_raster.yaml#L138>), ending at line 138.

```text
C3 (0× im Text), Z18XE, W906/W907, ZE1HE(S)(EU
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

## 2d3c171e1f45: /messung_gegen_den_bestand/fehlt_aufgeloest/nicht_im_dokument

Source: [06_raster.yaml, line 138](<../../../../Schema/06_raster.yaml#L138>), ending at line 138.

```text
31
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

## e2fd9b4624e2: /messung_gegen_den_bestand/folge

Source: [06_raster.yaml, line 139](<../../../../Schema/06_raster.yaml#L139>), ending at line 141.

```text
`kW nur im Bestand = 0` über 16.265 gemeinsame Paare: das Raster verliert keine einzige Leistungsangabe, die der Bestand führt.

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
