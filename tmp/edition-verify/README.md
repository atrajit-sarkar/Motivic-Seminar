# Motivic MZV Seminar

Open `motivic-seminar.tex` as the main document in Overleaf, or compile it from this directory.

```sh
latexmk -pdf motivic-seminar.tex
```

Two runs of `pdflatex motivic-seminar.tex` also build the volume from a fresh checkout. The second run fills the meeting guide, cover credits, bibliography links, and PDF bookmarks.

## Adding a meeting

Create a file in `chapters/` named for the meeting date. Start with the five fields used in every existing chapter.

```tex
\session{meeting:YYYY-MM-DD}{Day Month Year}
  {Chapter title}{Name of the note-taker}
  {A short introduction to the question discussed at this meeting.}

\section{First topic}
```

Add the dated `\input{chapters/YYYY-MM-DD}` to the master file in chronological order. The guide, date range, and note-taker list update on recompilation. Add new bibliography entries in `frontmatter/references.tex`. Figures are editable TikZ code beside the mathematics they illustrate.

## Source record

| Meeting | Note-taker | Source used for the chapter |
| --- | --- | --- |
| 20 October 2026 | Yunyang Luo | `Note20261020.pdf`, 12 handwritten pages |
| 27 October 2026 | Yunyang Luo | `Note20261027.pdf`, 11 handwritten pages |
| 10 November 2026 | Yunyang Luo | `Note20261110.pdf`, 17 handwritten pages |
| 24 November 2026 | Atrajit Sarkar | `Adobe Scan 24 Nov 2026.pdf`, 16 handwritten pages, and `motivic-seminar-notes_24112026.tex` |

The volume opens with Lucas Rufino's revised study plan of 28 October. Its original PDF is in `frontmatter/`. The version circulated on 13 October is preserved in `archive/` for comparison.
