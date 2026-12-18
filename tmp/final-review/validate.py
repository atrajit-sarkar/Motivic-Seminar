from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import re, collections, math

import pymupdf as f
import numpy as np
root=Path.cwd(); stage=root/'tmp/final-review'; project=root/'Seminar-Notes'
d=f.open(stage/'motivic-seminar.pdf')
source=f.open(project/'frontmatter/study-plan-2026-10-28.pdf')
def clean(s):return ' '.join(s.split())
for i,p in enumerate(source):
    q=d[i+1];assert clean(p.get_text())==clean(q.get_text())
    assert max(abs(x-y) for x,y in zip(p.rect,q.rect))<.02
    a,b=(np.frombuffer(k.get_pixmap().samples,dtype=np.uint8).astype(float) for k in (p,q))
    assert np.abs(a-b).mean()<.3
    assert len(q.get_links())==[5,1][i],q.get_links()
    for l in q.get_links():
        words=[w[4] for w in q.get_text('words') if l['from'].contains(f.Point((w[0]+w[2])/2,(w[1]+w[3])/2))]
        print('plan link:',l['uri'],' '.join(words));assert words
# Chapter navigation, citations and composition.
bookmarks=d.get_toc()
meetings=[(t,p) for n,t,p in bookmarks if n==1 and t[:2].isdigit()]
assert len(meetings)==4
assert all(p-1 in {l.get('page') for l in d[3].get_links()} for _,p in meetings)
assert all(clean(d[p-1].get_text()).find(t.split(' —')[0])>=0 for t,p in meetings)
assert 'Yunyang Luo and Atrajit Sarkar' in clean(d[0].get_text())
urls=collections.Counter(l['uri'] for p in d for l in p.get_links() if 'uri' in l)
for u in urls:
    assert u.startswith('https://') and (re.search(r'#page=[1-9]\d*$',u) or u.endswith('#L1-L4')),u
assert any('AT.pdf#page=355' in u for u in urls)
assert any('arxiv.org/pdf/math/0204102#page=3' in u for u in urls)
print('Pages',len(d),'unique external destinations',len(urls),'external annotations',sum(urls.values()),'internal bookmarks',len(bookmarks))
print('Chapter openers',meetings,'\\nWords per page', [len(p.get_text().split()) for p in d])
log=(stage/'motivic-seminar.log').read_text(errors='replace')
assert not re.search('Overfull|There were undefined|undefined on input line|Missing character|multiply defined',log)
# Check all dimensions in the primitive and Hodge tables by coefficient extraction.
ch=(project/'chapters/2026-10-20.tex').read_text()
for degree in (2,3,4,5):
    row=[((degree-1)**(n+2)+(-1)**n*(degree-1))//degree for n in range(2,7)]
    assert (' & '.join([str(degree)]+[f'{v:,}'.replace(',','{,}') for v in row])) in ch,row
for n in range(2,7):
    poly=np.array([1])
    for _ in range(n+2):poly=np.convolve(poly,[1,1,1])
    degrees=[4*(q+1)-n-2 for q in range(n+1)]
    dims=[int(poly[k]) if 0<=k<len(poly) else 0 for k in degrees]
    assert ','.join(f'{v:,}'.replace(',','{,}') for v in dims) in ch,dims
# Render all pages at reading resolution, then arrange thumbnails for overview.
for start in range(0,len(d),7):
    grid=f.open()
    sheet=grid.new_page(width=4*258,height=2*380)
    sheet.draw_rect(sheet.rect,fill=(.87,.91,.90),color=None)
    for k,p in enumerate(list(d)[start:start+7]):
        p.get_pixmap(matrix=f.Matrix(1.2,1.2),alpha=False).save(stage/f'page-{p.number+1:02}.png')
        x,y=(k%4)*258+6,(k//4)*380+4
        box=f.Rect(x,y,x+245,y+347)
        sheet.draw_rect(box,fill=(1,1,1),color=None)
        sheet.show_pdf_page(box,d,p.number)
        sheet.insert_text((x+2,y+361),str(p.number+1))
    sheet.get_pixmap().save(stage/f'overview-{start+1:02}.png')
