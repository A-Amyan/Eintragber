#!/usr/bin/env python3
"""Schreibt den Wortschatz aus der Datenbank nach vocab.sql.

vocab.sql ist die Quelle, die von Hand gepflegt wird: eine fehlende
Schreibweise oder ein fehlender Modellname ist dort eine Zeile. Nach dem
Bearbeiten `python3 load_vocab.py && python3 resolve.py` — fertig.
Dieses Skript ist der umgekehrte Weg und dient dazu, Änderungen, die direkt
in der Datenbank gemacht wurden, in die Datei zurückzuschreiben."""
import sqlite3, os

HERE = os.path.dirname(os.path.abspath(__file__))
con = sqlite3.connect(os.path.join(HERE, "eintragbar.db"))
q = lambda s: "'" + s.replace("'", "''") + "'"

out = ["""-- ---------------------------------------------------------------------------
-- Eintragbar — Wortschatz
--
-- Marken, Schreibweisen und Modellnamen sind Daten, nicht Code. Wer eine
-- Marke falsch zugeordnet findet, ergänzt hier eine Zeile und ruft auf:
--
--     python3 load_vocab.py && python3 resolve.py
--
-- make_alias    Schreibweisen in der Hersteller- oder Kopfangabe
-- model_pattern Modellnamen in der Verkaufsbezeichnung. priority staffelt die
--               Prüfung: Mercedes (10) vor VW (30), damit "Marco Polo" nicht
--               als Polo gelesen wird; MG (10) vor Audi (30), damit
--               "MG S5 EV" kein S5 wird.
-- non_make      Begriffe in der Herstellerspalte, die keine Fahrzeugmarke
--               sind: der Felgenhersteller, Konzernnamen, Logonamen.
--
-- Die Muster sind reguläre Ausdrücke und werden ohne Rücksicht auf Groß- und
-- Kleinschreibung geprüft. \\b ist eine Wortgrenze: \\bmg\\b trifft "MG ZS",
-- nicht "AMG".
-- ---------------------------------------------------------------------------

DELETE FROM make_alias;
DELETE FROM model_pattern;
DELETE FROM non_make;
"""]

out.append("\n-- Marken -------------------------------------------------------------------")
for name, sort in con.execute("SELECT name, sort_name FROM make ORDER BY name"):
    out.append(f"INSERT OR IGNORE INTO make(name, sort_name) VALUES ({q(name)}, {q(sort or '')});")

out.append("\n-- Schreibweisen der Hersteller ---------------------------------------------")
for name, pat, prio in con.execute("""SELECT m.name, a.pattern, a.priority
     FROM make_alias a JOIN make m ON m.id=a.make_id ORDER BY a.priority, m.name"""):
    out.append("INSERT INTO make_alias(make_id, pattern, priority) SELECT id, "
               f"{q(pat)}, {prio} FROM make WHERE name = {q(name)};")

out.append("\n-- Modellnamen -------------------------------------------------------------")
last = None
for name, pat, prio, note in con.execute("""SELECT m.name, p.pattern, p.priority, p.note
     FROM model_pattern p JOIN make m ON m.id=p.make_id
     ORDER BY p.priority, m.name, p.id"""):
    if prio != last:
        out.append(f"\n--   priority {prio}")
        last = prio
    if note:
        out.append(f"--   {note}")
    out.append("INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, "
               f"{q(pat)}, {prio}, {q(note) if note else 'NULL'} FROM make WHERE name = {q(name)};")

out.append("\n-- keine Fahrzeugmarken ----------------------------------------------------")
for pat, note in con.execute("SELECT pattern, note FROM non_make ORDER BY pattern"):
    out.append(f"INSERT INTO non_make(pattern, note) VALUES ({q(pat)}, "
               f"{q(note) if note else 'NULL'});")

with open(os.path.join(HERE, "vocab.sql"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print("vocab.sql geschrieben:", sum(1 for l in out if l.startswith("INSERT")), "Einträge")
