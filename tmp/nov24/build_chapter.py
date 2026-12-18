"""Adapt the dated typescript to the master volume without changing the input."""
from pathlib import Path
import re

work = Path(__file__).resolve().parent
root = work.parents[1]
original = next(root.glob("*24112026.tex")).read_text(encoding="utf-8-sig")
text = original[original.index(r"\section{A torus"):original.index(r"\section*{Reading guide}")]
text = text[:text.rfind("% ----------------")].strip()
text = text.removesuffix(r"\newpage").strip()
first, last = text.index(r"\begin{center}"), text.index(r"\topic{The two inclusion maps}")
text = text[:first] + (work/"tubes.txt").read_text(encoding="utf-8") + "\n\n" + text[last:]
text = re.sub(r"\\newpage\s*", "", text)
text = text.replace(r"\cont{", r"\subsection*{").replace(r"\topic{", r"\subsection*{")
text = text.replace(r"\panel{", r"\NovResult{").replace(r"\reading{", r"\NovReading{")
text = re.sub(r"\\label\{sec:(\w+)\}",r"\\label{sec:nov24-\1}",text)
text = re.sub(r"\\NovResult\{([A-Z -]+)\}", lambda m: r"\NovResult{"+m[1].capitalize()+"}",text)
text = text.replace("{The overlap calculation}", "{Kernels and cokernels}")
text = text.replace("{Torsion-free coefficients}", "{Torsion-free coefficients}")
text = text.replace("the requested isomorphism of abstract groups", "an isomorphism of abstract groups")
text = text.replace("open semicircles. Each contributes an entire cylinder to \\(A\\cap B\\).", "open semicircles. Each contributes an entire cylinder to \\(A\\cap B\\).")
base = {"ha":"ATch2", "hb":"ATch3", "hc":"ATch3.4"}
text = re.sub(r"\\(ha|hb|hc)\{(\d+)\}\{([^{}]*)\}", lambda m: r"\href{https://pi.math.cornell.edu/~hatcher/AT/"+base[m[1]]+r".pdf\#page="+m[2]+"}{"+m[3]+"}",text)
text = text.replace("Hatcher, ",r"Hatcher~\cite{hatcher}, ")
# Keep external links and internal bibliography anchors distinct.
text = re.sub(r"(\\href\{[^{}]+\})\{Hatcher~\\cite\{hatcher\}, ",r"Hatcher~\\cite{hatcher}, \1{",text)
index = text.index(r"\subsection*{The integral K")
text = text[:index] + (work/"product.txt").read_text(encoding="utf-8") + "\n\n" + text[index:]
reads = {"em":"eilenbergmaclane", "ez":"eilenbergzilber", "milnor":"milnor", "adams":"adams"}
text = re.sub(r"\\hyperref\[ref:(\w+)\]\{([^{}]+)\}", lambda m: m[2]+r"~\cite{"+reads[m[1]]+"}", text)
text = text.replace(r"See also Milnor~\cite{milnor} for an analytic proof and Adams~\cite{adams} for independent fields.",r"Milnor~\cite{milnor} proves the even-dimensional obstruction by a volume argument. Adams~\cite{adams} determines the maximum number of independent tangent fields on each sphere.")
text = text.replace("the extension viewpoint, see Eilenberg and Mac Lane", "the historical connection between abelian extensions and universal coefficients, see Eilenberg and Mac Lane")
# Preserve the exact location and derivation of each smaller diagram.
text = re.sub(r"\\begin\{center\}\n(\\begin\{tikzpicture\}.*?\\end\{tikzpicture\})\n\\end\{center\}\n\\captionline\{(\d+)\}\{([^\n]+)\}",lambda m: r"\begin{figure}[htbp]"+"\n"+r"\centering"+"\n"+m[1]+"\n"+r"\caption{"+m[3]+"}\n"+r"\label{fig:nov24-"+m[2]+"}\n"+r"\end{figure}",text,flags=re.S)
# Show the great circle for the field as the near arc of a sphere.
a = text.index(r"\begin{tikzpicture}",text.index("A field gives a homotopy"))
b = text.index(r"\end{tikzpicture}",a) + len(r"\end{tikzpicture}")
text = text[:a]+r"""\begin{tikzpicture}[x=1cm,y=1cm,>=Stealth,line cap=round,font=\small]
  \shade[ball color=Teal!15!white] (0,0) circle (1.49);
  \draw[Muted!70] (0,0) circle (1.49);
  \draw[Teal!65,dashed] (1.49,0) arc[start angle=0,end angle=-180,x radius=1.49,y radius=.63];
  \draw[Muted!65,dashed] (-1.49,0)--(1.49,0);
  \draw[Teal,line width=1.35pt] (1.49,0) arc[start angle=0,end angle=180,x radius=1.49,y radius=.63];
  \draw[Teal,line width=1.35pt,->] ({1.49*cos(55)},{.63*sin(55)})
      arc[start angle=55,end angle=75,x radius=1.49,y radius=.63];
  \draw[Copper,thick,->] (0,0)--({1.49*cos(45)},{.63*sin(45)});
  \fill[Ink] (0,0) circle(1.3pt) (1.49,0) circle(1.6pt) (-1.49,0) circle(1.6pt)
      (0,.63) circle(1.6pt);
  \node[right] at (1.49,0) {$p$};
  \node[left] at (-1.49,0) {$-p$};
  \node[above=1pt] at (0,.63) {$u(p)$};
  \draw[Copper,thin] (1.06,.45)--(1.77,.86);
  \node[anchor=west,text=Copper] at (1.75,.86) {$K(p,\tfrac14)$};
\end{tikzpicture}"""+text[b:]
text = text.replace(r"For each \(p\), its unit tangent vector chooses a semicircle",r"The plane spanned by \(p\) and \(u(p)\) meets the sphere in a great circle. For each \(p\), its unit tangent vector chooses a semicircle")
# Follow pp. 14--15 of the notebook: prove existence in odd dimension
# first, then deduce its necessity from degree.
start = text.index(r"\subsection*{A field gives a homotopy}")
middle = text.index(r"\subsection*{An explicit field on every odd sphere}")
end = text.index(r"\NovReading{", middle)
odd_direction = text[middle:end].replace("Conversely, for ", "For ")
text = text[:start] + odd_direction + "\n\n" + text[start:middle] + text[end:]
text = text.replace(r"\setlength{\tabcolsep}{10pt}",r"\setlength{\tabcolsep}{6pt}")
text = text.replace(r"\begin{center}"+"\n"+r"\small"+"\n"+r"\setlength{\tabcolsep}",r"\begin{center}"+"\n"+r"\small"+"\n"+r"\setlength{\tabcolsep}")
text = text.replace(r"\RP",r"\mathbb{R}\mathrm{P}")
for letter in "ZRCQ":
    text = re.sub(r"\\"+letter+r"(?![A-Za-z])",r"\\mathbb{"+letter+"}",text)
for op in ("Tor","Hom","Ext","im","coker"):
    text=re.sub(r"\\"+op+r"(?![A-Za-z])",r"\\operatorname{"+op+"}",text)
text = re.sub(r"\\id(?![A-Za-z])",r"\\mathrm{id}",text)
text = re.sub(r"(?:\n%[ -]+\n% Reading guide[\s%\-]*)\Z", "",text)
preamble = r"""% Notes for 24 November 2026. The master file supplies session metadata.
% The drawings are editable inline and use only TikZ and standard libraries.
\providecommand{\NovResult}[2]{\par\medskip\noindent{\sffamily\bfseries\color{Teal}#1}\par\nobreak\noindent #2\par\medskip}
\providecommand{\NovReading}[1]{\par\smallskip\noindent{\small\color{Muted}\textit{Further reading.}\enspace #1\par}}

"""
path=root/"tmp"/"chapters"/"nov24.tex"
path.parent.mkdir(exist_ok=True)
path.write_text(preamble+text.rstrip()+"\n",encoding="utf-8")
