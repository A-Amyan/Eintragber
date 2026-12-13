"""Record source-image dispositions without promoting illustrated examples to fitment."""
from contextlib import closing
from hashlib import sha256
from io import BytesIO
import json
import math
import sqlite3

from PIL import Image

import catalog
from finish_information_audit import document
from reconcile_information import OUT, REPORT, j

RECTS = ["ce0c88a681e4b51908af465b325457982009ea53e4cf5258b89fa8a03b308271","d15d7b7691a5e3257d9c20cd32397f0b9bb9656190a79a539c2d8a0833e63ac0","c0829b518bec0fa8625f052e7a4a3f2436bee5db0ba060e67664ec94e9db6fb0","871aa175b050d3a49cc69140cceb8c02b4590b5728ee4f3251176af64f99a9d7","7b44cd7834df74b43e7cac4ab9a9e95f6fdab3830738ba136a0c23d85c8f6d31","085df04f70c677dd8ada5ca7d0428effb288d9cad4c71df02672a7c455a4cfcc","6893e553941a48271940494af0cff57c486b44470a6b8e239b7af486f60df17e","a34a4991b378b5d79844395d054216552e976d65adbb206d4e75e79798bfaea8","5f6842a93eaaab6fc1542ffd0ba2db1e3916870a50a5cbf7eea3ebe6ad690b49","09f50e91bf8c6c7527202f87555eabe0f4a9401343bec8e9e485dec3d8429e75","74aa0ab0f462c281caee0be9023127d1df72193a6229107d88675b8cdf9ebc8c","cf9264d0769947a4bcf0b01b7d5132cc7112af7fb7fb6b95f12ccaf3908547ff","23c1547e6769f263329df14120dd6e14c2dccc96cd2d05c8530553460f93bc4f","48adad07234b60c52cfbdd1cf05b801bc74953762289a47f588b591ffb30aa9e","d5d07a16cfbabfd8184ddb05f567a8dcc98750da01cd740b964409160eb339ab","0e18d60ccb90b759830d86f8d7d89983bc6398c1ae900fd2a760620c91f4c8de","e6bc0dac59196ac8889f1c61acf8af1c325119f6c6b33820f8b6220c2d4f31e5","29643a488d211e8daf6d2ee59d89a5bdb1e58ca701c425c2244352e2fe3b9ea1","5bd547ee42f5e36521213f4c7396d31ff43fb1c191b9d5a68df1a4262310a26c","38bef82637b9725b116dac3e212247e3efe779bfa92916eb521ffebfd021dc0b","86a7a29bd34a8aa61d97981cabb4ff58f3af01169a0077823f5a37faae1e4171","f2f97eec68f29932e7bd021573d7986e0383b722c9b4a80d43f7f5371c3e61d2","7e90ffe053123909e38441dd19327ea27f9e5a49ca6920a299a9880b2cb0f0d4","82b245baaa515cd8bccac26217d2ebfdf2fff23fce2391739845ea30a0f1a95d","0ca74fd677dd788298caea1e1568afba1004a1fd37e0aa376ec19e16e86b2f6b","17ecd6565ec25237dd1cd826ac9606a6eed87c9490fceddf4c73961bdcff4de8","6093fbe6abc81d876bc1a79beb11fa5d9db5e559e72b60cb77c451fe1c0300bd","1a5d310e2d333e5aa8bbb4e7a3f7ce79ce8ebf538dc1a6ae24bd94ec56113ea1","98b9dc3b476062fadb4e56dd921061cce388788c454a3778a8010a0fdb26a0a8","e8917b74bfb97f7dcc9ebcc0c2397617f582c93f970b570eca6e10c19f490dc5","d21447029ba054238fa15cd4b1735fe253a97d922558702b3cdd91f7d1299a4f","fc0d719bee8d64a73247bcaee93db7cd006415973e53761ee1799862454d39ef","4731c451c93e75f3cfa80d4ed3831a9b93419ce0a2451f6939104134998e9b0f","5d141978523cc3970e2d7f2f098f973e11add6759a67c80d9962dd1e9fe799a5","d86832a7b10991eb5a01962cf7d16a7bd66bf05766b71de45002026863ef68b7","8235947aa0b7109af125a5f515b93baf1a760bcdc6d64cc445d9ca71d684be76","ae7ee77b7f067c4c691219fc9abee44afc800aea321799d5d872feb4e91a5d51","900204863945e6821c7df413cd9d260c59453c42279dfa3cf0e8789ded27c60b","1408e541c7517250d7f0fd4a0aa980af425a461678957c638b82862d03429533","1849cc7b2007fffec78e894b904cf43e0aecae6ddb6cab37c1c805c745acaa71","79046ec6ca548a9832f7811ce2a3b545becaafaf6554e7c0654a5a626cdd6c66","3c3eebd7cfe2bdae17ceabc624ad990fbf6affe41edcccd916a03de8dc1a1a34","d82ee680007d9a0e1cbaa6edde65f7ec368f8b5347725ccd85773e5f98f1a726","4718cfb5c416130d117f1804bc7ac379d91164fed5144ebbd78e6817cbefb815","e54bf13d17c05f1066b2dae165375856c5f479f2696034a1b970b1da229fdba8","1c011625058bcb26ca144e18b7ee2e2fff629b2e3ce9d20e8d709592df51f3c9","d83e8363b6faab45f9a6053c9f7c5e93799e65e97c7006265574b8dce3c330ae","3b444218b504fba90cf9ed8534bc9c5481ec1f24a46ca11ad0e49b0718debf8b","356f4cdca6dc7f138f663af94a5f3bfb65373aa368e5d415155f18e527e7dc32","e9ab68c6d174d1c14ce07962f2bed02c3c5e122ff52448d7082a3bdc919b0ed1","39eedfc236a62b3796ccde44eb765ec3fd316ee50e505c320db92ef95555e536","381fab4bbf7cc8cce7f4d662cfd8b906739bd82f84dd6d3c74f59c7786e21246","5c72c041817e482d2395e787c731ed9819b85af4e82d7f63dbe22b3324fbcf90","441d8cb5c21ecf66675feb54dbe46abab34964cd9502f9f4e0d51da7ed71fb11","483b3f2a7dac7123a5bf92b83a45393e6badb3c3014adfcc30dedef49024e3c7","915b221e0e859fa1969176958002d2a26fc2e72a3f5b327b3df6387eb9c1faf0","a185af8ebb2532cd89f1c369dcbb688aa59b2d38a551acca74babf899c25c905","cabd55b33ce32f073f262eb37081bf3f79c72a76ae264068edf63d0454c0e569","70b8808af5c7b6370cf89d564e7374ee09487b9c6aaf0412b7680150fd6ceb36","c9d261a85a796074d360e7641f0914919086adb5681f29e0856d7c1885b4d2b4","6f9be952005e8a4c726c0cd41dab9a3f82cb88673f55d942ea81622d8c307ca4","95fc7893f54635c709de45d237a38f97e6d469180a13807e7cd2d4b2947899f1","362606e3d7ba586be48109d3a0b9ab6651527e98cceca64c756ebba8fc711266","75221228b9e9ca05e811eeac62022755c731e927415a90c051651309823221e9","655906dfdf8ad1a427df708dda26fa3c455810039927c5836688431db8f914fb","fc99646602787033267a3e6d19e7854b9d212e7b08504f87bebaa847b7cdc918","daa6a71154204213742c89b187073e5b6848a14e2349f068a227bde0db2216b1","f3070e13aebb1ef3909fc5966d7457876a893230c4fe1b97a6ccfc64ccae8275","9ecfdc4a3a6beb0ad7613e5d5198eb05350e2a44c825349b0cfa4bd7f524f232","2dac0b71dccaad2463ea2c95c6d36fd08cb80f7fd063c59c576f990ab4261931","8d55515bbbdda8156c5bb9fc2a51d033d5913abddb334e97e0e4f90f3e8397fe","76e456a9d8b5b1619783f0ad9ce1f50377bd5fabe78a7a039472bfbaa6cb26bb","d777e75533b25f9262a491eefe50441e565fe5f90aa356d7fd14f8cc2d156ebf","be7e1a3ad3a03b0c0df1eec7a5cd29c5a816717a950d3f3fae7327b60dc9d408","b6a3e9dc114fc83c83c85b3be7e0c36456ef459801aee9f85d9f55f16e75099f","9c47f97900fa17d6136a844a0fca79ffc25a1ebdf8606c37d19ac0b346f8a339","7de135730a8eb7135bd67d6573123c25f28e16242ed4b01b9fecd965a9d2aba4","be6c3d2a31f7773ff0447668f2f3f7e0d1501c19554c556b8aed8ea5cd8b6b11","d07cf04af3f1538c10e5720db9f43224577412aa78cac67a2be77522d9f52b7e","f0b2541e1cec9431e6c0271108087aa6fbed8ab13ead314df58065ba8c733ffb","f987c2232ba8385d75ecd93e129917242b4ab48932435f21170afee9829db935","4d59cef15e241a37bd94df4afb6ec84cb516f829c61e08caff1efe11f86fab3e","111855d2d332209f1b74b7b5c1e73f99c38a2b8ab8e7b61814c8cfcce43c18e5","7d9e69c1ec1fc3e3d89c024c1761af2824d8763c0e72ab88e7b5d6a86c75df0e","fb1ac45cc84ad82d17f01e7dd234d14666aff21b661e190489741bb463112726","7499dbe79fe353b6cef6e86264a160d1665d61adafe8962bc1b21908dad52a05","84f66b5a050689f21b0ad5f311554d1307ca5f82765c09853e20cca1b1d92f27","b92ffeb94c9a93b59aa1f92d7e8b542c7b7b8a18f04c74c9dc728a991c9bbecb"]
IMAGES = {
    57927:'seal_signature',7823:'qr',70559:'qr',133218:'qr',123664:'qr',
    120289:'seal_austria',120290:'signature',113660:'qr',99387:'qr',
    7677:'seal_signature',68772:'seal_austria',68773:'signature',166827:'seal_nord',
    166828:'signature',3022:'seal_signature',28564:'qr',
}
DESCRIPTION = {
    'qr':('QR code','The visible type is confirmed. Encoded contents remain undecoded.'),
    'signature':('Handwritten signature','Stroke presence is visible. Identity and authentication remain unverified.'),
    'seal_signature':('TÜV Rheinland seal with handwriting','Issuer branding is legible. Signer and fine stamp text remain unverified.'),
    'seal_austria':('TÜV AUSTRIA seal','Issuer branding is legible. Stamp authentication remains unverified.'),
    'seal_nord':('TÜV NORD seal','Issuer branding is legible. Fine stamp text and authentication remain unverified.'),
    'arch_diagram':('Radmitte 0; x [mm]; y [mm]; Fahrtrichtung ←','Reference diagram only. The drawing supplies a coordinate convention and no individual dimension or axle assignment.'),
    'stroke':('Printed rule or stroke','Visible stroke only. It carries no standalone textual value.'),
    'logo':('Issuer branding','Logo is visible. No technical value comes from the logo.'),
    'form':('Printed form or table region','This overlapping rectangle is not a standalone value. Read the text and its source cells separately.'),
    'watermark':('Vertical approval mark','The object marks a margin identifier. The margin glyphs remain individually anchored; this is not a vehicle row.'),
}
STROKES={0,2,3,4,6,8,12,13,14,16,18,21,*range(65,88)}
WATERMARKS={1,11,15,17,22}
LOGOS={5,7,9}
DIAGRAMS={10,23}
SCHEMA="""
CREATE TABLE IF NOT EXISTS graphic_visual_disposition(
 item INTEGER PRIMARY KEY REFERENCES inventory_item,
 representative INTEGER NOT NULL REFERENCES inventory_item, image_sha256 TEXT NOT NULL,
 pixel_sha256 TEXT NOT NULL, classification TEXT NOT NULL, observation TEXT NOT NULL,
 reason TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS graphic_verified_fact(
 document TEXT,page INTEGER,fact TEXT, literal TEXT NOT NULL, structured TEXT NOT NULL,
 source_items TEXT NOT NULL,bbox TEXT NOT NULL,image_sha256 TEXT NOT NULL,
 scope TEXT NOT NULL,reason TEXT NOT NULL,
 PRIMARY KEY(document,page,fact),FOREIGN KEY(document,page) REFERENCES inventory_page);
CREATE TABLE IF NOT EXISTS graphic_verified_fact_source(
 document TEXT,page INTEGER,fact TEXT,item INTEGER REFERENCES inventory_item,
 PRIMARY KEY(document,page,fact,item),
 FOREIGN KEY(document,page,fact) REFERENCES graphic_verified_fact);
CREATE VIEW IF NOT EXISTS graphic_open_details AS
 SELECT i.document,i.page,i.bbox,g.* FROM graphic_visual_disposition g JOIN inventory_item i ON i.id=g.item
 WHERE classification IN ('qr','signature','seal_signature','seal_austria','seal_nord');
"""


