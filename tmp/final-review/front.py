from pathlib import Path
import pymupdf
P=Path('Seminar-Notes'); F=P/'frontmatter'
def put(p,s):p.write_text(s,encoding='utf-8')
p=F/'references.tex';put(p,r'''\clearpage\phantomsection\label{sec:bib}
\addcontentsline{toc}{chapter}{References}
\markboth{References}{}\thispagestyle{opening}
\eyebrow{FURTHER READING}\par\vspace{4pt}
{\fontsize{30}{34}\selectfont References\par}\medskip

\section*{Topology and homological algebra}
Allen Hatcher, \emph{Algebraic Topology}. Cambridge University Press, 2002.
\HatcherPage{111}{Homotopy invariance, p.~111},
\HatcherPage{119}{excision, p.~119},
\HatcherPage{149}{Mayer--Vietoris, p.~149},
\HatcherPage{195}{cohomology with coefficients, p.~195} and
\HatcherPage{264}{homology with coefficients, p.~264}.

H. Bass, H. Cartan, P. Freyd, A. Heller and S. Mac Lane, \emph{Samuel Eilenberg},
National Academy of Sciences, 2000. On \MemoirPage{9}{pp.~9--10}, Mac Lane recalls
Eilenberg's \emph{Singular homology theory} (1944) and the origins of their
\emph{Group extensions and homology} (1942).

S. Eilenberg and J. A. Zilber, \emph{On products of complexes}.
American Journal of Mathematics \textbf{75} (1953), 200--204.
\EZPage{3}{Chain equivalence, p.~201}.

The Stacks Project, \emph{More on Algebra}.
\StacksPage{138}{Injective abelian groups, Lemma 01D7, p.~138}.

J. Milnor, \emph{Analytic proofs of the \textquotedblleft hairy ball theorem\textquotedblright\
and the Brouwer fixed point theorem}. American Mathematical Monthly \textbf{85} (1978),
521--524. \MilnorPage{2}{Volume argument, Theorem~1, p.~521}.

J. F. Adams, \emph{Vector fields on spheres}. Annals of Mathematics (2)
\textbf{75} (1962), 603--632. \AdamsPage{1}{Sharp bound, Theorem~1.1, p.~603}.

\section*{Hypersurfaces and periods}
C. Voisin, \emph{Schiffer variations and the generic Torelli theorem for hypersurfaces}.
\VoisinPage{2}{Griffiths' residue isomorphism, eq.~(4), preprint p.~2}.
The original treatment is P. A. Griffiths, \emph{On the periods of certain rational integrals, II},
Annals of Mathematics (2) \textbf{90} (1969), 496--541.

A. Grothendieck, \emph{On the de Rham cohomology of algebraic varieties}.
Publications Math\'ematiques de l'IH\'ES \textbf{29} (1966), 95--103.
\GrothPage{2}{Affine comparison, p.~95} and \GrothPage{3}{general comparison, p.~96}.

D. Gvirtz-Chen and A. N. Skorobogatov, \emph{Surfaces defined by pairs of polynomials}.
Journal of the European Mathematical Society, published online 2025.
\FermatPage{30}{Picard field formula, Remark~6.6, preprint p.~30} and \FermatData.

M. Kontsevich and D. Zagier, \emph{Periods}. In \emph{Mathematics Unlimited---2001 and Beyond},
Springer, 2001, 771--808. \KZPage{6}{Multiple zeta values, eq.~(3), PDF p.~6}.

A. B. Goncharov and Yu. I. Manin, \emph{Multiple $\zeta$-motives and moduli spaces
$\overline{\mathcal M}_{0,n}$}. Compositio Mathematica \textbf{140} (2004), 1--14.
\GMPage{2}{Ordered-simplex formula, preprint p.~2} and \GMPage{3}{the case of $\zeta(2)$, p.~3}.
''')
p=F/'session-guide.tex';s=p.read_text()
i=s.index('Hatcher citations give sections')
put(p,s[:i]+r'''Click a page citation to open the source at the relevant passage. The study plan's
Hatcher readings are also clickable, including \HatcherPage{132}{Exercises~11--14, p.~132}.
The Week~1 statement about maps means that \emph{homotopic maps induce the same
homomorphism}. A homotopy equivalence induces an isomorphism. Full publication
details appear in the \hyperref[sec:bib]{references}.'''+'\n')
p=F/'original-plan.tex';s=p.read_text();doc=pymupdf.open(F/'study-plan-2026-10-28.pdf')
refs=[(0,'preamble of Chapter 2',97),(0,'Singular Homology',108),(0,'Homotopy Invariance',110),(0,'exercises 11, 12, 13, 14',132),(0,'Chapter 0',1),(1,'page 113 until page 124',113)]
rows=[[],[]]
for i,phrase,page in refs:
    rect=next(r for r in doc[i].search_for(phrase) if phrase!='Singular Homology' or 375<r.y0<376)
    rows[i].append(r'    \planlink'+'{%.2f}{%.2f}{%.2f}{%.2f}{%d}'%(rect.x0,rect.y1,rect.width,rect.height,page))
overlay=r'''% Transparent links on the original plan, measured in PDF points from the top left.
\newcommand{\planlink}[5]{\put(#1bp,-#2bp){\HatcherPage{#5}{\phantom{\rule{#3bp}{#4bp}}}}}
\AddToHook{shipout/foreground}[planreading]{%
  \ifnum\value{page}=2
'''.strip()+'\n'+'\n'.join(rows[0])+'\n'+r'  \else\ifnum\value{page}=3'+'\n'+'\n'.join(rows[1])+'\n'+r'  \fi\fi}'+'\n'
put(p,s.replace(r'\includepdf[',overlay+r'\includepdf[').replace(r'\endgroup',r'\RemoveFromHook{shipout/foreground}[planreading]'+'\n'+r'\endgroup'))
p=P/'README.md';s=p.read_text().replace('Add new bibliography entries in','For new citations, the macros in '+chr(96)+'frontmatter/source-pages.tex'+chr(96)+' take a page number and a visible label. The Hatcher macro accepts the printed page. Other macros accept the one-based PDF page. Add publication details in');put(p,s)

