from pathlib import Path
import re
import pymupdf
P=Path('Seminar-Notes')
C=P/'chapters'
def put(p,s): p.write_text(s,encoding='utf-8')
def replace(s,a,b):
    assert a in s,a
    return s.replace(a,b)
urls={
'Hatcher':'https://pi.math.cornell.edu/~hatcher/AT/AT.pdf',
'Voisin':'https://arxiv.org/pdf/2004.09310v3',
'Groth':'https://www.numdam.org/item/PMIHES_1966__29__95_0.pdf',
'Fermat':'https://arxiv.org/pdf/2305.08632',
'KZ':'https://people.mpim-bonn.mpg.de/zagier/files/periods/fulltext.pdf',
'GM':'https://arxiv.org/pdf/math/0204102',
'Memoir':'https://www.nasonline.org/wp-content/uploads/2024/06/eilenberg-samuel.pdf',
'EZ':'https://www.maths.ed.ac.uk/~v1ranick/papers/eilenzilb2.pdf',
'Milnor':'https://web.math.utk.edu/~freire/teaching/m462s20/hairy-ball.pdf',
'Adams':'https://www.math.ens.psl.eu/~benoist/refs/Adams.pdf',
'Stacks':'https://stacks.math.columbia.edu/download/more-algebra.pdf'
}
t='% PDF destinations. Hatcher arguments use the book’s printed pagination.\n'
for k,url in urls.items():
    page=r'\number\numexpr#1+9\relax' if k=='Hatcher' else '#1'
    t+='\\newcommand{\\'+k+'Page}[2]{\\href{'+url+r'\#page='+page+'}{#2}}\n'