def fact(out,doc,page,name,literal,value,scope,reason,*,lines=(),items=(),region=None):
    src=[]
    for seq in lines:
        row=out.execute("SELECT id,bbox FROM inventory_item WHERE document=? AND page=? AND kind='native_line' AND lines=?",
                        (doc,page,j([seq]))).fetchone()
        assert row,(doc,page,seq)
        src.append(row)
    for item in items:
        row=out.execute('SELECT id,bbox FROM inventory_item WHERE id=? AND document=? AND page=?',(item,doc,page)).fetchone()
        assert row,(item,doc,page)
        src.append(row)
    if region is None:
        boxes=[json.loads(r['bbox']) for r in src]
        region=[min(b[0] for b in boxes),min(b[1] for b in boxes),max(b[2] for b in boxes),max(b[3] for b in boxes)]
    p=out.execute('SELECT image_sha256 FROM inventory_page WHERE document=? AND page=?',(doc,page)).fetchone()
    out.execute('INSERT INTO graphic_verified_fact VALUES(?,?,?,?,?,?,?,?,?,?)',
                (doc,page,name,literal,j(value),j([r['id'] for r in src]),j(region),p[0],scope,reason))
    out.executemany('INSERT INTO graphic_verified_fact_source VALUES(?,?,?,?)',
                    ((doc,page,name,r['id']) for r in src))


