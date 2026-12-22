---
name: additive_combinatorics/davis_2026_solved_conjectures
title: Solved conjectures in combinatorics and number theory
desc: |
  OpenAI Codex and Cinna Davis collect unrefereed proofs, counterexamples
  and partial results, including a common construction for two Erdős–Freud
  sumset problems and colorings for two questions on arithmetic progressions.
license: MIT
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T05:33:55Z
---

# Solved conjectures in combinatorics and number theory

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_1032_degree_bound|erdos_1032_degree_bound]]: In an edge-critical four-chromatic graph on $n$ vertices, the
minimum degree times $\log n$ is at most $112n$.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_1033|erdos_1033]]: Davis's project claims the optimal leading constant for triangle degree
sums, with an additive error bounded by 300 for all large orders.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_1035|erdos_1035]]: Davis claims that one positive missing fraction suffices to force a
spanning hypercube in every dimension.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_counting_consequences|erdos_1186_counting_consequences]]: OpenAI Codex claims an upper bound for the monochromatic progression
density from a periodic coloring of prime period.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_fixed_length|erdos_1186_fixed_length]]: OpenAI Codex claims that the minimum count of monochromatic progressions
divided by the square of the interval length converges for each fixed
progression length.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_132|erdos_132]]: Davis claims that every sufficiently large set of $n$ planar points
determines at least $c n^{1/32768}$ distinct distances each occurring
between one and $n$ times.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_176|erdos_176]]: OpenAI Codex claims that for every fixed $0<\varepsilon<1$
the least length forcing discrepancy $\varepsilon k$ on a $k$-term
progression grows faster than any exponential in $k$.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_611_linear_transversals|erdos_611_linear_transversals]]: Cinna Davis claims that for any fixed fraction below one, all maximal
independent sets can have at least that fraction of the vertices and yet
require a linear number of vertices to meet them all.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_611_threshold|erdos_611_threshold]]: Davis claims that forcing a clique transversal smaller than $(1-c)n$ takes
a linear lower bound on maximal clique size for each fixed $0<c<1$.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_654_one_third|erdos_654_one_third]]: Codex proves that if no four points of a sufficiently large planar set
lie on a circle, the mean number of distinct positive distances from a
point exceeds one third of the size of the set by a fixed proportion.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_66|erdos_66]]: Davis claims that the ordered two-sum count can approach $c\log n$
with vanishing relative error from either prescribed side for every $c>0$.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_75|erdos_75]]: The existence of a graph of order and chromatic number
$\aleph_1$ with a uniform positive independence fraction on finite sets
is independent of ZFC if ZFC is consistent.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_75_continuum_tree|erdos_75_continuum_tree]]: Davis's tree graph has order the continuum, chromatic number $\aleph_1$
and independence number at least $(n+1)/3$ on every nonempty set of
$n$ vertices.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_811|erdos_811]]: OpenAI Codex and Cinna Davis claim that color degree at least 104 forces
two disjoint triangles using six colors in a balanced six-coloring.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_819|erdos_819]]: Cinna Davis proves that a set of exactly $\lfloor\sqrt N\rfloor$ elements
of $[1,N]$ can realize $(1/2+o(1))N$ distinct sums in the same interval.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_819_realization|erdos_819_realization]]: Every fixed probability vector gives a family of quasi-Sidon sets
at all large interval lengths. The size coefficient depends on the
peak of the discrete convolution.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_840|erdos_840]]: Davis proves the optimal quasi-Sidon coefficient is $\sqrt{2/C}$, where
$C$ is the infimum of the convolution peaks of probability densities on
the unit interval.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_917|erdos_917]]: Davis claims an edge lower bound of $(k-5)n^2/(2(k-4))-O_k(n^{3/2})$
for every fixed $k\ge7$, refuting the prediction at nine colors.

[[additive_combinatorics/davis_2026_solved_conjectures/erdos_949|erdos_949]]: Claims that in every rational vector space of regular uncountable
cardinality, each sum-free set misses both a set of full cardinality
and its sumset, including doubles.

