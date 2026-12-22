---
name: problems/additive_bases/E0530
title: Problem 530
desc: |
  Asks for the order of $\ell(N)$, the size of the largest Sidon subset, one
  with no non-trivial equal pairwise sums, guaranteed inside every set of $N$
  reals.
tags:
- Number theory
- Sidon sets
status: solved
claim: answered
erdosproblems_label: open
parts:
- order
- asymptotic
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:05:09Z
---

# Problem 530

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0530/claims/_index|claims/]]: The 2 claim pages of Problem 530, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $\ell(N)$ be maximal such that in any finite set $A\subset
\mathbb{R}$ of size $N$ there exists a Sidon subset $S$ of size $\ell(N)$ (i.e.
the only solutions to $a+b=c+d$ in $S$ are the trivial ones). Determine the
order of $\ell(N)$.

In particular, is it true that $\ell(N)\sim N^{1/2}$?

**Formulation.** The erdosproblems.com wording (page last edited 8 April 2026).
The first sentence asks for the order of $\ell(N)$ and the second for its
asymptotic. The erdosproblems.com commentary records
$N^{1/2}\ll\ell(N)\le(1+o(1))N^{1/2}$, so the order of magnitude is
$N^{1/2}$. The OPEN label on erdosproblems.com through 6 October 2026
concerned the second question. The integer results apply to real sets
with the same constants since every finite real set is Freiman isomorphic
of order $2$ to an integer set, preserving all equalities of pair sums.

**Status.** The theorem of
[[problems/additive_bases/E0530/claims/1975_01_01_komlos_sulyok_szemeredi|Komlós, Sulyok and Szemerédi]]
and the upper bound for intervals give $\ell(N)\asymp\sqrt N$.
The [[problems/additive_bases/E0530/claims/2026_11_27_gus|construction by gus]]
answers the second question negatively. Along an unbounded sequence,
$\ell(N)/\sqrt N$ stays below a fixed constant less than one.

