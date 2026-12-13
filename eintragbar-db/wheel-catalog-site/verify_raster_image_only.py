"""Save the visual dispositions for all OCR-only candidates outside inventoried images."""
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import sqlite3

from PIL import Image
import catalog
from build_comprehensive_inventory import DB,REPORT
from reconcile_information import j

REVIEWS=[["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",1,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",8,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",15,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",16,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",17,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",21,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",22,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",23,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d1c62759f55ef06f69c35767e37363f1bcaa20dedeebdb469643e19f55d92",25,12,"N","","The pixel region falls inside printed header text. The OCR letter N is not a standalone reading at this position."],["020d419c1433f7a2e6c889f7e3030782e6a20363ab37f336cb4a09bc8943d7b0",2,79,"3","","Only neighboring condition-list text and grid context are visible. No separate digit 3 is printed in the marked region."],["020d419c1433f7a2e6c889f7e3030782e6a20363ab37f336cb4a09bc8943d7b0",2,136,"3","","Only neighboring condition-list text and grid context are visible. No separate digit 3 is printed in the marked region."],["11449de88533f167a16a0d773977885261b530237d81b03ef05b624de904a43c",1,161,"i","","Visible table rule and nearby dot. No standalone letter is confirmed."],["11449de88533f167a16a0d773977885261b530237d81b03ef05b624de904a43c",3,23,"N","","The crop is part of an existing printed phrase. No separate N is present."],["135a8ae767d8fb11450bd1898d64d21cfe0e706b7590488aed359f960d4fd8c0",4,192,"\"","\"","The visible quotation mark belongs to the printed P.3 registration-field example, confirmed by native line 22."],["44226fbaba5048e53d35a81c19c26dadc6c1824657e4be8cc5a91c5f97a34f31",7,120,"24J;","24J;","The crop is on the printed code 24J, also visible in the already anchored native application line 24."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",8,259,"\\","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",8,272,"/","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",8,384,"Xt","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",8,392,"y","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,116,"\\","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,117,"/","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,119,")\\","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,343,"X","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,349,"_\\———","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,417,"J)","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["7cc4b405d20ec86a5a97fd47cc7402c11278a84d8ddda95b589d0dded92a2330",9,456,"J","","This region belongs to the red guide marks, arrows or grid strokes of the worked load/speed examples. It does not supply a standalone printed word."],["a372fabbf6d6b93a3b4810d0d07bbdd4f137cfce4b70e6954ae44b13d7ad49ba",2,118,"120;","12O;","The region contains 12O, with the letter O, already present on native line 20."]]
SCHEMA="""
CREATE TABLE raster_image_only_review(
 document TEXT,page INTEGER,ordinal INTEGER,crop_sha256 TEXT NOT NULL,review_bbox TEXT NOT NULL,
 PRIMARY KEY(document,page,ordinal),FOREIGN KEY(document,page,ordinal) REFERENCES raster_visual_confirmation);
"""


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(DB)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            for doc,page,ordinal,raw,read,reason in REVIEWS:
                w=out.execute("""SELECT * FROM raster_review_open WHERE document=? AND page=? AND ordinal=? AND assessment='image_only_candidate'""",
                              (doc,page,ordinal)).fetchone()
                assert w and w['raw']==raw,(doc,page,ordinal,raw)
                p=src.execute("""SELECT i.png,p.width,p.height FROM page_image i JOIN page p ON p.document=i.document AND p.number=i.page
                                 WHERE i.document=? AND i.page=?""",(doc,page)).fetchone()
                assert sha256(p[0]).hexdigest()==w['image_sha256']
                a,b,u,v=json.loads(w['bbox'])
                bound=[a-11,b-8,u+11,v+8]
                im=Image.open(BytesIO(p[0])).convert('RGB')
                crop=im.crop(tuple(map(int,(bound[0]*im.width/p[1],bound[1]*im.height/p[2],bound[2]*im.width/p[1],bound[3]*im.height/p[2]))))
                digest=sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
                out.execute('INSERT INTO raster_visual_confirmation VALUES(?,?,?,?,?,?)',(doc,page,ordinal,read,w['image_sha256'],reason))
                out.execute('INSERT INTO raster_image_only_review VALUES(?,?,?,?,?)',(doc,page,ordinal,digest,j(bound)))
            assert out.execute("SELECT count(*) FROM raster_review_open WHERE assessment='image_only_candidate'").fetchone()[0]==0
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['raster_image_only_visual_reviews']=out.execute('SELECT count(*) FROM raster_image_only_review').fetchone()[0]
        report['raster_open_priority']=dict(out.execute('SELECT priority,count(*) FROM raster_review_open GROUP BY priority'))
        report['raster_open_categories']=dict(out.execute('SELECT assessment,count(*) FROM raster_review_open GROUP BY assessment'))
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j({k:report[k] for k in ('raster_image_only_visual_reviews','raster_open_priority','raster_open_categories')}))


if __name__=='__main__':
    main()

