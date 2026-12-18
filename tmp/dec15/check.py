import pymupdf as fitz
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
import re,sys
w=Path(__file__).parent
src=Path("Seminar-Notes")
d=fitz.open(w/"build/motivic-seminar.pdf")
old=fitz.open(src/"motivic-seminar.pdf")
print('pages',len(d),'bookmarks',len(d.get_toc()),'old',len(old),len(old.get_toc()))
print(d.get_toc()[-14:])
links=0
for p in d:
    i=p.number+1
    blocks=[b for b in p.get_text('blocks') if b[1]>51 and b[1]<782]
    ls=p.get_links()
    for m in ls:
        if m['kind']==fitz.LINK_URI:
            if not re.search(r'#(?:page=\d+|L\d+-L\d+)$',m['uri']):print('URI',i,m['uri'])
        elif m.get('page',-1)<0:print('other',i,m)
    links+=len(ls)
    if i in (1,2,3,4) or i>=31:
        print('p',i,round(p.rect.width,1),round(p.rect.height,1),len(ls),'links',round(max([b[3] for b in blocks] or [0]),1),len(p.get_text()),'end',p.get_text().strip()[-66:].replace('\n',' '))
        if i==4:print('guide',[(m.get('page',-1)+1,m.get('uri','')) for m in ls])
        if i>=31:print([m.get('uri','') for m in ls if m.get('uri')])
        p.get_pixmap(matrix=fitz.Matrix(1.48,1.48)).save(w/f"check{i}.png")
    if 5<=i<=30:
        txt=lambda a:re.sub(r'[\s\u00ad\-]|[^\x20-\x7E]', '',a.get_text())
        if txt(p)!=txt(old[i-1]):print('older edition diff',i,len(txt(p)),len(txt(old[i-1])))
    if (i-1)%12==0:
        sheet=Image.new('RGB',(4*312,3*441),'#d3dddd')
    pix=p.get_pixmap(matrix=fitz.Matrix(.5,.5))
    img=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
    img.thumbnail((303,432))
    sheet.paste(img,((i-1)%4*312+5,((i-1)%12)//4*441+4))
    if i%12==0 or i==len(d):sheet.save(w/f'overview{i}.jpg',quality=84)
print('links',links)
print('fonts',[(f[3],f[2]) for f in d[-3].get_fonts()])
print('page one',d[0].get_text()[-225:])
