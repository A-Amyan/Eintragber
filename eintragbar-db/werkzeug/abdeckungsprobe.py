"""Quellzeilen und vorsichtige Verknüpfungskandidaten; keine Freigabe.

Geometrische Zeilen entstehen unabhängig vom bestehenden Tabellenleser.
Reifentreffer außerhalb seiner Tabellen bleiben ebenfalls sichtbar.
"""
import argparse
from collections import Counter
from contextlib import closing
import hashlib
import html
import importlib.util
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import quellregister as q

TIRE = re.compile(r'(?<!\d)\d{3}\s*/\s*\d{2}\s*[RZ]{1,2}\s*\d{2}(?:C)?', re.I)


def norm(text):
    return re.sub(r'\s+', '', text).upper()


def lines(chars):
    groups = []
    for seq, raw, box in sorted(chars, key=lambda c: (c[2][1], c[2][0], c[0])):
        if not groups or abs(groups[-1]['top'] - box[1]) > 2:
            groups.append({'top': box[1], 'items': []})
        groups[-1]['items'].append((seq, raw, box))
    out = []
    for group in groups:
        items = sorted(group['items'], key=lambda c: (c[2][0], c[0]))
        text, previous = '', None
        for _, raw, box in items:
            if previous is not None and box[0] - previous > 1.5 and not text.endswith(' '):
                text += ' '
            text += raw or ''
            previous = box[2]
        out.append({'text': text, 'members': [c[0] for c in items],
            'bbox': [min(c[2][0] for c in items), min(c[2][1] for c in items),
                     max(c[2][2] for c in items), max(c[2][3] for c in items)]})
    return out


def candidates(source_lines, rows):
    occurrences = []
    for line_id, line in enumerate(source_lines, 1):
        for match in TIRE.finditer(line['text']):
            occurrences.append({'line': line_id, 'value': norm(match.group()),
                                'offset': [match.start(), match.end()]})
    source_counts = Counter(o['value'] for o in occurrences)
    for occurrence in occurrences:
        hits = [i for i, row in enumerate(rows, 1) if norm(str(row[2])) == occurrence['value']]
        occurrence['reader_rows'] = hits
        occurrence['status'] = ('no_reader_candidate' if not hits else
            'unique_value_candidate_unverified' if len(hits) == source_counts[occurrence['value']] == 1
            else 'ambiguous_candidate')
    return occurrences


