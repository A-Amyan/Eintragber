"""Finish visual numeric checks and recheck ambiguous word boundaries and torque selectors."""
from collections import defaultdict
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import re
import sqlite3

from PIL import Image

import catalog
from reconcile_information import j
from verify_ocr_final_review import area,bounds,grid_mark,native_page,norm,overlap
from verify_workshop_final_review import DB,REPORT,types

VISUAL=[["0e35494a2523bc224b37f92960320189c0ae8648aace8f67c58a6a65a0a16e6d",9,18,"8020","9020","9020"],["0e35494a2523bc224b37f92960320189c0ae8648aace8f67c58a6a65a0a16e6d",20,18,"8020","9020","9020"],["135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0",2,138,"18","8","R18"],["2a62ba831b20c93e1c63e9ab28813987a91f8205a39b7dcafd1425061b5cbed4",1,233,"571","57,1","57,1"],["44226fbaba5048e53d35a81c19c26dadc6c1824657e4be8cc5a91c5f97a34f31",1,212,"155","55","55"],["44226fbaba5048e53d35a81c19c26dadc6c1824657e4be8cc5a91c5f97a34f31",6,75,"1100","100","100"],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",1,394,"571","57,1","57,1"],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",8,139,"25","45","45"],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",8,150,"25","45","45"],["484eeffce681eb5cd83dd6147110c20fdf1e3e03053e78dd3140e937495d9cac",12,172,"25","45","45"],["50460a04f551d814051457c0999712c29bbf7615a0738ed152fc6f207ad610b0",7,36,"20","40","40"],["50460a04f551d814051457c0999712c29bbf7615a0738ed152fc6f207ad610b0",7,44,"20","40","40"],["50460a04f551d814051457c0999712c29bbf7615a0738ed152fc6f207ad610b0",7,88,"20","40","40"],["50460a04f551d814051457c0999712c29bbf7615a0738ed152fc6f207ad610b0",7,126,"20","40","40"],["50460a04f551d814051457c0999712c29bbf7615a0738ed152fc6f207ad610b0",7,142,"20","40","40"],["50460a04f551d814051457c0999712c29bbf7615a0738ed152fc6f207ad610b0",12,171,"25","45","45"],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",3,67,"165","65","65"],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",8,375,"4","94","94"],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,335,"36","96","96"],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,385,"257","230231","230 | 231"],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,470,"257","230231","230 | 231"],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",12,19,"9","91","91"],["a372fabbf6d6b93a3b4810d0d07bbdd4f137cfce4b70e6954ae44b13d7ad49ba",2,282,"1141","141","141"],["d35d6c42b2d4e0f46366514bea545d970a11b846ebd7828a1bfe53cbb61963f7",6,60,"25","45","45"],["d35d6c42b2d4e0f46366514bea545d970a11b846ebd7828a1bfe53cbb61963f7",6,188,"25","45","45"],["d35d6c42b2d4e0f46366514bea545d970a11b846ebd7828a1bfe53cbb61963f7",9,126,"25","45","45"],["d35d6c42b2d4e0f46366514bea545d970a11b846ebd7828a1bfe53cbb61963f7",10,76,"25","45","45"],["e812427b018a44c33786ec3bac4e8aab7ce88dd5b355939ad83e13589537d072",2,98,"571","57,1","57,1"],["e812427b018a44c33786ec3bac4e8aab7ce88dd5b355939ad83e13589537d072",2,158,"571","57,1","57,1"],["e812427b018a44c33786ec3bac4e8aab7ce88dd5b355939ad83e13589537d072",8,70,"25","45","45"],["e812427b018a44c33786ec3bac4e8aab7ce88dd5b355939ad83e13589537d072",8,80,"25","45","45"],["ef03a89debfaeeaf2109b4d3c20d565a949a288dc52fb81dc81c067c4b3e7a03",10,156,"1110","110","110"]]
PRINTED_OCR={
 'ü':('ii','u','il','i','li'), 'Ü':('U','II','ii'), 'ä':('a','é','à'),
 'ö':('o','6'), 'ß':('B','R','S','ss'), 'Ø':('0','3','9','2','©','@','O'),
 '§':('8','S'),
}
LEGEND={
 'a372fabb':{'GH':[(110,45),(120,47)],'GHE':[(110,45)],'GJ':[(120,47)],'BL':[(120,47),(140,52)],'BLE':[(120,47)]},
 'bd836484':{'GH':[(110,52),(120,54)],'GHE':[(110,52)],'GJ':[(120,54)],'BL':[(120,54),(140,58)],'BLE':[(120,54)],'KF':[(110,52),(120,54)],'KE':[(110,52)]},
 '0e35494a':{'GH':[(110,39),(120,40)],'GJ':[(120,40)]},
}


