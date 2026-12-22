---
name: problems/distance_problems/E0662
title: Problem 662
desc: |
  Large square grids have more neighbors on average within distance
  $3/2$ than the unit triangular lattice. They disprove both printed
  bounds for one-separated planar sets.
tags:
- Geometry
- Distances
parts: [threshold, final_clause]
status: claimed
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 662

[[problems/distance_problems/_index|..]]

[[problems/distance_problems/E0662/claims/_index|claims/]]: The 2 claim pages of Problem 662, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Consider the triangular lattice with minimal distance between two
points $1$. Denote by $f(t)$ the number of distances from any points $\leq t$.
For example $f(1)=6$, $f(\sqrt{3})=12$, and $f(3)=18$.

Let $x_1,\ldots,x_n\in \mathbb{R}^2$ be such that $d(x_i,x_j)\geq 1$ for all
$i\neq j$. Is it true that, provided $n$ is sufficiently large depending on $t$,
the number of distances $d(x_i,x_j)\leq t$ is less than or equal to $f(t)$ with
equality perhaps only for the triangular lattice?

In particular, is it true that the number of distances $\leq \sqrt{3}-\epsilon$
is less than $1$?

**Formulation.** The first two examples count nonzero triangular-lattice
vectors of length at most $t$, with multiplicity. With this convention
$f(t)=6$ for $1\le t<\sqrt3$, $f(\sqrt3)=12$, $f(2)=18$ and $f(3)=36$.
The third example gives the count at radius $2$ in place of $3$.
For a finite set the three counts considered here are the total number
of unordered pairs, the number of neighbors at each point and the average
number of neighbors. Counting distinct numerical lengths would give only
one length at $t=1$ and two at $t=\sqrt3$ in the triangular lattice.

Bloom's catalog labeled the problem OPEN. The erdosproblems.com commentary
calls the wording essentially verbatim from [Er97e], p. 532, flags a likely
typo and invites suggestions. The curator gives no correction. For
$1\le t<\sqrt3$ the proposed upper bound is six. The last bound, “less
than $1$,” does not follow from it as “In particular” suggests.
The proposed repairs under Known Results are separate questions.

