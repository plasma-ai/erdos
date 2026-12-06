---
name: problems/set_systems/E0857
title: Problem 857
desc: |
  Asks for an estimate of the least $m$ such that any $m$ subsets of
  $\{1,\ldots,n\}$ contain a sunflower of size $k$, meaning $k$ of the sets with
  equal pairwise intersections.
tags:
- Combinatorics
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T23:10:03Z
---

# Problem 857

[[problems/set_systems/_index|..]]

[[problems/set_systems/E0857/claims/_index|claims/]]: The 3 claim pages of Problem 857, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $m=m(n,k)$ be minimal such that in any collection of sets
$A_1,\ldots,A_m\subseteq \{1,\ldots,n\}$ there must exist a sunflower of size
$k$ - that is, some collection of $k$ of the $A_i$ which pairwise have the same
intersection.

Estimate $m(n,k)$, or even better, give an asymptotic formula.

**Status.** Open. For $k=3$, Naslund and Sawin proved
$m(n,3)\le(3/2^{2/3})^{(1+o(1))n}$, and Ahmadi and Norouzi's preprint claims
the sharper $m(n,3)=O(n^{1/6}(3/2^{2/3})^n)$, with the same base and a
smaller polynomial factor
([[problems/set_systems/E0857/claims/2026_06_29_ahmadi_norouzi|its claim page]]);
Bucić, He and Lee's preprint, described below, claims a base below $2$ for
every $k\ge3$. None of these gives an asymptotic formula.

**Source.** [erdosproblems.com/857](https://www.erdosproblems.com/857), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #857,
https://www.erdosproblems.com/857.

**References.**

- [AhNo26] Ahmadi, Omran and Norouzi, Hassan, A Polynomial Improvement of
  Naslund–Sawin Bound for Sunflower-Free Families Using Triangular Tensors.
  arXiv:2606.30593v1 (2026).
- [ASU13] Alon, Noga and Shpilka, Amir and Umans, Christopher, On sunflowers and
  matrix multiplication. Comput. Complexity (2013), 219-243.
- [Er70] Erdős, Paul, Some extremal problems in combinatorial number theory.
  Mathematical Essays Dedicated to A. J. Macintyre (1970), 123-133.
- [NaSa17] Naslund, Eric and Sawin, Will, Upper bounds for sunflower-free sets.
  Forum Math. Sigma (2017), Paper No. e15, 10.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/857.lean).
The formal-papers collection of google-deepmind holds an AI-generated Lean
formalization of Ahmadi and Norouzi's bound $O(n^{1/6}(3/2^{2/3})^n)$ for
$k=3$; it is described on
[[problems/set_systems/E0857/claims/2026_06_29_ahmadi_norouzi|their claim page]],
was not built here, and is not verification evidence.

## Current assessment

The erdosproblems.com formulation (accessed 2026-09-04) asks for an estimate, or
an asymptotic formula, for $m(n,k)$, the least $m$ such that any $m$ subsets of
$\{1,\ldots,n\}$ contain $k$ with pairwise equal intersections;
erdosproblems.com called this the weak sunflower problem and labeled it OPEN.
On that date the only bound its commentary credited was for $k=3$:
[[problems/set_systems/E0857/claims/2016_06_30_naslund_sawin|Naslund and Sawin]]
prove $m(n,3)\le(3/2^{2/3})^{(1+o(1))n}$, with $3/2^{2/3}=1.889\ldots$, by
the polynomial method, refereed in Forum Math. Sigma
([[../library/set_systems/naslund_2017_upper_bounds_sunflower_free_sets/_index|card]]).
That claim is accepted and partial; a bound for one $k$ settles no estimate
of $m(n,k)$, so the problem's standing stays open. erdosproblems.com also noted
the connection, observed by Alon, Shpilka and Umans [ASU13]
([[../library/set_systems/alon_2013_sunflowers_matrix_multiplication/_index|card]]),
between the case $k=3$ and the cap set problem, the largest subset of
$\mathbb F_3^n$ with no three-term arithmetic progression; Naslund and
Sawin's [[../library/set_systems/naslund_2017_upper_bounds_sunflower_free_sets/theorem_8|Theorem 8]]
quantifies that reduction as $\mu_3^S\le\sqrt{1+C}$, $C$
the cap set capacity, which with the Ellenberg-Gijswijt bound $C\le2.7552$
gives only $1.938$. On that date erdosproblems.com credited no asymptotic
formula and no bound for $k\ge4$. Erdős's 1970 formulation [Er70]
([[../library/divisors/erdos_1970_extremal_problems_combinatorial_number_theory/_index|card]])
asks the equivalent question with unions in place of intersections.

