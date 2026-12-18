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

Add the dated `\input{chapters/YYYY-MM-DD}` to the master file in chronological order. The guide, date range, and contributor list update on recompilation. For an unsigned manuscript with a known contributor, the optional first argument of `\session` can give the credit as `[Manuscript shared by]`. For new citations, the macros in `frontmatter/source-pages.tex` take a page number and a visible label. The Hatcher and Riehl macros accept printed page numbers. The other page macros accept one-based PDF page numbers. Add publication details in `frontmatter/references.tex`. Figures are editable TikZ code beside the mathematics they illustrate.

## Source record

| Meeting | Manuscript credit | Source used for the chapter |
| --- | --- | --- |
| 20 October 2026 | Yunyang Luo | `Note20261020.pdf`, 12 handwritten pages |
| 27 October 2026 | Yunyang Luo | `Note20261027.pdf`, 11 handwritten pages |
| 10 November 2026 | Yunyang Luo | `Note20261110.pdf`, 17 handwritten pages |
| 24 November 2026 | Atrajit Sarkar | `Adobe Scan 24 Nov 2026.pdf`, 16 handwritten pages, and `motivic-seminar-notes_24112026.tex` |
| 8 December 2026 | Yunyang Luo (shared the manuscript) | `Note20261208.pdf`, 8 pages of handwriting and board photographs, [seminar post](https://bachmannstudents.slack.com/archives/C0C6PFSC2AC/p1796715393827829) |
| 15 December 2026 | Yunyang Luo (shared the manuscript) | `Note20261215.pdf`, 10 pages of handwriting and a board photograph, [seminar post](https://bachmannstudents.slack.com/archives/C0C6PFSC2AC/p1797322392905669) |

The volume opens with Lucas Rufino's revised study plan of 28 October. Its original PDF is in `frontmatter/`. The version circulated on 13 October is preserved in `archive/` for comparison.

## Editorial notes for 15 December

The chapter distinguishes additive and preabelian categories. The ring diagram uses the convention of the Stacks Project that fields count as Dedekind domains. The computation in the ring of integers of Q(√−5) identifies the repeated prime ideal over 2. The discussion of Carlitz's theorem includes class number one and explains the extra condition needed for class number exactly two. The topological example, ideal calculations and proof of the length criterion expand the handwritten arguments.
