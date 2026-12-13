"""Exercise every worksheet and verify its original line or image references."""
from collections import Counter
from contextlib import closing
from html import unescape
import json
import re
from urllib.parse import parse_qs, urlsplit

import catalog
import sample_workshop

LINK = re.compile(r'href="([^"]*/quelle/[0-9a-f]{64}/\d+[^"]*)"')
SECTIONS = ['Zentrierringe und Nabenbohrung','Radangaben im Dokument','Befestigungsteile und Anzugsmoment',
            'Auflagen und Hinweise','Abkürzungen']


def main():
    counts=Counter()
    with closing(catalog.connect()) as db:
        sources={(r[0],r[1],r[2]) for r in db.execute('SELECT document,page,seq FROM block')}
        dims={(r[0],r[1]):r[2:] for r in db.execute('SELECT document,number,width,height FROM page')}
        rows=sample_workshop.prepare(db)
        expected = db.execute('SELECT count(*) FROM web_application').fetchone()[0]
        assert len(rows) == len({row['id'] for row in rows}) == expected
        for case in rows:
            html=catalog.detail(db,case['id']).decode()
            assert all(f'<h2>{x}' in html for x in SECTIONS),case
            assert 'Reifen</dt>' in html or 'Reifen mit Auflagen</dt>' in html,case
            assert '<div class="status">' in html,case
            if ('Kein Drehmoment eindeutig dieser Quellzeile zugeordnet' in html
                    or 'data-row-torque="open"' in html):
                counts['torque_open']+=1
            else:
                counts['torque_values_with_source_context']+=1
            if 'Kein eindeutiger Wortlaut zugeordnet' in html:
                counts['rows_with_open_condition_text']+=1
            if 'Keine technische Radangabe als separate Zeile erkannt' in html:
                counts['wheel_separate_line_open']+=1
            for h in LINK.findall(html):
                u=urlsplit(unescape(h))
                _,_,_,doc,page=u.path.split('/')
                page=int(page)
                assert (doc,page) in dims,(case['id'],h)
                if u.fragment.startswith('line-'):
                    assert (doc,page,int(u.fragment[5:])) in sources,(case['id'],h)
                    counts['line_links']+=1
                elif u.fragment=='seitenbereich':
                    x,y,b,t=map(float,parse_qs(u.query)['bereich'][0].split(','))
                    w,he=dims[doc,page]
                    assert 0<=x<b<=w+.5 and 0<=y<t<=he+.5,(case['id'],h)
                    counts['image_region_links']+=1
                else:
                    counts['page_only_links']+=1
            counts['worksheets']+=1
        for query in ('e1*2007/46*2060*..','e1-2007-46-02060-02','e1 2007 46 2060 02'):
            html=sample_workshop.page(db,rows,{'k':[query]}).decode()
            assert '<option value="AUDI" selected>' in html,query
            assert 'A3 Limousine' in html and 'A3 Sportback' in html,query
            assert '<article' not in html,query
        html=sample_workshop.page(db,rows,{'k':['e99*2099/99*99999*00']}).decode()
        assert 'Kein Treffer' in html
    print(json.dumps(dict(counts),ensure_ascii=False))
    (catalog.BASE/'worksheet-audit.json').write_text(json.dumps(dict(counts),indent=2),encoding='utf-8')


if __name__=='__main__':
    main()


