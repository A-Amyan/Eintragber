"""Build a document-to-field evidence audit from frozen source and audit databases."""
from collections import Counter,defaultdict
from contextlib import closing
from hashlib import sha256,file_digest
from io import BytesIO
import json
import math
from pathlib import Path
import sqlite3
import zlib

from pypdf import PdfReader
import catalog
from reconcile_information import j
from verify_remaining_scope import RESULT

ROOT=Path(__file__).resolve().parent
DB=ROOT/'wheel-information-comprehensive.sqlite'
BUILD=ROOT/'wheel-information-comprehensive.building.sqlite'
REPORT=ROOT/'information-comprehensive-report.json'
SCHEMA="""
CREATE TABLE full_document_check(document TEXT PRIMARY KEY REFERENCES inventory_document,
 pdf_sha256 TEXT NOT NULL, pdf_pages INTEGER NOT NULL,reason TEXT NOT NULL);
CREATE TABLE full_page_check(document TEXT,page INTEGER, image_sha256 TEXT NOT NULL,
 native_glyphs INTEGER NOT NULL, unique_native_glyph_anchors INTEGER NOT NULL,
 native_lines INTEGER NOT NULL, physical_cells INTEGER NOT NULL, slots INTEGER NOT NULL,
 graph_objects INTEGER NOT NULL,unassigned_table_glyphs INTEGER NOT NULL,
 PRIMARY KEY(document,page),FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE TABLE full_annotation_review(item INTEGER PRIMARY KEY REFERENCES inventory_item,
 object_number INTEGER NOT NULL,appearance_sha256 TEXT NOT NULL,visible_literal TEXT NOT NULL,
 reason TEXT NOT NULL);
CREATE TABLE full_illustration_binding(item INTEGER PRIMARY KEY REFERENCES inventory_item,
 representative INTEGER NOT NULL REFERENCES inventory_item,
 prior_reading INTEGER REFERENCES inventory_item, page_fact TEXT,
 value TEXT NOT NULL,scope TEXT NOT NULL,reason TEXT NOT NULL);
CREATE TABLE full_application_field(application TEXT NOT NULL REFERENCES inventory_workshop,
 field TEXT NOT NULL,item INTEGER REFERENCES inventory_item,document TEXT,page INTEGER,lines TEXT NOT NULL,
 bbox TEXT NOT NULL,literal TEXT NOT NULL,method TEXT NOT NULL,
 PRIMARY KEY(application,field),FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE TABLE full_application_condition(application TEXT NOT NULL REFERENCES inventory_workshop,
 field TEXT NOT NULL,code TEXT NOT NULL, original_state TEXT NOT NULL,state TEXT NOT NULL,
 row_document TEXT,row_page INTEGER,row_lines TEXT NOT NULL,row_bbox TEXT NOT NULL,definition TEXT NOT NULL,
 reason TEXT NOT NULL,PRIMARY KEY(application,field,code),
 FOREIGN KEY(row_document,row_page) REFERENCES inventory_page);
CREATE TABLE full_mounting_torque(application TEXT NOT NULL REFERENCES inventory_workshop,
 document TEXT,page INTEGER,torque_nm REAL NOT NULL,source_lines TEXT NOT NULL,regions TEXT NOT NULL,
 literal TEXT NOT NULL,source_state TEXT NOT NULL,type_lines TEXT NOT NULL,type_literal TEXT NOT NULL,
 FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE VIEW full_source_inventory AS
 SELECT i.id,i.document,d.filename,i.page,i.lines,i.bbox,p.image_sha256,i.kind,i.source_key,
 i.literal AS source_literal,coalesce(a.visible_literal,f.decoded_literal,r.reviewed_literal,i.literal,g.observation) AS recorded_literal,
 i.value AS source_payload,r.structured AS structured_payload,
 CASE WHEN a.item IS NOT NULL THEN 'annotation_visually_read'
      WHEN f.item IS NOT NULL AND i.status='semantic_review_required' THEN 'literal_decoded_scope_open'
      WHEN b.item IS NOT NULL THEN 'illustration_features_bound'
      WHEN i.status='semantic_review_required' THEN 'scope_open'
      WHEN i.status='linked_to_extraction' AND i.kind='native_line' THEN 'line_has_source_links'
      ELSE i.status END AS evidence_state,
 coalesce(a.reason,b.reason,r.reason,i.reason) AS reason
 FROM inventory_item i JOIN inventory_document d USING(document) JOIN inventory_page p USING(document,page)
 LEFT JOIN item_scope_review r ON r.item=i.id LEFT JOIN font_decoding f ON f.item=i.id
 LEFT JOIN graphic_visual_disposition g ON g.item=i.id LEFT JOIN full_annotation_review a ON a.item=i.id
 LEFT JOIN full_illustration_binding b ON b.item=i.id;
CREATE VIEW full_open_workshop_fields AS
 SELECT w.application,w.document,w.page,w.lines,w.bbox,i.field,i.state,i.reason,i.source_candidates
 FROM inventory_workshop w JOIN inventory_application_issue i USING(application);
CREATE VIEW full_condition_open AS
 SELECT * FROM full_application_condition WHERE state IN ('definition_or_qualifier_open','reference_only','candidate_pending');
"""

