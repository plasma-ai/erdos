---
name: problems/primes/E1212
title: Problem 1212
desc: |
  Li proves that for almost every $\alpha\in(4/3,5/3)$ there is a
  simple path to infinity with $x/y\to\alpha$ through coprime pairs
  with both coordinates above one and at least one composite.
tags:
- Number theory
- Primes
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:33:45Z
---

# Problem 1212

[[problems/primes/_index|..]]

[[problems/primes/E1212/claims/_index|claims/]]: The 1 claim page of Problem 1212, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $G$ be the graph with vertex set those pairs $(x,y)\in
\mathbb{N}^2$ with $\mathrm{gcd}(x,y)=1$, in which we join two vertices if the
differ in only one coordinate, and there by $\pm 1$.

Is there a path going to infinity on $G$, say $P$, such that for all $(x,y)\in
P$ both $\min(x,y)>1$ and at least one of $x$ or $y$ is composite?

**Formulation.** The words "the differ" mean "they differ".
Each step changes exactly one coordinate by one in absolute value.
Erdős [Er80, p. 114] first asked only that the path avoid the
points with a coordinate equal to one. He reports Stewart's answer
to that question. For sufficiently large $k$, the route in the
problem commentary joins $(p_k,p_{k+1})$ to $(p_{k+1},p_{k+2})$
through $(p_k,p_{k+2})$, where $p_k$ is the $k$th prime. The bound
$p_{k+2}<2p_k$ ensures visibility along the first leg. The second
leg lies to the left of $x=p_{k+2}$. It visits pairs of primes, which
Erdős then proposed excluding. With both coordinates greater than
one this exclusion requires at least one composite coordinate.

**Status.** Yes. [[problems/primes/E1212/claims/2026_09_06_li|Alex Chengyu Li]]
proves that for Lebesgue-almost every $\alpha\in(4/3,5/3)$ there is
an infinite simple path of the required kind with
$x_t/y_t\to\alpha$ [Li26, Theorem 1.1]. The interval has positive
measure, so such a path exists. Its vertices are distinct, so it
eventually leaves every bounded region. The theorem leaves open
the additional questions in [Er80] about increasing the distance
from the origin at every step and bounding the number of steps
between turns.

**Source.** [erdosproblems.com/1212](https://www.erdosproblems.com/1212),
accessed 2026-09-04. The page last edited 8 April 2026 labeled the
problem OPEN. The discussion thread was read on 7 October 2026.
Cite as T. F. Bloom, Erdős Problem #1212,
https://www.erdosproblems.com/1212.

**References.**

- [Er80] P. Erdős,
  [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|A survey of problems in combinatorial number theory]].
  Ann. Discrete Math. 6 (1980), 89–115, p. 114.
- [HeSt71] F. Herzog and B. M. Stewart,
  [[../library/primes/herzog_1971_patterns_visible_nonvisible_lattice_points/_index|Patterns of visible and nonvisible lattice points]].
  Amer. Math. Monthly 78 (1971), 487–496.
- [Li26] Alex Chengyu Li,
  [[../library/primes/li_2026_infinite_paths_composite_restricted_visible_lattice/_index|Infinite paths in the composite-restricted visible lattice]].
  Manuscript dated 6 September 2026, Theorem 1.1, p. 1.

**Formalization.** The statement is in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1212.lean).
Li reports a Lean 4 formalization. The solution here rests on his
written proof.

## Current assessment

Call a site safe if it meets all three conditions on the coordinates.
Li's [[../library/primes/li_2026_infinite_paths_composite_restricted_visible_lattice/theorem_1_1|Theorem 1.1]]
uses a planar crossing argument. If no safe path crosses a rectangle
from left to right, a path of unsafe sites crosses it from top to
bottom, with diagonal steps allowed on this latter path only.

For large $N$, consider such a vertical obstruction spanning at least
$N^{9/10}$ rows in $[N/2,4N]^2$. Li finds a short stretch meeting
many rows indexed by pairwise coprime composite numbers with only
large prime factors. Each such row forces a different prime to divide
both coordinates at a site of the crossing. Interpolation then gives
a nonzero integer polynomial of controlled degree and coefficient size
vanishing at a site of the crossing
([[../library/primes/li_2026_infinite_paths_composite_restricted_visible_lattice/proposition_5_2|Proposition 5.2]]).
The argument uses the prime number theorem, Mertens' product theorem
and a uniform bound for gaps between integers coprime to the product
of any given set of primes.

Li excludes a set of directions of measure zero by counting all
possible leading forms of these polynomials at each scale. In the
remaining directions, at all sufficiently large dyadic scales $N$,
rectangles in a narrowing region about $x=\alpha y$ admit safe
horizontal crossings if they have at least $N^{9/10}$ rows, and
safe vertical crossings if they have at least that many columns.
Overlapping safe crossings give a connected unbounded subgraph.
A simple ray in it has the required limit along its entire length.

Since $\alpha>1$, a tail of the ray lies in $x>y$. Transposition
gives a ray in $x<y$, and no step can cross the excluded diagonal.
Even after finitely many vertices are removed, each side contains
an infinite component
([[../library/primes/li_2026_infinite_paths_composite_restricted_visible_lattice/corollary_7_1|Corollary 7.1]]).

## Related results

