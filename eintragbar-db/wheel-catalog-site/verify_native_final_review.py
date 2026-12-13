"""Assign remaining native lines only to source-proven text or report sections."""
from collections import defaultdict
from contextlib import closing
import json
import re
import sqlite3
import zlib

import catalog
from reconcile_information import j
from verify_workshop_final_review import DB,REPORT,norm

SCHEMA="""
CREATE TABLE native_line_followup(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,state TEXT NOT NULL,literal TEXT NOT NULL,
 role TEXT,reason TEXT NOT NULL,related_items TEXT NOT NULL);
CREATE TABLE native_line_followup_anchor(
 item INTEGER REFERENCES native_line_followup,evidence INTEGER REFERENCES inventory_item,role TEXT NOT NULL,
 PRIMARY KEY(item,evidence,role));
CREATE VIEW native_line_followup_with_source AS
 SELECT i.document,d.filename,i.page,i.lines,i.bbox,i.literal AS source_literal,p.image_sha256,r.*
 FROM native_line_followup r JOIN inventory_item i ON i.id=r.item
 JOIN inventory_document d USING(document) JOIN inventory_page p USING(document,page);
"""

SECTION={
 '0. hinweise':'report_general_notes', 'allgemeine anforderungen':'general_requirements',
 'allgemeine reifenhinweise':'general_tire_notes','durchgeführte prüfungen':'tests_performed',
 'fahrwerksfestigkeit':'chassis_strength_test','ergebnis der prüfungen':'test_results',
 'prüfort und prüfdatum':'test_place_and_date','prüfungen':'inspection_section',
 'prüfgegenstand pkw-sonderrad':'tested_product','kennzeichnungen':'marking_section',
 'allgemeine hinweise':'report_general_notes','verwendungsbereich':'vehicle_application_section',
 'wuchtgewichte':'balancing_weights','ersatzrad':'spare_wheel','allgemeine radhinweise':'general_wheel_notes',
}
EXTENDED={
 'report_general_notes':28,'general_requirements':6,'general_tire_notes':35,
 'tests_performed':7,'chassis_strength_test':5,'test_results':9,'balancing_weights':5,
 'spare_wheel':5,'general_wheel_notes':6,
}
LABELS=[
 ('inspection_office_address',r'(?:A-1030 Wien|(?:TÜV AUSTRIA GMBH .+ )?Räder- und Reifenprüfung A-1230 Wien|73760 Scharnhausen- Osterfildern/ Esslingen|45307 Essen|Liebigstr\. 27)'),
 ('technical_office_id',r'Technischer Dienst: KBA\s*[–-]\s*P\s*\d{5}-\d{2}'),
 ('inspection_office_name',r'IFM\s*-\s*(?:Institut für Fahrzeugtechnik und Mobilität|Geschäftsstelle Essen)'),
 ('report_identifier',r'Nr\.\s*:\s*(?:RA|RZ)-[\dA-Z-]+'),
 ('annex_number_label',r'Anlage-Nr\.\s*:'),
 ('inspection_office_name',r'TÜV AUSTRIA GMBH\s*[·•]\s*RÄDER- UND REIFENPRÜFUNG\s*[·•]\s*DEUTSCHSTRA(?:SS|ß|ẞ)E 10\s*[·•]\s*A-1230 WIEN'),
 ('vehicle_manufacturer_selector',r'Fahrzeughersteller oder Marke\s*:\s*[A-ZÄÖÜ][A-Za-zÄÖÜäöü .-]+'),
 ('report_type',r'T\s+e\s+i\s+l\s+e\s+g\s+u\s+t\s+a\s+c\s+h\s+t\s+e\s+n'),
 ('centring_type',r'Zentrierart\s+Mittenzentrierung'),
 ('manufacturer_marking',r'Herstellerzeichen\s+AD VIMOTION'),
 ('manufacture_date_label',r'Herstelldatum\s+Monat und Jahr'),
 ('wheel_coating',r'Korrosionsschutz\s*:\s*Mehrschicht-Einbrennlackierung'),
 ('wheel_dimensions_heading',r'(?:Mittenloch-ø \(mm\) \(kg\)|Rad Zentrierring \(kg\) \(mm\) datum|Kennzeichnung Kennzeichnung \(mm\) last umf\. Fertig|führung Lochkreis- \(mm\)/ tiefe last \(mm\))'),
]
STOP=re.compile(r'^(?:(?:[A-Z0-9]{3,5})[.)]\s|(?:[IVX]+(?:\.\d+)?)\.\s|(?:Fahrzeugtyp|Verkaufsbezeichnung|Auflagen|Fahrzeughersteller|Seite|Hersteller:)\b)',re.I)


def save(out,i,state,literal,role,reason,refs=()):
    out.execute('INSERT INTO native_line_followup VALUES(?,?,?,?,?,?)',
                (i,state,literal,role,reason,j([e for e,_ in refs])))
    out.executemany('INSERT OR IGNORE INTO native_line_followup_anchor VALUES(?,?,?)',((i,e,p) for e,p in refs))


