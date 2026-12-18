from pathlib import Path
import re
root=Path('Seminar-Notes')
tmp=Path('tmp/dec08')
parts=[(tmp/f'part-{c}.tex').read_text(encoding='utf-8').strip() for c in 'abc']
src='\n\n'.join(parts)
src=re.sub(r'\\href\{https://emilyriehl\.github\.io/files/context\.pdf\\#page=(\d+)\}\s*\{',lambda m:r'\RiehlPage{'+str(int(m[1])-20)+'}{',src)
src=src.replace(r'\section{Limits and equalizers}',r'\section{Limits, equalizers, and pullbacks}').replace(' gives the inverse: the outward and return',' gives the inverse because the outward and return').replace('The arrows between distinct points also carry information: a path class','A path class between distinct points also relates their fundamental groups. For instance,')
src=src.replace(r'At a chosen point \(x\) this recovers the',r'At a chosen point \(x\) the group of loops is the')
src=src.replace(r'\HatcherPage{27}{proof by path homotopies, p.~27}.',r"\HatcherPage{27}{proof by path homotopies, p.~27}. Brown's \BrownPage{6}{groupoid formulation, \S2, p.~390}, allows one to keep several basepoints at once.")
src=src.replace(r'The criterion used in the seminar is that \(F\) is fully faithful and',r'With the usual choice of representatives, this is equivalent to \(F\) being fully faithful and').replace(r'\CatPage{6}{Stacks Project, Lemma~2.19, p.~6}',r'\RiehlPage{33}{Riehl, Theorem~1.5.9, p.~33}')
src=src.replace(r'space \(V\) has a basis giving an isomorphism \(k^{\dim V}\cong V\).',r'space \(V\) has a basis giving an isomorphism \(k^{\dim V}\cong V\). See \RiehlPage{35}{Riehl, Example~1.5.12, p.~35}, for the positive-dimensional case.')
src=src.replace(r'For any \(K:\mathcal C\to\mathbf{Set}\), the Yoneda bijection is',r'''A \emph{natural transformation} \(\eta:H_X\Rightarrow K\) to a functor
\(K:\mathcal C\to\mathbf{Set}\) is a family of functions \(\eta_T:H_X(T)\to K(T)\)
satisfying \(K(f)\circ\eta_T=\eta_{T'}\circ H_X(f)\) for every \(f:T\to T'\).
The \RiehlPage{61}{Yoneda lemma (Riehl, Theorem~2.2.4, p.~61)} gives the bijection''')
src=src.replace(r'given an isomorphism',r'given an isomorphism')
src=src.replace(r'\paragraph{Which object represents the power set?}',r'''A covariant set-valued functor \(K\) is \emph{represented by \(X\)} if
\(K\cong\operatorname{Hom}_{\mathcal C}(X,-)\) naturally.
For a contravariant functor the representing object occurs in the other slot:
\(K\cong\operatorname{Hom}_{\mathcal C}(-,X)\).

\paragraph{Which object represents the power set?}''').replace('in the other slot:\n','in the other slot, giving\n')
src=src.replace(r'''contravariant form of the Yoneda lemma
(\CatPage{7}{Stacks Project, Lemma~3.5 and Definition~3.6, p.~7}).''',r'''contravariant form of the Yoneda lemma. See \RiehlPage{64}{Riehl,
Corollary~2.2.8, p.~64}, for both Yoneda embeddings and
\RiehlPage{68}{Example~2.3.6, p.~68}, for the power set.''')
src=src.replace(r'Let \(A\) and',r'Let \(A\) and')
header=r'''\session{meeting:2026-12-08}{8 December 2026}
  {Universal properties and the Yoneda lemma}{Yunyang Luo}
  {What can we learn about an object from the maps into or out of it?
   The projections characterize a product. By the end of the meeting,
   the same question identifies a two-element set as the object
   representing the power-set functor.}

'''
(root/'chapters/2026-12-08.tex').write_text(header+src+'\n',encoding='utf-8')
path=root/'README.md'
readme=path.read_text(encoding='utf-8')
marker='\nThe volume opens'
row='| 8 December 2026 | Yunyang Luo (shared the manuscript) | '+chr(96)+'Note20261208.pdf'+chr(96)+', 8 pages of handwriting and board photographs, [seminar post](https://bachmannstudents.slack.com/archives/C0C6PFSC2AC/p1796715393827829) |\n'
path.write_text(readme.replace(marker,row+marker),encoding='utf-8')
(tmp/'build').mkdir(exist_ok=True)