t+=r'\newcommand{\FermatData}{\href{https://github.com/dgvirtz/fermatdeffield/blob/main/fieldofdef.out\#L1-L4}{computational supplement, lines 1--4}}'+'\n'
put(P/'frontmatter/source-pages.tex',t)
p=P/'motivic-seminar.tex';put(p,replace(p.read_text(),r'\input{frontmatter/typography}',r'\input{frontmatter/typography}'+'\n'+r'\input{frontmatter/source-pages}'))
def hat(p,label): return r'\HatcherPage{'+str(p)+'}{'+label+'}'
def h(p,label): return hat(p,'Hatcher, '+label)
p=C/'2026-10-20.tex';s=p.read_text()
s=replace(s,r'\cite[\S1.1]{hatcher}',h(26,'pp.~26--27')+' and '+hat(29,'Theorem~1.7, p.~29'))
s=replace(s,r'\cite[Chapter~0 and \S4.1, Theorem~4.5]{hatcher}',h(346,'Theorem~4.5, p.~346'))
s=replace(s,r'\cite[\S\S2.1--2.2]{hatcher}',h(109,'Proposition~2.7, p.~109')+' and '+hat(130,'p.~130 on Betti numbers'))
s=replace(s,r'\cite[Chapter~0, the CW structure of complex projective space, and \S2.2]{hatcher}',h(6,'Example~0.6, p.~6'))
s=replace(s,'hypersurface\ndefined by a homogeneous polynomial of degree $d$.','hypersurface\nof complex dimension $n\\ge1$ and degree $d\\ge2$.')
s=replace(s,'Its complex dimension\nis $n$, and its real dimension is $2n$.','Its real dimension is $2n$.')
s=replace(s,r'In degree $n$, the part additional to'+'\n'+r'the ambient projective classes is called \emph{primitive}. Its dimension',r'''Let $h=c_1(\mathcal O_X(1))$ be the hyperplane class. In middle degree the
\emph{primitive cohomology} is the kernel of cup product with $h$ from
$H^n(X;\mathbb Q)$ to $H^{n+2}(X;\mathbb Q)$. If $n$ is even, the ambient
line $\mathbb Q h^{n/2}$ complements this kernel. If $n$ is odd, all of
$H^n(X;\mathbb Q)$ is primitive. The primitive dimension''')
s=replace(s,'has $21$ primitive\nclasses in degree two, and the hyperplane class supplies the twenty-second.','has primitive\nsecond Betti number $21$. Including the hyperplane class gives $b_2=22$.')
s=replace(s,r'''For a way to reproduce every row, use the Griffiths residue description
\cite{griffiths}. For a degree-$d$ Fermat hypersurface the Jacobian ring''',r'''The entries can be checked directly using Griffiths' residue isomorphism
(\VoisinPage{2}{Voisin, eq.~(4), preprint p.~2}). For a degree-$d$ Fermat hypersurface the Jacobian ring''')
s=replace(s,r'''Its degree $(q+1)d-(n+2)$ piece computes the primitive $(n-q,q)$
dimension.''',r'''For $0\le q\le n$, its degree $m=(q+1)d-(n+2)$ piece is isomorphic
to $H^{n-q,q}_{\rm prim}(X)$. Thus $h^{n-q,q}_{\rm prim}$ is the coefficient
of $t^m$ in $(1+t+\cdots+t^{d-2})^{n+2}$, taken as zero when $m<0$.''')
s=replace(s,r'The comparison sends a class represented by a closed form $\omega$ to',r'For a class represented analytically by a closed smooth form $\omega$, integration gives')
s=replace(s,r'complex; see \cite{grothendieck}.',r"complex. See \GrothPage{2}{Grothendieck, Theorem~1, p.~95} and \GrothPage{3}{Theorem~$1'$, p.~96}.")
s=replace(s,r'This records where its divisor \emph{classes} are defined.',r'Equivalently, $L_d$ is the fixed field of the kernel of this Galois representation. The entries concern divisor classes up to linear equivalence.')
s=replace(s,r'that occur in the handwritten list \cite[\S6]{gvirtz}.',r'in the handwritten list. They follow from the compositum formula in \FermatPage{30}{Gvirtz-Chen and Skorobogatov, Remark~6.6, preprint p.~30}.')
s=replace(s,r"the defining equations in the authors' computation"+'\n'+r'accompanying \cite[\S6, Remark~6.6]{gvirtz}.',r"the authors' \FermatData, together with \FermatPage{30}{Remark~6.6, p.~30}.")
s=replace(s,'Convergent multiple zeta values are periods.','Convergent multiple zeta values are periods (\\KZPage{6}{Kontsevich and Zagier, eq.~(3), PDF p.~6}).')
s=replace(s,r'''The domain and the
integrand are both defined over $\mathbb Q$. Iterated integrals of
$dt/t$ and $dt/(1-t)$ on ordered simplices give the corresponding
representations in higher depth \cite[\S1.1]{kontsevichzagier}.''',r'''The integral converges absolutely and its domain is given by rational
polynomial inequalities. To see the ordered simplex directly, set $t_1=xy$ and $t_2=y$.
The inverse substitution has Jacobian determinant $1/t_2$ on the interior, giving
\[
 \zeta(2)=\int_{0<t_1<t_2<1}\frac{dt_1\,dt_2}{(1-t_1)t_2}.
\]
In higher depth the same two forms, $dt/(1-t)$ and $dt/t$, occur in an order
determined by the indices. See \GMPage{2}{Goncharov and Manin, preprint p.~2}
for the general formula and \GMPage{3}{p.~3} for this example.''')
put(p,s)
p=C/'2026-10-27.tex';s=p.read_text()
s=replace(s,'computations in '+r'\cite[\S2.1, Propositions 2.6--2.8]{hatcher}', 'computations in '+hat(109,'Propositions~2.6--2.8, pp.~109--110'))
s=replace(s,r'For the proof and its geometric construction, see'+'\n'+r'Hatcher \cite[\S2.1, Theorem 2.10 and Corollary 2.11, pp.~111--113]{hatcher}.', 'For the theorem and its proof by prisms, see '+h(111,'Theorem~2.10 and Corollary~2.11, pp.~111--113')+'.')
s=s[:s.index("Eilenberg's research paper")]+r'''For the historical role of Eilenberg's 1944 paper on singular homology, see
\MemoirPage{9}{Mac Lane's account, p.~9}. The assigned reading for the next
meeting was \HatcherPage{113}{Hatcher, pp.~113--124}.'''+'\n'
put(p,s)
p=C/'2026-11-10.tex';s=p.read_text()
s=replace(s,r'\paragraph{The path in the punctured plane.}',r'''\paragraph{The boundary of a relative class.}
The short exact sequence of complexes
$0\to C_\bullet(A)\to C_\bullet(X)\to C_\bullet(X,A)\to0$ gives the exact sequence
\[
 \cdots\to H_n(A)\to H_n(X)\to H_n(X,A)
 \xrightarrow{\delta} H_{n-1}(A)\to H_{n-1}(X)\to\cdots .
\]
For $n\ge1$, lift a relative cycle to a chain $c$ in $X$. Its boundary is a cycle
in $A$, and $\delta[c]=[\partial c]$. Replacing $c$ by $c+\partial d+a$ changes
$\partial c$ only by the boundary $\partial a$ in $A$. In particular, $\delta[c]=0$
exactly when $\partial c=\partial a$ for some $a$ in $A$, in which case $c-a$ is an
absolute cycle lifting the class. See \HatcherPage{117}{Hatcher, Theorem~2.16, p.~117}.

\paragraph{The path in the punctured plane.}''')
s=replace(s,r'\cite[\S2.1, Prop.~2.19]{hatcher}', '('+h(118,'Proposition~2.19, p.~118')+')')
s=replace(s,r'\cite[\S2.1, Thm.~2.20]{hatcher}', '('+h(119,'Theorem~2.20, p.~119')+')')
s=s[:s.index('The complete small-chain argument')]+r'''For the small-chain equivalence see \HatcherPage{119}{Hatcher, Proposition~2.21, p.~119}.
The variable-depth construction appears on \HatcherPage{123}{p.~123}, and its
application to relative chains on \HatcherPage{124}{p.~124}.'''+'\n'
put(p,s)
p=C/'2026-11-24.tex';s=p.read_text()
s=s.replace(r'Hatcher~\cite{hatcher}, ','Hatcher, ')
def convert(m): 
    book,start,label=m.groups()
    offset={'2':96,'3':184,'3.4':260}[book]
    return hat(int(start)+offset,label)
