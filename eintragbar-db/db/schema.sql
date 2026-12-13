-- Eintragbar — Datenbank der ausgewerteten Rad-Gutachten
--
-- Grundsätze
--   1. Herkunft ist Pflicht. Jede Zeile, jeder Code, jedes Nacharbeitsprofil zeigt
--      auf das Dokument, aus dem es stammt, und behält seine Position darin (seq).
--      Ohne Position lässt sich die Blockstruktur einer Tabelle nicht mehr lesen.
--   2. Zuordnung ist Datum, nicht Nebenwirkung. Der Hersteller einer Fahrzeugzeile
--      steht in make_id, und daneben steht in make_method, WORAUS er folgt, und in
--      make_confidence, wie sicher das ist. Eine Zuordnung ohne Beleg bleibt leer.
--   3. Korrekturen überleben. make_override wird von Hand gepflegt und gewinnt gegen
--      jede automatische Methode. Ein erneuter Import überschreibt sie nicht.
--   4. Nachladen statt Neuaufbau. Alles hängt an document.source_file. Wird ein
--      Dokument neu extrahiert, ersetzt der Loader genau dessen Zeilen.

-- Kein WAL-Modus: die Datei liegt oft auf einem eingehängten oder geteilten
-- Laufwerk, und dort schlägt WAL mit "disk I/O error" fehl. Der Vorteil wäre
-- nebenläufiges Lesen beim Schreiben — das braucht hier niemand.
PRAGMA foreign_keys = ON;

-- ---------------------------------------------------------------- Herkunft

CREATE TABLE IF NOT EXISTS archive (
  id           INTEGER PRIMARY KEY,
  folder       TEXT NOT NULL UNIQUE,   -- Ordnername der Extraktion
  brand        TEXT NOT NULL,          -- Radmarke, z. B. "DOTZ"
  wheel_maker  TEXT,                   -- Hersteller, z. B. "ALCAR Wheels"
  pdf_count    INTEGER                 -- PDFs im Ordner; Nenner der Abdeckung
);

CREATE TABLE IF NOT EXISTS document (
  id                 INTEGER PRIMARY KEY,
  archive_id         INTEGER NOT NULL REFERENCES archive(id) ON DELETE CASCADE,
  source_file        TEXT NOT NULL,    -- Dateiname des PDF; fachlicher Schlüssel
  status             TEXT NOT NULL,    -- ok | skipped | error | empty
  status_note        TEXT,
  format_family      TEXT,             -- W366 | TUV_RHEINLAND | PSA | RA | UNKNOWN
  code_namespace     TEXT,             -- Codes sind nur innerhalb ihres Namensraums gültig
  gutachten_number   TEXT,
  approval_type      TEXT,             -- Teilegutachten | ABE | TTG …
  approval_number    TEXT,
  document_date      TEXT,
  annex_number       TEXT,
  annex_manufacturer TEXT,
  -- Das Bündel, zu dem dieses Dokument gehört. Ein Download beim Hersteller
  -- liefert ein Hauptgutachten, ein paar Beiblätter und EINE Fahrzeuganlage;
  -- bundle_key hält sie zusammen. Die allgemeinen Hinweise stehen in einem
  -- eigenen Beiblatt und gelten für jede Anlage desselben Bündels.
  bundle_key         TEXT,
  bundle_role        TEXT,              -- ANLAGE_VEHICLE | ANLAGE_NOTES | MAIN | …             -- Hersteller DIESES Anhangs, falls genannt
  wheel_type         TEXT,              -- Radtyp mit Maß, Wortlaut
  -- Das Radmodell ohne Maßangabe. Die eigentliche Zählgröße der Abdeckung:
  -- ein Gutachten gilt für ein Radmodell und zerfällt in viele Anlagen, eine
  -- je Fahrzeughersteller. Dateien zu zählen täuscht Vollständigkeit vor.
  wheel_model        TEXT,
  wheel_manufacturer TEXT,
  -- Raddaten. Was die Werkstatt am Rad selbst braucht.
  rim_size           TEXT,              -- "8.0Jx18H2", Wortlaut
  rim_width_in       REAL,
  rim_diameter_in    REAL,
  offset_et          INTEGER,
  bolt_pattern       TEXT,              -- normalisiert, "5x112"
  torque_nm          INTEGER,           -- höchstes genanntes Anzugsmoment
  fastener_text      TEXT,              -- Schraube/Mutter im Wortlaut
  kba_p_registration TEXT,
  pages_total        INTEGER,
  pages_sent         TEXT,
  chunked            INTEGER NOT NULL DEFAULT 0,
  analysed_at        TEXT,
  model_used         TEXT,
  tokens_in          INTEGER,
  tokens_out         INTEGER,
  loaded_at          TEXT NOT NULL,
  UNIQUE (archive_id, source_file)
);

