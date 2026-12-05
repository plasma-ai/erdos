---
name: set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2
title: "Kostochka: Transversals in uniform hypergraphs with property (p,2)"
desc: |
  Proves that an r-uniform family in which every p members have a two-point
  transversal has transversal number at most (3√3/4)r/(√p − o(√p)) when
  p < 0.01r^{2/3} (Theorem 1), through a small-witness form (Theorem 2), and
  quotes the 1992 general bounds of Erdős, Fon-Der-Flaass, Kostochka and Tuza
  as Theorem A.
license: reserved
created: 2026-12-05T06:53:35Z
updated: 2026-12-05T20:45:00Z
---

# Kostochka: Transversals in uniform hypergraphs with property (p,2)

[[set_systems/_index|..]]

[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/question_p276|question_p276]]: The first problem of Erdős, Fon-Der-Flaass, Kostochka and Tuza as Kostochka
quotes it: whether the largest complete r-uniform hypergraph with property
(p,t) is asymptotically extremal; at (p,t) = (7,2) a yes would give
f(k,7) = (3/4 + o(1))k, the first question of Problem 644.

[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_1|theorem_1]]: Kostochka's main theorem: when p < 0.01r^{2/3}, an r-uniform family in
which every p members have a two-point transversal has transversal number at
most (3√3/4)r/(√p − o(√p)); the o-term is asymptotic in p and not made
explicit, so the bound gives no number for a fixed p.

[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_2|theorem_2]]: The small-witness form in which Kostochka proves his main theorem: a family
of r-element sets with transversal number above f, where 10r^{2/3} < f < r,
contains at most (27/16)(r/f)^2(1 + o(1)) members with no two-point
transversal, the o-term taken as r/f tends to infinity.

[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_a|theorem_a]]: The general bounds of Erdős, Fon-Der-Flaass, Kostochka and Tuza (1992) as
Kostochka quotes them: f(r,p,t) > rp^{-1/t} always, and
f(r,p,t) ≤ t⌈r/(⌊p^{1/t}⌋ − 1)⌉ for r > p > 2^t; for t = 2 and p ≥ 16 the
upper bound is at most 2⌈r/3⌉, for families with at least p members.

***