Herzog and Stewart [HeSt71] study finite patterns of visible and
nonvisible points. Their
[[../library/primes/herzog_1971_patterns_visible_nonvisible_lattice_points/corollary_2|Corollary 2]]
concerns isolation in the unrestricted lattice. The composite
condition also permits isolated vertices. For instance $(3,4)$
is isolated. Its neighbors $(2,4)$, $(4,4)$ and $(3,3)$ in the
square lattice each have a common prime divisor, while $(3,5)$
has two prime coordinates.

Zijian Zeng's preprint
[Finite-prime obstructions for Erdős Problem 1212](https://doi.org/10.5281/zenodo.22293614)
of 4 September 2026 states a necessary condition. For each fixed $B$
a qualifying path must meet, at bounded gaps in the path index, sites
where neither coordinate has a prime factor below $B$. The preprint
also states that such sites occur arbitrarily far from the diagonal.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1980_survey_problems_combinatorial_number_theory/_index|erdos_1980_survey_problems_combinatorial_number_theory]]
- [[../library/primes/florez_2019_distribution_generalized_greatest_common_divisor_visibility/_index|florez_2019_distribution_generalized_greatest_common_divisor_visibility]]
- [[../library/primes/florez_2019_distribution_generalized_greatest_common_divisor_visibility/corollary_5|florez_2019_distribution_generalized_greatest_common_divisor_visibility / corollary_5]]
- [[../library/primes/florez_2019_distribution_generalized_greatest_common_divisor_visibility/theorem_6|florez_2019_distribution_generalized_greatest_common_divisor_visibility / theorem_6]]
- [[../library/primes/florez_2019_distribution_generalized_greatest_common_divisor_visibility/theorem_8|florez_2019_distribution_generalized_greatest_common_divisor_visibility / theorem_8]]
- [[../library/primes/fourn_2025_percolative_properties_random_coprime_colouring/_index|fourn_2025_percolative_properties_random_coprime_colouring]]
- [[../library/primes/herzog_1971_patterns_visible_nonvisible_lattice_points/_index|herzog_1971_patterns_visible_nonvisible_lattice_points]]
- [[../library/primes/herzog_1971_patterns_visible_nonvisible_lattice_points/corollary_2|herzog_1971_patterns_visible_nonvisible_lattice_points / corollary_2]]
- [[../library/primes/herzog_1971_patterns_visible_nonvisible_lattice_points/theorem_1|herzog_1971_patterns_visible_nonvisible_lattice_points / theorem_1]]
- [[../library/primes/li_2026_infinite_paths_composite_restricted_visible_lattice/_index|li_2026_infinite_paths_composite_restricted_visible_lattice]]
- [[../library/primes/li_2026_infinite_paths_composite_restricted_visible_lattice/corollary_7_1|li_2026_infinite_paths_composite_restricted_visible_lattice / corollary_7_1]]
- [[../library/primes/li_2026_infinite_paths_composite_restricted_visible_lattice/proposition_5_2|li_2026_infinite_paths_composite_restricted_visible_lattice / proposition_5_2]]
- [[../library/primes/li_2026_infinite_paths_composite_restricted_visible_lattice/theorem_1_1|li_2026_infinite_paths_composite_restricted_visible_lattice / theorem_1_1]]
- [[../library/primes/martineau_2022_coprime_percolation_visibility_graphon_local_limit/_index|martineau_2022_coprime_percolation_visibility_graphon_local_limit]]
- [[../library/primes/martineau_2022_coprime_percolation_visibility_graphon_local_limit/proposition_2_3|martineau_2022_coprime_percolation_visibility_graphon_local_limit / proposition_2_3]]
- [[../library/primes/martineau_2022_coprime_percolation_visibility_graphon_local_limit/remark_p13|martineau_2022_coprime_percolation_visibility_graphon_local_limit / remark_p13]]
- [[../library/primes/martineau_2022_coprime_percolation_visibility_graphon_local_limit/theorem_1_1|martineau_2022_coprime_percolation_visibility_graphon_local_limit / theorem_1_1]]
- [[../library/primes/martineau_2022_coprime_percolation_visibility_graphon_local_limit/theorem_2_1|martineau_2022_coprime_percolation_visibility_graphon_local_limit / theorem_2_1]]
- [[../library/primes/vardi_1998_prime_percolation/_index|vardi_1998_prime_percolation]]
- [[../library/primes/vardi_1998_prime_percolation/question_p277|vardi_1998_prime_percolation / question_p277]]
- [[../library/primes/vardi_1999_deterministic_percolation/_index|vardi_1999_deterministic_percolation]]
- [[../library/primes/vardi_1999_deterministic_percolation/lemma_7_1|vardi_1999_deterministic_percolation / lemma_7_1]]
- [[../library/primes/vardi_1999_deterministic_percolation/proposition_3_1|vardi_1999_deterministic_percolation / proposition_3_1]]
- [[../library/primes/vardi_1999_deterministic_percolation/theorem_3_2|vardi_1999_deterministic_percolation / theorem_3_2]]
- [[../library/primes/vardi_1999_deterministic_percolation/theorem_3_3|vardi_1999_deterministic_percolation / theorem_3_3]]
- [[../library/primes/vardi_1999_deterministic_percolation/theorem_3_4|vardi_1999_deterministic_percolation / theorem_3_4]]

<!-- END problem library links -->