def readings(out,body,worked):
    reason='Text and red circles read in context. Values are explicitly labeled Beispieldaten.'
    for page,seq,speed,required,alternate in [
        (8,38,198,['91 H','93 H'],[None,None]),(9,22,230,['94 V','96 V'],['91 W','93 W']),
    ]:
        for n,load in enumerate((1210,1265)):
            value={'axle':n+1,'axle_load_kg':load,'speed_kmh':speed,'required':required[n],'alternate':alternate[n]}
            literal=f'{load} kg; {speed} km/h; {required[n]}'+(f'; {alternate[n]}' if alternate[n] else '')
            fact(out,worked,page,f'worked_example_axle_{n+1}',literal,value,'worked_example_only',reason,lines=(seq+n,seq+2))
    fact(out,worked,8,'example_chart_required','91 → 1230 kg; 93 → 1300 kg; H',
         {'chart_speed_kmh':201,'chart_speed_with_tolerance_kmh':210,'li_capacity_before_slash_kg':{'91':1230,'93':1300},'required_symbol':'H'},
         'worked_example_only','Arrow and circles identify example chart entries.',
         region=[70,570,570,775])
    fact(out,worked,9,'example_chart_required_and_alternative','94 V → 1223 kg; 91 W → 1230 kg; 96 V → 1296 kg; 93 W → 1300 kg',
         {'required_before_slash_kg':{'94 V':1223,'96 V':1296},'alternate_after_slash_kg':{'91 W':1230,'93 W':1300}},
         'worked_example_only','The report illustrates before-slash and after-slash readings with arrows and circles.',
         lines=(33,37),region=[70,365,568,640])
    for label,axis,before,after,region,items in [
        ('front_coverage_forward',1,30,None,[64,278,218,465],[165545]),
        ('front_coverage_combined',1,30,50,[221,278,502,465],[165546,165547]),
        ('rear_coverage_rearward',2,None,50,[64,496,218,701],[165548]),
        ('rear_coverage_combined',2,30,50,[221,496,502,701],[165549,165550]),
    ]:
        literal='; '.join(x for x in (f'{before}° vor der Radmitte' if before else '',f'{after}° hinter der Radmitte' if after else '') if x)
        fact(out,body,6,label,literal,{'axle':axis,'before_deg':before,'after_deg':after},
             'illustrated_inspection_geometry','The red regions demonstrate coverage angles. Applicability requires the row-specific condition.',items=items,region=region)
    for name,item,literal,val in [
        ('fastener_torque',165071,'204 Nm',{'torque_nm':204,'fastener_code':'BF1','axles':[1,2]}),
        ('fastener',165070,'Serien-Radmutter, Kegel 60°, Gewinde M14x1,5',{'fastener_code':'BF1','seat_angle_deg':60,'thread':'M14x1,5'}),
        ('offset',165042,'49 mm',{'offset_mm':49}),('wheel_load',165048,'1250 kg',{'test_load_kg':1250}),
        ('pcd',165053,'120 mm',{'pcd_mm':120}),('hole_count',165044,'6',{'hole_count':6}),
        ('wheel_bore',165054,'74,50 mm',{'bore_mm':74.5}),('rolling_circumference',165056,'2115 mm',{'rolling_circumference_mm':2115}),
    ]:
        support={
            'fastener_torque':[165067,165069,165070],'fastener':[165067,165069],
            'offset':[165041],'wheel_load':[165047],'pcd':[165061],
            'hole_count':[165043],'wheel_bore':[165062],'rolling_circumference':[165064],
        }
        fact(out,body,1,name,literal,val,'report_form_value_only',
             'Value and labeled form were checked visually. Application still requires matching the report and wheel configuration.',
             items=[item,*support[name]])