def visual(src,out):
    for doc,page,ordinal,a,b,value in VISUAL:
        w=out.execute("""SELECT * FROM ocr_disagreement_followup_with_source WHERE document=? AND page=? AND ordinal=?""",
                       (doc,page,ordinal)).fetchone()
        assert w['ocr_literal']==a and w['prior_native_literal']==b and w['state']=='open'
        p=src.execute("""SELECT png,width,height FROM page_image i JOIN page p ON p.document=i.document AND p.number=i.page
                        WHERE i.document=? AND i.page=?""",(doc,page)).fetchone()
        assert sha256(p[0]).hexdigest()==w['image_sha256']
        im=Image.open(BytesIO(p[0])).convert('L')
        x,y,u,v=json.loads(w['ocr_bbox'])
        bb=[max(0,x-10),max(0,y-5),min(p[1],u+14),min(p[2],v+5)]
        crop=im.crop(tuple(int(q*f) for q,f in zip(bb,(im.width/p[1],im.height/p[2],im.width/p[1],im.height/p[2]))))
        digest=sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
        reason='The printed numeric or code fragment was read on the enlarged source image. Grid strokes and nearby characters are separate.'
        if value=='230 | 231':
            reason='The crop shows two different reference-chart rows, 230 and 231. OCR merged their marks into a spurious single reading.'
        elif value=='R18':
            reason='The visible text is part of the tire size ending in R18. OCR and the earlier native word window captured only fragments.'
        out.execute("""UPDATE ocr_disagreement_followup SET state='visually_confirmed',confirmed_literal=?,reason=?,
                     evidence_bbox=?,crop_sha256=?,visual_representative=? WHERE document=? AND page=? AND ordinal=?""",
                    (value,reason,j(bb),digest,j([doc,page,ordinal]),doc,page,ordinal))


def alternatives(t):
    parts=[]
    for ch in t:
        opts=PRINTED_OCR.get(ch)
        if opts:
            parts.append('(?:'+'|'.join(re.escape(x) for x in (ch,*opts))+')')
        else:
            parts.append(re.escape(ch))
    return ''.join(parts)