PANEL={
 99130:'arch_reference',164651:'front_panel_1',164652:'front_panel_2',164653:'front_panel_3',
 164654:'rear_panel_1',164655:'rear_panel_2',164656:'rear_panel_3',
}
BODY={
 165468:'front_coverage_forward',165469:'front_coverage_combined',165470:'front_coverage_combined',
 165471:'rear_coverage_rearward',165472:'rear_coverage_combined',165473:'rear_coverage_combined',
}


def documents(src,out):
    for doc,pdf in src.execute('SELECT document,pdf FROM source_pdf ORDER BY document'):
        assert sha256(pdf).hexdigest()==doc
        docrow=out.execute('SELECT pages FROM inventory_document WHERE document=?',(doc,)).fetchone()
        reader=PdfReader(BytesIO(pdf))
        assert len(reader.pages)==docrow[0]
        out.execute('INSERT INTO full_document_check VALUES(?,?,?,?)',
                    (doc,doc,len(reader.pages),'Retained source PDF bytes match the recorded document identifier and independently read page count.'))
        for n,pdf_page in enumerate(reader.pages,1):
            key=doc,n
            p=src.execute("""SELECT p.objects,i.png,i.image_sha256 FROM page p JOIN page_image i
                              ON p.document=i.document AND p.number=i.page WHERE p.document=? AND p.number=?""",key).fetchone()
            glyphs=json.loads(zlib.decompress(p['objects']))['chars']
            manifest=out.execute('SELECT * FROM inventory_page WHERE document=? AND page=?',key).fetchone()
            assert sha256(p['png']).hexdigest()==p['image_sha256']==manifest['image_sha256']
            assert len(glyphs)==manifest['native_glyphs']
            used=[]
            line_ids={}
            for r in src.execute("SELECT id,seq,members FROM block WHERE document=? AND page=? AND kind NOT LIKE 'ocr_%'",key):
                used.extend(json.loads(zlib.decompress(r['members'])))
                line_ids[r['seq']]=r['id']
            assert sorted(used)==list(range(len(glyphs)))
            counts=dict(out.execute('SELECT kind,count(*) FROM inventory_item WHERE document=? AND page=? GROUP BY kind',key))
            nc=src.execute('SELECT count(*) FROM table_cell_verification WHERE document=? AND page=?',key).fetchone()[0]
            ns=src.execute("""SELECT count(*) FROM table_slot_verification v JOIN category_table t ON t.id=v.table_id
                              WHERE t.document=? AND t.page=?""",key).fetchone()[0]
            ng=src.execute('SELECT count(*) FROM visual_region WHERE document=? AND page=?',key).fetchone()[0]
            nu=src.execute('SELECT count(*) FROM table_unassigned_glyph WHERE document=? AND page=?',key).fetchone()[0]
            assert nc==counts.get('table_cell',0) and ns==counts.get('table_slot',0)
            assert ng==sum(v for k,v in counts.items() if k.startswith('visual_'))
            assert counts.get('native_line',0)==len(line_ids)
            out.execute('INSERT INTO full_page_check VALUES(?,?,?,?,?,?,?,?,?,?)',
                        (doc,n,p['image_sha256'],len(glyphs),len(set(used)),len(line_ids),nc,ns,ng,nu))
            annotations=out.execute("""SELECT id,bbox,value FROM inventory_item
                            WHERE document=? AND page=? AND kind='pdf_annotation' ORDER BY id""",key).fetchall()
            if not annotations:
                continue
            assert doc.startswith('135a8ae7') and len(annotations)==2
            refs=pdf_page['/Annots']
            assert len(refs)==2
            for item,ref in zip(annotations,refs):
                q=ref.get_object()
                assert q['/Subtype']=='/Watermark'
                payload=q['/AP']['/N'].get_object().get_data()
                digest=sha256(payload).hexdigest()
                assert digest=='8e0329e59b1d36cc232ea3fc0cbb746f37b763c2f9cd252d24827718d7ecc582'
                why='Visually read on all six page renders. Two same-position annotations share the same appearance on each page. Scope is the report watermark.'
                out.execute('INSERT INTO full_annotation_review VALUES(?,?,?,?,?)',
                            (item['id'],ref.idnum,digest,'§22 55752*01',why))


