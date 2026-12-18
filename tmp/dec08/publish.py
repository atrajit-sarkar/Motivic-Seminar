from hashlib import sha256
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile, ZIP_DEFLATED
import pymupdf

stage = Path(__file__).resolve().parent
root = stage.parents[1]
project = root / 'Seminar-Notes'
pdf = stage / 'build/motivic-seminar.pdf'
source = project / 'chapters/2026-12-08.tex'
archive = root / 'motivic-seminar-source.zip'
with pymupdf.open(pdf) as doc:
    dates = [(s, p) for n, s, p in doc.get_toc() if n == 1 and s[:1].isdigit()]
    assert len(dates) == 5 and dates[-1][0].startswith('8 December 2026')
    assert 'the Yoneda lemma' in doc[dates[-1][1]-1].get_text().replace('\n', ' ')
with ZipFile(archive) as previous:
    names = sorted(set(previous.namelist()) | {source.relative_to(project).as_posix()})
assert 'motivic-seminar.tex' in names and all((project / n).is_file() for n in names)
staged_archive = stage / archive.name
with ZipFile(staged_archive, 'w', compression=ZIP_DEFLATED) as out:
    for name in names:
        out.write(project / name, name)
with ZipFile(staged_archive) as out:
    assert out.testzip() is None
    assert names == out.namelist()
    for name in names:
        assert out.read(name) == (project / name).read_bytes()
staged_archive.replace(archive)
dest = project / pdf.name
stage_pdf = stage / 'verified-edition.pdf'
copyfile(pdf, stage_pdf)
stage_pdf.replace(dest)
assert sha256(pdf.read_bytes()).digest() == sha256(dest.read_bytes()).digest()
print(f'{dest.name} {dest.stat().st_size} bytes; {archive.name} {archive.stat().st_size} bytes; {len(names)} build inputs.')
