---
name: problems/discrete_geometry/E0506/claims/2026_10_12_cambie_paliy_wrona
title: Short proofs of f(8) = 17 and of the formula for n at least 15
desc: |
  Cambie, Paliy and Wrona claim short proofs that eight points, not all on one
  circle or one line, determine at least $17$ circles, sharply, and that the
  corrected Elliott formula is the minimum for every $n\ge15$. By the
  preprint's own account it is not the first proof, and it cites other
  sources for the remaining values.
authors:
- Stijn Cambie
- Denis Paliy
- Rafał Wrona
status: claimed
claim: decidable
scope: partial
published: 2026-10-12
submitted: null
links:
- url: https://arxiv.org/abs/2610.18918v1
  kind: preprint
  date: 2026-10-12
- url: https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2610.18918
  kind: formalization
  date: 2026-12
created: 2026-12-05T22:05:36Z
updated: 2026-12-22T15:17:39Z
---

***

**Claim.** Stijn Cambie, Denis Paliy and Rafał Wrona, *Short Proofs for the
Minimum Number of Determined Circles*, arXiv:2610.18918v1, submitted on 12
October 2026; carded at
[[../library/discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/_index|cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles]].
Write $f(n)$ for the least number of circles determined by $n$ points of the
plane that are neither all collinear nor all concyclic, a circle being
determined when it passes through at least three of the points, and put
$g(n)=1+\binom{n-1}{2}-\lfloor(n-1)/2\rfloor$. The paper's
[[../library/discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/theorem_1|Theorem 1]]
(p. 1) states

$$
f(8)=17\qquad\text{and}\qquad f(n)=g(n)\quad\text{for every }n\ge15.
$$

Its proof for $n=8$ (Section 2, pp. 3--4) inverts the other seven points
about each point and applies a lemma on the three-point lines of seven points,
and an explicit configuration with coordinates in $\mathbb{Q}(\sqrt7)$ attains
$17$; its proof for $n\ge15$ (Section 3, pp. 4--6) combines Melchior's
inequality and Langer's incidence bound after inversion, and $n-1$ points on
a circle with its center attain $g(n)$ (p. 1). Since $g(8)=19$, the value at
$n=8$ lies below the formula.

The paper's own account of what it leaves to other sources (pp. 1--2): it
calls itself short proofs for "the main parts of the recently completed
solution" and says that the cases $n=7$ and $9\le n\le14$ "are not proved
here", citing for them Wrona's repository, L. Wang's preprint *Circles
determined by planar point sets* (arXiv:2608.19844v1, 20 August 2026), D.
Paliy's proof archive (version 1.0.2, 28 August 2026) and P. White's report
with Claude of 31 July 2026; it credits the values for $4\le n\le6$ to
Jucovič (1967), who also showed $f(7)\ge10$; and it says that Purdy and Smith
proved $f(n)=g(n)$ for $n\ge394$, where
[[problems/discrete_geometry/E0506/claims/2009_07_03_purdy_smith|their claim page]]
records that the modification of Elliott's proof they assert is not printed.
Its classification (2) of every value, $f(6)=8$, $f(7)=11$, $f(8)=17$ and
$f(n)=g(n)$ for $n=4,5$ and $n\ge9$, combines those sources with Theorem 1
and is not proved in the paper. The paper does not present Theorem 1 as a
first proof: its Remark (p. 2) says that the theorem was obtained in the
summer of 2026 by at least five investigations, those of Rafał Wrona, Liyan
Wang, Stijn Cambie, Denis Paliy and the erdosproblems.com forum user mzn,
independent "assuming that their AI use would not influence each other (which
is unclear)", and that the paper summarizes their main insights. It says that
both of its approaches were already developed in related forms in Wrona's
manuscript, which it streamlines, and it names counterparts of its lemmas in
Wang's preprint, which treats $n=15$ and $n=16$ separately. The repository it
cites as Wrona's is the one linked from
[[problems/discrete_geometry/E0506/claims/2026_08_20_wrona|Wrona's claim page]],
whose Lean theorem gives every value of that classification. The paper's
disclosure (p. 6) says that the investigations used AI-assisted exploration
and checking, including OpenAI ChatGPT and Codex, that GPT-6 helped compare
and streamline the exposition and Claude reviewed computations, references
and phrasing, and that the authors checked and revised the arguments.

**Covers.** The values $f(8)=17$ and $f(n)=g(n)$ for every $n\ge15$ in
[[problems/discrete_geometry/E0506/_index|Problem 506]], under its modified
Statement, whose condition, not all on one circle or one line, is the paper's.
Compared with Purdy and Smith's range $n\ge394$, the paper treats
$n=8$ and $15\le n\le393$ as well. It takes the values at $4\le n\le7$
and $9\le n\le14$ from other sources. Wrona's separate proof covers
all these ranges. Its verification does not extend to the short proofs
in this paper.

**Formalization.** The formal-papers collection of google-deepmind on GitHub,
Lean 4 formalizations of research papers generated by AI systems, formalizes
this paper in the folder of its `formal-papers-2026` repository linked above,
read at the repository's commit of 5 December 2026, which the source card
names. Its metadata names Google
DeepMind as the author, an autonomous method with the model "Gemini 4" and the
review status "agent-reviewed". Its theorem
`Papers.arxiv_2610_18918.erdos_506_main` states Theorem 1 with the paper's
definitions of the admissible sets, the circles counted, the minimum and
$g(n)$, and its metadata lists only `propext`, `Classical.choice` and
`Quot.sound` as axioms. A search of the 24 modules of the collection's shared
library that the work's imports reach found no megatheorem, a library
statement backed by a private axiom, and no axiom, at the revision the work
pins and at that of 5 December 2026; the
[[../library/discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/_index|source card]]
gives the details. The formalization was not built or replayed here, so it is
a link and not `formalized` evidence, which requires Lean this corpus built
and audited. The paper itself cites Wrona's Lean development and Lean files
accompanying Wang's preprint, and says that neither is needed to follow its
arguments.

**Depends on.**
[[../library/discrete_geometry/cambie_paliy_wrona_2026_short_proofs_minimum_number_determined_circles/theorem_1|Theorem 1 of the paper]],
the library's result page, whose read status it records; the proof uses
Melchior's inequality and Langer's incidence bound, both cited from the
literature. Nothing in this wiki.

**Acceptance.** None documented. The paper is an unrefereed arXiv preprint,
v1 being its only version on 5 December 2026. Neither the paper's proofs nor
the collection's formalization has been checked here, and the formalization
was not built or replayed. The claim is not accepted, and its status is
claimed.

**Dating.** The page is dated by the arXiv submission of v1 on 12 October
2026, the date arXiv prints for it. The paper prints the date 11 October 2026,
and nothing in it shows that it was public before its submission.
