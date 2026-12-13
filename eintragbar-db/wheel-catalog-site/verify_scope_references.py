"""Verify remaining headings, split margin glyphs, and physical condition references."""
from collections import defaultdict
from contextlib import closing
import json
import re
import sqlite3
import zlib

import catalog
from finish_information_audit import CID_DOC,decode
from verify_remaining_scope import RESULT,REPORT,normalized
from verify_scope_paragraphs import update


LABELS=[
 ('trade_name',r'^(?:Verkaufsbezeichnung|Handelsbez\.)\s*:\s*(\S.*)$','printed_vehicle_subsection'),
 ('vehicle_type',r'^Fahrzeugtyp\s*:\s*(\S.*)$','printed_vehicle_subsection'),
 ('vehicle_variant',r'^Variante\(n\)\s*:\s*(\S.*)$','printed_vehicle_subsection'),
 ('type_approval',r'^Genehm\.Nr\.\s*:\s*(\S.*)$','printed_vehicle_subsection'),
 ('vehicle_manufacturer',r'^Verwendungsbereich/Fz-Hersteller\s*:\s*(\S.*)$','printed_vehicle_subsection'),
 ('applicant_and_revision',r'^Antragsteller:\s*(\S.+\sStand:\s*\d{2}\.\d{2}\.\d{4})$','report_administrative'),
 ('manufacturer',r'^Hersteller\s*:?\s+((?:AD Vimotion|ALCAR WHEELS)\s+GmbH)$','report_administrative'),
 ('manufacturer_supplier',r'^Fertiger/Zulieferer\s*:?\s+(\S.+)$','report_administrative'),
 ('annex_and_report_number',r'^(Anlage\s+\d+\s+zum Prüfbericht Nr\.\s*\d+(?:\s+\(.*\))?)$','report_administrative'),
 ('report_page_number',r'^Seite\s*:?\s*(\d+\s+von\s+\d+)$','report_administrative'),
 ('test_subject',r'^Prüfgegenstand\s*:?\s+(PKW-Sonderrad\s+.+)$','report_form_value_only'),
 ('test_reference_number',r'^Nummer\s*:?\s*(\d{2}-\d{4}-[A-Z]\d{2}-V\d{2})$','report_administrative'),
 ('wheel_type',r'^Teiletyp\s*:\s*(\S.*)$','report_form_value_only'),
 ('accessory',r'^Zubehör\s*:\s*(\S.*)$','printed_accessory_declaration'),
 ('version_stamp',r'^V\s*:\s*(\d{2}\.\d{2}\.\d{4})$','report_administrative'),
]
HEADINGS={
 'technologiezentrum typprüfstelle lambsheim - königsberger straße 20d - d-67245 lambsheim':'testing_office_address',
 'prüfergebnis':'test_result_section','auflagen':'conditions_heading','abe/ewg-nr.':'type_approval_heading',
 'fahrzeug-typ hinweise hinweise':'application_header_continuation',
 'berichtart berichtnummer datum technischer dienst':'supporting_documents_header',
 'nr. art der befestigungsmittel bund anzugsmoment (nm) schaftlänge (mm)':'fastener_table_header',
 'rad zentrierring in kg in mm datum':'wheel_table_header_continuation',
 'kennzeichnung kennzeichnung in mm last umf. fertig':'wheel_table_header_continuation',
 'ausführung ausführungsbezeichnung mittenl zentrierring- zul. zul. gültig':'wheel_table_header_continuation',
 'och werkstoff rad- abroll ab':'wheel_table_header_continuation',
}
HEADER_TABLES={'83c97c8','8c5e86f','1ab0392','20771db','063dcbe','f696ef6'}


