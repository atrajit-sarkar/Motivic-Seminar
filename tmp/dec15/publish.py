import json,pathlib
p=pathlib.Path
work=p('tmp/dec15')
docs=[(work/'build/motivic-seminar.pdf',p('Seminar-Notes/motivic-seminar.pdf')),(work/'motivic-seminar-source.zip',p('motivic-seminar-source.zip'))]
old=json.loads(p('tmp/dec08/file-receipts.json').read_text('utf-8-sig'))
for src,dst in docs:
    attrs=next(r['attrs'] for r in old if r['file']==dst.as_posix())
    for a in attrs:assert p(str(dst)+':'+a['name']).read_text('utf-8')==a['value']
    assert dst.stat().st_size in (861554,238277)
b=work/'previous'
b.mkdir(exist_ok=True)
for src,dst in docs:
    (b/dst.name).write_bytes(dst.read_bytes())
    dst.write_bytes(src.read_bytes())
    assert dst.read_bytes()==src.read_bytes()
    print(dst.resolve(),dst.stat().st_size)
