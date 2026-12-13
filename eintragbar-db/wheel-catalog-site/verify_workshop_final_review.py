"""Independent follow-up audit of the frozen workshop queues."""
from collections import defaultdict
from contextlib import closing
import json
from pathlib import Path
import re
import sqlite3

import catalog
from build_comprehensive_inventory import DB as PREVIOUS
from reconcile_information import j

ROOT=Path(__file__).resolve().parent
DB=ROOT/'wheel-information-final-review.sqlite'
REPORT=ROOT/'information-final-review.json'
SCHEMA="""
CREATE TABLE workshop_followup(
 application TEXT REFERENCES inventory_workshop,field TEXT,state TEXT NOT NULL,value TEXT,
 reason TEXT NOT NULL,note_de TEXT NOT NULL,context TEXT NOT NULL,
 PRIMARY KEY(application,field));
CREATE TABLE workshop_followup_anchor(
 application TEXT,field TEXT,item INTEGER REFERENCES inventory_item,role TEXT NOT NULL,
 PRIMARY KEY(application,field,item,role),
 FOREIGN KEY(application,field) REFERENCES workshop_followup);
CREATE VIEW workshop_followup_with_source AS
 SELECT w.application,w.document,w.page,w.lines,w.bbox,f.field,f.state,f.value,f.reason,f.note_de,f.context
 FROM inventory_workshop w JOIN workshop_followup f USING(application);
"""

# Selectors come from the complete printed torque lists, including alternatives.
TORQUE={
 '0e35494a':{'GJ':(120,4,40),'KE':(110,4,39),'KF':(110,4,39),'JF':(110,2,53),'RP':(100,3,42),
             'XMFL':(107,2,52),'QL':(120,2,54),'QLE':(120,3,43),'ER':(110,4,39),'ERE':(110,4,39),
             'M156':(100,4,23)},
 '020d419c':{'3':(110,1,35),'E':(115,1,48),**{x:(140,2,33) for x in ('J','JV','K','KV','S','T')}},
 'cec8618d':{x:(110,1,23) for x in ('B5','4B','C4')},
 'a1dfe37b':{'JB':(125,6,27),'CCX':(128,6,28)},
 '09177063':{x:(110,1,47) for x in ('XPA1F(EU,M)','XPA1F(EU,M)TGRE')},
 'bc730e5a':{x:(110,1,46) for x in ('XPA1F(EU,M)','XPA1F(EU,M)TGRE')},
 '4bccb6bb':{x:(110,1,50) for x in ('XPA1F(EU,M)','XPA1F(EU,M)TGRE')},
}
SUPPORT={
 ('020d419c',1,35):[(1,21),(1,36)],
 ('020d419c',1,48):[(1,45),(2,7),(2,15),(2,23)],
 ('020d419c',2,33):[(2,23)],
 ('cec8618d',1,23):[(1,21),(1,24),(1,34),(1,42),(1,49)],
 ('0e35494a',4,23):[(4,21),(4,24)],
 ('0e35494a',2,52):[(2,50)],
 ('0e35494a',2,53):[(2,50)],
 ('0e35494a',2,54):[(2,50)],
 ('0e35494a',3,42):[(3,40)],
 ('0e35494a',3,43):[(3,40)],
 ('0e35494a',4,39):[(4,37)],
 ('0e35494a',4,40):[(4,37)],
 ('a1dfe37b',6,27):[(6,24)],
 ('a1dfe37b',6,28):[(6,24)],
}
OEM={'0c23de1a':[(2,28),(2,55)],'265e772e':[(1,60),(2,8)]}


def norm(x):
    return ' '.join((x or '').split())


def compact(x):
    return ''.join((x or '').split()).upper()


def types(raw):
    parts=[]
    for line in raw.splitlines():
        if parts and parts[-1].count('(')>parts[-1].count(')'):
            parts[-1]+=line
        elif line.strip():
            parts.append(line)
    return {compact(t) for t in parts}


