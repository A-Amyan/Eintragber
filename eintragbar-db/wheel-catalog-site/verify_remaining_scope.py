"""Audit the frozen 8,026 native lines, 6,295 cells, and 168 OCR lines."""
from collections import Counter,defaultdict
from contextlib import closing
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import json
import math
import re
import sqlite3
import zlib

from PIL import Image

import catalog
from finish_information_audit import decode, CID_DOC, role as header_role
from reconcile_information import OUT, j

RESULT=OUT.with_name('wheel-information-scope-audited.sqlite')
STAGING=OUT.with_name('wheel-information-scope-audited.building.sqlite')
REPORT=OUT.with_name('information-scope-audit.json')
OCR=json.loads(Path(__file__).with_name('ocr-line-reviewed-crops.json').read_text(encoding='utf-8-sig'))

PROFILES=[
 ('2a62ba8','4731ba','3c1fe8','c7cf8c','081e65 0a0809 8b4660'),
 ('484eeff','3b2a55','078344 a15bc7','88d184','34f869 0ebe4b 9c8029 fa7c98 7bce3a 42eb91 985de4 305afd'),
 ('50460a0','9bd620','db0161 487aa7','085abf','feaea9 c71011 600bd0 7472f5 42c6ad 4a084f'),
 ('d35d6c4','def12b','d8a12b de9a3b','41aefd','e2a045 7dd52c f36b37 44036e e43dc6'),
 ('e812427','07047a','1f487e 3c6132','6bc0c5','8cf451 ebeb20 ba6952 b41a48 49db38 7a6e2a'),
]
WHEEL=('wheel_variant','wheel_marking','centring_ring_marking','pcd_and_hole_count',
       'wheel_bore_mm','wheel_offset_mm','approved_wheel_load_kg','rolling_circumference_mm','valid_from_manufacture_month')
ANNEX=('application_annex_number','vehicle_manufacturer_as_printed','wheel_variants_as_printed',
       'listed_wheel_offset_mm','annex_prepared_date','general_notes_attachment_status')
FORM={
 'hersteller':'manufacturer','art des sonderrades':'wheel_construction','handelsmarke':'wheel_brand',
 'montageposition':'wheel_report_axle_position','radausführung':'wheel_variant','radausführungskennz.':'wheel_marking',
 'radgröße':'wheel_size','rad-einpresstiefe':'wheel_offset_mm','lochkreisdurchmesser':'pcd_mm','lochzahl':'hole_count',
 'mittenlochdurchmesser':'wheel_bore_mm','zentrierart':'centring_method','zentrierring':'centring_ring',
 'geprüfte radlast':'test_wheel_load_kg','reifenabrollumfang':'rolling_circumference_mm','radtyp':'wheel_type',
 'radlastprüfung':'wheel_load_test_report','bei reifenabrollumfang':'test_rolling_circumference_mm',
 'hersteller/herstellerzeichen':'wheel_manufacturer_marking','ausführung':'wheel_variant',
 'einpreßtiefe':'wheel_offset_mm','zentrierring kennzeichnung':'centring_ring_marking',
 'ab herstelldatum (monat/jahr)':'valid_from_manufacture_month',
}
SCHEMA="""
CREATE TABLE item_scope_review(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,
 review_state TEXT NOT NULL,scope TEXT NOT NULL,reason TEXT NOT NULL,
 reviewed_literal TEXT,structured TEXT NOT NULL DEFAULT '{}');
CREATE TABLE item_scope_evidence(
 item INTEGER NOT NULL REFERENCES item_scope_review,evidence INTEGER NOT NULL REFERENCES inventory_item,
 relation TEXT NOT NULL,PRIMARY KEY(item,evidence,relation));
CREATE TABLE scope_cell_role(
 item INTEGER PRIMARY KEY REFERENCES item_scope_review,
 source_table TEXT NOT NULL, source_row INTEGER NOT NULL, source_column INTEGER NOT NULL,
 role TEXT NOT NULL,scope TEXT NOT NULL, literal TEXT NOT NULL,context TEXT NOT NULL);
CREATE TABLE ocr_line_visual_review(
 item INTEGER PRIMARY KEY REFERENCES item_scope_review, representative INTEGER NOT NULL REFERENCES inventory_item,
 image_sha256 TEXT NOT NULL,crop_sha256 TEXT NOT NULL,transcription TEXT NOT NULL, state TEXT NOT NULL,
 scope TEXT NOT NULL,reason TEXT NOT NULL);
CREATE VIEW scope_review_with_source AS
 SELECT i.document,d.filename,i.page,i.lines,i.bbox,i.kind,i.literal AS source_literal,
  p.image_sha256,r.* FROM item_scope_review r JOIN inventory_item i ON i.id=r.item
  JOIN inventory_document d USING(document) JOIN inventory_page p USING(document,page);
CREATE VIEW scope_review_open AS
 SELECT * FROM scope_review_with_source WHERE review_state IN ('open','partially_bound','visually_read_fragment');
"""