Alexandr V. Kostochka, *Transversals in Uniform Hypergraphs with Property
$(p,2)$*, Combinatorica **22** (2002), no. 2, 275--285, DOI
10.1007/s004930200013 (the first page prints "Combinatorica 22 (2) (2002)
275–285"; the DOI is not printed on the pages); received September 23, 1999;
dedicated to the memory of Paul Erdős; the author at the Institute of
Mathematics, Novosibirsk, and the University of Illinois, Urbana; a footnote
on p. 275 records partial support from grant 99-01-00581 of the Russian
Foundation for Fundamental Research and the Dutch–Russian grant
NWO-047-008-006. Bucić, Korándi and Sudakov cite it as [31]
([[set_systems/bucic_et_al_2019_covering_graphs_by_monochromatic_trees_helly_type_results_hypergraphs/_index|card]]).
The edition cited is the published article; no preprint or repository version
is known here. Of its five references (p. 285), the library files [3]
Fon-Der-Flaass, Kostochka and Woodall 1999 as
[[set_systems/fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2/_index|fon_der_flaass_et_al_1999_transversals_uniform_hypergraphs_property_7_2]];
[1] Erdős, Fon-Der-Flaass, Kostochka and Tuza 1992, [2] Erdős, Hajnal and
Tuza 1991, [4] Iwaniec and Pintz 1984 and [5] Lovász's *Combinatorial
Problems and Exercises* (1979) have no card here.

The copy read for this card is the publisher's PDF of the printed article:
11 pages, printed pp. 275--285 being PDF pp. 1--11 (printed p. $n$ is PDF
p. $n-274$), typeset pages with a text layer that reads the prose and garbles
the displayed mathematics. Provenance: purchased from the publisher; 203,796
bytes. Terms: p. 275 prints "0209–9683/102/\$6.00 ©2002 János Bolyai
Mathematical Society" under the masthead "Bolyai Society – Springer-Verlag";
no license is printed, and every other right is reserved. The publisher's page
for the article was not read.

Read status: all eleven pages were read on the page images at 300 dpi, with
600 dpi crops of four marks in doubt (pp. 280, 281, 282 and 284). Claims
checked, clause by clause: the abstract, the definitions, the values cited
from [1] and [3] and Theorem A (pp. 275--276); Theorem 1, the comparison after
it and the question of [1] (p. 276); Lemmas 1--2 and Theorem 2 (p. 277);
Lemmas 3--6 (pp. 278--283); Section 4 and the closing Remark (pp. 283--285);
the references (p. 285). Proofs: the proofs of Lemma 3 and of the first step
of Section 4 were followed; the leading coefficients in Lemmas 3--6 and in
Section 4, and the printed values of the functions $g$, were recomputed here
and agree with the print; the proofs of Lemma 2, Lemmas 4--6 and Case 2 of
Section 4 were read in full and not checked step by step. The paper does not
write the step from Theorem 2 to Theorem 1; it is derived on the Theorem 1
page. Theorem A, Lemma 1 and the values cited from [1] and [3] are quoted
without proof. Nothing here is independently reviewed.

## Contents

- Abstract and introduction (pp. 275--276, page images). For $p>t\ge1$ and
  $r\ge2$, $f(r,p,t)$ is the largest transversal number of an $r$-uniform
  family with property $(p,t)$: every subfamily of exactly $p$ members has a
  transversal of at most $t$ points (p. 275), a problem the paper credits to
  Erdős, Hajnal and Tuza [2]. The introduction recalls
  $f(r,p,1)=\lceil r/(p-1)\rceil$, the exact values of $f(r,p,2)$ for
  $3\le p\le6$ found in [1] ("in particular, $f(r,6,2)=r$", p. 276), the
  general bounds of [1] as Theorem A, and from [3] the bounds
  $f(4k,7,2)\ge3k+1$ for $k\ge10$ and $f(r,7,2)\le\lceil7r/8\rceil$, with the
  worst complete $4k$-uniform family with property $(7,2)$ having transversal
  number $3k$. It defines $h(r,p,t)$ through complete hypergraphs, states the
  first problem of [1] (Erdős's expectation that complete hypergraphs are
  asymptotically worst), and announces Theorem 1 as evidence for it at $t=2$.
- § 2, Preliminaries (p. 277). Lemma 1 is the Iwaniec--Pintz theorem on
  primes in $[x-x^{23/42},x]$ for $x\ge n_0$, quoted without proof and
  without a value of $n_0$. Lemma 2, called folklore and proved: for
  $2r^{2/3}<f<r$, $(r/f)^2+o((r/f)^2)$ sets of $f$ vertices cover all edges
  of $K_r$, by blowing up the lines of a projective plane of prime order
  $q\in[x+1,x+2x^{23/42}]$, $x=r/f$ "sufficiently large". Theorem 2 restates
  the main result as a small-witness theorem, proved for $f/6$ and $r/(48f)$
  integers.
- § 3, Subfamilies of $\mathcal B$ with large transversal number
  (pp. 277--283). Lemmas 3--6: if a subfamily of transversal number above
  $f/3$ (Lemma 6: above $2f/3$) has every two, three, four or eight members
  meeting in at least $\frac{61}{72}r$, $\frac{31}{40}r$, $\frac34r$ or
  $\frac12r$ points, then the witness (1) of Theorem 2 exists; each lemma
  falls back on the one before through a tuple of least intersection.
- § 4, Proof of Theorem 2 (pp. 283--285). Either every set of at most $f/3$
  points is avoided by twelve members meeting in at most $3r/8$ points, which
  gives the witness at once, or a set $M_0$ maximizing that least twelve-wise
  intersection leads, through Lemma 6 and two cases, to Lemma 5 or to a
  direct witness. The closing Remark says that the factor $27/16$ in (1) can
  be slightly improved and that making it $1+o(1)$ seems to need an
  additional idea.
- References (p. 285), five items, listed above where the library files them.

Filing observations, from the page images: Lemma 6 (p. 282) prints its
hypothesis as "$\tau(\mathcal{B}')>2f/3$" [sic] for a subfamily named
$\mathcal B''$, and its condition (4) as
"$|A_1\cap\ldots\cap A_8|\ge0.5$" [sic], where the proof reads it as
$\ge r/2$; the proof of Lemma 5 prints "$M(j_1,1.2)$" [sic] (p. 280) and
"$\alpha\in M(j,1,2)$" [sic] (p. 281); Case 2 of § 4 (p. 284) prints
"$j=1+\lceil3rz/f\rceil$" [sic] where the rest of the case has
$\lceil3z/f\rceil$, and "$D_1\setminus(D_2\cap\ldots\cap D_8)$" where the
rest has $D_1\setminus(D_1\cap\ldots\cap D_8)$. Each reads as a misprint and
none changes a statement. The definition of $h(r,p,t)$ (p. 276) names
property "$(p,2)$" for general $t$.

## Compiled scope

The paper is compiled at statement depth for the four statements Problem 644
consumes: Theorem A (p. 276, cited from [1]), Theorem 1 (p. 276), Theorem 2
(p. 277) and the question of [1] (p. 276). Lemmas 1--6 are described here and
in the proof pointers and have no pages of their own. The values cited from
[1] and [3] and Theorem A are the paper's citations, not its results. Nothing
here is independently reviewed.

**Bears on.** [[../wiki/problems/set_systems/E0644/_index|#644]]: the
problem's $f(k,r)$ is the paper's $f(k,r,2)$. The paper's $r$ is the set size
($k$ there), its $p$ is the number of sets tested together ($r$ there), and
$t=2$; both test collections of exactly that many members, and the paper's
largest transversal number is the problem's least universal bound. In those
letters, Theorem 1 gives
$f(k,r)\le\frac{3\sqrt3}{4}\,k/(\sqrt r-o(\sqrt r))$ when
$r<0.01k^{2/3}$, the $o$-term being asymptotic in $r$ and not made explicit,
so it gives no number for any fixed $r$. Theorem A, cited from [1], gives
$f(k,r)>k/\sqrt r$ for all $k,r$ and, for $k>r>4$,
$f(k,r)\le2\lceil k/(\lfloor\sqrt r\rfloor-1)\rceil$; that is $2k$ for
$5\le r\le8$, $2\lceil k/2\rceil$ for $9\le r\le15$ and at most
$2\lceil k/3\rceil$ for $r\ge16$. Read under the exactly-$r$ convention, this
upper bound needs the floor $r-1$ that $r-1$ disjoint sets force (the
[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_a|Theorem A]]
page gives the range). The question of [1] (p. 276) at $(p,t)=(7,2)$ is the
first question of Problem 644. The paper settles neither question.

**Results.**

- [[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_a|Theorem A]]
  (p. 276, cited from [1]): $f(r,p,t)>rp^{-1/t}$ for all $r,p,t$, and
  $f(r,p,t)\le t\lceil r(\lfloor p^{1/t}\rfloor-1)^{-1}\rceil$ for
  $r>p>2^t$.
- [[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_1|Theorem 1]]
  (p. 276): if $p<0.01r^{2/3}$, then
  $f(r,p,2)\le\frac{3\sqrt3}{4}\,\frac{r}{\sqrt p-o(\sqrt p)}\le1.3\frac{r}{\sqrt p-o(\sqrt p)}$.
- [[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_2|Theorem 2]]
  (p. 277): for $10r^{2/3}<f<r$, a family of $r$-sets with transversal
  number above $f$ has a subfamily of at most
  $\frac{27}{16}\frac{r^2}{f^2}+o\left(\frac{r^2}{f^2}\right)$ members with
  transversal number above 2.
- [[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/question_p276|Question]]
  (p. 276, from [1]): whether
  $h(r,p,t)\ge(1-o(1))f(r,p,t)+r$ as $r\to\infty$ with $p$ and $t$ fixed.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
No transcription of the work is made: its terms are reserved, and the
result pages of this card restate each theorem that a claim or a page uses,
checked against the print.