def torque_value(prefix,typ,condition,approvals,page):
    mapping=TORQUE.get(prefix,{})
    if typ and all(t in mapping for t in typ):
        picks={mapping[t] for t in typ}
        if len({p[0] for p in picks})==1:
            if prefix=='020d419c' and (typ=={'3'} and page!=1 or typ=={'E'} and page!=2):
                return None
            if prefix=='cec8618d' and page!=1:
                return None
            if prefix=='0e35494a' and typ=={'M156'} and page!=4:
                return None
            v=next(iter(picks))[0]
            return v,[(p,l) for _,p,l in sorted(picks)],'printed_type_or_manufacturer_section',None
    if prefix=='a7212d35' and typ=={'199'}:
        return 120,[(1,57),(1,58)],'same_value_for_both_printed_fastener_variants',None
    if prefix=='a1dfe37b' and typ=={'WA6'} and 'ab e13*2001/116*0185*24' in condition:
        return 180,[(1,43)],'explicit_approval_revision', 'ab e13*2001/116*0185*24'
    if prefix=='0a600d35' and typ=={'5N'}:
        versions={'e1*2007/46*0487':(14,15),'e1*2001/116*0450':(23,24)}
        proofs=[]
        for key in versions:
            if key+'*' not in approvals:
                continue
            lo,hi=versions[key]
            candidates=[]
            for m in re.finditer(r'\b(bis|ab) '+re.escape(key)+r'\*(\d+)',condition):
                rev=int(m[2])
                if m[1]=='bis' and rev<=lo:
                    candidates.append((120,52,m[0]))
                elif m[1]=='ab' and rev>=hi:
                    candidates.append((140,54,m[0]))
            if len(candidates)!=1:
                return None
            proofs.extend(candidates)
        if proofs and len({x[0] for x in proofs})==1:
            v,line,_=proofs[0]
            return v,[(1,line)],'explicit_approval_revision','; '.join(x[2] for x in proofs)
    return None


