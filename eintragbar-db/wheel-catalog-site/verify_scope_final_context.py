"""Link visually read OCR fragments to their printed context and explicit native sections."""
from collections import defaultdict
from contextlib import closing
import json
import re
import sqlite3

import catalog
from reconcile_information import j
from verify_remaining_scope import RESULT, REPORT, normalized
from verify_scope_paragraphs import update


def overlap(a,b):
    return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))


def ocr_context(db):
    for i in db.execute("""SELECT q.*,v.transcription FROM scope_review_open q JOIN ocr_line_visual_review v USING(item)
                          WHERE q.kind='ocr_line'""").fetchall():
        box=json.loads(i['bbox'])
        text=i['transcription']
        other=db.execute("""SELECT id,kind,literal,bbox,value,lines FROM inventory_item
                            WHERE document=? AND page=? AND kind IN ('native_line','drawing_reading')
                              AND bbox IS NOT NULL""",(i['document'],i['page'])).fetchall()
        context=[]
        field=None
        for r in other:
            literal=normalized(r['literal'])
            b=json.loads(r['bbox'])
            if r['kind']=='drawing_reading':
                name=json.loads(r['value'])['kind']
                if text=='x [mm]' and name=='arch_reference' and overlap(b,box)>0:
                    context.append(r)
                    field='wheel_arch_coordinate_reference'
                elif text.startswith(('Bereich 30 Grad','Zu Auflage 243','Zu Aufl age')) and 'panel_' in name and overlap(b,box)>0:
                    context.append(r)
                    field='illustrated_coverage_not_vehicle_assignment'
            elif overlap(b,box)>0:
                if text.startswith('zu den im Gutachten') and text in literal and literal.startswith('Hinweisblatt '):
                    context.append(r)
                    field='illustration_condition_index'
                elif text.startswith('Die nachfolgenden Bilder') and text==literal:
                    n=json.loads(r['lines'])[0]
                    continuation=[x for x in other if x['kind']=='native_line' and json.loads(x['lines'])==[n+1]
                                  and normalized(x['literal'])=='Radabdeckungsauflagen beschrieben sind.']
                    if len(continuation)==1:
                        context.extend([r,*continuation])
                        field='illustration_introduction'
                elif text.startswith('TÜV AUSTRIA') and literal.startswith('TÜV AUSTRIA GMBH') and 'A-1230 WIEN' in literal:
                    context.append(r)
                    field='issuer_footer'
        if context and field:
            why='The visual crop remains a fragment. A same-page printed line or illustrated panel supplies its full field context; both locations are retained.'
            update(db,i['item'],'fragment_context_bound',field,text,why,{'context_items':[x['id'] for x in context]},
                   [(x['id'],'same_page_fragment_context') for x in context])
            db.execute('UPDATE ocr_line_visual_review SET scope=?,reason=? WHERE item=?',(field,why,i['item']))


SECTION_LABELS={
 'wuchtgewichte':'balancing_weights','allgemeine reifenhinweise':'general_tire_notes',
 'ersatzrad':'spare_wheel','allgemeine radhinweise':'general_wheel_notes',
 'verwendungsbereich':'vehicle_application_section',
 'v. unterlagen und anlagen:':'report_annex_section','v.1. verwendungsbereichsanlagen:':'vehicle_application_annex_section',
 'v.2. allgemeine hinweise:':'general_notes_annex_section','v.3. technische unterlagen:':'technical_document_annex_section',
 'prüfungen und prüfergebnisse':'testing_section','typ(en): abe / eg-genehmigung(en):':'vehicle_identity_headers',
 'fahrzeugtyp betriebserlaubnis kw reifen radgrösse radaus- hinweise':'application_headers',
 'führung':'possible_word_fragment',
}
PATTERNS=[
 ('issuer_footer',r'^TÜV AUSTRIA GMBH\s+[·•]\s+RÄDER- UND REIFENPRÜFUNG\s+[·•]\s+DEUTSCHSTRA(?:SS|ß|ẞ)E 10\s+[·•]\s+(?:A-)?1230 WIEN$'),
 ('technical_report_title',r'^(?:Anhang zum )?Teilegutachten nach Anlage XIX zu §19\.3 STVZO$'),
 ('test_lab_accreditation',r'^Akkreditiert nach DIN EN ISO/IEC 17025:\s*D-PL-\d+-\d+-\d+$'),
 ('report_file_reference',r'^Nr\.\s*:\s*RZ-\d+-[A-Z]\d+-\d+$'),
 ('report_annex_number',r'^Anlage-Nr\.\s*:\s*\d+$'),
 ('applicant',r'^(?:Antragsteller|Auftraggeber)\s*:\s*(?:AD VIMOTION|ALCAR WHEELS) GmbH$'),
 ('general_note_reference',r'^siehe Anlage:\s*Allgemeine Hinweise$'),
 ('technical_document_reference',r'^siehe Anlage:\s*Technische Unterlagen$'),
 ('illustration_condition_index',r'^Hinweisblatt zu den im Gutachten genannten (?:Radabdeckungsauflagen|Nacharbeitsauflagen) Nr\..*$'),
]