def attach_references(db,src):
    lookup={}
    for r in db.execute("SELECT * FROM scope_condition_text WHERE code IS NOT NULL"):
        k=(r['document'],r['page'],r['code'],normalized(r['literal']))
        lookup.setdefault(k,[]).append(r['id'])
    evidence=defaultdict(set)
    for r in src.execute("""SELECT e.table_id,e.row_index,e.field,e.document,e.cell_id,e.literal
        FROM application_evidence e WHERE e.cell_id IS NOT NULL AND e.method='direct_cell'"""):
        evidence[tuple(r[:3])].add((r[3],r[4],r[5]))
    cells={r['source_key']:r for r in db.execute("SELECT id,source_key,document,page,literal FROM inventory_item WHERE kind='table_cell'")}
    conflicts=defaultdict(set)
    picks=[]
    for row in src.execute("""SELECT a.*,t.document FROM application_condition_review a
        JOIN category_table t ON t.id=a.table_id WHERE a.state IN ('unique_same_pdf_candidate','same_pdf_glossary_paragraph')"""):
        defs=json.loads(row['definitions'])
        if len(defs)!=1:
            continue
        f=defs[0]
        doc=row['document']
        code=row['code']
        if doc!=f.get('document') or not f.get('literal'):
            continue
        literal=normalized(f['literal'])
        conflicts[doc,code].add(literal)
        ids=lookup.get((doc,f['page'],code,literal),[])
        if len(ids)!=1:
            continue
        k=row['table_id'],row['row_index'],row['field']
        ev=evidence[k]
        if len(ev)!=1:
            continue
        ed,cell_key,cell_lit=next(iter(ev))
        cell=cells.get(cell_key)
        token=r'(?<![A-Za-z0-9])'+re.escape(code)+r'(?![A-Za-z0-9])'
        if ed!=doc or not cell or cell['document']!=doc or not cell_lit or not cell['literal']:
            continue
        if not re.search(token,cell_lit) or not re.search(token,cell['literal']):
            continue
        picks.append((doc,code,ids[0],k,cell['id']))
    for doc,code,pid,key,item in picks:
        if len(conflicts[doc,code])==1:
            db.execute('INSERT OR IGNORE INTO scope_condition_row_reference VALUES(?,?,?,?,?)',(pid,*key,item))
    db.execute("""UPDATE item_scope_review SET scope='document_local_condition_with_physical_row_references',
      reason='Exact condition text, same-document definition uniqueness and the printed code in the cited physical application cell support the row links. Axle and additional qualifiers remain as printed.'
      WHERE scope='document_local_coded_condition_only' AND json_extract(structured,'$.paragraph_id')
        IN (SELECT paragraph FROM scope_condition_row_reference)""")