def review(src,out):
    location={}
    for i in out.execute("SELECT id,document,page,lines,literal FROM inventory_item WHERE kind='native_line'"):
        location[i['document'],i['page'],json.loads(i['lines'])[0]]=i
    by_doc=defaultdict(list)
    for i in location.values():
        if re.search(r'\b(?:Anzugsmoment|Montageposition|Montageachse)\b|\b\d+\s*Nm\b',i['literal'] or '',re.I):
            by_doc[i['document']].append(i)
    fields=defaultdict(dict)
    for r in out.execute('SELECT * FROM full_application_field'):
        fields[r['application']][r['field']]=r
    for w in out.execute('SELECT * FROM full_open_workshop_fields').fetchall():
        app,doc,field=w['application'],w['document'],w['field']
        prefix=doc[:8]
        refs=[]
        for seq in json.loads(w['lines']):
            i=location.get((doc,w['page'],seq))
            if i:
                refs.append((i['id'],'printed_application_row'))
        for name,r in fields[app].items():
            if name in ('vehicle_type','type_approval','tire','row_conditions','tire_conditions') and r['item']:
                refs.append((r['item'],'printed_'+name))
        fv=lambda name:fields[app][name]['literal'] if name in fields[app] else ''
        value=None
        state='scope_open'
        context={'previous_source_candidates':json.loads(w['source_candidates'] or '[]')}
        if field=='mounting_torque':
            typ=types(fv('vehicle_type'))
            cond=norm(fv('row_conditions'))
            result=torque_value(prefix,typ,cond,norm(fv('type_approval')),w['page'])
            if result:
                nm,sources,method,qualifier=result
                for pg,ln in sources:
                    i=location[doc,pg,ln]
                    assert re.search(r'(?<!\d)'+str(nm)+r'\s*Nm\b',i['literal']),(prefix,pg,ln,nm)
                    refs.append((i['id'],'printed_torque'))
                    for page,line in SUPPORT.get((prefix,pg,ln),[]):
                        refs.append((location[doc,page,line]['id'],'printed_section_scope'))
                if prefix=='0a600d35':
                    refs.extend((location[doc,1,n]['id'],'other_printed_torque_scope') for n in (52,53,54))
                if prefix=='a1dfe37b' and typ=={'WA6'}:
                    refs.append((location[doc,1,42]['id'],'other_printed_torque_scope'))
                state='conditional_value_bound' if qualifier else 'value_bound'
                value={'torque_nm':nm,'qualifier':qualifier}
                context['method']=method
                reason='Printed torque and the cited application selector match. The stored selector limits this value to the applicable row.'
                note=f'{nm} Nm gemäß Gutachten' + (f' ({qualifier}). Nachtragsstand im Feld K prüfen.' if qualifier else '. Befestigungsmittel laut Gutachten beachten.')
            else:
                selectors=[]
                for i in by_doc[doc]:
                    raw=i['literal'] or ''
                    if re.search(r'\b\d+\s*Nm\b',raw):
                        if len(selectors)<45:
                            selectors.append({'item':i['id'],'literal':raw,'page':i['page'],'lines':json.loads(i['lines'])})
                context['document_torque_candidates']=selectors
                for item in selectors:
                    refs.append((item['item'],'candidate_torque_do_not_apply'))
                if prefix in OEM:
                    reason='The report requires the vehicle manufacturer specifications for the original fastening hardware. It supplies no printed numerical torque for this row.'
                    note='Anzugsmoment nach Herstellervorgabe für die serienmäßigen Befestigungsteile ermitteln.'
                    for p,n in OEM[prefix]:
                        refs.append((location[doc,p,n]['id'],'manufacturer_instruction'))
                elif prefix in ('bd836484','a372fabb') or prefix=='0e35494a' and 'GH' in typ:
                    reason='The printed type selectors overlap with differing torques. The row has no explicit qualifier that chooses a value.'
                    note='Mehrere Anzugsmomente für den Fahrzeugtyp. Eindeutige Zuordnung vor Montage klären.'
                else:
                    reason='The row does not uniquely select a numerical torque from the inspected report sections. Candidate values and the type/approval fields are retained.'
                    note='Kein eindeutiges Anzugsmoment aus dieser Zuordnung. Fahrzeugausführung und Befestigungsmittel vor Montage prüfen.'
        else:
            notes=[]
            for c in out.execute("""SELECT c.code,c.definition,c.state FROM full_application_condition c
                WHERE c.application=? AND c.state<>'candidate_pending'""",(app,)):
                code=c['code']
                if code in ('V18','V19','V00','573','F23','F24','X55','VB1','VB2'):
                    notes.append({'code':code,'state':c['state']})
                    for it, in out.execute("""SELECT item FROM full_condition_anchor WHERE application=? AND code=? AND role<>'application_row'""",(app,code)):
                        refs.append((it,'related_condition_not_mounting_assignment'))
            context['relevant_condition_codes']=notes
            if any(c['code'] in ('V18','V19') for c in notes):
                reason='A same-document front/rear table is conditional. The tire in this row has no exact entry under this condition code, so no axle can be assigned.'
                note='Reifengröße nicht eindeutig in der zugehörigen VA/HA-Tabelle. Achszuordnung am Original prüfen.'
            elif notes:
                reason='The cited source constrains construction, equipment or combined tire use, but does not identify the mounting axle for this individual tire row.'
                note='Die zitierte Auflage enthält eine Achsbedingung. Die Montageachse dieser Reifengröße vor Montage prüfen.'
            else:
                reason='No explicit mounting-axle designation binds this tire and vehicle row. Drivetrain, bodywork, brake clearance and chain instructions cannot supply that assignment.'
                note='Montageachse für diese Rad-/Reifenkombination aus den Quellen nicht eindeutig. Vor Montage prüfen.'
        out.execute('INSERT INTO workshop_followup VALUES(?,?,?,?,?,?,?)',(app,field,state,j(value) if value else None,reason,note,j(context)))
        out.executemany('INSERT OR IGNORE INTO workshop_followup_anchor VALUES(?,?,?,?)',((app,field,item,role) for item,role in refs))


def main():
    if DB.exists():
        raise SystemExit('Follow-up database already exists')
    with closing(catalog.connect()) as src,closing(sqlite3.connect(PREVIOUS.as_uri()+'?mode=ro',uri=True)) as old,closing(sqlite3.connect(DB)) as out:
        old.backup(out)
        out.row_factory=sqlite3.Row
        out.execute('PRAGMA foreign_keys=ON')
        out.executescript(SCHEMA)
        with out:
            review(src,out)
            assert out.execute('SELECT count(*) FROM workshop_followup').fetchone()[0]==1833
            assert not out.execute('PRAGMA foreign_key_check').fetchall()
            assert out.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
        stats={'workshop':[dict(r) for r in out.execute('SELECT field,state,count(*) AS items FROM workshop_followup GROUP BY 1,2')],
               'workshop_anchors':out.execute('SELECT count(*) FROM workshop_followup_anchor').fetchone()[0]}
    REPORT.write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(j(stats))


if __name__=='__main__':
    main()