-- Die Herstellerliste der Kopfzeile, in der Reihenfolge, in der sie im Dokument
-- steht. Die Reihenfolge ist Information: die Fahrzeugtabelle folgt ihr blockweise.
CREATE TABLE IF NOT EXISTS document_manufacturer (
  document_id INTEGER NOT NULL REFERENCES document(id) ON DELETE CASCADE,
  seq         INTEGER NOT NULL,
  raw_name    TEXT NOT NULL,           -- Wortlaut aus dem Dokument
  make_id     INTEGER REFERENCES make(id),
  PRIMARY KEY (document_id, seq)
);

-- Ausführungen eines Radtyps: Zentrierring, Mittenbohrung, Radlast.
CREATE TABLE IF NOT EXISTS wheel_variant (
  document_id   INTEGER NOT NULL REFERENCES document(id) ON DELETE CASCADE,
  seq           INTEGER NOT NULL,
  code          TEXT,                   -- Ausführung, z. B. "H9"
  name          TEXT,                   -- Kennzeichnung am Rad
  centring_ring TEXT,
  centre_bore_mm REAL,
  wheel_load_kg INTEGER,
  rolling_circumference_mm INTEGER,
  PRIMARY KEY (document_id, seq)
);

-- Das Anzugsmoment hängt am Fahrzeugtyp. Genau das braucht die Werkstatt.
CREATE TABLE IF NOT EXISTS document_torque (
  document_id   INTEGER NOT NULL REFERENCES document(id) ON DELETE CASCADE,
  seq           INTEGER NOT NULL,
  torque_nm     INTEGER NOT NULL,
  vehicle_types TEXT,                   -- JSON-Array der Typschlüssel
  condition     TEXT,
  PRIMARY KEY (document_id, seq)
);

-- Allgemeine Hinweise aus dem Beiblatt „Anlage — Hinweise". Sie nennen keine
-- Fahrzeuge und standen deshalb bisher in keiner Auswertung — obwohl sie
-- Werkstattarbeit vorschreiben: Mindestabstand der Wuchtgewichte zu Brems- und
-- Lenkungsteilen, Regeln zum Ersatzrad, Tragfähigkeit nach Geschwindigkeits-
-- symbol. Sie gelten für jede Anlage ihres Bündels.
CREATE TABLE IF NOT EXISTS general_note (
  id          INTEGER PRIMARY KEY,
  document_id INTEGER NOT NULL REFERENCES document(id) ON DELETE CASCADE,
  seq         INTEGER NOT NULL,
  heading     TEXT,
  text        TEXT NOT NULL,
  UNIQUE (document_id, seq)
);

