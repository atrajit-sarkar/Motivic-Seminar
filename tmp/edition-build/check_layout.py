from pathlib import Path
import re
import pymupdf as pdf
import numpy as np

work = Path(__file__).resolve().parent
root = work.parents[1]
doc = pdf.open(work / "motivic-seminar.pdf")
plan = pdf.open(root / "Study Plan updated.pdf")
for index, source in enumerate(plan):
    page = doc[index + 1]
    normalize = lambda p: re.sub(r"\s", "", p.get_text())
    print("Plan page", index+1, "matches text:", normalize(page) == normalize(source))
    def raster(p):
        image = p.get_pixmap(matrix=pdf.Matrix(420/p.rect.width,595/p.rect.height), alpha=False)
        return np.frombuffer(image.samples, dtype=np.uint8).reshape(image.height,image.width,3)[:595,:420].astype(np.int32)
    print("Plan page", index+1, "mean pixel delta (0-255):", np.abs(raster(page)-raster(source)).mean())

print("Bookmarks:", [(n, s, p) for n,s,p in doc.get_toc() if n==1])
for page in doc:
    blocks = page.get_text("blocks")
    print(f'{page.number+1:2}', len(page.get_text().split()), 'words;',
          len(page.get_links()), 'links;',
          round(max((b[3] for b in blocks if b[3] < page.rect.height-57),default=0)))
for start in range(0,len(doc),9):
    cols=3
    canvas = pdf.open()
    grid = canvas.new_page(width=cols*300,height=3*445)
    grid.draw_rect(grid.rect, fill=(.88,.90,.89),color=None)
    for offset in range(9):
        if start+offset>=len(doc): break
        page=doc[start+offset]
        x=(offset%cols)*300+10
        y=(offset//cols)*445+10
        grid.draw_rect(pdf.Rect(x,y,x+280,y+396), fill=(1,1,1),color=None)
        grid.show_pdf_page(pdf.Rect(x,y,x+280,y+396),doc,start+offset)
        grid.insert_text((x,y+413),f'p. {page.number+1}',fontsize=12)
    grid.get_pixmap().save(work / f'pages-{start+1:02}.png')
for index in (0,3):
    doc[index].get_pixmap(matrix=pdf.Matrix(1.0,1.0),alpha=False).save(work / f'detail-{index+1:02}.png')
for page in doc:
    if "The torus and its two bent cylinders" in " ".join(page.get_text().split()):
        page.get_pixmap(matrix=pdf.Matrix(1.2,1.2),alpha=False).save(work / 'torus-page.png')