def lines(db,src):
    all_items=defaultdict(list)
    for r in db.execute("""SELECT i.id,i.document,i.page,i.lines,i.bbox,i.source_key,
        coalesce(f.decoded_literal,i.literal) reading FROM inventory_item i LEFT JOIN font_decoding f ON i.id=f.item
        WHERE i.kind='native_line' ORDER BY i.document,i.page"""):
        all_items[r['document'],r['page']].append(r)
    page_rows={}
    for k,items in all_items.items():
        page_rows[k]=sorted(items,key=lambda r:json.loads(r['lines'])[0])
    pending={r['item']:r for r in db.execute("SELECT * FROM scope_review_open WHERE kind='native_line'")}
    for k,items in page_rows.items():
        for n,i in enumerate(items):
            ident=i['id']
            if ident not in pending:
                continue
            lit=normalized(i['reading'])
            scope='source_text_scope_only'
            role=SECTION_LABELS.get(lit.casefold())
            refs=[]
            if role=='possible_word_fragment':
                role=None
            if not role:
                for label,pat in PATTERNS:
                    if re.fullmatch(pat,lit,re.I):
                        role=label
                        break
            if not role and re.fullmatch(r'Technologiezentrum Typprüfstelle Lambsheim [-–] Königsberger Straße 20d [-–] D-67245 Lambsheim',lit):
                role='testing_office_address'
            if not role and lit in (':','ee','MMoobbiilliittäätt'):
                continue
            if role:
                update(db,ident,'field_bound',scope,lit,
                       'Complete printed section title, cross-reference or metadata. Application remains limited to the document context.',
                       {'role':role},refs)
                continue
            if not i['bbox'] or not lit or len(lit)<3:
                continue
            x,y,u,v=json.loads(i['bbox'])
            if x>75 or x<58:
                continue
            # These printed headings introduce document-wide guidance, not vehicle rows.
            for previous in reversed(items[max(0,n-13):n]):
                title=normalized(previous['reading'])
                label=SECTION_LABELS.get(title.casefold())
                if label not in {'balancing_weights','general_tire_notes','spare_wheel','general_wheel_notes'}:
                    continue
                if not previous['bbox'] or y-json.loads(previous['bbox'])[1]>160:
                    break
                q=items.index(previous,n-13 if n>=13 else 0,n)
                body=[r for r in items[q+1:n+1] if normalized(r['reading']) and r['bbox'] and json.loads(r['bbox'])[2]>28]
                if any(SECTION_LABELS.get(normalized(r['reading']).casefold()) or re.match(r'^[A-Z0-9]{3}\)|^[IVX]+\.',normalized(r['reading'])) for r in body[:-1]):
                    break
                if not body:
                    break
                prev_end=previous
                contiguous=True
                for current in body:
                    py=json.loads(prev_end['bbox'])[1]
                    b=json.loads(current['bbox'])
                    if not (0<b[1]-py<23 and abs(b[0]-x)<4):
                        contiguous=False
                        break
                    prev_end=current
                if not contiguous:
                    break
                update(db,ident,'field_bound','printed_general_notes_section',lit,
                       'Contiguous, aligned printed text follows the cited general-notes subheading without an intervening section or condition code.',
                       {'role':label},[(previous['id'],'same_printed_general_notes_heading')])
                break


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(RESULT)) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            ocr_context(db)
            lines(db,src)
            assert db.execute('SELECT count(*) FROM scope_review_with_source').fetchone()[0]==14489
            assert db.execute("SELECT count(*) FROM scope_review_open WHERE kind='table_cell'").fetchone()[0]==0
            assert db.execute("SELECT count(*) FROM ocr_line_visual_review").fetchone()[0]==168
            assert not db.execute('PRAGMA foreign_key_check').fetchall()
            assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['decisions']=[dict(r) for r in db.execute('SELECT kind,review_state,count(*) AS items FROM scope_review_with_source GROUP BY 1,2')]
        report['evidence_links']=db.execute('SELECT count(*) FROM item_scope_evidence').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

