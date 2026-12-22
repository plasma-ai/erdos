---
name: problems/diophantine_problems/E1110
title: Problem 1110
desc: |
  For coprime $p>q\ge2$ other than $(3,2)$, Cresswell determines the density
  of integers that are not sums of pairwise nondividing terms $p^kq^l$ and
  proves that infinitely many such integers are pairwise coprime.
tags:
- Number theory
status: solved
claim: answered
erdosproblems_label: open
parts: [coprime]
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:30:34Z
---

# Problem 1110

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E1110/claims/_index|claims/]]: The 5 claim pages of Problem 1110, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $p>q\geq 2$ be two coprime integers. We call $n$
representable if it is the sum of integers of the form $p^kq^l$, none of which
divide each other.

If $\{p,q\}\neq \{2,3\}$ then what can be said about the density of
non-representable numbers? Are there infinitely many coprime non-representable
numbers?

**Formulation.** erdosproblems.com asks whether there are infinitely many
"coprime non-representable numbers", and Erdős and Lewin (p. 840) also say only
coprime. The phrase reads either as infinitely many non-representable numbers
coprime to $pq$ or as an infinite pairwise coprime family of non-representable
numbers. The pairwise reading implies the other, since each prime factor of $pq$
divides at most one member of a pairwise coprime family. The formal-conjectures
statement takes the pairwise reading. Each claim page that bears on the
second question says which reading it covers. The second question is
the part `coprime`. The first asks what can be said about the density.
It is open-ended and does not count as a part for the standing.

**Status.**
[[problems/diophantine_problems/E1110/claims/2026_12_12_cresswell|Ben Cresswell]]
determined the natural density of the non-representable numbers for every
pair in the question. Even when this density is zero, there is an infinite
pairwise coprime set of non-representable numbers, each prime to $pq$.

**Source.** [erdosproblems.com/1110](https://www.erdosproblems.com/1110),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1110,
https://www.erdosproblems.com/1110.

**References.**

- [BMS98] Blecksmith, Richard and McCallum, Michael and Selfridge, J. L.,
  $3$-smooth representations of integers. Amer. Math. Monthly (1998), 529-543.
- [Er92b] Erdős, Paul, Some of my favourite problems in various branches of
  combinatorics. Matematiche (Catania) (1992), 231-240.
- [ErLe96] Erdős, P. and Lewin, Mordechai,
  [[../library/diophantine_problems/erdos_1996_d_complete_sequences_integers/_index|$d$-complete sequences of integers]].
  Math. Comp. (1996), 837-840.
- [YaZh25] Yang, Quan-Hui and Zhao, Lilu, A conjecture of Yu and Chen related to
  the Erd\H os-Lewin theorem. Acta Arith. (2025), 277-286.
- [YuCh22] Yu, Wang-Xing and Chen, Yong-Gao, On a conjecture of Erdős and Lewin.
  J. Number Theory 238 (2022), 763-778.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/83397bad317ac2cf180ffd418f791b8613d1a78f/FormalConjectures/ErdosProblems/1110.lean)
takes the pairwise reading and lists `research open` at that revision.
[[problems/diophantine_problems/E1110/claims/2026_08_05_apiros3|Kamegai]]
and
[[../library/diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4/erdos_1110|Takeyama]]
give Lean statements covering coprimality. Cresswell's
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem|combined theorem]]
in `Companion.lean` proves both the density classification and the
existence of the coprime family.

## Current assessment

Cresswell's
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities|density theorem]]
gives non-representable density $0$ for $(5,2)$ and $(5,3)$,
$1/2$ for $(7,2)$, $1/4$ for $(9,2)$, $2/3$ for $(4,3)$ and $1$
for all other pairs in the question. In the first five cases the
representable numbers have positive density, contrary to Yu and Chen's
Conjecture 1.5. Cresswell's
[[../library/diophantine_problems/cresswell_2026_density_sums_divisibility_antichains/theorem|density preprint]]
explains how the first nonzero digit in each base restricts which
integers are representable.

For any positive integer $D$ one can choose an infinite pairwise coprime
set of non-representable integers $n>1$ prime to $pqD$.
Each such $n$ is congruent to arbitrarily large representable numbers
modulo every fixed positive integer. Taking $D=1$ answers both readings
of the coprimality question. For the five pairs in Yu and Chen's
conjecture, Cresswell's
[[../library/diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_2|companion preprint]]
extends Kamegai's construction of exceptions of the form $p^r+cq^s$.

## Known results

