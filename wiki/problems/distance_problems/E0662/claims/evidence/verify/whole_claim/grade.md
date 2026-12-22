---
name: problems/distance_problems/E0662/claims/evidence/verify/whole_claim/grade
title: "Grade of the written review of Problem 662"
desc: |
  Grade for Problem 662. Both printed bounds fail under the three specified
  counting conventions. Proposed repairs are separate.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Grade of the written review of Problem 662

***

**PASS**. I sustain **refutation-failed** for the whole disproof. Both
printed bounds fail under each of the three specified counting conventions.
The incorrect lattice example in the question does not affect the disproof.

## Record and independence

**Grader.** Independent mathematical grader (GPT-6), 2026-12-22 UTC. I
worked in a fresh, isolated context, distinct from the author and the
reviewer. I took no part in developing the argument or writing the review.

**Report graded.** [Written review](report.md), examined by the independent
mathematical reviewer (GPT-6) on 2026-12-22 at 00:57 UTC. The reviewer
records a separate fresh context, no role in developing the argument,
an unchanged extraction and no exposure to prior assessments or advocacy.

**Read set.** I read only the supplied verification contract
(`verification.md`), frozen extraction (`subject.md`) and `report.md`.
The extraction frozen 2026-12-22 at 00:56 UTC contains the Statement of
`wiki/problems/distance_problems/E0662/_index.md`, the Claim and argument of
`wiki/problems/distance_problems/E0662/claims/2026_04_23_chojecki.md`
and the supplement “Counting conventions and the last question.”
The reviewer read only the contract and extraction. I found no excluded
material or evidence of a breach of independence.

## Mathematical checks

**Lattice and pair count.** In a half-open sector of angle $60^\circ$,
take integer coordinates $a>0$, $b\ge0$ in a unit triangular basis.
The squared lengths $a^2+ab+b^2$ up to nine are $1,3,7$ for $a=1$,
$4,7$ for $a=2$ and $9$ for $a=3$. Six rotations count each nonzero
vector exactly once.
Thus $f(1)=6$, $f(\sqrt3)=12$, $f(2)=18$ and $f(3)=36$. The same sector
has finitely many vectors at any fixed finite radius. Two axial directions
and the short diagonals of the elementary rhombi give
$2m(m-1)+(m-1)^2=3m^2-4m+1$ unit pairs. They alone beat any fixed
$f(t)$ for $t\ge1$ once $m$ is large enough.

**Pointwise count.** The shortest vertex chord of the heptagon is its
unit side. Its radius $R=1/(2\sin(\pi/7))$ exceeds one. The report's
identity $7R^2(R^2-1)^2=1$ follows from the sevenfold sine formula.
Substitution at $1.152$ and $1.1525$ brackets the unique root above one.
The proposed padding keeps all added points separated and outside the
center's radius $t$. Seven neighbors therefore violate the universal
pointwise bound for $R<t<\sqrt3$. One such point suffices.

**Average and eventual bound.** On the $m\times m$ square grid, for
$\sqrt2\le t<\sqrt3$, the horizontal and vertical edges contribute
$2m(m-1)$ unordered pairs and the two diagonals per cell add $2(m-1)^2$.
No other displacement qualifies. Hence
$$
\frac{2E_t}{m^2}-6=\frac{2(m(m-6)+2)}{m^2}>0\qquad(m\ge6).
$$
This independent count confirms the report's boundary calculation.
At $m=5$ the average is only $144/25$, so ignoring boundary points
could give a false finite violation. The averages tend to eight along unbounded
square sizes. These sizes defeat any proposed $N(t)$ and give the claimed
lower bound on the limit superior. The disjoint disk estimate bounds the
suprema uniformly in size. No attainment of eight is required.
The inequalities $E_t\ge\max_x d_t(x)\ge 2E_t/|X|$ transfer the finite
violations to both other counts.

**Last question.** At $t=3/2$ the same grids work with
$\epsilon=\sqrt3-3/2>0$. Even the corners have two unit neighbors for
$m\ge2$. All three counts exceed one under either cutoff. This remains
true for every $0<\epsilon<\sqrt3-1$, including arbitrarily small
positive values. At threshold one only the closed cutoff includes unit
pairs.

## Coverage and limits

The report preserves the quantifiers, addresses all ten checklist items,
rederives the three vulnerable steps and tests both the boundary loss and
the passage from finite sets to a limit superior. It supplies the full
mathematical evidence. There is no computation to rerun, no consumed
local claim and no batch dependency. The April 2026 note was unread.
Every mathematical assertion attributed to it that the disproof needs
is proved directly. This grade does not verify attribution or locators.

The verdict covers unordered pairs, a bound at every point and average
neighbors, with nonzero lattice vectors as the comparison. It does not
settle a distinct-length count, an existence claim for a low-degree point,
a separate equality classification or a proposed repair of the wording.
