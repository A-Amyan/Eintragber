"""Source-shape admission checks; these do not authenticate a document."""
from contextlib import closing
from pathlib import Path
import json
import re
import sqlite3
import zlib
from schema_rules_runtime import margin_approval,source_admission,classifier_guard
import schema_alignment as a

SQL="""CREATE TABLE IF NOT EXISTS schema_document_admission(
 document TEXT PRIMARY KEY,markers TEXT,features TEXT,abe_head TEXT,abe_footer TEXT,
 state TEXT,evidence TEXT,reason TEXT);"""
OWN=[r'Eintragbar\s*[·|]\s*Auftragsblatt',r'\beintragbar\.de\b',
     r'Datenstand\s+\d{4}-\d{2}-\d{2}',r'Erfasst sind zurzeit die Räder von']
FEATURES={'legal_basis':r'§\s*(?:19|22)|StVZO|ECE|UN.R124',
          'subject':r'Prüfgegenstand|Teilegutachten|Sonderrad|Radtyp|Fahrzeugteil',
          'issuer':r'Hersteller|Auftraggeber|Fertiger'}
def check_all(src,out):
    from schema_spec import load_specs
    configured=load_specs()['01_erkennung.yaml']['data']['einlass']['eigene_ausgabe']['marken']
    own_patterns=[item['muster'] for item in configured]
    out.executescript(SQL);bad=[]
    with out:
        for doc, in src.execute('SELECT id FROM web_document'):
            lines=[a.line(src,r) for r in src.execute("SELECT * FROM block WHERE document=? AND kind NOT LIKE 'ocr_%' ORDER BY page,seq",(doc,))]
            text=a.norm(' '.join(v['literal'] for v in lines))
            markers=[p for p in own_patterns if re.search(p,text,re.I)]
            found={k:bool(re.search(pattern,text,re.I)) for k,pattern in FEATURES.items()}
            heads=set();feet=set();proof=[];feature_seen=set()
            for line in lines:
                clean=a.norm(line['literal'])
                for name,pattern in FEATURES.items():
                    if name not in feature_seen and re.search(pattern,clean,re.I):
                        proof.append(dict(line,feature=name));feature_seen.add(name)
                if line['page']==1:
                    for m in re.finditer(r'ABE(?:\s*-?\s*Nr\.?)?\s*(\d{5})\b',clean,re.I):heads.add(m[1]);proof.append(line)
                for m in re.finditer(r'§\s*22\s+(\d{5})\s*\*',clean):feet.add(m[1]);proof.append(line)
            for page,packed in src.execute('SELECT number,objects FROM page WHERE document=?',(doc,)):
                footer=margin_approval(json.loads(zlib.decompress(packed))['chars'],lambda text:a.decode(text,doc))
                if footer:
                    feet.add(footer['approval'])
                    proof.append(dict(document=doc,page=page,lines='[]',bbox=a.j(footer['bbox']),literal=footer['literal'],
                                      glyph_ids=footer['glyph_ids'],duplicate_overprint_ids=footer['duplicate_overprint_ids'],method=footer['method']))
            checked=source_admission(text,own_patterns,FEATURES,heads,feet)
            family_headers=[];ambiguous_tables=[]
            for table in src.execute('SELECT * FROM category_table WHERE document=?',(doc,)):
                cells=a.cells(src,table)
                for n in range(4):
                    part=[c for c in cells if c['row_index']==n]
                    roles0=[a.role(c['raw']) for c in part]
                    if 'power' in roles0 and ('identity' in roles0 or 'trade_name' in roles0) and roles0.count('tire')!=1:
                        ambiguous_tables.append(dict(table_id=table['id'],page=table['page'],header_row=n,
                                                     tire_columns=roles0.count('tire'),roles=roles0))
                head,roles,family=a.classify(cells)
                if family:family_headers.append(family)
            role=classifier_guard(text,bool(family_headers),bool(re.search('Raddaten|Radgröße|Radtyp|Sonderrad',text,re.I)),False)
            if role=='general_part_no_fitment_rows' and len({m[0] for m in a.TIRE.finditer(text)})>3:
                role='unknown_quarantine_no_import'
            rejected=checked['rejected'] or role=='unknown_quarantine_no_import' or len(set(family_headers))>1 or bool(ambiguous_tables)
            proof.extend(dict(document=doc,method='ambiguous_application_header',**p) for p in ambiguous_tables)
            state='rejected_own_output_or_identity_shape' if rejected else 'accepted_source_shape_not_authentication'
            reason=('Own output, missing source characteristics or conflicting explicit approval identifiers.' if rejected else
                    'At least one source feature found; missing features: '+', '.join(checked['missing_features'])+'; identity check: '+checked['identity']+'; intake role: '+role+'. Source shape is not authenticity.')
            out.execute('INSERT OR REPLACE INTO schema_document_admission VALUES(?,?,?,?,?,?,?,?)',
                        (doc,a.j(markers),a.j(found),a.j(sorted(heads)),a.j(sorted(feet)),state,a.j(proof),reason))
            if rejected:bad.append(doc)
    return bad
def main():
    with closing(sqlite3.connect(a.SOURCE.as_uri()+'?mode=ro',uri=True)) as src,closing(sqlite3.connect(a.OUT)) as out:
        src.row_factory=out.row_factory=sqlite3.Row
        bad=check_all(src,out)
        assert not bad,bad
        with out:
            out.execute('INSERT OR REPLACE INTO schema_gap_review VALUES(?,?,?,?,?)',
              ('source_admission_and_identity','No recorded Schema admission gate for this frozen corpus','implemented',
               a.j(dict(documents=54,rejected=len(bad))),
               'Own-output text markers, source features and explicitly readable ABE head/footer identifiers checked. Source shape is not an authenticity proof.'))
        print(a.j(dict(documents=54,rejected=bad)))
if __name__=='__main__':main()