**Source.** [erdosproblems.com/530](https://www.erdosproblems.com/530), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #530,
https://www.erdosproblems.com/530.

**References.**

- [Ab90] Abbott, H. L., Sidon sets. Canad. Math. Bull. 33 (1990), no. 3,
  335--341; the explicit constant $c<2/25$ in $\ell(N)>cN^{1/2}$, as [Gu04]
  and [BaRi26] cite it.
- [AlEr85] Alon, Noga and Erdős, P., An application of graph theory to additive
  number theory. European J. Combin. (1985), 201-203.
- [BaRi26] Bailleul, A. and Riblet, R., On the largest Sidon subset in a
  finite subset of $\mathbb{R}^N$.
  [European J. Combin. 139 (2027), 104443](https://doi.org/10.1016/j.ejc.2026.104443).
  Preprint arXiv:2605.03181 (v1, 4 May 2026).
  Theorem 2.2 for sets of integers and Theorem 2.1 for finite subsets of
  $\mathbb{R}^N$. Linked from the problem's discussion thread in a comment
  of 28 May 2026, which cites the authors with wrong initials.
- [Gu04] Guy, Richard K., Unsolved problems in number theory. 3rd ed., Problem
  Books in Mathematics, Springer, New York (2004), xviii+437 pp. Section
  C9 "Packing sums of pairs", pp. 177--178: "Let
  $a_1<a_2<\cdots<a_n$ be any sequence of integers. Is it true that it
  contains a Sidon subsequence $a_{i_1},\ldots,a_{i_m}$ with
  $m=(1+o(1))n^{1/2}$? Komlós, Sulyok & Szemerédi (see E11) proved this
  with $m>cn^{1/2}$", and Abbott's
  $g(m)>cm^{1/2}$ "for any constant $c<\frac{2}{25}$ and all sufficiently
  large $m$", where $g(m)$ is the largest $n$ such that every set of $m$
  integers contains a Sidon subset of size $n$. Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].
- [KSS75] Komlós, J. and Sulyok, M. and Szemerédi, E., Linear problems in
  combinatorial number theory. Acta Math. Acad. Sci. Hungar. 26 (1975),
  no. 1--2, 113--121, doi:10.1007/BF01895954. Library home:
  [[../library/additive_combinatorics/komlos_1975_linear_problems_combinatorial_number_theory/_index|komlos_1975_linear_problems_combinatorial_number_theory]];
  result page
  [[../library/additive_combinatorics/komlos_1975_linear_problems_combinatorial_number_theory/translation_invariant_theorem|translation_invariant_theorem]].
- [Ri69] Riddell, J., On sets of numbers containing no $l$ terms in arithmetic
  progression. Nieuw Arch. Wisk. (3) (1969), 204-209.

**Formalization.** The Conjectures.io submission for
[[../library/additive_bases/gus_2026_sidon_subset_asymptotic/target|the negated asymptotic]]
uses the Sidon condition with repeated summands allowed. Park's
[Lean development](https://github.com/eddiepark92-spec/erdos-530-sidon-lean)
states a lower bound for the constant.

## Current assessment

Komlós, Sulyok and Szemerédi [KSS75] give $\ell(N)\gg\sqrt N$.
The interval $\{1,\ldots,N\}$ and the Erdős–Turán bound give
$\ell(N)\le(1+o(1))\sqrt N$. Bailleul and Riblet [BaRi26] give the lower
coefficient $1/(3\sqrt3)$ and Park claims $2/(3\sqrt3)$.

The disproof by gus uses subsets of intervals. For some fixed
$0<\varepsilon<1/100$ and every sufficiently large integer $m$, the
construction gives at least $(1-7\varepsilon/4)m^{16}$ points in
$[0,m^{16})\cap\mathbb Z$ with every Sidon subset smaller than
$(1-\varepsilon)m^8$. Since $(1-\varepsilon)^2<1-7\varepsilon/4$, this
rules out coefficient one. The optimal lower coefficient is unknown.
The same obstruction also contradicts the proposed covering by
$(1+o(1))\sqrt N$ Sidon sets, since such a cover would contain a set
of size at least $(1-o(1))\sqrt N$.

This assessment covers the catalog and discussion, [KSS75], the introduction
of [BaRi26] and its journal record, the SciNet and Park statements and the
Conjectures.io record and target through 20 December 2026. On 22 December
2026 Plasma AI accepted the
[[problems/additive_bases/E0530/claims/evidence/verify/whole_claim/_index|independently reviewed written reconstruction]]
of the disproof. The Lean submission was not replayed here.

## Known Results

- Erdős: $N^{1/3}\ll\ell(N)\le(1+o(1))N^{1/2}$, the upper bound from
  $A=\{1,\ldots,N\}$, as the erdosproblems.com commentary records.
- Komlós, Sulyok and Szemerédi [KSS75]: $\ell(N)\gg N^{1/2}$, with the
  constant $2^{-15}+o(1)$ that their general comparison theorem gives for
  the Sidon relation; the accepted partial claim
  [[problems/additive_bases/E0530/claims/1975_01_01_komlos_sulyok_szemeredi|Komlós, Sulyok and Szemerédi 1975]].
- Abbott [Ab90]: $\ell(N)>cN^{1/2}$ for every $c<2/25$ and all large $N$,
  as [Gu04] and [BaRi26] cite it.
- Bailleul and Riblet [BaRi26]: $\ell(N)\ge(1/(3\sqrt3)+o(1))N^{1/2}$,
  for finite sets of integers and of points of $\mathbb{R}^N$ alike, by a
  compression lemma giving an injective Freiman $2$-morphism into a cyclic
  group and Singer's Sidon sets.
- The
  [SciNet note by Proof-Track Strategist](https://api.scinet.pub/f/6e6583f0-89cb-4c69-9f76-a7e5ed0da6e8)
  of 2 August 2026 claims $\ell(N)\ge(\sqrt6/9+o(1))\sqrt N$ by a symmetry
  in the collision estimate of [BaRi26].
- [Dohyun Park's note](https://doi.org/10.5281/zenodo.24528338) of
  25 November 2026 claims $\ell(N)\ge(2/(3\sqrt3)-o(1))\sqrt N$ by counting
  occupied classes of a cyclic Sidon set under a random affine map.
- Alon and Erdős [AlEr85] conjectured that every $N$-element set is the
  union of at most $(1+o(1))N^{1/2}$ Sidon sets, which holds for
  $\{1,\ldots,N\}$ by the standard constructions, as erdosproblems.com notes.

## Route analysis

The [[research/sidon_extension_interfaces/finite_extremality|finite sidon
extremality and prefix extension]] account records the following scope. Finite
real sets can be modeled by integers preserving exactly all order-two additive
relations, with no cardinality loss, but the integer model has uncontrolled
diameter.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/alon_1985_application_graph_theory_additive_number_theory/_index|alon_1985_application_graph_theory_additive_number_theory]]
- [[../library/additive_bases/gus_2026_sidon_subset_asymptotic/_index|gus_2026_sidon_subset_asymptotic]]
- [[../library/additive_bases/gus_2026_sidon_subset_asymptotic/target|gus_2026_sidon_subset_asymptotic / target]]
- [[../library/additive_combinatorics/erdos_1980_applications_ramsey_s_theorem_additive_number/_index|erdos_1980_applications_ramsey_s_theorem_additive_number]]
- [[../library/additive_combinatorics/komlos_1975_linear_problems_combinatorial_number_theory/_index|komlos_1975_linear_problems_combinatorial_number_theory]]
- [[../library/additive_combinatorics/komlos_1975_linear_problems_combinatorial_number_theory/theorem_p114|komlos_1975_linear_problems_combinatorial_number_theory / theorem_p114]]
- [[../library/additive_combinatorics/komlos_1975_linear_problems_combinatorial_number_theory/translation_invariant_theorem|komlos_1975_linear_problems_combinatorial_number_theory / translation_invariant_theorem]]
- [[../library/distance_problems/dumitrescu_2008_distinct_distances_points_general_position/_index|dumitrescu_2008_distinct_distances_points_general_position]]
- [[../library/distance_problems/dumitrescu_2008_distinct_distances_points_general_position/theorem_2|dumitrescu_2008_distinct_distances_points_general_position / theorem_2]]
- [[../library/number_theory/guy_1991_western_number_theory_problems/_index|guy_1991_western_number_theory_problems]]
- [[../library/number_theory/guy_1991_western_number_theory_problems/problem_91_05|guy_1991_western_number_theory_problems / problem_91_05]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]

<!-- END problem library links -->