def drawings(out):
    for i in out.execute("""SELECT i.id,i.document,i.page,g.representative FROM inventory_item i
        JOIN inventory_visual_group g ON g.item=i.id WHERE i.status='visual_illustration_classified'""").fetchall():
        rep=i['representative']
        if rep in PANEL:
            kind=PANEL[rep]
            matches=[r for r in out.execute("""SELECT id,value FROM inventory_item WHERE document=? AND page=? AND kind='drawing_reading'
                                  AND json_extract(value,'$.kind')=?""",(i['document'],i['page'],kind))]
            assert len(matches)==1,(i['id'],rep,kind)
            ref=matches[0]['id']
            value=matches[0]['value']
            fact=None
            scope='wheel_arch_coordinates' if kind=='arch_reference' else 'condition_referenced_axle_illustration'
        else:
            assert rep in BODY and i['document'].startswith('135a8ae7')
            fact=BODY[rep]
            r=out.execute('SELECT structured FROM graphic_verified_fact WHERE document=? AND page=? AND fact=?',
                          (i['document'],i['page'],fact)).fetchone()
            assert r
            ref=None
            value=r['structured']
            scope='illustrated_inspection_geometry'
        why='The drawing was checked directly or by exact rendered-pixel equivalence. The source panel supplies directions or sectors. Vehicle applicability requires the cited condition in the application row.'
        out.execute('INSERT INTO full_illustration_binding VALUES(?,?,?,?,?,?,?)',(i['id'],rep,ref,fact,value,scope,why))