def analyze(db, pdf, reader, executable):
    import pdfplumber
    h = q.digest(pdf)
    registered = db.execute('SELECT pages FROM extraction WHERE hash=?', (h,)).fetchone()
    if not registered:
        raise ValueError('PDF zuerst mit quellregister.py probe erfassen: ' + str(pdf))
    output = []
    with db, pdfplumber.open(pdf) as source:
        db.execute('DELETE FROM coverage_line WHERE hash=?', (h,))
        db.execute('DELETE FROM reader_candidate WHERE hash=?', (h,))
        for page in range(1, registered[0] + 1):
            chars = [(seq, raw, json.loads(box)) for seq, raw, box in db.execute(
                "SELECT seq,raw,bbox FROM region WHERE hash=? AND page=? AND kind='character'", (h, page))]
            page_lines = lines(chars)
            # Per-page execution deliberately does not infer continuation across pages.
            # This limitation is recorded; missing candidates are not called losses.
            if executable:
                proc = subprocess.run([executable, '-f', str(page), '-l', str(page),
                    '-layout', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True, check=True, timeout=90)
                text = proc.stdout.decode('utf-8')
            else:
                text = source.pages[page-1].extract_text(layout=True) or ''
                source.pages[page-1].close()
            rows = reader.fahrzeugzeilen(text)
            rows = list(rows)
            for seq, row in enumerate(rows, 1):
                db.execute('INSERT INTO reader_candidate VALUES(?,?,?,?)',
                           (h, page, seq, json.dumps(row, ensure_ascii=False)))
            matches = candidates(page_lines, rows)
            for seq, line in enumerate(page_lines, 1):
                db.execute('INSERT INTO coverage_line VALUES(?,?,?,?,?,?,?)',
                    (h, page, seq, line['text'], json.dumps(line['bbox']),
                     json.dumps(line['members']), 'uninterpreted'))
                line['occurrences'] = [m for m in matches if m['line'] == seq]
            flat = [member for line in page_lines for member in line['members']]
            if sorted(flat) != sorted(c[0] for c in chars):
                raise ValueError('Zeichenzuordnung nicht vollständig/eindeutig')
            output.append({'page': page, 'characters': len(chars), 'lines': page_lines,
                'reader_rows': len(rows), 'occurrences': len(matches),
                'candidate_status': dict(Counter(m['status'] for m in matches))})
    return {'file': str(pdf), 'hash': h, 'pages': output}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--db', type=Path, required=True)
    parser.add_argument('--reader', type=Path, required=True)
    parser.add_argument('--pdf', type=Path, action='append', required=True)
    parser.add_argument('--pdftotext', help='Optionaler geprüfter Poppler-Pfad; sonst pdfplumber layout')
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location('audited_vehicle_reader', args.reader)
    reader = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(reader)
    with closing(q.connect(args.db)) as db:
        db.executescript('''CREATE TABLE IF NOT EXISTS coverage_line(
          hash TEXT,page INTEGER,seq INTEGER,raw TEXT,bbox TEXT,members TEXT,status TEXT,
          PRIMARY KEY(hash,page,seq));
          CREATE TABLE IF NOT EXISTS reader_candidate(
          hash TEXT,page INTEGER,seq INTEGER,data TEXT,PRIMARY KEY(hash,page,seq));''')
        result = [analyze(db, p.resolve(), reader, args.pdftotext) for p in args.pdf]
    report = {'reader': str(args.reader.resolve()),
        'layout_engine': args.pdftotext or 'pdfplumber-layout',
        'reader_sha256': hashlib.sha256(args.reader.read_bytes()).hexdigest(),
        'limits': ['Keine semantische Abdeckung/Freigabe.',
            'Zeilenbildung ist geometrische Heuristik, keine bestätigte Zellstruktur.',
            'Wertgleichheit liefert Kandidaten, keinen Nachweis richtiger Fahrzeugzuordnung.',
            'Leser pro Seite: Fortsetzungen können fehlen; keine Verlustbehauptung.'], 'documents': result}
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / 'abdeckung.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    body = ['<!doctype html><meta charset="utf-8"><title>Quellabdeckung — Prüfprobe</title>',
        '<style>body{font:16px system-ui;max-width:1200px;margin:24px auto}pre{white-space:pre-wrap}details{border:1px solid #bbb;padding:10px;margin:8px}.warn{color:#914800}</style>',
        '<h1>Quellabdeckung — Prüfprobe</h1><p>Keine fachliche Freigabe. Alle Quellzeilen bleiben uninterpretiert. Treffer sind ausschließlich Verknüpfungskandidaten.</p>']
    for doc in result:
        body.append('<h2>' + html.escape(Path(doc['file']).name) + '</h2>')
        for page in doc['pages']:
            body.append(f"<details><summary>Seite {page['page']} · {page['characters']} Zeichen · {page['reader_rows']} Leserzeilen · {page['occurrences']} Reifenvorkommen</summary>")
            for i, line in enumerate(page['lines'], 1):
                text = html.escape(line['text'])
                notes = html.escape(', '.join(m['status'] for m in line['occurrences']))
                body.append(f'<pre>{i}: {text}</pre>' + (f'<p class="warn">{notes}</p>' if notes else ''))
            body.append('</details>')
    (args.out / 'abdeckung.html').write_text('\n'.join(body), encoding='utf-8')
    print(json.dumps({'documents': len(result), 'pages': sum(len(d['pages']) for d in result)}))


if __name__ == '__main__':
    main()