def align(src,out):
    code_docs={(r[0],r[1]) for r in out.execute("SELECT DISTINCT row_document,code FROM full_application_condition")}
    words=out.execute("""SELECT * FROM ocr_disagreement_followup_with_source WHERE state='open'
                          ORDER BY document,page,ordinal""").fetchall()
    current=None
    for w in words:
        k=w['document'],w['page']
        if current!=k:
            index,tokens,_,_=native_page(src,*k)
            grids=[json.loads(x[0]) for x in out.execute("""SELECT bbox FROM inventory_item WHERE document=? AND page=?
                    AND kind IN ('visual_rect','visual_line')""",k)]
            current=k
        raw,prior=w['ocr_literal'],w['prior_native_literal']
        a,b=norm(raw),norm(prior)
        box=json.loads(w['ocr_bbox'])
        x,y,u,v=box
        possibilities=list(tokens.get(b,[]))
        if not possibilities:
            # Recover the earlier glyph spelling on one baseline. Search only inside a narrow
            # local window and retain each candidate's actual span.
            groups=defaultdict(list)
            for level in range(int((y-2)//8),int((v+2)//8)+1):
                for text,q,seq in index.get(level,[]):
                    if x-4<=(q[0]+q[2])/2<=u+4 and y-2<=(q[1]+q[3])/2<=v+2:
                        groups[seq].append((text,q,seq))
            for seq,g in groups.items():
                g.sort(key=lambda z:z[1][0])
                for start in range(len(g)):
                    literal=''
                    for stop in range(start,len(g)):
                        literal+=g[stop][0]
                        n=norm(literal)
                        if len(n)>len(b):
                            break
                        if n==b:
                            possibilities.append((seq,literal,bounds(g[start:stop+1])))
                            break
        hits=[(seq,lit,bb) for seq,lit,bb in possibilities if
              overlap(bb,box)/max(.1,area(bb))>=.57 and overlap(bb,box)/max(.1,area(box))>=.34]
        # Multiple readings in different rows are not resolved by a spelling heuristic.
        ids={seq for seq,_,_ in hits}
        if len(hits)!=1 or len(ids)!=1:
            continue
        seq,literal,bb=hits[0]
        state='native_word_alignment_supported'
        why=None
        if a.casefold()==b.casefold():
            why='One exact native word is aligned to the image region. The difference is letter case or typography.'
        elif len(b)>=3 and re.fullmatch(alternatives(b),a,re.I) and any(c in PRINTED_OCR for c in b):
            why='One exact native word is aligned to the image region. Its printed German diacritic or special symbol accounts for the raster spelling.'
        elif b and a.strip('|[]_()')==b and a!=b and not any(c in b for c in '|[]_()'):
            if grid_mark(box,grids) or re.fullmatch(r'[|_]+.*|.*[|_]+',a):
                why='The original word is supported by its glyph span. Extra OCR marks at its boundary are not part of the native token.'
        elif re.fullmatch(r'^[+-]?\d+[,.]\d+$',a) and a.replace(',','.')==b.replace(',','.'):
            why='The aligned native token supplies the printed decimal separator.'
        else:
            aa=a.rstrip(';,.)')
            cc=b.rstrip(';,.)')
            if len(cc)==3 and (k[0],cc) in code_docs and aa in {cc.replace('I','1'),cc.replace('O','0'),
                    cc.replace('J',''),cc.replace('B','8'),cc.replace('C','0')}:
                state='source_condition_code_supported'
                why='The uniquely aligned native token is a documented condition code in this report. OCR altered or omitted a code character.'
        if why:
            out.execute("""UPDATE ocr_disagreement_followup SET state=?,confirmed_literal=?,reason=?,native_lines=?,evidence_bbox=?
                          WHERE document=? AND page=? AND ordinal=?""",
                        (state,literal,why,j([seq]),j(bb),*k,w['ordinal']))


def torque(out):
    loc={(r['document'],r['page'],json.loads(r['lines'])[0]):r for r in out.execute(
          "SELECT id,document,page,lines,literal FROM inventory_item WHERE kind='native_line'")}
    f=defaultdict(dict)
    for r in out.execute('SELECT application,field,literal FROM full_application_field'):
        f[r['application']][r['field']]=r['literal']
    for row in out.execute("SELECT * FROM workshop_followup_with_source WHERE field='mounting_torque' AND state='scope_open'").fetchall():
        app,doc=row['application'],row['document']
        prefix=doc[:8]
        typ=types(f[app].get('vehicle_type',''))
        choice=None
        if prefix=='a1dfe37b' and row['page'] in (9,10,11) and typ and typ<={'A','A-2D','B','B-2D','D','D-N2D','D-2D','F','P'}:
            choice=(140,(8,37),[(8,26),(8,29),(8,30),(8,32),(8,33),(8,35)])
        elif prefix=='4bccb6bb' and typ and typ<={'XW5(EU,M)','XW5(EU,M)-TMG','XW5P(EU,M)'}:
            choice=(103,(1,47),[(1,48)])
        elif prefix=='7cc4b405' and row['page']==3 and 'Baureihe W906' in f[app].get('trade_name',''):
            choice=(180,(2,38),[(2,35),(2,36),(2,39),*((3,n) for n in range(12,21))])
        context=json.loads(row['context'])
        if choice:
            nm,(p,n),section=choice
            i=loc[doc,p,n]
            assert str(nm)+' Nm' in i['literal']
            evidence=[(i['id'],'printed_torque')]+[(loc[doc,pg,no]['id'],'printed_section_scope') for pg,no in section]
            reason='The printed type list, continuation or application-table header identifies all types in this row and the same torque.'
            note=f'{nm} Nm für die im Gutachten zugeordneten Fahrzeugtypen. Befestigungsmittel laut Gutachten beachten.'
            context['method']='verified_complete_type_list_or_table_header'
            out.execute("""UPDATE workshop_followup SET state='value_bound',value=?,reason=?,note_de=?,context=?
                         WHERE application=? AND field='mounting_torque'""",
                         (j({'torque_nm':nm,'qualifier':None}),reason,note,j(context),app))
            out.executemany('INSERT OR IGNORE INTO workshop_followup_anchor VALUES(?,?,?,?)',((app,'mounting_torque',e,r) for e,r in evidence))
            continue
        if prefix not in LEGEND:
            continue
        page=4 if prefix=='0e35494a' else 1
        known=[]
        for t in sorted(typ):
            for nm,n in LEGEND[prefix].get(t,[]):
                i=loc[doc,page,n]
                known.append({'type':t,'torque_nm':nm,'item':i['id']})
                out.execute('INSERT OR IGNORE INTO workshop_followup_anchor VALUES(?,?,?,?)',
                            (app,'mounting_torque',i['id'],'conflicting_type_torque'))
        if known:
            context['printed_type_specific_candidates']=known
            out.execute("UPDATE workshop_followup SET context=? WHERE application=? AND field='mounting_torque'",(j(context),app))


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        with out:
            visual(src,out)
            align(src,out)
            torque(out)
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['workshop']=[dict(r) for r in out.execute('SELECT field,state,count(*) AS items FROM workshop_followup GROUP BY 1,2')]
        report['workshop_anchors']=out.execute('SELECT count(*) FROM workshop_followup_anchor').fetchone()[0]
        report['ocr']=dict(out.execute('SELECT state,count(*) FROM ocr_disagreement_followup GROUP BY state'))
        report['ocr_open_reasons']=dict(out.execute("SELECT reason,count(*) FROM ocr_disagreement_followup WHERE state='open' GROUP BY reason"))
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()


