"""Separates, nicht publizierendes Quellenregister. Keine fachliche Freigabe.

inventar: alle PDF mit SHA256; probe: begrenzte Auswahl geometrisch erfassen.
Bestehende Produktionsdatenbanken werden weder geöffnet noch verändert.
"""
import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3

VERSION = '0.1.0'
DDL = '''
CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS source(hash TEXT PRIMARY KEY, bytes INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS location(path TEXT PRIMARY KEY, hash TEXT NOT NULL REFERENCES source(hash));
CREATE TABLE IF NOT EXISTS page(
 hash TEXT NOT NULL REFERENCES source(hash), number INTEGER NOT NULL,
 width REAL NOT NULL, height REAL NOT NULL, status TEXT NOT NULL,
 PRIMARY KEY(hash,number));
CREATE TABLE IF NOT EXISTS region(
 hash TEXT NOT NULL, page INTEGER NOT NULL, seq INTEGER NOT NULL,
 kind TEXT NOT NULL, bbox TEXT NOT NULL, raw TEXT, status TEXT NOT NULL,
 PRIMARY KEY(hash,page,seq), FOREIGN KEY(hash,page) REFERENCES page(hash,number));
CREATE TABLE IF NOT EXISTS extraction(
 hash TEXT PRIMARY KEY REFERENCES source(hash), version TEXT NOT NULL, pages INTEGER NOT NULL);
'''


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def connect(path):
    path = Path(path).resolve()
    # Never initialize or mutate an existing unrelated SQLite database.
    if path.exists():
        with closing(sqlite3.connect(path.as_uri() + '?mode=ro', uri=True)) as old:
            tables = {r[0] for r in old.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            if 'metadata' not in tables:
                raise ValueError('Keine Quellenregister-Datenbank; Zugriff verweigert')
            if old.execute("SELECT value FROM metadata WHERE key='application'").fetchone() != ('eintragbar-quellregister-v1',):
                raise ValueError('Fremde Datenbank; Zugriff verweigert')
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript(DDL)
    db.execute("INSERT OR IGNORE INTO metadata VALUES('application','eintragbar-quellregister-v1')")
    db.commit()
    return db


def inventory(db, root):
    files = sorted(p for p in root.rglob('*') if p.is_file() and p.suffix.lower() == '.pdf')
    seen = set()
    for p in files:
        h = digest(p)
        seen.add(h)
        with db:
            db.execute('INSERT OR IGNORE INTO source VALUES(?,?)', (h, p.stat().st_size))
            db.execute('INSERT OR REPLACE INTO location VALUES(?,?)', (str(p.resolve()), h))
    return {'pdf_dateien': len(files), 'eindeutige_inhalte': len(seen),
            'gleiche_inhalte_zusaetzlich': len(files) - len(seen)}


def page_regions(page):
    # Preserve every observed character occurrence, including repeated values.
    # Coordinates are pdfplumber's top-origin page coordinates in points.
    out = []
    for c in page.chars:
        out.append(('character', [c['x0'], c['top'], c['x1'], c['bottom']], c.get('text', ''), 'uninterpreted'))
    for kind, objects in [('image', page.images), ('line', page.lines),
                          ('rect', page.rects), ('curve', page.curves)]:
        for obj in objects:
            out.append((kind, [obj['x0'], obj['top'], obj['x1'], obj['bottom']],
                        None, 'visual_review_required'))
    return out


def extract(db, path):
    import pdfplumber
    path = path.resolve()
    h = digest(path)
    rows = []
    # One transaction per PDF: a failing page must not leave a partial success.
    with db:
        db.execute('INSERT OR IGNORE INTO source VALUES(?,?)', (h, path.stat().st_size))
        db.execute('INSERT OR REPLACE INTO location VALUES(?,?)', (str(path), h))
        existing_tables={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        for derived in ('coverage_line', 'reader_candidate'):
            if derived in existing_tables:
                db.execute(f'DELETE FROM {derived} WHERE hash=?', (h,))
        db.execute('DELETE FROM region WHERE hash=?', (h,))
        db.execute('DELETE FROM page WHERE hash=?', (h,))
        with pdfplumber.open(path) as pdf:
            for number, page in enumerate(pdf.pages, 1):
                regions = page_regions(page)
                text_chars = sum(bool((r[2] or '').strip()) for r in regions if r[0] == 'character')
                status = 'uninterpreted' if text_chars else 'no_text_review_required'
                db.execute('INSERT INTO page VALUES(?,?,?,?,?)',
                           (h, number, page.width, page.height, status))
                db.executemany('INSERT INTO region VALUES(?,?,?,?,?,?,?)',
                    [(h, number, seq, kind, json.dumps(bbox), raw, state)
                     for seq, (kind, bbox, raw, state) in enumerate(regions, 1)])
                rows.append({'seite': number, 'zeichen': len(page.chars),
                             'bilder': len(page.images), 'status': status})
                page.close()
        if not rows:
            raise ValueError('PDF ohne Seiten')
        db.execute('INSERT OR REPLACE INTO extraction VALUES(?,?,?)', (h, VERSION, len(rows)))
    return {'datei': str(path), 'hash': h, 'seiten': rows,
            'fachliche_freigabe': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['inventar', 'probe'])
    parser.add_argument('--db', required=True)
    parser.add_argument('--root', type=Path)
    parser.add_argument('--pdf', type=Path, action='append', default=[])
    parser.add_argument('--report', type=Path, required=True)
    args = parser.parse_args()
    if args.action == 'inventar' and (not args.root or not args.root.is_dir()):
        parser.error('--root muss ein vorhandener Ordner sein')
    if args.action == 'probe' and (not args.pdf or any(not p.is_file() for p in args.pdf)):
        parser.error('--pdf muss vorhandene Dateien nennen')
    with closing(connect(args.db)) as db:
        result = inventory(db, args.root) if args.action == 'inventar' else [extract(db, p) for p in args.pdf]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps({'version': VERSION, 'result': result,
        'grenze': 'Erfasste PDF-Objekte sind nicht semantisch analysiert. Keine visuelle Vollständigkeitsgarantie.'},
        ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'bericht': str(args.report), 'aktion': args.action}, ensure_ascii=False))


if __name__ == '__main__':
    main()