Omran Ahmadi and Hassan Norouzi's preprint of 29 June 2026 [AhNo26]
([[problems/set_systems/E0857/claims/2026_06_29_ahmadi_norouzi|claim page]])
claims, as its Theorem 1.4, that a family of subsets of $\{1,\ldots,n\}$ with
no three distinct members of pairwise equal intersections has
$O(n^{1/6}(3/2^{2/3})^n)$ members, so $m(n,3)=O(n^{1/6}(3/2^{2/3})^n)$.
Naslund and Sawin's explicit bound $3(n+1)\sum_{k\le n/3}\binom nk$ is of
order $n^{1/2}(3/2^{2/3})^n$, so for large $n$ the claimed bound is smaller by
a factor of order $n^{1/3}$, with the same base; the claim page sets the two
statements side by side. The proof replaces Naslund and Sawin's split of the
family into layers of sets of equal size by a single tensor that is
triangular rather than diagonal for an order by size, with a slice-rank lemma
for such tensors. The claim is pending and partial: it concerns $k=3$ only
and gives no asymptotic formula.

Matija Bucić, Fankang He and Hyunwoo Lee's preprint of 19 October 2026
([[problems/set_systems/E0857/claims/2026_10_19_bucic_he_lee|claim page]])
claims that for every $k\ge3$ and $n\ge1$ a family of distinct subsets of
$\{1,\ldots,n\}$ with no $k$ members of pairwise equal intersections has at most
$3(2-1/(16k^3))^n$ members, so $m(n,k)\le c_k^n$ with $c_k<2$ for all large $n$.
For $k\ge4$ the paper cites no earlier base below $2$, its best earlier bound
being $2^{n-\Omega(n/\log n)}$; for $k=3$ its base $2-1/432$ is weaker than
Naslund and Sawin's. Its Lean formalization, on Lean `v4.35.0-rc2`, is
registered with the Palomar registry. The claim is pending and partial: it gives
no asymptotic formula, so the problem's standing stays open. Pull request 505 of
the community database teorth/erdosproblems, merged on 22 November 2026, marked
the problem proved; the pull request reports that erdosproblems.com reworded the
problem on 20 October 2026 to ask whether $m(n,k)\le(2-c_k)^n$ and credits
$m(n,k)\ll(2-1/(16k^3))^n$ to an account by Bucić, He and Lee. The Statement
above is the wording accessed on 2026-09-04; the reported rewording has not been
read here, and under it this claim would be full and the problem claimed.

A thread post of 26 February 2026 reports a Lean 4 development
(github.com/SproutSeeds/sunflower-lean) that certifies exact values of its
weak sunflower numbers $M(n,3)$ for $n\le7$, among them $M(1,3)=2$,
$M(4,3)=8$, $M(5,3)=12$, $M(6,3)=19$ and $M(7,3)=29$, the cases $n\le4$ by
decision in Lean and the rest through SAT solving with checked LRAT
certificates; the post says the development was carried out with OpenAI
Codex and Anthropic Claude generating candidate proofs, with one exploratory
call to Aristotle. It is a thread post linking a repository, not a dated
manuscript, and exact values at $n\le7$ settle no part of the asymptotic
question, so it has no claim page; this corpus has not built or audited the
development.

Search scope, with the changing sources as they stood on 2026-10-07: the
erdosproblems.com page and discussion thread (one comment, no proof claims), the
community database (teorth/erdosproblems, which lists the problem as open with
a formalized statement), the formal-conjectures statement file
([857.lean](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/857.lean),
which leaves the asymptotic answer as `sorry` and names no formal proof), the
journal and arXiv records of Naslund and Sawin's paper, and the linked
library cards. No other bound on $m(n,k)$ credited by erdosproblems.com or found
in these sources is recorded.
## Threshold conventions and the cap-set comparison

