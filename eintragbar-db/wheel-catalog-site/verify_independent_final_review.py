"""Use an independent PDF reader and preserve reviewed document-context anchors."""
from collections import defaultdict
from contextlib import closing
from hashlib import sha256
import json
import re
import sqlite3

import pypdfium2 as pdfium
import catalog
from finish_information_audit import CID_DOC
from reconcile_information import j
from verify_ocr_final_review import norm as wordnorm
from verify_workshop_final_review import DB,REPORT,norm

SCHEMA="""
CREATE TABLE independent_ocr_text_check(
 document TEXT,page INTEGER,ordinal INTEGER,reader TEXT NOT NULL,text TEXT NOT NULL,
 bbox TEXT NOT NULL,state TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page,ordinal) REFERENCES ocr_disagreement_followup);
CREATE TABLE reviewed_native_margin(
 document TEXT,page INTEGER,literal TEXT NOT NULL,bbox TEXT NOT NULL,
 image_sha256 TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES inventory_page);
"""
EXACT={
 'befestigungsmittel':'fastener_heading','anzugsmoment':'torque_heading',
 'auflagen und hinweise':'conditions_heading','auftragsnummer':'report_job_heading',
 'der begutachtung zugrunde liegende unterlagen:':'supporting_documents_heading',
 'bezeichnung unterlagen datum / änderung / datum':'supporting_documents_columns',
 'aus- kennzeichnung rad/ zentrierring lochzahl/ einpress- rad- abrollumfang':'wheel_specification_columns',
 'spurverbreiterung innerhalb 2%':'reported_track_width_increase_limit',
 '2) nur zulässig an fahrzeugausführungen, die serienmäßig stahlräder verwenden dürfen.':'printed_steel_wheel_requirement',
 '1) einzuhalten sind die vorgaben des fahrzeugherstellers gem. wvta im bezug auf:':'printed_vehicle_manufacturer_requirements_heading',
 'die nachfolgenden bilder stellen die hilfsmittel zur erfüllung der radabdeckung dar, die in den':'bodywork_illustration_intro',
 'radabdeckungsauflagen beschrieben sind.':'bodywork_illustration_intro',
 '26b, 26p, 27b, 27i, 26n, 26j, 27f, 27h':'illustration_condition_index',
}
PAIRED=[
 ('report_validity_conditions',re.compile(r'Das Gutachten verliert seine Gültigkeit, wenn sich',re.I),
                         re.compile(r'eintreten, die die Begutachtungspunkte beeinflussen\.',re.I)),
 ('test_method',re.compile(r'Entsprechend den Kriterien des VdTÜV Merkblattes 751',re.I),
                         re.compile(r'Handlingsprüfungen durchgeführt\.',re.I)),
 ('issuer_accreditation_footer',re.compile(r'Der Technische Dienst Typprüfstelle Fahrzeuge/Fahrzeugteile',re.I),
                         re.compile(r'das Typgenehmigungsverfahren des KBA unter der Nummer KBA-P 00010-96 benannt\.',re.I)),
]


def pdf_check(src,out):
    by_doc=defaultdict(lambda:defaultdict(list))
    for w in out.execute("""SELECT * FROM ocr_disagreement_followup_with_source WHERE state='open' ORDER BY document,page,ordinal"""):
        by_doc[w['document']][w['page']].append(w)
    for doc,pages in by_doc.items():
        if doc==CID_DOC:
            continue
        raw=src.execute('SELECT pdf FROM source_pdf WHERE document=?',(doc,)).fetchone()[0]
        assert sha256(raw).hexdigest()==doc
        with pdfium.PdfDocument(raw) as pdf:
            for pg,words in pages.items():
                with closing(pdf[pg-1]) as page,closing(page.get_textpage()) as txt:
                    w,h=page.get_width(),page.get_height()
                    for r in words:
                        lines=json.loads(r['native_lines'])
                        prior=r['prior_native_literal']
                        if len(lines)!=1 or len(wordnorm(prior))<2:
                            continue
                        x,y,u,v=json.loads(r['ocr_bbox'])
                        prior_compact=wordnorm(prior)
                        proof=[]
                        for padx,pady in ((1,.55),(2,1),(3.2,1.05)):
                            box=[max(0,x-padx),max(0,y-pady),min(w,u+padx),min(h,v+pady)]
                            raw_text=txt.get_text_bounded(left=box[0],bottom=h-box[3],right=box[2],top=h-box[1])
                            if len(raw_text.splitlines())>1:
                                continue
                            if wordnorm(raw_text)==prior_compact:
                                proof.append((box,raw_text.strip()))
                        # Two nested source windows must produce the same spelling.
                        if len(proof)<2:
                            continue
                        box,literal=proof[-1]
                        reason='Two nested PDFium reading windows reproduce the native spelling at the same source line. The raster disagreement remains recorded as a separate observation.'
                        out.execute('INSERT INTO independent_ocr_text_check VALUES(?,?,?,?,?,?,?,?)',
                                    (doc,pg,r['ordinal'],'PDFium text geometry',literal,j(box),'native_spelling_corroborated',reason))
                        out.execute("""UPDATE ocr_disagreement_followup SET state='two_source_readers_agree',confirmed_literal=?,
                                     evidence_bbox=?,reason=? WHERE document=? AND page=? AND ordinal=?""",
                                    (literal,j(box),reason,doc,pg,r['ordinal']))


