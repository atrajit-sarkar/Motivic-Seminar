from pathlib import Path

root = Path(__file__).resolve().parents[2]
sessions = [
    ("oct20", "2026-10-20", "20 October 2026", "Cohomology and periods", "Yunyang Luo",
     "Why does integrating a differential form around a loop sometimes produce a distinguished number? The punctured plane gives a first period, and Fermat hypersurfaces show what changes in higher dimensions."),
    ("oct27", "2026-10-27", "27 October 2026", "Singular homology and the prism operator", "Yunyang Luo",
     "A homotopy sweeps each singular simplex through a prism. Subdividing that prism gives an explicit formula for why homotopic maps act identically on homology."),
    ("nov10", "2026-11-10", "10 November 2026", "Relative homology and excision", "Yunyang Luo",
     "Passing to chains modulo a subspace allows a path with endpoints to become a cycle. Barycentric subdivision then explains exactly which parts of a pair can be excised."),
    ("nov24", "2026-11-24", "24 November 2026", "From the torus to the hairy ball theorem", "Atrajit Sarkar",
     "Two overlapping cylinders compute the homology of a torus. Changing coefficients and taking products lead to higher tori, while the degree of a sphere map detects an obstruction to a tangent field."),
]
for short, iso, date, title, scribe, summary in sessions:
    source = (root / "tmp/chapters" / (short + ".tex")).read_text(encoding="utf-8-sig")
    header = "\\session{meeting:" + iso + "}{" + date + "}\n  {" + title + "}{" + scribe + "}\n  {" + summary + "}\n\n"
    (root / "Seminar-Notes/chapters" / (iso + ".tex")).write_text(header + source, encoding="utf-8")