def final_lines(db,src):
    for i in db.execute("SELECT * FROM scope_review_open WHERE kind='table_cell'").fetchall():
        x=json.loads(i['structured'])['slots']
        if not x:
            continue
        t,r,c=x[0]
        if t[:7] in HEADER_TABLES and r==0 and c==4 and i['reviewed_literal']=='Radgröße':
            reason='The printed table heading identifies the wheel size column.'
            update(db,i['item'],'header_bound','table_header','Radgröße',reason,{'role':'wheel_size_header'})
            db.execute('INSERT INTO scope_cell_role VALUES(?,?,?,?,?,?,?,?)',(i['item'],t,r,c,'wheel_size_header','table_header','Radgröße','{}'))
    by_page=defaultdict(dict)
    for r in db.execute("""SELECT i.id,i.document,i.page,i.source_key FROM inventory_item i
        WHERE i.kind='table_cell' AND (i.id IN (SELECT item FROM field_binding)
            OR i.id IN (SELECT item FROM scope_cell_role WHERE scope<>'layout'))"""):
        raw=src.execute('SELECT char_members FROM category_cell WHERE id=?',(r['source_key'],)).fetchone()[0]
        for gid in json.loads(zlib.decompress(raw)):
            by_page[r['document'],r['page']].setdefault(gid,set()).add(r['id'])
    cache={}
    pending=db.execute("""SELECT q.*,i.source_key,p.width FROM scope_review_open q
        JOIN inventory_item i ON i.id=q.item JOIN inventory_page p ON p.document=q.document AND p.page=q.page
        WHERE q.kind='native_line' ORDER BY q.document,q.page""").fetchall()
    for i in pending:
        k=i['document'],i['page']
        if k not in cache:
            raw=src.execute('SELECT objects FROM page WHERE document=? AND number=?',k).fetchone()[0]
            cache[k]={x['seq']:x for x in json.loads(zlib.decompress(raw))['chars']}
        raw=src.execute('SELECT members FROM block WHERE id=?',(i['source_key'],)).fetchone()[0]
        significant=[]
        margin=[]
        for gid in json.loads(zlib.decompress(raw)):
            g=cache[k][gid]
            literal=decode(g['text']) if k[0]==CID_DOC else g['text']
            if not literal.strip():
                continue
            b=g['bbox']
            if (b[2]<27 or b[0]>i['width']-27) and re.fullmatch(r'[\d§*.-]+',literal):
                margin.append({'glyph':gid,'text':literal,'bbox':b})
            else:
                significant.append(g)
        text=normalized(''.join(g['text'] if k[0]!=CID_DOC else decode(g['text']) for g in sorted(significant,key=lambda g:g['seq'])))
        # Retain source word spacing from the line unless an exact margin split is needed.
        original=i['reviewed_literal']
        if margin:
            parts=[(g['bbox'][0],decode(g['text']) if k[0]==CID_DOC else g['text']) for g in sorted(significant,key=lambda g:g['seq'])]
            text=normalized(''.join(v for _,v in parts))
        else:
            text=normalized(original)
        covered=by_page[k]
        matches={c for g in significant for c in covered.get(g['seq'],())}
        if significant and all(g['seq'] in covered for g in significant):
            update(db,i['item'],'field_bound','physical_cells_only',original,
                   'Every non-margin native glyph belongs to a field-bound table cell. Margin fragments have separate coordinates.',
                   {'margin_glyphs':margin},[(c,'exact_body_glyph_membership') for c in matches])
            continue
        if not significant and margin:
            update(db,i['item'],'layout_recorded','page_margin',original,
                   'All significant glyphs are isolated margin fragments with explicit coordinates.',{'margin_glyphs':margin})
            continue
        key=text.casefold()
        if key in HEADINGS:
            update(db,i['item'],'field_bound','printed_heading_or_report_footer',original,
                   'The complete source text matches the printed heading or report footer.',{'role':HEADINGS[key],'margin_glyphs':margin})
            continue
        for field,pattern,scope in LABELS:
            m=re.fullmatch(pattern,text)
            if m:
                update(db,i['item'],'field_bound',scope,original,
                       'Explicit source label identifies the value. Any vehicle range beyond this printed subsection requires its application row.',
                       {'role':field,'value':m[1],'margin_glyphs':margin})
                break


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(RESULT)) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            attach_references(db,src)
            final_lines(db,src)
            assert db.execute('SELECT count(*) FROM scope_review_with_source').fetchone()[0]==14489
            assert db.execute("SELECT count(*) FROM scope_review_with_source WHERE bbox IS NULL OR trim(reason)=''").fetchone()[0]==0
            assert not db.execute('PRAGMA foreign_key_check').fetchall()
            assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['decisions']=[dict(r) for r in db.execute('SELECT kind,review_state,count(*) AS items FROM scope_review_with_source GROUP BY 1,2')]
        report['cell_scopes']=dict(db.execute('SELECT scope,count(*) FROM scope_cell_role GROUP BY scope'))
        report['explicit_condition_row_references']=db.execute('SELECT count(*) FROM scope_condition_row_reference').fetchone()[0]
        report['conditions_with_physical_row_references']=db.execute('SELECT count(DISTINCT paragraph) FROM scope_condition_row_reference').fetchone()[0]
        report['evidence_links']=db.execute('SELECT count(*) FROM item_scope_evidence').fetchone()[0]
        report['source_catalog_sha256']=__import__('hashlib').sha256(catalog.DB.read_bytes()).hexdigest()
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':
    main()