def normalized(s):
    return ' '.join((s or '').split())


def labels(s):
    return normalized(s).casefold()


def members(blob):
    return set(json.loads(zlib.decompress(blob)))


class Review:
    def __init__(self,src,out):
        self.src,self.out=src,out
        self.target={r['id']:r for r in out.execute("""SELECT i.*,coalesce(f.decoded_literal,i.literal) AS reading
           FROM inventory_item i LEFT JOIN font_decoding f ON f.item=i.id
           WHERE (i.kind IN ('native_line','table_cell') AND i.status='semantic_review_required')
              OR (i.kind='ocr_line' AND i.status='readings_not_certified')""")}
        assert Counter(r['kind'] for r in self.target.values())=={'native_line':8026,'table_cell':6295,'ocr_line':168}
        self.done=set()
        self.cells={r['source_key']:r for r in out.execute("""SELECT i.id,i.source_key,i.document,i.page,i.lines,
            coalesce(f.decoded_literal,i.literal) AS reading FROM inventory_item i LEFT JOIN font_decoding f ON f.item=i.id
            WHERE kind='table_cell'""")}
        self.bound={}
        self.tables={r['table_id']:r for r in out.execute('SELECT * FROM inventory_table')}
        self.slots={}
        self.cell_location={}
        for r in src.execute('SELECT * FROM table_slot_verification WHERE owner_cell_id IS NOT NULL ORDER BY row_index,col_index'):
            slot=(r['row_index'],r['col_index'])
            cell=self.cells[r['owner_cell_id']]
            self.slots.setdefault(r['table_id'],{})[slot]=(cell,json.loads(r['bbox']))
            self.cell_location.setdefault(cell['id'],[]).append((r['table_id'],*slot))
        self.native={r['source_key']:r for r in out.execute("SELECT id,source_key,document,page,lines,bbox FROM inventory_item WHERE kind='native_line'")}
        self.lines={(r['document'],r['page'],json.loads(r['lines'])[0]):r for r in self.native.values()}

    def save(self,item,state,scope,reason,literal=None,context=None,evidence=()):
        if item not in self.target or item in self.done:
            return False
        self.out.execute('INSERT INTO item_scope_review VALUES(?,?,?,?,?,?)',
                         (item,state,scope,reason,literal,j(context or {})))
        for e,relation in dict.fromkeys(evidence):
            self.out.execute('INSERT INTO item_scope_evidence VALUES(?,?,?)',(item,e,relation))
        if state not in ('open','partially_bound','visually_read_fragment'):
            self.out.execute('UPDATE inventory_item SET status=?,reason=? WHERE id=?',('scope_'+state,reason,item))
        else:
            self.out.execute('UPDATE inventory_item SET reason=? WHERE id=?',(reason,item))
        self.done.add(item)
        return True

    def cell(self,cell,t,r,c,role,scope,context,reason,refs=(),state='field_bound'):
        literal=normalized(cell['reading'])
        if not literal:
            return False
        item=cell['id']
        if item in self.target:
            if not self.save(item,state,scope,reason,literal,context,refs):
                return False
            self.out.execute('INSERT INTO scope_cell_role VALUES(?,?,?,?,?,?,?,?)',
                             (item,t,r,c,role,scope,literal,j(context)))
        if state not in ('open','partially_bound'):
            self.bound[item]=(cell,scope)
        return True

    def find_table(self,prefix):
        ids=[t for t in self.tables if t.startswith(prefix)]
        assert len(ids)==1,prefix
        return ids[0]

    def row(self,t,r):
        return {c:v for (rr,c),v in self.slots[t].items() if rr==r}

    def rows(self,t):
        ans=defaultdict(dict)
        for (r,c),v in self.slots[t].items():
            ans[r][c]=v
        return ans

    def ocr(self):
        evidence={digest:(text,state) for digest,text,state in OCR}
        cache={}
        for i in self.target.values():
            if i['kind']!='ocr_line':
                continue
            key=i['document'],i['page']
            if key not in cache:
                p=self.src.execute("""SELECT i.png,i.image_sha256,p.width,p.height FROM page_image i
                  JOIN page p ON p.document=i.document AND p.number=i.page WHERE i.document=? AND i.page=?""",key).fetchone()
                assert sha256(p['png']).hexdigest()==p['image_sha256']
                cache[key]=(Image.open(BytesIO(p['png'])).convert('RGB'),p)
            im,p=cache[key]
            x,y,u,v=json.loads(i['bbox'])
            w,h=p['width'],p['height']
            crop=im.crop((max(0,math.floor(x*im.width/w)),max(0,math.floor(y*im.height/h)),
                          min(im.width,math.ceil(u*im.width/w)),min(im.height,math.ceil(v*im.height/h))))
            digest=sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
            text,state=evidence[digest]
            scope='printed_annex_or_illustration'
            if text.startswith(('Gutachten','zur Erteilung','Hersteller:', 'ANLAGE:', 'ANHANG:', 'Seite', 'Anlage 0')):
                scope='report_or_annex_metadata'
            elif 'bis zu 10 mm zulässig' in text:
                scope='annex_K01_K02_K03_K04_rubber_strip_method_only'
            elif '27I' in text:
                scope='listed_bodywork_conditions_only'
            if state=='fragment_read':
                status='visually_read_fragment'
                reason='The crop clips the sentence, isolates a fragment, or spans separate figure captions. Only visible content is transcribed and applicability is not assigned from this crop.'
            elif state=='image_fragment':
                status='visual_mark'
                reason='Crop depicts a fragment of the vehicle illustrations. It has no standalone OCR text.'
            else:
                status='visually_read'
                reason='The rendered line or a pixel-identical crop was read visually. Vertical bars separate distinct printed regions.'
            rep=reps.setdefault(digest,i['id'])
            self.save(i['id'],status,scope,reason,text,evidence=((rep,'pixel_identical_review_crop'),) if rep!=i['id'] else ())
            self.out.execute('INSERT INTO ocr_line_visual_review VALUES(?,?,?,?,?,?,?,?)',
                             (i['id'],rep,p['image_sha256'],digest,text,state,scope,reason))
        assert len(reps)==len(evidence)==80

    def profiles(self):
        for prefix,ht,wheels,at,annexes in PROFILES:
            wheel=self.find_table(ht)
            index=self.find_table(at)
            doc=self.tables[wheel]['document']
            assert doc.startswith(prefix) and self.tables[index]['document']==doc
            for family,root,tails,fields in [
                ('wheel',wheel,wheels,WHEEL),('annex',index,annexes,ANNEX),
            ]:
                root_slots=self.row(root,1 if family=='wheel' else 0)
                header=[root_slots[c][0]['id'] for c in range(len(fields))]
                edges=[root_slots[c][1][::2] for c in range(len(fields))]
                if family=='wheel':
                    actual=[labels(root_slots[c][0]['reading']) for c in range(len(fields))]
                    assert 'kennzeichnung rad'==actual[1] and 'zentrierring' in actual[2] and 'fertig' in actual[-1]
                elif prefix=='d35d6c4':
                    title=self.lines[doc,4,58]
                    assert self.tables[index]['page']==5
                    header=[title['id']]*len(fields)
                else:
                    assert [labels(root_slots[c][0]['reading']) for c in range(len(fields))]==[
                        'anl age','hersteller','ausführung','et','erstellt am','allg. hinweise']
                tables=[root]+[self.find_table(p) for p in tails.split()]
                for t in tables:
                    p=self.tables[t]['page']
                    assert self.tables[t]['document']==doc
                    slots=self.rows(t)
                    assert len(slots[0])==len(fields)
                    for c in range(len(fields)):
                        assert all(abs(x-y)<.12 for x,y in zip(slots[1 if t==root and family=='wheel' else 0][c][1][::2],edges[c])),(prefix,t,c)
                    previous_table=tables[tables.index(t)-1] if t!=root else None
                    for r,cols in slots.items():
                        if len(cols)!=len(fields):
                            continue
                        row=[normalized(cols[c][0]['reading']) for c in range(len(fields))]
                        hdr= t==root and (r<2 if family=='wheel' else r==0)
                        if hdr:
                            for c,name in enumerate(fields):
                                cell=cols[c][0]
                                self.cell(cell,t,r,c,'printed_header','table_header',{'column_role':name},
                                          'Printed header or header fragment in the identified overview.',
                                          ((header[c],'complete_header'),),'header_bound')
                            continue
                        if prefix=='e812427' and family=='wheel' and t!=root and r==0 and row[0] in ('34','1') and not any(row[1:]):
                            prev=max(self.rows(previous_table))
                            start=self.row(previous_table,prev)[0][0]
                            joined=normalized(start['reading']).replace(' ','')+row[0]
                            assert joined in ('TKBYHSA50E16C634','TKBY0SA435EN671'),joined
                            self.cell(cols[0][0],t,r,0,'wheel_variant_continuation','wheel_variant_row',
                                      {'complete_variant':joined,'previous_table':previous_table,'previous_row':prev},
                                      'A page break separates the suffix from its wheel variant. Both printed pages were checked visually.',
                                      ((start['id'],'variant_prefix_previous_page'),(header[0],'column_heading')))
                            self.cell(start,previous_table,prev,0,'wheel_variant','wheel_variant_row',{'complete_variant':joined},
                                      'Wheel variant is completed by the visually verified suffix on the following page.',
                                      ((cols[0][0]['id'],'variant_suffix_next_page'),(header[0],'column_heading')))
                            continue
                        if not all(row):
                            continue
                        if family=='wheel':
                            if not (re.fullmatch(r'[A-Z0-9 -]{5,60}',row[0]) and row[1].startswith('PCD')
                                    and re.fullmatch(r'\d+(?:[.,]\d+)?\s*/\s*\d+',row[3])
                                    and all(re.fullmatch(r'\d+(?:[.,]\d+)?',row[x]) for x in range(4,8))
                                    and re.fullmatch(r'\d{2}/\d{2}',row[8])):
                                continue
                            scope='wheel_variant_row'
                            context={'printed_variant':row[0].replace(' ',''),'pcd_and_count':row[3],
                                     'wheel_marking':row[1],'rolling_circumference':row[7],
                                     'vehicle_scope':'requires_separate_application_annex'}
                            if prefix=='e812427' and r==max(slots) and p in (1,2):
                                suffix='34' if p==1 else '1'
                                context['complete_variant']=row[0].replace(' ','')+suffix
                        else:
                            if not (row[0].isdigit() and re.fullmatch(r'\d+(?:[.,]\d+)?',row[3])
                                    and re.fullmatch(r'\d{2}\.\d{2}\.\d{4}',row[4]) and row[5].casefold()=='liegt bei'):
                                continue
                            scope='application_annex_index_row_only'
                            context={'annex_number':row[0],'manufacturer_as_printed':row[1],
                                     'specific_vehicle_and_axle_scope':'requires_the_numbered_annex'}
                        for c,name in enumerate(fields):
                            if prefix=='e812427' and family=='wheel' and c==0 and r==max(slots) and p in (1,2):
                                continue
                            cell=cols[c][0]
                            occupied=self.cell_location[cell['id']]
                            if len(occupied)!=1:
                                continue
                            refs=[(header[c],'same_document_printed_heading'),(cols[0][0]['id'],'physical_row_identifier')]
                            if family=='annex' and prefix=='d35d6c4' and c in (0,5):
                                refs.append((root_slots[c][0]['id'],'header_suffix_next_page'))
                            why='Cell shares the verified report table grid and its row identifier. Scope is limited to this wheel variant or annex index row.'
                            self.cell(cell,t,r,c,name,scope,context,why,refs)

    def other_cells(self):
        legacy=set('6c25339 ccf6eb7 fe41b68 019086b 90cb2d 430943 818ee1 12e421 06fa9c'.split())
        charts=set('ed4ff80 18e4e1e b3012b0'.split())
        fast=set('eb79cef af506c8 61ba586 83378d3 2aed013 6ca278b'.split())
        for t in self.tables:
            rows=self.rows(t)
            initial=t[:7]
            if not any(cell['id'] in self.target and cell['id'] not in self.done for cols in rows.values() for cell,_ in cols.values()):
                continue
            for r,cols in rows.items():
                literals={c:normalized(cell['reading']) for c,(cell,_) in cols.items()}
                for c,(cell,_) in cols.items():
                    value=literals[c]
                    if not value or cell['id'] not in self.target or cell['id'] in self.done:
                        continue
                    tag=scope=None
                    evidence=[]
                    ctx={}
                    state='field_bound'
                    if initial in legacy and len(cols) in (3,4) and re.fullmatch(r'\d{2}\.\d{2}\.\d{4}(?: \d{2}\.\d{2}\.\d{4})*',literals.get(2,'')):
                        tag=['supporting_document_subject','supporting_document_identifier','supporting_document_date','supporting_document_issuer'][c]
                        scope='listed_supporting_document_only'
                        ctx={'subject':literals[0],'identifier':literals[1]}
                        evidence=[(cols[0][0]['id'],'physical_row_subject')]
                    elif initial in ('e1af37d','533c5e8') and len(cols)==2:
                        lab=re.sub(r'\s*\[(?:mm|kg)\]|\s*:\s*(?:\*\)|ET)?\s*$','',labels(literals[0])).strip()
                        tag=FORM.get(lab)
                        if tag:
                            scope='report_form_value_only'
                            evidence=[(cols[0][0]['id'],'printed_field_label')]
                            if c==0:
                                state='header_bound'
                    elif initial in fast:
                        hr=1 if initial in ('eb79cef','af506c8') else 0
                        heads=rows[hr]
                        h=labels(heads[c][0]['reading']).replace('- ','')
                        tag={'nr.':'fastener_code','auflagenkürzel':'fastener_code','achse':'fastener_axle',
                             'fahrzeugtyp(en)':'fastener_vehicle_types','zubehör-kit':'fastener_accessory_kit',
                             'anzugsmoment':'fastener_torque','anzugsmoment (nm)':'fastener_torque',
                             'art der befestigungsmittel':'fastener_description','beschreibung der befestigungsteile':'fastener_description',
                             'bund':'fastener_seat','schaftlänge (mm)':'fastener_shank_mm'}.get(h)
                        if tag and r>=hr:
                            scope='fastener_row_with_printed_selector' if r>hr else 'table_header'
                            evidence=[(heads[c][0]['id'],'printed_heading')]
                            if r==hr:
                                state='header_bound'
                            else:
                                ctx={'printed_selector':literals.get(0),'printed_axle':literals.get(1) if initial=='af506c8' else None}
                                evidence.append((cols[0][0]['id'],'printed_selector'))
                        else:
                            tag=None
                    elif initial in charts or (self.tables[t]['document'].startswith('7cc4b405') and any('alt. GSY' in normalized(x['literal']) for x in json.loads(self.tables[t]['heading_cells']))):
                        scope='worked_example_chart_only' if initial in charts else 'report_reference_chart_only'
                        h0=normalized(rows[0].get(c,(cell,None))[0]['reading'])
                        h1=normalized(rows.get(1,{}).get(c,(cell,None))[0]['reading']) if initial in charts else h0
                        if value==':':
                            tag,state='ellipsis','layout_recorded'
                        elif r==0 or (r==1 and initial in charts):
                            tag='load_index_column_header' if value.isdecimal() else 'chart_header'
                            state='header_bound'
                        elif h0.isdecimal() and re.fullmatch(r'\d+\s*/\s*\d*',value):
                            first,second=value.split('/')
                            tag='axle_load_at_index'
                            ctx={'load_index':int(h0),'required_kg':int(first),'alternative_kg':int(second) if second.strip() else None}
                            evidence=[(rows[0][c][0]['id'],'printed_load_index')]
                        elif re.fullmatch(r'(?i)v(?: m\.tol\.?)? max|(?:erf|alt)\. GSY',h1) and re.fullmatch(r'\d+|[A-Z]',value):
                            tag={'erf. gsy':'required_speed_symbol','alt. gsy':'alternative_speed_symbol'}.get(h1.casefold(),'vehicle_speed_chart_column')
                            evidence=[(rows[1 if initial in charts else 0][c][0]['id'],'printed_heading')]
                    else:
                        if labels(value) in ('vorderachse','hinterachse','vorderachse:','hinterachse:') and r==0:
                            tag,scope,state='illustration_axle_label','illustrated_coverage_not_vehicle_assignment','header_bound'
                        elif value.startswith('Bereich ') and any(labels(v[0]['reading']).rstrip(':') in ('vorderachse','hinterachse') for v in rows[0].values()):
                            head=rows[0][c][0]
                            m=re.match(r'Bereich (30 Grad vor(?: und 50 Grad hinter)?|50 Grad hinter) der Radmitte(?: Zu Aufl\s*age (.*))?$',value)
                            if m:
                                tag,scope='illustration_coverage_angle_and_codes','illustrated_coverage_not_vehicle_assignment'
                                ctx={'axle':1 if labels(head['reading']).startswith('vorder') else 2,'printed_angles':m[1],'printed_codes':m[2]}
                                evidence=[(head['id'],'printed_axle_heading')]
                        elif r==0:
                            h=header_role(value)
                            if h and (self.tables[t]['document']==CID_DOC or sum(bool(header_role(v)) for v in literals.values())>=2):
                                tag,scope,state=h,'table_header','header_bound'
                    if tag:
                        self.cell(cell,t,r,c,tag,scope,ctx,
                                  'The printed label, table section and physical row identify the value scope. It does not extend beyond the cited context.',
                                  evidence,state)

    def native_lines(self):
        by_page=defaultdict(dict)
        known={r[0] for r in self.out.execute('SELECT DISTINCT item FROM field_binding')}
        known.update(self.bound)
        for cell in self.cells.values():
            if cell['id'] in known:
                k=cell['document'],cell['page']
                glyphs=members(self.src.execute('SELECT char_members FROM category_cell WHERE id=?',(cell['source_key'],)).fetchone()[0])
                for g in glyphs:
                    by_page[k].setdefault(g,set()).add(cell['id'])
        csource=defaultdict(list)
        for r in self.src.execute('SELECT id,document,page,code,source_lines,literal,bbox FROM scoped_definition'):
            for n in json.loads(r['source_lines']):
                csource[r['document'],r['page'],n].append(r)
        page_cache={}
        simple={
            'von der benennungsstelle des kraftfahrt-bundesamtes, bundesrepublik deutschland.':('issuer_accreditation_footer','report_administrative'),
            'technologiezentrum typprüfstelle lambsheim - königsberger straße 20d - d-67245 lambsheim':('testing_office_address','report_administrative'),
            'tga-art 13.1':('report_type','report_administrative'),
            'teilegutachten nach §19(3) stvzo':('report_type','report_administrative'),
            'raddaten:':('wheel_data_section','printed_heading'),
            'technische daten, kurzfassung':('technical_data_section','printed_heading'),
            'nacharbeitsprofile fahrzeug':('rework_profile_section','printed_heading'),
            'nacharbeit radhausausschnittkantenbereich:':('wheel_arch_rework_section','printed_heading'),
            'aufweiten radhausausschnittkantenbereich:':('wheel_arch_widening_section','printed_heading'),
            'fahrzeug:':('vehicle_heading','printed_heading'),
            'variante(n):':('variant_heading','printed_heading'),
            'auflagen nacharbeit im bereich achse':('rework_column_headings','printed_heading'),
            'auflagen im bereich aufweiten achse':('widening_column_headings','printed_heading'),
            'von [mm] bis [mm]':('rework_range_units','printed_heading'),
            'von [mm] bis [mm] um [mm]':('widening_range_units','printed_heading'),
            'fahrzeugtyp betriebserlaubnis kw reifen auflagen zu reifen auflagen':('vehicle_application_column_headings','printed_heading'),
            'handelsbezeichnung kw-bereich reifen reifenbezogene auflagen und auflagen und':('vehicle_application_column_headings','printed_heading'),
        }
        for item,i in self.target.items():
            if i['kind']!='native_line':
                continue
            k=i['document'],i['page']
            seq=json.loads(i['lines'])[0]
            value=normalized(i['reading'])
            m=re.match(r'^ANLAGE:\s*(\d+)\b(.*?)\bRadtyp:\s*(.+)$',value)
            if m:
                self.save(item,'field_bound','report_annex_metadata','Explicit annex number and wheel type printed on the same line.',
                          value,{'annex_number':int(m[1]),'annex_description':m[2].strip(),'wheel_type':m[3]})
                continue
            role=simple.get(labels(value))
            if role:
                self.save(item,'field_bound',role[1],'Explicit printed section title or administrative text.',value,{'role':role[0]})
                continue
            if k not in page_cache:
                chars=json.loads(zlib.decompress(self.src.execute('SELECT objects FROM page WHERE document=? AND number=?',k).fetchone()[0]))['chars']
                page_cache[k]={c['seq'] for c in chars if (decode(c['text']) if k[0]==CID_DOC else c['text']).strip()}
            glyphs=members(self.src.execute('SELECT members FROM block WHERE id=?',(i['source_key'],)).fetchone()[0])&page_cache[k]
            hit=by_page[k]
            cells=set().union(*(hit.get(g,set()) for g in glyphs))
            n=sum(g in hit for g in glyphs)
            if glyphs and n==len(glyphs):
                self.save(item,'field_bound','physical_cells_only','Every non-space glyph belongs to a cited cell with known role. The cell records preserve its individual scope.',
                          value,{'matched_glyphs':n},[(c,'exact_native_glyph_membership') for c in sorted(cells)])
                continue
            candidates=csource.get((*k,seq),[])
            proven=[r for r in candidates if value and value in normalized(r['literal']) and r['code']]
            if len(proven)==1:
                r=proven[0]
                first=self.lines.get((*k,r['line']))
                refs=[(first['id'],'same_page_condition_definition_start')] if first else []
                self.save(item,'field_bound','same_document_condition_definition',
                          'The full native line appears verbatim in the document-local scoped definition. Vehicle scope requires a resolved row reference.',
                          value,{'definition_id':r['id'],'condition_code':r['code']},refs)
                continue
            if n:
                self.save(item,'partially_bound','physical_cells_only','Only some native glyphs belong to labeled cells. Remaining text has no unique field or condition scope.',
                          value,{'matched_glyphs':n,'significant_glyphs':len(glyphs)},[(c,'partial_exact_native_glyph_membership') for c in sorted(cells)])
            else:
                why=('Several scoped definitions cite the line and none can be chosen safely.' if len(candidates)>1 else
                     'No verified field cell or complete document-local condition covers the line. Its section, adjoining prose or application reference must establish scope.')
                self.save(item,'open','undetermined',why,value,{'candidate_definitions':[r['id'] for r in candidates]})

    def residuals(self):
        for item,i in self.target.items():
            if item in self.done:
                continue
            assert i['kind']=='table_cell'
            where=self.cell_location.get(item,[])
            context={'slots':[list(w) for w in where]}
            if len(where)>1:
                reason='The physical owner spans several grid slots. No unique column and row scope was proven.'
            elif where:
                t,r,c=where[0]
                context['row_literals']=[normalized(v[0]['reading']) for _,v in sorted(self.row(t,r).items())]
                reason='The physical row is known. The source heading, section continuation or selector has not been verified for this cell.'
            else:
                reason='No unique physical grid owner was found. The printed crop and line references are retained.'
            self.save(item,'open','undetermined',reason,normalized(i['reading']),context)
        assert len(self.done)==len(self.target)