Erdős and Lewin asked both questions on p. 840 of
[[../library/diophantine_problems/erdos_1996_d_complete_sequences_integers/_index|Erdős and Lewin 1996]],
after their Theorem 1 and its Corollary showed that every positive integer is
representable only for $\{p,q\}=\{2,3\}$ and that the non-representable
numbers are closed under multiplication by $p$ and $q$. The erdosproblems.com
remarks record that Erdős [Er92b] had conjectured the $\{2,3\}$ case and that it
has a short induction proof. In the literature erdosproblems.com cites, Yu and
Chen [YuCh22] proved that the representable numbers have density zero when
$q>3$, when $q=3$ and $p>6$, and when $q=2$ and $p>10$, and that there are
infinitely many coprime non-representable numbers when $q>3$, when $q=3$ and
$p\neq 5$, and when $q=2$ and $p\notin\{3,5,9\}$. erdosproblems.com also records
a threshold question of Erdős and Lewin for the pair $\{2,3\}$: with $f(n)$ the
fastest-growing function such that every large $n$ is a sum of numbers $2^k3^l$,
none dividing another, all exceeding $f(n)$, Yu and Chen proved
$n/(\log n)^{\log_2 3}\ll f(n)\ll n/\log n$, Yang and Zhao [YaZh25] raised
the lower bound to $n/\log n$, and a comment on erdosproblems.com observes that
a result of Blecksmith, McCallum and Selfridge [BMS98] already gives
$f(n)\sim\tfrac{1}{2}(\log 2)(\log 3)\,n/\log n$.
[[problems/diophantine_problems/E0123/_index|Problem 123]],
[[problems/diophantine_problems/E0845/_index|Problem 845]] and
[[problems/diophantine_problems/E0246/_index|Problem 246]] treat three
bases, the $\{2,3\}$ density question and the problem without the
non-divisibility condition.

[[problems/diophantine_problems/E1110/claims/2026_08_05_apiros3|Kamegai]]
claims an infinite pairwise coprime sequence of positive exceptions
prime to $pq$ for each of $(5,2),(9,2),(5,3)$, the three pairs left by
Yu and Chen. His October preprint gives the combined conclusion in
[[../library/diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/corollary_2|Corollary 2]].
[[problems/diophantine_problems/E1110/claims/2026_12_03_takeyama|Takeyama]]
also claims the pairwise conclusion for the entire range, using
different initial exceptions in the three remaining cases.

[[problems/diophantine_problems/E1110/claims/2026_08_24_ding_li_liu_zhang|Ding, Li, Liu and Zhang]]
claim positive lower density of the representable integers for $(5,2)$.
[[problems/diophantine_problems/E1110/claims/2026_09_29_becart|Bécart]]
claims the same for $(7,2)$ and in a repository draft for $(4,3)$.
For $(7,2)$ Bécart reports about $22\%$ represented up to $2^{27}$.
That finite count is consistent with Cresswell's limit of $1/2$.

The sources checked include the erdosproblems.com page and proof claims,
the formal-conjectures statement, the claimants' preprints and Lean
statements and the Palomar entry. The earlier results of Yu and Chen
and of Yang and Zhao are given here from the erdosproblems.com remarks.

## Route analysis

The
[[research/diophantine_representation_interfaces/nondividing_sums|nondividing
smooth sums and density implications]] account records the following scope.
Density zero of representables would imply an infinite pairwise-coprime family
of positive exceptions prime to $pq$. The note distinguishes the
unrestricted rectangle assertion in Kamegai's submission sketch from
the two size conditions in the embedding. The printed
[[../library/diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/lemma_3|Lemma 3]]
requires $p^r<q^s$. This rules out the counterexample to the
unrestricted assertion given on the claim page.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/cresswell_2026_density_sums_divisibility_antichains/_index|cresswell_2026_density_sums_divisibility_antichains]]
- [[../library/diophantine_problems/cresswell_2026_density_sums_divisibility_antichains/theorem|cresswell_2026_density_sums_divisibility_antichains / theorem]]
- [[../library/diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/_index|cresswell_2026_local_global_representation_divisibility_antichains]]
- [[../library/diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_1|cresswell_2026_local_global_representation_divisibility_antichains / theorem_1]]
- [[../library/diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_2|cresswell_2026_local_global_representation_divisibility_antichains / theorem_2]]
- [[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/_index|cresswell_2026_natural_densities_sums_divisibility_antichains]]
- [[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities|cresswell_2026_natural_densities_sums_divisibility_antichains / densities]]
- [[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem|cresswell_2026_natural_densities_sums_divisibility_antichains / full_problem]]
- [[../library/diophantine_problems/erdos_1996_d_complete_sequences_integers/_index|erdos_1996_d_complete_sequences_integers]]
- [[../library/diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/_index|kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases]]
- [[../library/diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/corollary_2|kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases / corollary_2]]
- [[../library/diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/lemma_3|kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases / lemma_3]]
- [[../library/diophantine_problems/kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases/theorem_1|kamegai_2026_pairwise_coprime_nonrepresentable_integers_two_coprime_bases / theorem_1]]
- [[../library/diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4/_index|takeyama_2026_erdos_problem_1110_lean_4]]
- [[../library/diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4/erdos_1110|takeyama_2026_erdos_problem_1110_lean_4 / erdos_1110]]
- [[../library/extremal_graph_theory/erdos_1992_my_favourite_problems_various_branches_combinatorics/_index|erdos_1992_my_favourite_problems_various_branches_combinatorics]]

<!-- END problem library links -->