def application(src,out):
    app={(r['table_id'],r['row_index']):r for r in src.execute('SELECT * FROM web_application')}
    assert len(app)==1817
    cite={r['source_key']:r['id'] for r in out.execute("SELECT id,source_key FROM inventory_item WHERE kind='table_cell'")}
    fields={}
    for r in src.execute('SELECT * FROM application_evidence'):
        row=app.get((r['table_id'],r['row_index']))
        if not row:
            continue
        i=cite.get(r['cell_id'])
        assert r['bbox'] and r['lines'] and row['document']==r['document']
        out.execute('INSERT INTO full_application_field VALUES(?,?,?,?,?,?,?,?,?)',
                    (row['id'],r['field'],i,r['document'],r['page'],r['lines'],r['bbox'],r['literal'],r['method']))
        fields[row['id'],r['field']]=r
    scopes={(r['table_id'],r['row_index'],r['field'],r['code']):r for r in src.execute('SELECT * FROM scoped_reference_decision')}
    proven={(r['table_id'],r['row_index'],r['field'],r['code']):r for r in out.execute("""
        SELECT t.id,t.code,t.document,t.page,t.literal,t.source_ids,r.table_id,r.row_index,r.field
        FROM scope_condition_row_reference r JOIN scope_condition_text t ON t.id=r.paragraph""")}
    conditions={
        'same_pdf_glossary_paragraph':('cited_same_pdf_paragraph','Prior same-document glossary paragraph has source lines.'),
        'same_pdf_explicit_axle_table':('cited_table_with_conditional_scope','The printed axle table remains conditional on its row, combination and notes.'),
        'unique_same_pdf_candidate':('candidate_pending','Same-document text candidate retained. Its exact row association has not been independently reproduced by this audit.'),
        'cross_page_source_candidate':('candidate_pending','A cross-page text candidate is retained. Its boundaries or exact row association need proof.'),
        'definition_unlocated':('definition_or_qualifier_open','No complete definition or type of qualifier is established from the cited source.'),
    }
    for r in src.execute('SELECT * FROM application_condition_review'):
        k=r['table_id'],r['row_index']
        row=app.get(k)
        if not row:
            continue
        loc=(*k,r['field'],r['code'])
        f=fields.get((row['id'],r['field']))
        if f:
            page,lines,box=f['page'],f['lines'],f['bbox']
        else:
            w=out.execute('SELECT page,lines,bbox FROM inventory_workshop WHERE application=?',(row['id'],)).fetchone()
            page,lines,box=w
        val=json.loads(r['definitions'])
        state,reason=conditions.get(r['state'],('reference_only','The reference is present. Confirm its operative text and scope in the cited source.'))
        if loc in proven:
            p=proven[loc]
            val=[{'document':p['document'],'page':p['page'],'literal':p['literal'],'source_items':json.loads(p['source_ids'])}]
            state='verified_physical_row_and_literal'
            reason='The code is visible in the cited physical cell and resolves to an exact paragraph in the same document.'
        elif loc in scopes:
            sr=scopes[loc]
            st=sr['state']
            val=[{'document':sr['document'],'page':sr['page'],'lines':json.loads(sr['source_lines']),
                  'bbox':json.loads(sr['bbox']),'literal':sr['literal'],'qualifier_value':sr['qualifier_value'],
                  'definitions':json.loads(sr['definition_ids'])}]
            state='cited_typed_qualifier' if st!='same_document_definition_bound' else 'cited_same_pdf_paragraph'
            reason='Prior scoped decision preserves the exact text and its stated qualifier. Applicability remains within that qualifier.'
        out.execute('INSERT INTO full_application_condition VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                    (row['id'],r['field'],r['code'],r['state'],state,row['document'],page,lines,box,j(val),reason))
    for t in src.execute('SELECT * FROM web_torque_review WHERE torque_nm IS NOT NULL'):
        row=app.get((t['table_id'],t['row_index']))
        if row:
            out.execute('INSERT INTO full_mounting_torque VALUES(?,?,?,?,?,?,?,?,?,?)',
                        (row['id'],t['document'],t['page'],t['torque_nm'],t['source_lines'],t['regions'],
                         t['literal'],t['state'],t['type_lines'],t['type_literal']))


def report(out):
    def counts(q):
        return dict(out.execute(q))
    return {
        'documents':out.execute('SELECT count(*) FROM full_document_check').fetchone()[0],
        'pages':out.execute('SELECT count(*) FROM full_page_check').fetchone()[0],
        'glyphs_and_anchors':list(out.execute('SELECT sum(native_glyphs),sum(unique_native_glyph_anchors) FROM full_page_check').fetchone()),
        'components':counts('SELECT kind,count(*) FROM inventory_item GROUP BY kind'),
        'unassigned_table_glyphs':out.execute('SELECT sum(unassigned_table_glyphs) FROM full_page_check').fetchone()[0],
        'watermark_annotations':out.execute('SELECT count(*) FROM full_annotation_review').fetchone()[0],
        'image_bindings':out.execute('SELECT count(*) FROM full_illustration_binding').fetchone()[0],
        'application_fields':counts('SELECT field,count(*) FROM full_application_field GROUP BY field'),
        'application_conditions':counts('SELECT state,count(*) FROM full_application_condition GROUP BY state'),
        'torque_observations':out.execute('SELECT count(*) FROM full_mounting_torque').fetchone()[0],
        'open_workshop_fields':counts('SELECT field,count(*) FROM full_open_workshop_fields GROUP BY field'),
        'open_native_lines':out.execute("SELECT count(*) FROM scope_review_open WHERE kind='native_line'").fetchone()[0],
        'open_graphic_details':counts('SELECT classification,count(*) FROM graphic_open_details GROUP BY classification'),
        'integrity_check':'ok','foreign_key_violations':0,'semantic_exhaustiveness_proven':False,
    }


def main():
    if DB.exists() or BUILD.exists():
        raise SystemExit('Audit output already exists')
    with closing(catalog.connect()) as src,closing(sqlite3.connect(RESULT.as_uri()+'?mode=ro',uri=True)) as old,closing(sqlite3.connect(BUILD)) as out:
        old.backup(out)
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            documents(src,out)
            drawings(out)
            application(src,out)
            assert out.execute("SELECT count(*) FROM full_source_inventory WHERE bbox IS NULL OR trim(reason)=''").fetchone()[0]==0
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        stats=report(out)
    BUILD.replace(DB)
    REPORT.write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(j(stats))


if __name__=='__main__':
    main()



