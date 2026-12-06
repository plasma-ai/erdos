---
name: discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles
desc: |
  A six-page unrefereed preprint claiming short proofs that eight points of the
  plane, not all on one line or one circle, determine at least 17 circles, and
  that n >= 15 such points determine at least 1 + C(n-1,2) - floor((n-1)/2),
  both sharp; by its own account it streamlines parallel work of 2026 and
  cites other sources for the remaining values.
license: CC-BY-4.0
created: 2026-12-05T22:05:47Z
updated: 2026-12-05T22:05:47Z
---

# discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles

[[discrete_geometry/_index|..]]

[[discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/theorem_1|theorem_1]]: Eight points of the plane, not all collinear and not all concyclic,
determine at least 17 circles, a number some configuration attains, and
n >= 15 such points determine at least 1 + C(n-1,2) - floor((n-1)/2), the
count of n-1 points on a circle with its center.

***

Stijn Cambie, Denis Paliy and Rafał Wrona, *Short Proofs for the Minimum
Number of Determined Circles*, arXiv:2610.18918v1, submitted 12 October 2026,
6 pages, 2 figures, math.HO and math.CO, MSC 52C10; the PDF prints the date
11 October 2026. The card was read against v1, the only version on the day of
reading, 5 December 2026. The arXiv record names the Creative Commons
Attribution 4.0 license (<https://creativecommons.org/licenses/by/4.0/>; record
<https://arxiv.org/abs/2610.18918>, read 2026-12-05). No file of this source
is held here; the card cites the edition it names above.

**Digest.** Section 1 (pp. 1--2) takes Erdős's question in the nondegenerate
form it credits to Elliott: a finite set of points of the plane is admissible
when its points are neither all collinear nor all concyclic, $C(P)$ counts the
distinct circles through at least three points of $P$, and $f(n)$ is the least
$C(P)$ over admissible $P$ with $|P|=n\ge4$. Display (1) gives
$f(n)\le g(n)=1+\binom{n-1}{2}-\lfloor(n-1)/2\rfloor$ by $n-1$ points on a
circle in $\lfloor(n-1)/2\rfloor$ antipodal pairs together with its center.
[[discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/theorem_1|Theorem 1]]
(p. 1) states $f(8)=17$ and $f(n)=g(n)$ for every $n\ge15$. Section 2
(pp. 3--4) proves the case $n=8$ with Lemma 1, on the three-point lines of
seven points with no four collinear, applied after inversion, and an explicit
eight-point configuration with coordinates in $\mathbb{Q}(\sqrt7)$; Section 3
(pp. 4--6) proves $n\ge15$ with Lemma 2, a form of Melchior's inequality with
an added point, and Langer's incidence bound. The rest of this digest is the
paper's own account of earlier and parallel work (pp. 1--2 and 4), as it
prints it. Elliott began the study of circle counts; Jucovič (E. Jucovič,
*Beitrag zur kombinatorischen Inzidenzgeometrie*, Acta Math. Acad. Sci.
Hungar. 18 (1967), 255--259) "established the small values for $4\le n\le6$
and showed $f(7)\ge10$"; Purdy and Smith corrected Elliott's large-$n$
argument, "proving $f(n)=g(n)$ for $n\ge394$" (their card records that the
modified proof is not printed:
[[discrete_geometry/purdy_2009_lines_circles_planes_spheres/remark_p8|their remark on p. 8]]);
and the recent investigations of Wrona, Wang and Paliy "close the remaining
gap". Its display (2) gives the complete classification, $f(6)=8$, $f(7)=11$,
$f(8)=17$ and $f(n)=g(n)$ for $n=4,5$ and $n\ge9$, combining Jucovič's cases
$4\le n\le6$ with the recent contributions, and it states that $n=7$ and
$9\le n\le14$ are not proved in the paper but in those contributions, the
latter with further finite-case analysis and computational verification. Its
Remark (p. 2) says that Theorem 1 was obtained in the summer of 2026 by at
least five investigations, those of Rafał Wrona, Liyan Wang, Stijn Cambie,
Denis Paliy and the erdosproblems.com forum user mzn, independent "assuming
that their AI use would not influence each other (which is unclear)", and
that the paper summarizes their main insights. It says that both of its
approaches were already developed in related forms in Wrona's manuscript,
which it streamlines; that its carrier estimate, inversion count and Melchior
argument have counterparts in Lemmas 2.1, 2.2 and 6.1 of Wang's preprint,
which treats $n=15$ and $n=16$ separately; that Paliy developed an exact
computational and SAT-based approach to the finite cases, such as $n=12,13$;
and (p. 4) that mzn reported a different eight-point configuration with $17$
circles. Its references for this work: P. White with Claude, *Erdős
problem #506—wave w041*, Erdős Problem a Day working report, 31 July 2026; mzn's
contribution of 18 August 2026 to the erdosproblems.com discussion thread of
Problem 506; L. Wang, *Circles determined by planar point sets*,
arXiv:2608.19844v1, 20 August 2026; D. Paliy, *Erdős Problem 506—corrected
self-contained proof archive*, version 1.0.2, 28 August 2026; and R. Wrona,
*Erdős 506 reviewer artifact: manuscript, Lean formalization, audits, and
reproducibility files*, a GitHub repository with no date in the entry. The
disclosure (p. 6) says that the investigations used AI-assisted exploration
and checking, including OpenAI ChatGPT and Codex, that GPT-6 helped compare
and streamline the exposition and Claude reviewed computations, references
and phrasing, and that the authors checked and revised the arguments.

**Lean in the paper.** The paper reports no Lean formalization of its own. It
says (p. 2) that Wrona's repository "contains a Lean 4 formalization of the
full classification (theorem Erdos506.erdos_506); its published axiom audit
reports only the standard axioms propext, Classical.choice, and Quot.sound",
that "The accompanying Lean files of [9] formalize an arithmetic layer of that
proof", [9] being Wang's preprint, and that neither formalization is needed to
follow its arguments; its disclosure (p. 6) ends "A Lean 4 formalization is
cited above." Wrona's development is the one recorded on
[[../wiki/problems/discrete_geometry/E0506/claims/2026_08_20_wrona|Wrona's claim page]].

**Formalization in the formal-papers collection.** The repository
`google-deepmind/formal-papers-2026` on GitHub, the 2026 part of a collection
of Lean 4 formalizations of research papers generated by AI systems, holds one
of this paper in its folder `arxiv/2610.18918`, read here at the repository's
commit `18792c65c1a00793f457747d168fb4eef3dd5513` of 5 December 2026
(<https://github.com/google-deepmind/formal-papers-2026/tree/18792c65c1a00793f457747d168fb4eef3dd5513/arxiv/2610.18918>),
licensed Apache-2.0. Its metadata (`formalization.yaml`) names Google DeepMind
as the author, the method as "autonomous" with the model "Gemini 4", the
paper's authors' endorsement as "not-contacted" and the review status as
"agent-reviewed"; its README calls it an AI-generated formalization adapted
from the preprint, in Lean 4 v4.36.0. The theorem
`Papers.arxiv_2610_18918.erdos_506_main`
(`Papers/arxiv_2610_18918/LargeN.lean`, line 560) states
`minDeterminedCircles 8 = 17` and
`minDeterminedCircles n = upperBoundCircles n` for every natural `n ≥ 15`,
which is Theorem 1. Its definitions (`Defs.lean`) are the paper's:
`IsAdmissible` (line 540) says that the points of a finite set of
`EuclideanSpace ℝ (Fin 2)` are not `Collinear` and not
`EuclideanGeometry.Concyclic`, which in Mathlib is cospherical and coplanar,
every planar set being coplanar; `determinedCircles` (line 663) collects the
circumcircles of the noncollinear ordered triples of the set, which the file
proves are exactly the circles of positive radius through at least three of
its points (line 710), and `determinedCirclesCount` (line 756) counts them
once each; `minDeterminedCircles` (line 775) is the infimum in the natural
numbers of the counts of admissible sets of `n` points, a minimum whenever
such a set exists, as the file's `standardConfig` provides for every `n ≥ 4`;
and `upperBoundCircles` (line 765) is `1 + (n - 1).choose 2 - (n - 1) / 2`,
which equals $g(n)$, the subtraction never truncating. The metadata's `axioms`
field lists `propext`, `Classical.choice` and `Quot.sound`, with a
`sorry_count` of 0. In the collection a megatheorem is a statement of its
shared library `PaperLib` (repository `google-deepmind/formal-papers`) backed
by a private axiom. A search made here on 2026-12-05, without a build, found
that the work's imports reach 24 modules of that library and that none of
them declares a megatheorem or an axiom, at the library revision the work's
manifest pins (`73c76b4ba5589d4214cc55baeacc7d3984d29c86`, 4 December 2026)
and at its revision of 5 December 2026
(`642cfe616ff9cac7357068d0bb3f4043ef4a7be6`); Mathlib and TauCeti, which the
work also imports, were not searched. Nothing of the formalization was built
or replayed here.

**Read status.** The whole of v1 was read, in the PDF (pp. 1--6) with the
arXiv HTML text as a reading aid. Claims checked for Theorem 1, with the
definitions of Section 1 and Lemmas 1 and 2, read clause by clause; the proofs
of Sections 2 and 3 were read through, not checked step by step. Nothing here
is independently reviewed, and none of the sources the paper cites for the
values it does not prove was read.

## Results

- [[discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/theorem_1|Theorem 1]]
  (p. 1): $f(8)=17$ and $f(n)=g(n)$ for every $n\ge15$, for points neither
  all collinear nor all concyclic; proofs in Section 2 (pp. 3--4) and
  Section 3 (pp. 4--6).

## Bears on

- [[../wiki/problems/discrete_geometry/E0506/_index|Problem 506]]: Theorem 1
  claims the least number of determined circles under the problem's modified
  Statement for $n=8$ and for every $n\ge15$, the range $n\ge394$ being
  already the corrected Elliott bound of Purdy and Smith; recorded on
  [[../wiki/problems/discrete_geometry/E0506/claims/2026_10_12_cambie_paliy_wrona|Cambie, Paliy and Wrona's claim page]].
  The paper's classification (2) of every value rests on other sources and is
  not a result of the paper.