If $F_k(n)$ is the maximum size of a distinct sunflower-free family, the
forcing threshold for distinct families is $F_k(n)+1$. For indexed lists
that permit repetitions, each set appears at most $k-1$ times in a
sunflower-free list, and its support is also sunflower-free. Consequently
the corresponding threshold satisfies

$$
F_k(n)+1\le m_{\mathrm{list}}(n,k)\le(k-1)F_k(n)+1.
$$

The fixed-$k$ exponential capacities agree, but exact finite thresholds
and relative asymptotics need their convention stated.

To improve the direct base $a=3/2^{2/3}$ through Theorem 8 alone requires
$C<a^2-1=9/2^{4/3}-1$. The quoted upper bound $2.7552$ does not meet
that cutoff. This is a comparison of the inspected theorem statements;
it supplies neither a sharper cap-set estimate nor a matching sunflower
lower bound.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/divisors/erdos_1970_extremal_problems_combinatorial_number_theory/_index|erdos_1970_extremal_problems_combinatorial_number_theory]]
- [[../library/divisors/erdos_1970_extremal_problems_combinatorial_number_theory/theorem_p127|erdos_1970_extremal_problems_combinatorial_number_theory / theorem_p127]]
- [[../library/integer_sequences/tang_2025_harmonic_lcm_patterns_sunflower_free_capacity/_index|tang_2025_harmonic_lcm_patterns_sunflower_free_capacity]]
- [[../library/integer_sequences/tang_2025_harmonic_lcm_patterns_sunflower_free_capacity/theorem_1_4|tang_2025_harmonic_lcm_patterns_sunflower_free_capacity / theorem_1_4]]
- [[../library/number_theory/guy_1991_western_number_theory_problems/_index|guy_1991_western_number_theory_problems]]
- [[../library/number_theory/guy_1991_western_number_theory_problems/problem_91_01|guy_1991_western_number_theory_problems / problem_91_01]]
- [[../library/set_systems/ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families/_index|ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families]]
- [[../library/set_systems/ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families/theorem_1_4|ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families / theorem_1_4]]
- [[../library/set_systems/alon_2013_sunflowers_matrix_multiplication/_index|alon_2013_sunflowers_matrix_multiplication]]
- [[../library/set_systems/alon_2013_sunflowers_matrix_multiplication/theorem_2_3|alon_2013_sunflowers_matrix_multiplication / theorem_2_3]]
- [[../library/set_systems/alon_2013_sunflowers_matrix_multiplication/theorem_2_7|alon_2013_sunflowers_matrix_multiplication / theorem_2_7]]
- [[../library/set_systems/alon_2013_sunflowers_matrix_multiplication/theorem_3_2|alon_2013_sunflowers_matrix_multiplication / theorem_3_2]]
- [[../library/set_systems/alon_2013_sunflowers_matrix_multiplication/theorem_3_7|alon_2013_sunflowers_matrix_multiplication / theorem_3_7]]
- [[../library/set_systems/alon_2013_sunflowers_matrix_multiplication/theorem_3_9|alon_2013_sunflowers_matrix_multiplication / theorem_3_9]]
- [[../library/set_systems/alweiss_2020_improved_bounds_sunflower_lemma/_index|alweiss_2020_improved_bounds_sunflower_lemma]]
- [[../library/set_systems/alweiss_2020_improved_bounds_sunflower_lemma/theorem_4_1|alweiss_2020_improved_bounds_sunflower_lemma / theorem_4_1]]
- [[../library/set_systems/naslund_2017_upper_bounds_sunflower_free_sets/_index|naslund_2017_upper_bounds_sunflower_free_sets]]
- [[../library/set_systems/naslund_2017_upper_bounds_sunflower_free_sets/theorem_3|naslund_2017_upper_bounds_sunflower_free_sets / theorem_3]]
- [[../library/set_systems/naslund_2017_upper_bounds_sunflower_free_sets/theorem_8|naslund_2017_upper_bounds_sunflower_free_sets / theorem_8]]

<!-- END problem library links -->
