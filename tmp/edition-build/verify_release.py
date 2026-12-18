from pathlib import Path
from zipfile import ZipFile
import re
import numpy as np
import pymupdf as pdf

root = Path(__file__).resolve().parents[2]
build = root / "tmp/edition-verify"
doc = pdf.open(build / "motivic-seminar.pdf")
original = pdf.open(root / "Study Plan updated.pdf")
for i, orig in enumerate(original):
    reproduced = doc[i+1]
    assert all(abs(a-b) < .02 for a,b in zip(orig.rect, reproduced.rect))
    assert re.sub(r"\s","",orig.get_text()) == re.sub(r"\s","",reproduced.get_text())
    rgb = lambda p: np.frombuffer(p.get_pixmap().samples,dtype=np.uint8).astype(int)
    delta = np.abs(rgb(orig)-rgb(reproduced)).mean()
    assert delta < .3, (i,delta)
    print("Original plan page",i+1,"mean rendering difference on 0--255 scale",round(delta,4))
cover = ' '.join(doc[0].get_text().split())
assert all(t in cover for t in ("20 October 2026","24 November 2026","Yunyang Luo and Atrajit Sarkar","Lucas Rufino"))
chapters = {5:("20 October 2026","Yunyang Luo"),10:("27 October 2026","Yunyang Luo"),
            14:("10 November 2026","Yunyang Luo"),18:("24 November 2026","Atrajit Sarkar")}
for p,(date,name) in chapters.items():
    assert date in doc[p-1].get_text() and name in doc[p-1].get_text()
guide_destinations = set(x.get("page",-1)+1 for x in doc[3].get_links())
assert set(chapters).issubset(guide_destinations)
bookmarks = [(t,p) for depth,t,p in doc.get_toc() if depth==1]
assert [(t[:6],p) for t,p in bookmarks if t[:2].isdigit()] == [(d[:6],p) for p,(d,_) in chapters.items()]
log = (build/"motivic-seminar.log").read_text(encoding="utf-8",errors="replace")
assert not re.search(r"Overfull|undefined on input line|There were undefined|Missing character|multiply defined",log)
with ZipFile(root/"motivic-seminar-source.zip") as z:
    assert z.testzip() is None
    for name in z.namelist():
        assert z.read(name) == (root/"Seminar-Notes"/name).read_bytes()
print(len(doc),"pages",len(doc.get_toc()),"bookmarks",sum(len(p.get_links()) for p in doc),"links")
print("Guide and bookmarks correct for all four meetings. Archive matches editable project.")
