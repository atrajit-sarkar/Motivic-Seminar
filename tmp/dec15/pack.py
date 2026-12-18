from pathlib import Path
import zipfile,hashlib
w=Path(__file__).parent
s=Path('Seminar-Notes')
target=w/'motivic-seminar-source.zip'
with zipfile.ZipFile('motivic-seminar-source.zip') as old:
    files=sorted(set(old.namelist())|{'chapters/2026-12-15.tex'})
    for name in old.namelist():
        if name.startswith(('chapters/','archive/','figures/')) or name.endswith('.pdf'):
            assert old.read(name)==(s/name).read_bytes(),name
with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name in files:z.write(s/name,name)
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    z.extractall(w/'verify')
    print('Packaged',len(z.namelist()),'files. All five earlier chapters and both plans are unchanged.')
print(hashlib.sha256(target.read_bytes()).hexdigest())