def bind(out,item,literal,role,reason,refs=()):
    out.execute('UPDATE native_line_followup SET state=?,literal=?,role=?,reason=?,related_items=? WHERE item=?',
                ('bound',literal,role,reason,j([i for i,_ in refs]),item))
    out.executemany('INSERT OR IGNORE INTO native_line_followup_anchor VALUES(?,?,?)',
                    ((item,i,r) for i,r in refs))


def text_context(out):
    all_rows=defaultdict(dict)
    for i in out.execute("""SELECT i.id,i.document,i.page,i.lines,i.bbox,
                     coalesce(f.decoded_literal,i.literal) AS reading,p.width,p.image_sha256
                     FROM inventory_item i LEFT JOIN font_decoding f ON f.item=i.id
                     JOIN inventory_page p USING(document,page) WHERE i.kind='native_line'"""):
        all_rows[i['document'],i['page']][json.loads(i['lines'])[0]]=i
    local={}
    for k,rows in all_rows.items():
        local[k]={n:(i,norm(i['reading'])) for n,i in rows.items()}
    phrases={}
    for k,rows in local.items():
        for n,(i,text) in rows.items():
            for label,first,last in PAIRED:
                if not first.search(text):
                    continue
                window=[(j,r,t) for j,(r,t) in rows.items() if n<=j<=n+8 and r['bbox'] and
                        json.loads(r['bbox'])[2]>27 and t]
                window.sort(key=lambda q:q[0])
                for m,(num,end,final) in enumerate(window):
                    if last.search(final):
                        part=window[:m+1]
                        if len(part)>=2 and all(abs(json.loads(r['bbox'])[0]-json.loads(i['bbox'])[0])<6 for _,r,_ in part):
                            for _,r,_ in part:
                                phrases[r['id']]=(label,i['id'],end['id'])
                        break
    reviewed_margins=set()
    for r in out.execute("SELECT * FROM native_line_followup_with_source WHERE state='open'").fetchall():
        k=r['document'],r['page']
        seq=json.loads(r['lines'])[0]
        item,text=local[k][seq]
        p=local[k].get(seq-1)
        box=json.loads(r['bbox'])
        refs=[]
        role=None
        why=None
        val=text
        if k[0].startswith(('0c23de1a','265e772e')) and box[2]<=20 and 337<=box[1] and box[3]<=538:
            role='watermark_fragment'
            why='The source image shows a rotated watermark, § 22 43737, Erweiterung 85. The report header separately prints N90. The margin does not change the application fields.'
            if k not in reviewed_margins:
                out.execute('INSERT INTO reviewed_native_margin VALUES(?,?,?,?,?,?)',
                            (*k,'§ 22 43737, Erweiterung 85',j([0,337,20,538]),item['image_sha256'],why))
                reviewed_margins.add(k)
        elif box[2]<=20 and re.fullmatch(r'[\d§*a-zA-Z.-]{1,7}',text):
            role='layout_margin_fragment'
            why='The isolated glyphs lie entirely outside the printed body. This is a margin fragment, with no table-field or vehicle scope.'
        elif r['item'] in phrases:
            role,a,b=phrases[r['item']]
            refs=[(a,'printed_paragraph_start'),(b,'printed_paragraph_end')]
            why='The exact introductory and closing language identifies this aligned report paragraph.'
        elif text=='Anzugsmoment' and p and p[1].endswith('erhöhtes'):
            role='fastener_qualifier_continuation'
            refs=[(p[0]['id'],'preceding_fastener_qualifier')]
            why='This line completes the printed phrase erhöhtes Anzugsmoment. Its value and selector remain in the cited fastener section.'
        elif text=='EUROPE NV/SA' and p and p[1].endswith('TOYOTA MOTOR'):
            role='vehicle_manufacturer_label_continuation'
            refs=[(p[0]['id'],'preceding_manufacturer_label')]
            why='This line continues the same printed manufacturer name.'
        elif text.casefold() in EXACT:
            role=EXACT[text.casefold()]
            why='The complete printed label or statement identifies its report, drawing, or table role.'
        elif text==':' and p and abs(json.loads(p[0]['bbox'])[1]-box[1])<16:
            role='punctuation_fragment'
            why='The colon is a printed punctuation fragment. It has no separate technical value.'
        if role:
            bind(out,r['item'],val,role,why,refs)


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            pdf_check(src,out)
            text_context(out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['ocr']=dict(out.execute('SELECT state,count(*) FROM ocr_disagreement_followup GROUP BY state'))
        report['ocr_open_reasons']=dict(out.execute("SELECT reason,count(*) FROM ocr_disagreement_followup WHERE state='open' GROUP BY reason"))
        report['native_lines']=dict(out.execute('SELECT state,count(*) FROM native_line_followup GROUP BY state'))
        report['visual_watermark_pages']=out.execute('SELECT count(*) FROM reviewed_native_margin').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()