def main():
    with closing(catalog.connect()) as src,closing(sqlite3.connect(OUT)) as out:
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        rows=out.execute("""SELECT * FROM inventory_item WHERE status='visual_read_required'
                            AND kind IN ('visual_image','visual_curve','visual_rect') ORDER BY kind,document,page,id""").fetchall()
        assert len(rows)==443
        assert len(RECTS)==len(set(RECTS))==88
        by_image={}
        representative={}
        cached_key=None
        body=document(out,'135a8ae767d8')
        worked=document(out,'7cc4b405d20e')
        pending=[]
        for i in rows:
            key=i['document'],i['page']
            if cached_key!=key:
                p=src.execute("""SELECT i.png,i.image_sha256,p.width,p.height FROM page_image i
                  JOIN page p ON i.document=p.document AND i.page=p.number WHERE i.document=? AND i.page=?""",key).fetchone()
                assert sha256(p['png']).hexdigest()==p['image_sha256']
                im=Image.open(BytesIO(p['png'])).convert('RGB')
                cached_key=key
            x,y,u,v=json.loads(i['bbox'])
            w,h=p['width'],p['height']
            crop=im.crop((max(0,int(x*im.width/w)),max(0,int(y*im.height/h)),
                          min(im.width,math.ceil(u*im.width/w)),min(im.height,math.ceil(v*im.height/h))))
            digest=sha256(str(crop.size).encode()+crop.tobytes()).hexdigest()
            group=i['kind'],digest
            rep=representative.setdefault(group,i['id'])
            if i['kind']=='visual_image':
                if i['id'] in IMAGES:
                    by_image[digest]=IMAGES[i['id']]
                c=by_image[digest]
            elif i['kind']=='visual_rect':
                n=RECTS.index(digest)
                c=('stroke' if n in STROKES else 'watermark' if n in WATERMARKS else 'logo' if n in LOGOS
                   else 'arch_diagram' if n in DIAGRAMS else 'seal_signature' if n==20 else 'form')
            elif key==(body,6):
                c='bodywork_illustration'
            else:
                assert key in {(worked,8),(worked,9)}
                c='worked_example_annotation'
            detail=DESCRIPTION.get(c)
            if c=='bodywork_illustration':
                detail=('Red outline around bodywork region','The marked drawing was checked in page context. Refer to the front/rear scope and angle facts.')
            elif c=='worked_example_annotation':
                detail=('Arrow, circle or connector in the LI/GSY worked example','The surrounding chart was checked visually. The object links or highlights a worked example.')
            pending.append((i['id'],rep,p['image_sha256'],digest,c,*detail))
        assert len(by_image)==16
        with out:
            out.executemany('INSERT INTO graphic_visual_disposition VALUES(?,?,?,?,?,?,?)',pending)
            for item,_,_,_,classification,_,reason in pending:
                status='graphic_subdetail_open' if classification in {'qr','signature','seal_signature','seal_austria','seal_nord'} else 'graphic_visually_classified'
                out.execute('UPDATE inventory_item SET status=?,reason=? WHERE id=?',(status,reason,item))
            readings(out,body,worked)
            for page in (8,9):
                out.execute('UPDATE visual_page_followup SET observation=? WHERE document=? AND page=?',
                            ('LI/GSY worked example with red-circle and arrow markup',worked,page))
            assert out.execute('SELECT count(*) FROM graphic_visual_disposition').fetchone()[0]==443
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        report=json.loads(REPORT.read_text(encoding='utf-8'))
        report['graphic_classifications']=dict(out.execute('SELECT classification,count(*) FROM graphic_visual_disposition GROUP BY classification'))
        report['graphic_verified_facts']=out.execute('SELECT count(*) FROM graphic_verified_fact').fetchone()[0]
        report['graphic_open_details']=out.execute('SELECT count(*) FROM graphic_open_details').fetchone()[0]
        report['open_by_kind']=dict(out.execute('SELECT kind,count(*) FROM review_queue GROUP BY kind'))
        report['source_database_sha256']=sha256(catalog.DB.read_bytes()).hexdigest()
        REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(j(report))


if __name__=='__main__':
    main()