[[additive_combinatorics/davis_2026_solved_conjectures/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1032.

***

OpenAI Codex and Cinna Davis, *Solved conjectures in combinatorics and
number theory* (2026),
[1337isnot1337/solved-conjectures](https://github.com/1337isnot1337/solved-conjectures)
and its [online edition](https://itsdavis.com/solved-conjectures/).
The collection's `CITATION.cff` and README give this credit and refer
readers to the individual notes for their authors. The version read here
is commit `d1f6b6026bf600cc730547dfcf244f7b195c28ce` of 19 December 2026.
The result pages identify the versions of the individual arguments.

**Sumsets.** In the
[11 December version](https://github.com/1337isnot1337/solved-conjectures/tree/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/sharp)
of the [Erdős–Freud note](https://itsdavis.com/solved-conjectures/results/erdos-819-quasi-sidon/sharp/),
Cinna Davis proves the
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_840|sharp coefficient]]
for [[../wiki/problems/additive_bases/E0840/_index|Problem 840]].
For every growing quasi-Sidon family in $[1,N]$ the upper limit of
$|A_N|/\sqrt N$ is at most $\sqrt{2/C}$. Here $C$ is the infimum of
$\|\rho*\rho\|_\infty$ over probability densities on $[0,1]$ extended
by zero. The [[additive_combinatorics/davis_2026_solved_conjectures/erdos_819_realization|construction for finite probability vectors]]
gives a family attaining this coefficient as a limit through all
large lengths. The one-cell case on $[1,\lfloor N/2\rfloor]$ gives
the [[additive_combinatorics/davis_2026_solved_conjectures/erdos_819|leading term]] $N/2$
for the maximum number of distinct sums at most $N$ in
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]].
The note on [[../wiki/problems/additive_bases/E0066/_index|Problem 66]]
claims that for any $c>0$ one can choose a set $A$ of positive integers
so that the number of ordered pairs in $A^2$ with sum $n$ is asymptotic
to $c\log n$.

**Progressions.** The note on
[[../wiki/problems/discrepancy/E0176/_index|Problem 176]]
credits OpenAI Codex with a coloring construction for fixed proportional
discrepancy. The
[progression density supplement](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/progressions/)
adapts the construction to the circle and samples at points of prime
denominator. It claims an upper bound on the minimum density of
monochromatic $k$-term progressions for large $k$ in
[[../wiki/problems/additive_combinatorics/E1186/_index|Problem 1186]].
Its separate claim that the density has a limit for each fixed length rests
on the collection's theorem on color patterns in linear systems.

**Graphs.** The note on
[[../wiki/problems/graph_coloring/E0075/_index|Problem 75]]
proves that the question about independent sets of linear size is
independent of ZFC if ZFC is consistent. Davis's note on
[[../wiki/problems/extremal_graph_theory/E0611/_index|Problem 611]]
addresses both questions on transversals of maximal cliques. The
collection credits OpenAI Codex with the computer-assisted estimate of
the degree sum on a triangle in
[[../wiki/problems/extremal_graph_theory/E1033/_index|Problem 1033]].
The computer-assisted argument by OpenAI Codex and Cinna Davis for
[[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]
concerns two disjoint rainbow triangles using six different colors.

For [[../wiki/problems/graph_coloring/E1032/_index|Problem 1032]],
the collection credits Ethan Yang for the upper estimate and gives
a direct Lean proof of the
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_1032_degree_bound|minimum degree bound]]
$\delta(G)\log n\le112n$ for edge-critical four-chromatic graphs.
Thus $\delta(G)/n$ tends uniformly to zero as $n$ grows.

**Formalization.** The README's Lean labels describe the collection's
own Lean package. The note on
[[../wiki/problems/distance_problems/E0132/_index|Problem 132]]
gives a written argument for a power lower bound on the number of rare
distances. For the one-third bound on pinned distances in
[[../wiki/problems/distance_problems/E0654/_index|Problem 654]],
the collection includes the Lean theorem
`ErdosPinnedDistances.erdos_654_one_third`, allowing collinearities.
The spanning hypercube note on
[[../wiki/problems/extremal_graph_theory/E1035/_index|Problem 1035]]
points to an external Lean proof of the same statement by a different
argument.

**License.** The repository's `LICENSE`, read on 20 December 2026, gives the
MIT license and reads “Copyright (c) 2026 Repository contributors”.
The
[[../wiki/problems/distance_problems/E0654/evidence/verify/one_third/_index|review record for Problem 654]]
holds the mathematical text of the 2 December proof with its license.
The [[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/_index|joint record for Problems 819 and 840]]
holds the mathematical text of all four files of the 11 December
argument with the MIT license. Its index identifies the omitted
editorial paragraph and the adjustment to a historical link.
The
[[../wiki/problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/_index|review record for Problem 75]]
holds the four excerpts from 12 December and their MIT license.

**Lean source for Problem 1032.** The
[[additive_combinatorics/davis_2026_solved_conjectures/evidence/_index|source selection]]
comes from the
[21 December 2026 revision](https://github.com/1337isnot1337/solved-conjectures/tree/4ecd83cc043b250f9fadf2b9595f438f31a23926).
The [archive](evidence/assets/erdos_1032_formalization.tar.gz) contains
the thirteen upper bound modules, three imports from the development
for Problem 917, the three project files and the MIT license read on
22 December 2026. See the [replay script](evidence/util/replay.sh).
Yang's manuscript and standalone Lean file are separate sources.

**Read status.** Proof verified for the written
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_654_one_third|one-third theorem]]
by the
[[../wiki/problems/distance_problems/E0654/evidence/verify/one_third/grade|graded review]]
of 22 December 2026. Proof verified for the
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_75|relative independence theorem]]
and its
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_75_continuum_tree|tree construction]]
by the
[[../wiki/problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/grade|graded review of Problem 75]]
that day, excluding the Proper Forcing Axiom consequence. A separate
[[../wiki/problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/grade|graded review]]
on the same date verified Davis's written construction and both
sumset applications, including the upper bound for Problem 840.
These written reviews cover no Lean development.

Proof verified for `Erdos1032.degree_bound` by the
[[additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/replay_receipt|kernel replay]]
and the
[[additive_combinatorics/davis_2026_solved_conjectures/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. This verification covers only the upper bound.
The negative answer follows by a separate mathematical argument.
The other claims were checked against the notes and their summaries
on 20 December 2026. The result pages give the depth of reading for
each claim.