def review(src,out):
    pending={r['item']:r for r in out.execute("SELECT * FROM scope_review_open WHERE kind='native_line'")}
    assert len(pending)==1236
    by_page=defaultdict(dict)
    for r in out.execute("""SELECT i.id,i.document,i.page,i.lines,i.bbox,i.source_key,coalesce(f.decoded_literal,i.literal) reading
        FROM inventory_item i LEFT JOIN font_decoding f ON f.item=i.id WHERE kind='native_line'"""):
        by_page[r['document'],r['page']][json.loads(r['lines'])[0]]=r
    condition={}
    for r in out.execute("""SELECT DISTINCT a.item,a.role,a.application,a.field,a.code,c.definition
                  FROM full_condition_anchor a JOIN full_application_condition c USING(application,field,code)
                  WHERE a.role<>'application_row' AND a.item IN (SELECT item FROM scope_review_open)"""):
        if r['item'] in pending:
            condition.setdefault(r['item'],[]).append(r)
    for (doc,page),rows in by_page.items():
        ordered=sorted(rows)
        for n in ordered:
            i=rows[n]
            ident=i['id']
            if ident not in pending:
                continue
            t=norm(i['reading'])
            decision=pending[ident]
            matches=condition.get(ident,[])
            exact={m['code'] for m in matches if m['role']=='condition_source'
                and any(t and t in norm(e.get('literal')) for e in json.loads(m['definition']))}
            if len(exact)==1:
                code=next(iter(exact))
                save(out,ident,'bound',t,'document_local_condition_'+code,
                     'The entire source line occurs within the same-document condition text and has an explicit source anchor.')
                continue
            if t=='Vorderachse Hinterachse' and any(x['role']=='conditional_table_header' for x in matches):
                save(out,ident,'bound',t,'conditional_front_rear_column_heading',
                     'The printed heading identifies the two columns of the conditional paired-tire table.')
                continue
            direct=SECTION.get(t.casefold())
            if not direct:
                direct=next((role for role,regex in LABELS if re.fullmatch(regex,t,re.I)),None)
            if direct:
                save(out,ident,'bound',t,direct,'The printed title or labeled literal identifies its report-level field.')
                continue
            if t=='MMoobbiilliittäätt':
                raw=src.execute("SELECT objects FROM page WHERE document=? AND number=?",(doc,page)).fetchone()[0]
                chars={x['seq']:x for x in json.loads(zlib.decompress(raw))['chars']}
                packed=src.execute('SELECT members FROM block WHERE id=?',(i['source_key'],)).fetchone()[0]
                unique={}
                for gid in json.loads(zlib.decompress(packed)):
                    x=chars[gid]
                    if x['text'].strip():
                        unique.setdefault((x['text'],tuple(round(z,1) for z in x['bbox'])),x)
                txt=''.join(x['text'] for x in sorted(unique.values(),key=lambda x:x['bbox'][0]))
                if txt=='Mobilität':
                    save(out,ident,'bound',txt,'issuer_artwork',
                         'Coincident duplicate PDF glyphs collapse to the printed issuer text Mobilität.')
                    continue
            if i['bbox'] and t and len(t)>12:
                x,y,u,v=json.loads(i['bbox'])
                for h in range(n-1,max(0,n-36),-1):
                    p=rows.get(h)
                    if not p:
                        continue
                    title=norm(p['reading'])
                    section=SECTION.get(title.casefold())
                    if section:
                        if section not in EXTENDED or n-h>EXTENDED[section] or not p['bbox']:
                            break
                        b=json.loads(p['bbox'])
                        if abs(x-b[0])>5 or not 0<y-b[1]<380:
                            break
                        group=[rows[q] for q in range(h+1,n+1) if q in rows and rows[q]['bbox'] and norm(rows[q]['reading']) and json.loads(rows[q]['bbox'])[2]>27]
                        if not group or any(STOP.match(norm(q['reading'])) for q in group):
                            break
                        previous=b
                        for q in group:
                            c=json.loads(q['bbox'])
                            if not (0<c[1]-previous[1]<32 and abs(c[0]-b[0])<9):
                                break
                            previous=c
                        else:
                            save(out,ident,'bound',t,section,
                                 'This aligned passage continues the cited printed heading on the same page. Its scope is this report section.',
                                 ((p['id'],'same_page_section_heading'),))
                            break
                        break
                    if STOP.match(title):
                        break
                else:
                    h=None
                exists=out.execute('SELECT 1 FROM native_line_followup WHERE item=?',(ident,)).fetchone()
                if exists:
                    continue
            context=json.loads(decision['structured'])
            reason=decision['reason']
            tag=context.get('reason_category','unassigned_text')
            if tag=='unassigned_text':
                reason='The literal and source position are retained. The line has no unique printed heading, complete matching condition, or proven application-field boundary.'
            save(out,ident,'open',t,None,reason)
    assert out.execute('SELECT count(*) FROM native_line_followup').fetchone()[0]==len(pending)


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            review(src,out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['native_lines']=dict(out.execute('SELECT state,count(*) FROM native_line_followup GROUP BY state'))
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report['native_lines']))


if __name__=='__main__':
    main()