**Status.** The main bound fails under all three counts.
[[problems/distance_problems/E0662/claims/2026_04_23_chojecki|Przemek Chojecki's square grids]]
have more than six neighbors on average within distance $3/2$ once each
side has at least six points.
[[problems/distance_problems/E0662/claims/2026_07_15_snyder|Colin Snyder]]
also disproves the main bound using an oblique lattice. Even a corner of
Chojecki's grid has two unit neighbors, so the grid disproves the printed
last bound for $\epsilon=\sqrt3-3/2$ under all three counts. For every
$t<\sqrt3$ the grid has at most eight neighbors per point, so it leaves
open Snyder's proposed bound of fewer than $12$ neighbors.

**Source.** [erdosproblems.com/662](https://www.erdosproblems.com/662), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #662,
https://www.erdosproblems.com/662.

**References.**

- [Er97e] Erdős, Paul, Some of my favourite unsolved problems. Math. Japon.
  (1997), 527-537. The problem is on p. 532. Unread.

**Formalization.** The
[[../library/distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture|Lean port by AItoBit]]
of Snyder's proof gives a fixed $t\ge1$ at which arbitrarily large sets
violate the closed bound on average degree. The theorem leaves $t$
unspecified and does not answer the last question. The
[[problems/distance_problems/E0662/claims/2026_07_15_snyder|claim page]]
distinguishes the replay of the port from outside checks of Snyder's
original archive.

## Current assessment

For $\sqrt2\le t<\sqrt3$ each unit square in an $m\times m$ grid
contributes both diagonals to the count $E_t$ of unordered pairs at
distance at most $t$. No other non-unit pairs qualify.
Together with the horizontal and vertical edges this gives
$E_t=2m(m-1)+2(m-1)^2$. Thus $2E_t/m^2=8-12/m+4/m^2>6=f(t)$ for
every $m\ge6$. These sizes exceed any proposed cutoff. Some point has
at least the average number of neighbors, and all its incident pairs
contribute to the total. The strict excess rules out the proposed bound
regardless of its equality qualification.

For the last question, every grid point has at least two unit neighbors
when $m\ge2$. All three counts therefore exceed one for every
$0<\epsilon\le\sqrt3-1$ with the printed closed cutoff. For a strict
cutoff the same argument works for $0<\epsilon<\sqrt3-1$.

[[problems/distance_problems/E0662/claims/2026_04_23_chojecki|Chojecki's note]]
also gives separate counterexamples for the total and pointwise counts.
A triangular-lattice rhombus has $3m^2-4m+1$ unit pairs among $m^2$
points. A regular heptagon of side one with its center gives seven
neighbors at the center for $1/(2\sin(\pi/7))<t<\sqrt3$. Adding distant
points preserves this violation.

The intended last bound remains unclear. Chojecki points out that the
shell list $1,\sqrt3,3,5$ in the erdosproblems.com commentary
omits $2$ and $\sqrt7$. Snyder reports reconstructing 943 consecutive
characters of [Er97e], p. 532, from National Diet Library snippets
(NDL PID 10996926). His reconstruction includes the same comparison,
equality qualification, last question and stronger shell conjecture.
The complete printed page has not been checked here.

OpenAI's release of 6 October 2026 claims universal optimality of the
triangular lattice, with a Lean formalization: at fixed density it minimizes
the energy of every completely monotone function of the squared distance, as
its preprint
[Universal optimality of the triangular lattice](https://github.com/openai/math/blob/adc7f1241/preprints/Universal-optimality-of-the-triangular-lattice-September-23-2026/paper.pdf)
states; the library's
[[../library/discrete_geometry/openai_2026_universal_optimality_triangular_lattice/_index|intake card]]
records the manuscript. That theorem does not bear on this problem: a
threshold count of distances is a step function of the distance, not a
completely monotone potential, and the problem fixes a minimum separation
rather than a density, so the oblique-lattice counterexample below is
consistent with it. The release is recorded here for that reason and not as
progress.

## Known Results

Two mathematically different variants occur in the literature and the
discussion; the discussion also suggests a densest-packing variant, which
Fejes Tóth's theorem on the hexagonal packing answers yes. The two variants
are stated separately below.

1. **Threshold counts.** For a finite planar set $X$ with minimum separation
   at least $1$, let $E_t(X)$ count unordered pairs at distance at most $t$.
   A possible comparison with the triangular-lattice neighbor count uses
   the average degree $2E_t(X)/|X|$. The April 2026 note
   [Reconstructing a corrupted Erdős problem on small distances](https://www.ulam.ai/research/erdos662.pdf) defines

   $$
   M(t)=\limsup_{n\to\infty}\sup_{\substack{|X|=n\\
   \min_{x\ne y\in X}|x-y|\geq1}}\frac{2E_t(X)}{n}.
   $$

   The grid argument proves $M(t)\ge8$ for $\sqrt2\le t<\sqrt3$.
   The note also claims $M(t)=6$ for $1\le t<\sqrt2$. This equality
   concerns the proposed repair $M(t)=f(t)$ and relies on the upper
   bound discussed below.

2. **Smallest distinct distances.** Let $d_1<d_2<\cdots$ be the distinct
   distances of an $n$-point set, and let $m_i$ count unordered pairs at
   distance $d_i$, assuming at least two distance values occur.
   [[../library/distance_problems/vesztergombi_1987_bounds_number_small_distances_finite_planar_set/theorem_p100|Vesztergombi's Theorem on p. 100]] proves
   $m_1+m_2\leq6n$. This counts the first two occurring distance values,
   regardless of their numerical size. It does not count every pair below
   a fixed threshold. The same paper's
   [[../library/distance_problems/vesztergombi_1987_bounds_number_small_distances_finite_planar_set/theorem_p99|Theorem on p. 99]]
   gives $m_2\leq5n$, and its
   [[../library/distance_problems/vesztergombi_1987_bounds_number_small_distances_finite_planar_set/construction_pp99_100|hexagonal construction]]
   gives $m_2=(24/7)n+o(n)$ along finite patches. Brass (*The maximum number
   of second smallest distances in finite planar sets*, Discrete Comput.
   Geom. 7 (1992), 371--379) proved an upper bound for $m_2$ whose constant
   $24/7$ is best possible, which the threshold note states as
   $m_2<24n/7$; so the hexagonal construction is asymptotically extremal.
   Complete local proof compilations are supplied on those result pages, with
   explicitly labeled source-local repairs. Those bounded proof scopes and
   this multiplicity application have been independently checked against the
   published source; the result pages record **Verified at the stated
   scope**, and the
   [[../library/distance_problems/vesztergombi_1987_bounds_number_small_distances_finite_planar_set/evidence/verify/final_review|final
   review]] filed with the source retains the report. They do not bear on the
   Statement's fixed-threshold count or certify any fixed-threshold variant.
   [Csizmadia's publisher abstract](https://www.sciencedirect.com/science/article/pii/S0012365X98001162)
   reports refinements depending on the ratio of the two smallest distances.
   Only its abstract is cited; its theorems and proofs are not compiled.

The proof of Lemma 3 on p. 3 of Chojecki's note assumes without
justification that the projections of $B$ and $D$ onto the line $AC$
lie on the segment $AC$. The gap affects the proposed upper bound
$M(t)\le6$ for $1\le t<\sqrt2$. The three counterexamples use only
display (1), Proposition 1 and the square-grid calculation in Theorem 2(c).

The [public discussion](https://www.erdosproblems.com/forum/thread/662)
records Przemek Chojecki's announcement of 23 April 2026. He credits
GPT-5.4 Pro with a literature search. Nat Sothanaphan's reply
reports that an automated check raised a mathematical issue and objections to
its historical presentation. These comments do not establish acceptance of
either repair.

In his
[[problems/distance_problems/E0662/claims/2026_07_15_snyder|submission of 15 July 2026]],
Snyder reports a $365\times365$ oblique-lattice patch $X$ with
$2E_6(X)>126|X|$. The proof in the Lean port uses separated copies
of this patch. Snyder further claims a counterexample at squared radius
$300$ to the stronger conjecture comparing distances strictly below
the $n$th lattice distance $t_n$ with $f(t_n)$, and a positive answer
to a repaired last question asking for fewer than $12$ neighbors below
$\sqrt3-\epsilon$. Neither variant follows from the registered statement.
Snyder's answer to the repaired last question remains unverified here.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/discrete_geometry/openai_2026_atomic_certificate_triangular_lattice_universal_optimality/_index|openai_2026_atomic_certificate_triangular_lattice_universal_optimality]]
- [[../library/discrete_geometry/openai_2026_atomic_certificate_triangular_lattice_universal_optimality/theorem_1_1|openai_2026_atomic_certificate_triangular_lattice_universal_optimality / theorem_1_1]]
- [[../library/discrete_geometry/openai_2026_atomic_certificate_triangular_lattice_universal_optimality/theorem_1_2|openai_2026_atomic_certificate_triangular_lattice_universal_optimality / theorem_1_2]]
- [[../library/discrete_geometry/openai_2026_sharp_fourier_certificate_planar_circle_packing/_index|openai_2026_sharp_fourier_certificate_planar_circle_packing]]
- [[../library/discrete_geometry/openai_2026_sharp_fourier_certificate_planar_circle_packing/corollary_5_2|openai_2026_sharp_fourier_certificate_planar_circle_packing / corollary_5_2]]
- [[../library/discrete_geometry/openai_2026_sharp_fourier_certificate_planar_circle_packing/theorem_1_1|openai_2026_sharp_fourier_certificate_planar_circle_packing / theorem_1_1]]
- [[../library/discrete_geometry/openai_2026_triangular_minimality_planar_coulomb_renormalized_energy/_index|openai_2026_triangular_minimality_planar_coulomb_renormalized_energy]]
- [[../library/discrete_geometry/openai_2026_triangular_minimality_planar_coulomb_renormalized_energy/theorem_1_1|openai_2026_triangular_minimality_planar_coulomb_renormalized_energy / theorem_1_1]]
- [[../library/discrete_geometry/openai_2026_universal_optimality_triangular_lattice/_index|openai_2026_universal_optimality_triangular_lattice]]
- [[../library/discrete_geometry/openai_2026_universal_optimality_triangular_lattice/theorem_1_1|openai_2026_universal_optimality_triangular_lattice / theorem_1_1]]
- [[../library/distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/_index|snyder_2026_erdos_662_corrected_global_threshold_conjecture]]
- [[../library/distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture|snyder_2026_erdos_662_corrected_global_threshold_conjecture / not_global_threshold_conjecture]]
- [[../library/distance_problems/vesztergombi_1987_bounds_number_small_distances_finite_planar_set/_index|vesztergombi_1987_bounds_number_small_distances_finite_planar_set]]
- [[../library/distance_problems/vesztergombi_1987_bounds_number_small_distances_finite_planar_set/construction_pp99_100|vesztergombi_1987_bounds_number_small_distances_finite_planar_set / construction_pp99_100]]
- [[../library/distance_problems/vesztergombi_1987_bounds_number_small_distances_finite_planar_set/theorem_p100|vesztergombi_1987_bounds_number_small_distances_finite_planar_set / theorem_p100]]
- [[../library/distance_problems/vesztergombi_1987_bounds_number_small_distances_finite_planar_set/theorem_p99|vesztergombi_1987_bounds_number_small_distances_finite_planar_set / theorem_p99]]

<!-- END problem library links -->
