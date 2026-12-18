"""Validate the 8 December seminar release and render the pages changed by the edit."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
from urllib.parse import urlsplit

import pymupdf as fitz


stage = Path(__file__).resolve().parent
root = stage.parents[1]
build = stage / "build"
project = root / "Seminar-Notes"
previous = root / "tmp/final-review/motivic-seminar.pdf"
dates = ["20 October 2026", "27 October 2026", "10 November 2026",
         "24 November 2026", "8 December 2026"]


def normalized(text):
    return " ".join(text.split())


def bookmarks(document):
    return [(title, page) for level, title, page in document.get_toc() if level == 1]


def chapter_bookmarks(document):
    return [(title, page) for title, page in bookmarks(document) if title[:1].isdigit()]


def chapter_text(document, start, stop):
    # Exclude printed page numbers, which may move when the guide grows.
    parts = []
    for index in range(start - 1, stop - 1):
        page = document[index]
        bounds = fitz.Rect(0, 0, page.rect.width, page.rect.height - 47)
        parts.append(page.get_text(clip=bounds))
    return normalized(" ".join(parts))


def thumbnails(document, numbers):
    for offset in range(0, len(numbers), 4):
        group = numbers[offset:offset + 4]
        with fitz.open() as canvas:
            sheet = canvas.new_page(width=650, height=480 * ((len(group) + 1) // 2))
            sheet.draw_rect(sheet.rect, color=None, fill=(.9, .93, .92))
            for position, number in enumerate(group):
                x, y = 325 * (position % 2) + 8, 480 * (position // 2) + 6
                box = fitz.Rect(x, y, x + 309, y + 437)
                sheet.draw_rect(box, color=None, fill=(1, 1, 1))
                sheet.show_pdf_page(box, document, number - 1)
                sheet.insert_text((x + 2, y + 455), f"Page {number}", fontsize=10)
            path = stage / f"check-pages-{group[0]:02}-{group[-1]:02}.png"
            sheet.get_pixmap(matrix=fitz.Matrix(1.35, 1.35), alpha=False).save(path)
            print("Visual review:", path)


source = root / "Note20261208.pdf"
assert sha256(source.read_bytes()).hexdigest() == (
    "b94c507c67ce3e545f59519a43073d5ddc9770ebf43ea2ac360293a550b44ef4"
), "The source manuscript changed during editing"
with fitz.open(source) as scan:
    assert len(scan) == 8

doc = fitz.open(build / "motivic-seminar.pdf")
assert doc.metadata["title"] == "Motivic MZV Seminar | Seminar notes"
meetings = chapter_bookmarks(doc)
assert len(meetings) == len(dates), meetings
cover = normalized(doc[0].get_text())
for term in ("Motivic MZV Seminar", "Seminar notes", dates[0], dates[-1], "Lucas Rufino",
             "Yunyang Luo", "Atrajit Sarkar"):
    assert term in cover, ("missing cover text", term)

primary = dict(bookmarks(doc))
guide = primary["Guide to the meetings"]
refs = primary["References"]
guide_pages = list(range(guide, meetings[0][1]))
guide_links = Counter(link.get("page", -1) + 1 for n in guide_pages for link in doc[n - 1].get_links())
guide_text = normalized(" ".join(doc[n - 1].get_text() for n in guide_pages))
for date, (name, number) in zip(dates, meetings):
    assert name.startswith(date), name
    title = name[len(date):].strip(" \N{EM DASH}\N{EN DASH}-")
    opening = normalized(doc[number - 1].get_text())
    assert date in opening and title in opening, (name, number, opening[:300])
    assert date in guide_text and title in guide_text, (name, "not in printed guide")
    assert guide_links[number] >= 2, (name, "missing linked title or page number")
    print(f"Guide and bookmark: {name.encode('ascii', 'replace').decode()} -> {number}")
assert dates[-1] in normalized(doc[meetings[-1][1] - 1].get_text())
assert meetings[-1][1] < refs <= len(doc)

external = Counter()
for page in doc:
    for link in page.get_links():
        if "uri" in link:
            url = urlsplit(link["uri"])
            assert url.scheme == "https" and url.netloc, link
            assert re.fullmatch(r"page=[1-9]\d*|L\d+(?:-L\d+)?", url.fragment), link
            external[link["uri"]] += 1
        else:
            assert 0 <= link.get("page", -1) < len(doc), (page.number + 1, link)

plan_file = project / "frontmatter/study-plan-2026-10-28.pdf"
assert sha256(plan_file.read_bytes()).hexdigest() == (
    "588656c11fafd02cd7a4ee0fd48bfbe941bfac69f2e1da28f26b0bbd6daef6d5"
)
with fitz.open(plan_file) as plan:
    for index, original in enumerate(plan):
        included = doc[index + 1]
        assert all(abs(x - y) < .02 for x, y in zip(original.rect, included.rect))
        assert normalized(original.get_text()) == normalized(included.get_text())
        assert len(included.get_links()) == (5, 1)[index]
        a, b = [p.get_pixmap(colorspace=fitz.csGRAY).samples for p in (original, included)]
        assert len(a) == len(b) and sum(abs(x-y) for x, y in zip(a, b)) / len(a) < .3

if previous.exists():
    with fitz.open(previous) as old:
        old_meetings = chapter_bookmarks(old)
        assert len(old_meetings) == 4
        for i, (title, old_page) in enumerate(old_meetings):
            assert title == meetings[i][0]
            old_stop = old_meetings[i + 1][1] if i + 1 < 4 else dict(bookmarks(old))["References"]
            assert chapter_text(old, old_page, old_stop) == chapter_text(
                doc, meetings[i][1], meetings[i + 1][1]), f"Prior chapter changed: {title}"
        print("Verified printed content of all four prior chapters.")

log = (build / "motivic-seminar.log").read_text(encoding="utf-8", errors="replace")
error = re.search(r"^!|Overfull \\[hv]box|undefined on input line|There were undefined|"
                  r"Missing character|multiply defined|Rerun to get|has been referenced but does not exist|"
                  r"destination with the same identifier", log, re.IGNORECASE | re.MULTILINE)
assert not error, log[max(0, error.start() - 55):error.end() + 200]
new_start = meetings[-1][1]
print(f"{len(doc)} pages; December chapter pp. {new_start}-{refs - 1}; references p. {refs}; "
      f"{len(external)} external destinations / {sum(external.values())} links.")
thumbnails(doc, guide_pages + list(range(new_start, len(doc) + 1)))