s=re.sub(r'\\href\{https://pi.math.cornell.edu/~hatcher/AT/ATch(3\.4|2|3)\.pdf\\#page=(\d+)\}\{([^}]+)\}',convert,s)
s=replace(s,r'If \(s:R\to E\) satisfies',r'If a homomorphism \(s:R\to E\) satisfies')
s=replace(s,r'every \(n\ge0\)',r'every \(n\ge0\)')
s=replace(s,r'In degree one, the'+'\n'+r'middle three maps',r'In degree one, exactness at the three middle terms')
s=s.replace('terms give a short exact','terms gives a short exact')
s=replace(s,r'For the historical connection between abelian extensions and universal coefficients, see Eilenberg and Mac Lane~\cite{eilenbergmaclane}.',r'Mac Lane recalls how group extensions led to the coefficient theorem in \MemoirPage{9}{his account, pp.~9--10}.')
s=replace(s,r'\href{https://stacks.math.columbia.edu/tag/01D7}{The Stacks Project, Lemma 01D7}',r'\StacksPage{138}{The Stacks Project, Lemma 01D7, p.~138}')
s=replace(s,r'For the singular-chain construction, see Eilenberg--Zilber~\cite{eilenbergzilber}.',r'For the chain equivalence underlying the singular version, see \EZPage{3}{Eilenberg and Zilber, theorem, p.~201}.')
s=replace(s,r'Milnor~\cite{milnor} proves the even-dimensional obstruction by a volume argument. Adams~\cite{adams} determines the maximum number of independent tangent fields on each sphere.',r'\MilnorPage{2}{Milnor, Theorem~1, p.~521}, begins a volume proof for differentiable fields. \AdamsPage{1}{Adams, Theorem~1.1, p.~603}, gives the sharp bound for independent continuous fields.')
s=replace(s,r'''A diagonal divides the oriented square
into two singular triangles. Their diagonal edges occur with opposite
signs. The remaining opposite sides have equal images under the product
map and cancel in pairs. The sum is a \(2\)-cycle representing
\([a]\times[b]\).''',r'''Name the corners $O=(0,0)$, $P=(1,0)$, $Q=(1,1)$ and $S=(0,1)$.
With the product orientation, the square gives the chain $[O,P,Q]-[O,S,Q]$,
pushed forward by the product map. Its boundary before pushforward is
\[
 [P,Q]-[S,Q]+[O,P]-[O,S].
\]
The diagonal $[O,Q]$ has already cancelled. After pushforward, $[P,Q]$ and
$[O,S]$ are the same parametrized singular edge because $a(1)=a(0)$.
Likewise $[S,Q]$ and $[O,P]$ agree because $b(1)=b(0)$. The result is a
cycle representing $[a]\times[b]$.''')
s=replace(s,r'{$\sigma_1$}',r'{$[O,P,Q]$}');s=replace(s,r'{$\sigma_2$}',r'{$-[O,S,Q]$}')
s=replace(s,r'The product of two loops as a sum of two triangles.',r'The signed triangles in the product of two loops.')
s=replace(s,r'Since integral chains',r'Since integral chains')
s=replace(s,'this functional on '+r'\(B_{n-1}\) extends','this functional on '+r'\(B_{n-1}\) extends')
s=replace(s,'This also explains the kernel of evaluation.',r'''Evaluation is onto: given $H_n\to G$, pull back to $Z_n$ and extend by zero on
a chosen complement in $C_n$. The extension vanishes on $B_n$, so it is a cocycle.
To identify the kernel, consider a class with zero evaluation.''')
put(p,s)

