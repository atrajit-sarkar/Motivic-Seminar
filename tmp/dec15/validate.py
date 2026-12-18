import pymupdf as fitz, re, unicodedata as u, zipfile, hashlib
from pathlib import Path
w=Path(__file__).parent
source=Path("Seminar-Notes")
old=fitz.open(source/"motivic-seminar.pdf")
new=fitz.open(w/"build/motivic-seminar.pdf")
zipname=w/'motivic-seminar-source.zip'
with zipfile.ZipFile(zipname) as z:
    assert z.testzip() is None and len(z.namelist())==17
    for fn in z.namelist():assert z.read(fn)==(source/fn).read_bytes()==(w/"verify"/fn).read_bytes()
print('Source files matched the tested archive.')
assert len(new)==38
assert new.get_toc()[:41]==old.get_toc()[:41]
assert new.get_toc()[-1][2]==37
assert len([row for row in new.get_toc() if row[0]==1 and 'December 2026' in row[1]])==2
assert '15 December 2026' in new[0].get_text() and '15 December 2026' in new[3].get_text()
assert [x.get('page',-1)+1 for x in new[3].get_links()][:12]==[5,5,10,10,14,14,18,18,27,27,31,31]
def normtext(p):
    return re.sub(r'[\s\u00ad\-]|[^\x20-\x7E]', '',u.normalize('NFKC',p.get_text()))
for i in range(4,30):
    a,b=normtext(old[i]),normtext(new[i])
    if i==10:assert a.endswith('so11') and a[:-4]+'11'==b
    elif i==11:assert b.replace('rims.soY','rims.Y')==a
    else:assert a==b
for k in (1,2):
    assert new[k].get_text()==old[k].get_text()
    oldlinks=old[k].get_links()
    newlinks=new[k].get_links()
    assert len(oldlinks)==len(newlinks)>0
    for a,b in zip(oldlinks,newlinks):
        assert a['uri']==b['uri'] and max(abs(x-y) for x,y in zip(a['from'],b['from']))<1.1
        assert new[k].get_textbox(b['from']+(-1,-2,1,3)).strip()
print('Opening plan, six Hatcher links, five earlier chapters, meeting guide, and bookmarks verified.')
def uris(d):return set(m['uri'] for p in d for m in p.get_links() if 'uri' in m)
assert not uris(old)-uris(new),uris(old)-uris(new)
count=0
for i,p in enumerate(new):
    assert '??' not in p.get_text() and len(p.get_text())>100
    for m in p.get_links():
        count+=1
        assert m['from'] in p.rect and not m['from'].is_empty
        if 'uri' in m:
            assert re.search(r'#(?:page=\d+|L\d+-L\d+)$',m['uri']),m
        else:assert 0<=m.get('page',-1)<len(new)
    if 30<=i<=37:
        for x0,y0,x1,y1,s,*_ in p.get_text('blocks'):
            assert x0>47 and x1<548 and y0>11 and y1<829
print('Checked',count,'links,',len(uris(new)),'different external targets. No earlier targets lost.')
log=(w/'build/motivic-seminar.log').read_text(encoding='utf-8',errors='ignore')
issues=[l for l in log.splitlines() if re.search(r'Overfull|Underfull|Missing character|undefined|There were|LaTeX Warning|Rerun to get|^!',l)]
print('Log',issues)
assert not issues
for k in (w/'build/motivic-seminar.pdf',zipname):
    print(k,hashlib.sha256(k.read_bytes()).hexdigest(),k.stat().st_size)
