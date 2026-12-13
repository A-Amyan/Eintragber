"""Resolve exact report sections and retain specific explanations for residual native lines."""
from collections import defaultdict
from contextlib import closing
import json
import re
import sqlite3
import zlib

import catalog
from reconcile_information import j
from verify_remaining_scope import RESULT,REPORT,normalized
from verify_scope_paragraphs import update

SECTION={
 'I':'report_overview','I.2':'report_technical_description','I.3':'report_identification','I.4':'report_manufacture',
 'II':'wheel_testing_section','II.1':'rim_testing_section','II.2':'wheel_material_section',
 'III':'vehicle_testing_section','III.1':'installation_test_section','III.2':'driving_test_section',
 'IV':'report_summary','V':'report_documentation','V.1':'annex_index_section',
 'V.2':'general_notes_annex_section','V.3':'technical_document_annex_section','V.4':'report_revision_section',
}


def source_sections(db,src):
    native={r['source_key']:r for r in db.execute("""SELECT i.id,i.source_key,i.document,i.page,i.lines,i.bbox,
        coalesce(f.decoded_literal,i.literal) AS reading FROM inventory_item i LEFT JOIN font_decoding f ON i.id=f.item
        WHERE i.kind='native_line'""")}
    pending={r['item']:r for r in db.execute("SELECT * FROM scope_review_open WHERE kind='native_line'")}
    by_line={}
    sections=defaultdict(list)
    fragments=defaultdict(list)
    for r in native.values():
        by_line[r['document'],r['page'],json.loads(r['lines'])[0]]=r
    for row in src.execute("""SELECT * FROM category_clause WHERE section IS NOT NULL
                               AND kind IN ('section','paragraph_fragment')"""):
        if row['section'] not in SECTION:
            continue
        source=[native[k] for k in json.loads(row['block_ids']) if k in native]
        if not source or any(i['document']!=row['document'] or i['page']!=row['page'] for i in source):
            continue
        if row['kind']=='section':
            for i in source:
                lit=normalized(i['reading'])
                if re.match(r'^'+re.escape(row['section'])+r'\.\s+\S',lit):
                    sections[row['document'],row['section']].append(i)
        else:
            for i in source:
                fragments[i['id']].append(row)
    for k,i in pending.items():
        doc,page=i['document'],i['page']
        value=i['reviewed_literal']
        rr=by_line[doc,page,json.loads(i['lines'])[0]]
        if not value:
            continue
        match=re.fullmatch(r'([IVX]+(?:\.\d+)?)\.\s+\S.*',value)
        section=match[1] if match else None
        same_section=[r for r in sections.get((doc,section),[]) if r['id']==k]
        if same_section:
            update(db,k,'field_bound','report_section_heading',value,
                   'The printed Roman numeral section and matching source anchor identify the report heading.',
                   {'section_number':section,'role':SECTION[section]})
            continue
        possible=fragments.get(k,[])
        categories={r['section'] for r in possible}
        if len(categories)==1 and len(value)>9 and re.search(r'[A-Za-zÄÖÜäöüß]{4,}',value) and rr['bbox']:
            sec=next(iter(categories))
            # Require the actual section heading on the same page above this paragraph.
            candidates=[h for h in sections[doc,sec] if h['page']==page and h['bbox']
                        and 0<json.loads(rr['bbox'])[1]-json.loads(h['bbox'])[1]<470]
            if len(candidates)==1:
                heading=candidates[0]
                y1=json.loads(heading['bbox'])[1]
                y2=json.loads(rr['bbox'])[1]
                intervening=[h for (dd,ss),rows in sections.items() if dd==doc and ss!=sec
                             for h in rows if h['page']==page and h['bbox'] and y1<json.loads(h['bbox'])[1]<y2]
                if not intervening and not re.match(r'^[A-Z0-9]{3}\)',value):
                    update(db,k,'field_bound','printed_report_section_only',value,
                           'The line is cited by the source paragraph under the same-page printed section heading. No broader application is derived.',
                           {'section_number':sec,'role':SECTION[sec]},[(heading['id'],'same_page_section_heading')])
                    continue
        if re.fullmatch(r'\d+\s+von \[mm\] bis \[mm\] um \[mm\]',value):
            raw=src.execute('SELECT members FROM block WHERE id=?',(rr['source_key'],)).fetchone()[0]
            ids=set(json.loads(zlib.decompress(raw)))
            ob=src.execute('SELECT objects FROM page WHERE document=? AND number=?',(doc,page)).fetchone()[0]
            glyphs=[x for x in json.loads(zlib.decompress(ob))['chars'] if x['seq'] in ids]
            margin=[x for x in glyphs if x['bbox'][2]<27 and x['text'].isdigit()]
            if margin:
                update(db,k,'field_bound','printed_heading',value,
                       'The leading digits are in the page margin. The body contains the printed dimensions header.',
                       {'role':'widening_range_units','body_literal':'von [mm] bis [mm] um [mm]','margin_glyphs':margin})
                continue
        reason=i['reason']
        tag='unassigned_text'
        if len(value)<=4 and not re.search(r'[A-Za-z]{4}',value):
            tag='isolated_fragment'
            reason='Isolated marks or short text are legible here, but they have no independently verified field or clause scope.'
        elif value.endswith((':',';')) or re.match(r'^(?:[a-zäöü]|[)\[(])',value):
            tag='adjacent_context_required'
            reason='This fragment can be read, but the source does not yet identify its complete adjoining paragraph, table field or qualifier with certainty.'
        elif re.match(r'^[A-Z0-9]{3}(?:[.)]|\s)',value):
            tag='condition_scope_unverified'
            reason='A possible condition or identifier is visible. Its complete paragraph or unique row reference has not been verified in this source.'
        elif i['review_state']=='partially_bound':
            tag='partial_table_line'
        ctx=json.loads(i['structured'])
        ctx['reason_category']=tag
        db.execute('UPDATE item_scope_review SET reason=?,structured=? WHERE item=?',(reason,j(ctx),k))
        db.execute('UPDATE inventory_item SET reason=? WHERE id=?',(reason,k))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(RESULT)) as db:
        db.row_factory=sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        with db:
            source_sections(db,src)
            assert db.execute('SELECT count(*) FROM scope_review_with_source').fetchone()[0]==14489
            assert db.execute("SELECT count(*) FROM scope_review_with_source WHERE bbox IS NULL OR trim(reason)=''").fetchone()[0]==0
            assert db.execute("""SELECT count(*) FROM scope_condition_row_reference r JOIN scope_condition_text t ON t.id=r.paragraph
                JOIN inventory_item i ON i.id=r.source_cell WHERE i.document<>t.document""").fetchone()[0]==0
            assert db.execute("""SELECT count(*) FROM ocr_line_visual_review v JOIN inventory_item i ON i.id=v.item JOIN inventory_page p USING(document,page)
                WHERE v.image_sha256<>p.image_sha256""").fetchone()[0]==0
            assert not db.execute('PRAGMA foreign_key_check').fetchall()
            assert db.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['decisions']=[dict(r) for r in db.execute('SELECT kind,review_state,count(*) AS items FROM scope_review_with_source GROUP BY 1,2')]
        report['residual_reason_categories']=dict(db.execute("""SELECT json_extract(structured,'$.reason_category'),count(*) FROM scope_review_open
                                                              GROUP BY 1"""))
        report['evidence_links']=db.execute('SELECT count(*) FROM item_scope_evidence').fetchone()[0]
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

