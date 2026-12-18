import os, zipfile, hashlib
from pathlib import Path
root=Path(r'C:\Users\atraj\AppData\Local\Programs\MiKTeX')
build=Path(__file__).resolve().parent
files={}
for path in [root/'tex',root/'fonts',root/'dvipdfmx',root/'dvips',Path(r'C:\Users\atraj\AppData\Local\MiKTeX\fonts\map'),Path(r'C:\Users\atraj\AppData\Roaming\MiKTeX\dvipdfmx')]:
    for d,sub,fs in os.walk(path):
        for n in fs:
            if n.endswith(('.exe','.bat','.dll','.cmd','.ps1','.jar','.lua','.pl','.py','.sh','.zip','.pdf','.dvi','.html','.md','.doc','.docx','.ttf','.otf','.bmp','.png','.jpg')): continue
            if n not in files or 'latex\\base' in d or 'latex\\tex-ini-files' in d or 'latex\\l3' in d or 'generic\\unicode-data' in d: files[n]=Path(d)/n
files['tectonic-format-latex.tex']=files['xelatex.ini']
files['pdftex.map']=Path('tmp/master-engine/data/fonts/map/pdftex/pdftex.map')
files['language.dat']=b'english hyphen.tex\n=usenglish\n=USenglish\n=american\n'
files['language.def']=b'\\addlanguage{english}{hyphen.tex}{}{2}{3}\n'
digest=hashlib.sha256()
with zipfile.ZipFile(build/'bundle.zip','w') as z:
    for name,src in files.items():
        b=src if isinstance(src,bytes) else src.read_bytes()
        digest.update(name.encode()+b)
        z.writestr(name,b)
    z.writestr('SHA256SUM',digest.hexdigest()+'\n')
print(len(files),digest.hexdigest())