def main():
    if RESULT.exists() or STAGING.exists():
        raise SystemExit('Audit output already exists')
    with closing(catalog.connect()) as src, closing(sqlite3.connect(OUT.as_uri()+'?mode=ro',uri=True)) as old, closing(sqlite3.connect(STAGING)) as out:
        old.backup(out)
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            review=Review(src,out)
            review.ocr()
            review.profiles()
            review.other_cells()
            review.native_lines()
            review.residuals()
            assert out.execute('SELECT count(*) FROM scope_review_with_source').fetchone()[0]==14489
            assert out.execute("SELECT count(*) FROM scope_review_with_source WHERE bbox IS NULL OR trim(reason)=''").fetchone()[0]==0
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report={
            'decisions':[dict(r) for r in out.execute('SELECT kind,review_state,count(*) AS items FROM scope_review_with_source GROUP BY 1,2')],
            'cell_scopes':dict(out.execute('SELECT scope,count(*) FROM scope_cell_role GROUP BY scope')),
            'ocr_groups':out.execute('SELECT count(DISTINCT crop_sha256) FROM ocr_line_visual_review').fetchone()[0],
            'evidence_links':out.execute('SELECT count(*) FROM item_scope_evidence').fetchone()[0],
            'integrity_check':'ok','foreign_key_violations':0,
        }
    STAGING.replace(RESULT)
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(j(report))


if __name__=='__main__':
    reps={}
    main()


