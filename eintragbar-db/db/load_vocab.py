#!/usr/bin/env python3
"""Liest vocab.sql in die Datenbank. Danach `python3 resolve.py`."""
import sqlite3, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
con = sqlite3.connect(os.path.join(HERE, "eintragbar.db"))
con.execute("PRAGMA foreign_keys = ON")
sql = open(os.path.join(HERE, "vocab.sql"), encoding="utf-8").read()
try:
    con.executescript(sql)
except sqlite3.Error as e:
    sys.exit(f"vocab.sql fehlerhaft: {e}")
con.commit()
# Jedes Muster muss ein gültiger regulärer Ausdruck sein, sonst bricht resolve.py.
bad = []
for table in ("make_alias", "model_pattern", "non_make"):
    for (p,) in con.execute(f"SELECT pattern FROM {table}"):
        try: re.compile(p)
        except re.error as e: bad.append(f"{table}: {p}  ({e})")
if bad:
    sys.exit("ungültige Muster:\n  " + "\n  ".join(bad))
for label, t in (("Marken", "make"), ("Schreibweisen", "make_alias"),
                 ("Modellmuster", "model_pattern"), ("Nicht-Marken", "non_make")):
    print(f"{label:16s} {con.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]}")
