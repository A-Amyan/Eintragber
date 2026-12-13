from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3

APPLICATION = 'eintragbar-extraktor-v1'
SCHEMA = '''
CREATE TABLE IF NOT EXISTS metadata(key TEXT PRIMARY KEY,value TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS document(
 hash TEXT PRIMARY KEY,path TEXT NOT NULL,version TEXT NOT NULL,status TEXT NOT NULL,
 pages INTEGER NOT NULL DEFAULT 0,families TEXT NOT NULL DEFAULT '[]',error TEXT);
CREATE TABLE IF NOT EXISTS page(
 document TEXT NOT NULL REFERENCES document(hash),number INTEGER NOT NULL,
 width REAL NOT NULL,height REAL NOT NULL,layout TEXT NOT NULL,objects BLOB,
 status TEXT NOT NULL,PRIMARY KEY(document,number));
CREATE TABLE IF NOT EXISTS block(
 id TEXT PRIMARY KEY,document TEXT NOT NULL,page INTEGER NOT NULL,seq INTEGER NOT NULL,
 kind TEXT NOT NULL,raw TEXT NOT NULL,bbox TEXT NOT NULL,members BLOB NOT NULL,
 state TEXT NOT NULL DEFAULT 'uninterpreted',
 FOREIGN KEY(document,page) REFERENCES page(document,number));
CREATE TABLE IF NOT EXISTS fact(
 id TEXT PRIMARY KEY,document TEXT NOT NULL REFERENCES document(hash),
 kind TEXT NOT NULL,value TEXT NOT NULL,evidence TEXT NOT NULL,origin TEXT NOT NULL,
 rule_version TEXT NOT NULL,state TEXT NOT NULL DEFAULT 'unreviewed');
CREATE TABLE IF NOT EXISTS fact_block(
 fact TEXT NOT NULL REFERENCES fact(id) ON DELETE CASCADE,
 block TEXT NOT NULL REFERENCES block(id),PRIMARY KEY(fact,block));
CREATE TABLE IF NOT EXISTS fact_evidence_order(
 fact TEXT NOT NULL REFERENCES fact(id) ON DELETE CASCADE,
 block TEXT NOT NULL REFERENCES block(id),position INTEGER NOT NULL,
 PRIMARY KEY(fact,position),UNIQUE(fact,block));
CREATE TABLE IF NOT EXISTS finding(
 id TEXT PRIMARY KEY,document TEXT NOT NULL REFERENCES document(hash),
 kind TEXT NOT NULL,detail TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS job(
 id TEXT PRIMARY KEY,document TEXT NOT NULL REFERENCES document(hash),
 payload TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'pending',attempts INTEGER NOT NULL DEFAULT 0,
 lease_until REAL NOT NULL DEFAULT 0,next_attempt REAL NOT NULL DEFAULT 0,
 last_error TEXT,model TEXT,prompt_version TEXT,response TEXT);
CREATE TABLE IF NOT EXISTS decision(
 id INTEGER PRIMARY KEY,fact TEXT NOT NULL REFERENCES fact(id),
 action TEXT NOT NULL,reviewer TEXT NOT NULL,reason TEXT NOT NULL,created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
CREATE TABLE IF NOT EXISTS run(
 id INTEGER PRIMARY KEY,version TEXT NOT NULL,status TEXT NOT NULL,
 completed INTEGER NOT NULL DEFAULT 0,errors INTEGER NOT NULL DEFAULT 0,
 started TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,finished TEXT);
CREATE INDEX IF NOT EXISTS ix_block_doc ON block(document,page,seq);
CREATE INDEX IF NOT EXISTS ix_fact_doc ON fact(document,state);
CREATE INDEX IF NOT EXISTS ix_fact_block_block ON fact_block(block,fact);
CREATE INDEX IF NOT EXISTS ix_job_status ON job(status,next_attempt);
'''


def stable(*parts):
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def filehash(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1048576), b''):
            h.update(chunk)
    return h.hexdigest()


def connect(path):
    p = Path(path).resolve()
    if p.exists():
        # Immutable read performs no journal recovery. It only verifies our
        # persistent application marker before a normal connection may recover
        # an interrupted transaction. Foreign databases remain untouched.
        with closing(sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1', uri=True)) as old:
            try:
                identity = old.execute("SELECT value FROM metadata WHERE key='application'").fetchone()
            except sqlite3.DatabaseError as e:
                raise ValueError('Keine Extraktor-Datenbank') from e
            if identity != (APPLICATION,):
                raise ValueError('Fremde Datenbank wird nicht verändert')
    p.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(p, timeout=30)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript(SCHEMA)
    db.execute('INSERT OR IGNORE INTO metadata VALUES(?,?)', ('application', APPLICATION))
    db.commit()
    return db


def add_fact(db, doc, kind, value, evidence, block_ids, version, origin='deterministic'):
    if not evidence.strip() or not block_ids:
        raise ValueError('Fakt ohne Beleg')
    sources = [db.execute('SELECT document,raw FROM block WHERE id=?', (b,)).fetchone() for b in block_ids]
    if any(b is None or b['document'] != doc for b in sources):
        raise ValueError('Ungültiger Quellenbezug')
    if evidence not in '\n'.join(b['raw'] for b in sources):
        raise ValueError('Beleg nicht wörtlich in Quellblöcken')
    fid = stable(doc, kind, value, evidence, block_ids, version, origin)
    db.execute('INSERT OR IGNORE INTO fact VALUES(?,?,?,?,?,?,?,?)',
        (fid, doc, kind, json.dumps(value, ensure_ascii=False, sort_keys=True), evidence, origin, version, 'unreviewed'))
    db.executemany('INSERT OR IGNORE INTO fact_block VALUES(?,?)', [(fid,b) for b in block_ids])
    db.executemany('INSERT OR IGNORE INTO fact_evidence_order VALUES(?,?,?)',[(fid,b,i) for i,b in enumerate(block_ids)])
    return fid


def evidence_blocks(db,fid):
    """Retain quotation order even when a visual correction was appended later."""
    return list(db.execute('''SELECT b.* FROM fact_block fb JOIN block b ON b.id=fb.block
        LEFT JOIN fact_evidence_order o ON o.fact=fb.fact AND o.block=fb.block
        WHERE fb.fact=? ORDER BY coalesce(o.position,1000000000),b.page,b.seq''',(fid,)))