-- ---------------------------------------------------- Beiblätter ohne Fließtext
--
-- Ein Bündel enthält Blätter, die die Auswertung übersprungen hat, weil auf
-- ihnen kein auswertbarer Text steht: die Skizze der Nacharbeitsprofile, das
-- Verzeichnis der technischen Unterlagen, der Vordruck der Anbauabnahme. Sie
-- waren damit zwar in der Datenbank, aber stumm — zwölf Dokumente, über die sie
-- nur „übersprungen" sagen konnte.
--
-- Stumm heißt nicht unwichtig. Die Skizze ist das Blatt, auf das die
-- Nacharbeitsauflagen verweisen („Die genauen Maße / Bereiche sind dem
-- beigefügten Anhang / Hinweisblatt ‚Nacharbeitsprofile Fahrzeug' zu
-- entnehmen"). Die Werkstatt muss wissen, WELCHES Blatt das ist. Die Zeichnung
-- selbst bleibt beim Gutachten — sie ist geschützt und wird nicht weitergegeben;
-- was hier steht, ist ihre Anschrift, nicht ihr Inhalt.

-- Der Kopf eines solchen Blattes: Titel, Gutachten, Radtyp, Stand — und bei der
-- Skizze die Liste der Auflagennummern, für die sie gilt.
CREATE TABLE IF NOT EXISTS annex_sheet (
  id          INTEGER PRIMARY KEY,
  document_id INTEGER REFERENCES document(id) ON DELETE CASCADE,
  source_file TEXT NOT NULL UNIQUE,   -- trägt die Zuordnung über jedes Neuladen
  kind        TEXT NOT NULL,          -- skizze | unterlagen | formular
  title       TEXT,                   -- „Nacharbeitsprofile - Skizze Radhaus"
  gutachten   TEXT,
  wheel_type  TEXT,
  stand       TEXT,
  pages       TEXT,
  codes       TEXT,                   -- JSON-Array; bei skizze und radabdeckung
  -- Woher die Zeile stammt: 'text' aus der Textschicht des PDF, am Seitenbild
  -- bestätigt; 'bild' nur vom Seitenbild, weil die Datei keine Textschicht hat.
  -- Die Unterscheidung entscheidet, ob ein erneuter Lesedurchlauf die Zeile
  -- erzeugen kann oder sie stehen lassen muss.
  source      TEXT
);

-- Die Zeilen des Verzeichnisses „Technische Unterlagen": Befestigungsteile,
-- Radzeichnung, Technischer Bericht, Zentrierringe. Die Werkstatt findet hier
-- die Teilebezeichnungen, nach denen sie beim Händler fragt — etwa den
-- Zentrierring „Ring for BASE-System 71,6".
CREATE TABLE IF NOT EXISTS annex_item (
  id          INTEGER PRIMARY KEY,
  document_id INTEGER REFERENCES document(id) ON DELETE CASCADE,
  source_file TEXT NOT NULL,
  seq         INTEGER NOT NULL,
  label       TEXT NOT NULL,          -- Bezeichnung
  reference   TEXT,                   -- Unterlage / Zeichnungsnummer
  item_date   TEXT,                   -- Datum der Unterlage, Wortlaut
  UNIQUE (source_file, seq)
);

-- Tragfähigkeit nach Geschwindigkeitssymbol: „V bis 210 km/h 100 %, bei 240 km/h
-- 91 %, dazwischen linear". Als Tabelle abgelegt, nicht nur als Fliesstext, weil
-- sich damit rechnen lässt.
CREATE TABLE IF NOT EXISTS load_capacity_rule (
  id          INTEGER PRIMARY KEY,
  document_id INTEGER NOT NULL REFERENCES document(id) ON DELETE CASCADE,
  symbol      TEXT NOT NULL,            -- V · W · Y · ZR
  seq         INTEGER NOT NULL,
  speed_kmh   INTEGER,
  max_load_percent REAL,
  note        TEXT,
  UNIQUE (document_id, symbol, seq)
);

CREATE TABLE IF NOT EXISTS anomaly (
  id          INTEGER PRIMARY KEY,
  document_id INTEGER NOT NULL REFERENCES document(id) ON DELETE CASCADE,
  seq         INTEGER NOT NULL,
  text        TEXT NOT NULL
);

-- ---------------------------------------------------------------- Marken

CREATE TABLE IF NOT EXISTS make (
  id         INTEGER PRIMARY KEY,
  canonical  TEXT NOT NULL UNIQUE,     -- Anzeigename, z. B. "Seat / Cupra"
  note       TEXT
);

-- Jede Schreibweise, unter der eine Marke in den Dokumenten auftaucht. Der Loader
-- legt unbekannte Schreibweisen mit make_id = NULL ab, statt sie zu verwerfen: so
-- ist sichtbar, was die Dokumente sagen und noch nicht zugeordnet ist.
CREATE TABLE IF NOT EXISTS make_alias (
  alias_norm TEXT PRIMARY KEY,         -- kleingeschrieben, ohne Sonderzeichen
  alias_raw  TEXT NOT NULL,
  make_id    INTEGER REFERENCES make(id),
  kind       TEXT NOT NULL DEFAULT 'vehicle',  -- vehicle | group | wheelmaker | unknown
  seen       INTEGER NOT NULL DEFAULT 0
);

-- ---------------------------------------------------------------- Fahrzeugzeilen

CREATE TABLE IF NOT EXISTS vehicle_row (
  id              INTEGER PRIMARY KEY,
  document_id     INTEGER NOT NULL REFERENCES document(id) ON DELETE CASCADE,
  seq             INTEGER NOT NULL,    -- Position in der Tabelle des Dokuments
  chunk           INTEGER,             -- aus welchem Seitenabschnitt
  designation     TEXT,                -- Verkaufsbezeichnung, Wortlaut
  designation_norm TEXT,               -- für Verknüpfungen
  chassis_types   TEXT,                -- JSON-Array
  type_approvals  TEXT,                -- JSON-Array
  tire_size       TEXT,
  tire_width      INTEGER,
  tire_ratio      INTEGER,
  tire_diameter   INTEGER,
  load_index      INTEGER,
  power_kw_min    INTEGER,
  power_kw_max    INTEGER,
  year_from       TEXT,
  year_to         TEXT,
  diff_condition  TEXT,
  -- Was die Zeile selbst über ihren Hersteller sagt, im Wortlaut. Vom Loader
  -- geschrieben, vom Resolver nie verändert: nur so bleibt der Beleg ein Beleg,
  -- auch nachdem der Resolver mehrfach gelaufen ist.
  raw_make        TEXT,
  -- Zuordnung: Ergebnis, Begründung, Sicherheit
  make_id         INTEGER REFERENCES make(id),
  make_method     TEXT,                -- override | row | annex_single | document_pair
                                       -- | designation_prefix | corpus_pair | unresolved
  make_confidence TEXT,                -- certain | probable | none
  make_note       TEXT,
  UNIQUE (document_id, seq)
);

CREATE TABLE IF NOT EXISTS row_code (
  row_id INTEGER NOT NULL REFERENCES vehicle_row(id) ON DELETE CASCADE,
  code   TEXT NOT NULL,
  scope  TEXT NOT NULL,                -- general | tire_specific | leaked
  PRIMARY KEY (row_id, code, scope)
);

-- Die Betriebserlaubnis der Zeile, zerlegt. Dasselbe, was in Feld K der
-- Zulassungsbescheinigung Teil I steht — der einzige Schlüssel, den die Werkstatt
-- vom Fahrzeug ablesen kann und den auch die Gutachten führen.
-- base ist die Grundnummer ohne Nachtrag; ext_from/ext_to grenzen den
-- Änderungsstand ein, soweit das Gutachten ihn angibt. NULL heisst: gilt für jeden
-- Nachtrag. base NULL heisst: die Nummer stand unvollständig im Dokument und ist
-- nicht durchsuchbar — sie bleibt trotzdem als raw erhalten.
CREATE TABLE IF NOT EXISTS row_approval (
  row_id   INTEGER NOT NULL REFERENCES vehicle_row(id) ON DELETE CASCADE,
  seq      INTEGER NOT NULL,
  raw      TEXT NOT NULL,
  base     TEXT,
  ext_from INTEGER,
  ext_to   INTEGER,
  PRIMARY KEY (row_id, seq)
);

CREATE TABLE IF NOT EXISTS row_qualifier (
  row_id INTEGER NOT NULL REFERENCES vehicle_row(id) ON DELETE CASCADE,
  kind   TEXT NOT NULL,                -- body | excluded | exclusive | series | note
  seq    INTEGER NOT NULL,
  text   TEXT NOT NULL,
  PRIMARY KEY (row_id, kind, seq)
);

-- ---------------------------------------------------------------- Auflagen

CREATE TABLE IF NOT EXISTS code_definition (
  id          INTEGER PRIMARY KEY,
  namespace   TEXT NOT NULL,
  code        TEXT NOT NULL,
  text        TEXT NOT NULL,          -- voller Wortlaut der Auflage
  category    TEXT,                   -- Einordnung der Extraktion
  -- Zwei Angaben, die das Gutachten selbst macht. Sie entscheiden über das Urteil
  -- und sind dafür weit verlässlicher als jede Textregel: ein Verbot ist ein
  -- Verbot, weil das Dokument es so führt, nicht weil ein Wort darin vorkommt.
  is_prohibition         INTEGER,
  requires_modification  INTEGER,
  part_number            TEXT,
  document_id INTEGER REFERENCES document(id) ON DELETE SET NULL,
  UNIQUE (namespace, code)
);

CREATE TABLE IF NOT EXISTS rework_profile (
  id           INTEGER PRIMARY KEY,
  document_id  INTEGER NOT NULL REFERENCES document(id) ON DELETE CASCADE,
  seq          INTEGER NOT NULL,
  raw_make     TEXT,                   -- diese Tabelle nennt den Hersteller meist selbst
  make_id      INTEGER REFERENCES make(id),
  vehicle_type TEXT,
  designation  TEXT,
  designation_norm TEXT,
  code         TEXT,
  operation    TEXT,
  from_mm      INTEGER,
  to_mm        INTEGER,
  widen_by_mm  INTEGER,
  axle         TEXT,
  variant      TEXT,
  UNIQUE (document_id, seq)
);

-- ---------------------------------------------------------------- Korrekturen

-- Von Hand gepflegt. Gewinnt gegen jede automatische Methode und bleibt über jeden
-- Import und jede Neu-Extraktion hinweg bestehen. document_id = NULL heißt: gilt
-- korpusweit für diese Verkaufsbezeichnung.
CREATE TABLE IF NOT EXISTS make_override (
  id               INTEGER PRIMARY KEY,
  designation_norm TEXT NOT NULL,
  document_id      INTEGER REFERENCES document(id) ON DELETE CASCADE,
  make_id          INTEGER NOT NULL REFERENCES make(id),
  reason           TEXT NOT NULL,
  created_at       TEXT NOT NULL DEFAULT (datetime('now')),
  UNIQUE (designation_norm, document_id)
);

-- Protokoll jedes Resolver-Laufs, damit nachvollziehbar bleibt, wann sich eine
-- Zuordnung geändert hat und warum.
CREATE TABLE IF NOT EXISTS resolve_run (
  id         INTEGER PRIMARY KEY,
  ran_at     TEXT NOT NULL DEFAULT (datetime('now')),
  rows_total INTEGER,
  by_method  TEXT                      -- JSON: Methode -> Anzahl
);

-- ---------------------------------------------------------------- Indizes

CREATE INDEX IF NOT EXISTS ix_row_doc      ON vehicle_row(document_id, seq);
CREATE INDEX IF NOT EXISTS ix_row_make     ON vehicle_row(make_id);
CREATE INDEX IF NOT EXISTS ix_row_desig    ON vehicle_row(designation_norm);
CREATE INDEX IF NOT EXISTS ix_row_method   ON vehicle_row(make_method);
CREATE INDEX IF NOT EXISTS ix_code_row     ON row_code(row_id);
CREATE INDEX IF NOT EXISTS ix_appr_base    ON row_approval(base);
CREATE INDEX IF NOT EXISTS ix_appr_row     ON row_approval(row_id);
CREATE INDEX IF NOT EXISTS ix_qual_row     ON row_qualifier(row_id);
CREATE INDEX IF NOT EXISTS ix_rework_doc   ON rework_profile(document_id, seq);
CREATE INDEX IF NOT EXISTS ix_rework_desig ON rework_profile(designation_norm);
CREATE INDEX IF NOT EXISTS ix_defn         ON code_definition(namespace, code);
CREATE INDEX IF NOT EXISTS ix_bundle       ON document(bundle_key);
CREATE INDEX IF NOT EXISTS ix_note_doc     ON general_note(document_id);

-- ---------------------------------------------------------------- Views

DROP VIEW IF EXISTS v_row;
CREATE VIEW v_row AS
SELECT r.id, r.document_id, r.seq, r.designation, r.tire_size,
       r.tire_width, r.tire_ratio, r.tire_diameter, r.load_index,
       r.power_kw_min, r.power_kw_max, r.year_from, r.year_to,
       m.canonical AS make, r.make_method, r.make_confidence,
       d.source_file, d.format_family, d.code_namespace, d.annex_number,
       d.gutachten_number, d.approval_type, d.approval_number, d.wheel_type,
       a.brand, a.folder
FROM vehicle_row r
JOIN document d ON d.id = r.document_id
JOIN archive  a ON a.id = d.archive_id
LEFT JOIN make m ON m.id = r.make_id;

-- Was in den Markenindex der Seite gehört: nur belegte Zuordnungen.
DROP VIEW IF EXISTS v_row_resolved;
CREATE VIEW v_row_resolved AS
SELECT * FROM v_row WHERE make IS NOT NULL AND make_confidence = 'certain';

-- Die Arbeitsliste: Zeilen ohne Beleg, nach Dokument gebündelt.
DROP VIEW IF EXISTS v_row_unresolved;
CREATE VIEW v_row_unresolved AS
SELECT * FROM v_row WHERE make IS NULL OR make_confidence <> 'certain';

-- Dokumente, deren Fahrzeugtabelle ohne Herstellerspalte extrahiert wurde und die
-- mehrere Hersteller führen. Genau diese müssen neu extrahiert werden.
DROP VIEW IF EXISTS v_document_needs_reextraction;
CREATE VIEW v_document_needs_reextraction AS
SELECT d.id, a.folder, a.brand, d.source_file, d.format_family,
       (SELECT COUNT(*) FROM document_manufacturer dm WHERE dm.document_id = d.id) AS makes_in_header,
       COUNT(r.id)                                                                 AS rows_total,
       SUM(CASE WHEN r.make_confidence = 'certain' THEN 1 ELSE 0 END)              AS rows_certain,
       SUM(CASE WHEN r.make_confidence = 'certain' THEN 0 ELSE 1 END)              AS rows_open
FROM document d
JOIN archive a ON a.id = d.archive_id
JOIN vehicle_row r ON r.document_id = d.id
GROUP BY d.id
HAVING rows_open > 0
ORDER BY rows_open DESC;

-- Marke -> Verkaufsbezeichnung, so wie die Seite es anzeigt.
-- Suche nach Feld K: Grundnummer -> Fahrzeug.
DROP VIEW IF EXISTS v_approval;
CREATE VIEW v_approval AS
SELECT ra.base, ra.ext_from, ra.ext_to, ra.raw,
       m.canonical AS make, r.designation, r.tire_size, r.id AS row_id,
       d.source_file, d.wheel_type, a.brand
FROM row_approval ra
JOIN vehicle_row r ON r.id = ra.row_id
JOIN document d    ON d.id = r.document_id
JOIN archive a     ON a.id = d.archive_id
LEFT JOIN make m   ON m.id = r.make_id
WHERE ra.base IS NOT NULL AND r.make_confidence = 'certain';

DROP VIEW IF EXISTS v_make_models;
CREATE VIEW v_make_models AS
SELECT make, designation, COUNT(*) AS rows_total,
       COUNT(DISTINCT source_file) AS documents
FROM v_row_resolved
GROUP BY make, designation
ORDER BY make, designation;

-- Abdeckung, ehrlich gezählt.
--
-- wheel_models ist die Zahl, die zählt. documents zählt Dateien, und Dateien
-- sind Anlagen: 75 AEZ-Dateien sind EIN Radmodell (AMO1) in 75 Anlagen, eine je
-- Fahrzeughersteller. Ein Prozentsatz aus Dateien geteilt durch Dateien ergibt
-- "96 % abgedeckt" für genau ein Rad — deshalb steht hier keiner.
DROP VIEW IF EXISTS v_coverage;
CREATE VIEW v_coverage AS
SELECT a.folder, a.brand, a.pdf_count,
       COUNT(DISTINCT d.id)                                               AS documents,
       SUM(CASE WHEN d.status = 'ok' THEN 1 ELSE 0 END)                   AS documents_ok,
       COUNT(DISTINCT d.wheel_model)                                      AS wheel_models,
       COUNT(DISTINCT d.wheel_type)                                       AS wheel_types,
       COUNT(DISTINCT d.gutachten_number)                                 AS gutachten,
       (SELECT COUNT(*) FROM vehicle_row r JOIN document dd ON dd.id = r.document_id
         WHERE dd.archive_id = a.id)                                      AS rows_total,
       (SELECT COUNT(*) FROM vehicle_row r JOIN document dd ON dd.id = r.document_id
         WHERE dd.archive_id = a.id AND r.make_confidence = 'certain')     AS rows_certain
FROM archive a
LEFT JOIN document d ON d.archive_id = a.id
GROUP BY a.id;

-- Allgemeine Hinweise mit dem Bündel, für das sie gelten.
DROP VIEW IF EXISTS v_general_notes;
CREATE VIEW v_general_notes AS
SELECT a.brand, d.bundle_key, d.source_file, n.seq, n.heading, n.text
FROM general_note n
JOIN document d ON d.id = n.document_id
JOIN archive  a ON a.id = d.archive_id
ORDER BY a.brand, d.bundle_key, n.seq;

-- Welche Radmodelle sind im Bestand, und mit wie vielen Anlagen?
DROP VIEW IF EXISTS v_wheel_models;
CREATE VIEW v_wheel_models AS
SELECT a.brand, d.wheel_model,
       COUNT(*)                            AS anlagen,
       COUNT(DISTINCT d.wheel_type)        AS groessen,
       COUNT(DISTINCT d.gutachten_number)  AS gutachten,
       (SELECT COUNT(*) FROM vehicle_row r
         WHERE r.document_id IN (SELECT id FROM document x
                                  WHERE x.wheel_model = d.wheel_model
                                    AND x.archive_id = d.archive_id)
           AND r.make_confidence = 'certain') AS rows_certain
FROM document d JOIN archive a ON a.id = d.archive_id
WHERE d.status = 'ok' AND d.wheel_model IS NOT NULL
GROUP BY a.brand, d.wheel_model
ORDER BY a.brand, d.wheel_model;

-- Auflagen-Codes mit und ohne Wortlaut, je Namensraum.
DROP VIEW IF EXISTS v_code_coverage;
CREATE VIEW v_code_coverage AS
SELECT d.code_namespace AS namespace, rc.code,
       COUNT(DISTINCT rc.row_id) AS uses,
       (SELECT cd.text FROM code_definition cd
         WHERE cd.namespace = d.code_namespace AND cd.code = rc.code) AS text
FROM row_code rc
JOIN vehicle_row r ON r.id = rc.row_id
JOIN document d    ON d.id = r.document_id
GROUP BY d.code_namespace, rc.code;
