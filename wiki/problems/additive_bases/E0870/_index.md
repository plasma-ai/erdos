---
name: problems/additive_bases/E0870
title: Problem 870
desc: |
  For $k\ge3$, does a lower bound of $c(k)\log n$ on the number of
  representations by at most $k$ terms force a minimal subbasis? Koch
  gives counterexamples with polynomially many representations.
tags:
- Number theory
- Additive bases
status: claimed
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 870

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0870/claims/_index|claims/]]: The 2 claim pages of Problem 870, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $k\geq 3$ and $A$ be an additive basis of order $k$. Does
there exist a constant $c=c(k)>0$ such that if $r(n)\geq c\log n$ for all large
$n$ then $A$ must contain a minimal basis of order $k$? (Here $r(n)$ counts the
number of representations of $n$ as the sum of at most $k$ elements from $A$.)

**Formulation.** Here a basis represents every sufficiently large
positive integer. A minimal basis has no proper subset that is a basis
of the same order. The erdosproblems.com wording counts all representations
by at most $k$ terms. Replacing unordered sums by ordered tuples changes
the count by a factor of at most $k!$ and leaves the question unchanged.
Daniel Larsen suggested on the forum on 4 May 2026 that Erdős meant
exactly $k$ terms. Koch's answer also covers that convention.

The source [ErNa88], Part 3, Problem 3 (p. 8), uses $f(n)$ for $h>2$
without redefining it there. Its abstract (p. 1) defines $f(n)$ as the
maximum number of pairwise disjoint representations by exactly $h$ terms.
Theorems 4 and 5 (p. 6) count a maximal family of such representations.
Two different unordered two-term representations of the same integer
cannot share a summand. For $h>2$ many different representations can
share one summand, so a logarithmic lower bound on the disjoint count
is a stronger hypothesis.

**Status.** Claimed. For the count in Bloom's catalog, the answer is
no. For every $k\ge3$ and every $0<\gamma<1/(k-1)$,
[[problems/additive_bases/E0870/claims/2026_11_30_koch|Bennet Luis Koch]]
constructs a basis with at least $n^\gamma$ representations of every
large $n$ by $k$ distinct terms and no minimal subbasis. If the intended
count is $f(n)$ from the abstract of [ErNa88], the question remains
unresolved here. In Koch's examples this count stays bounded along
an infinite sequence.

**Source.** [erdosproblems.com/870](https://www.erdosproblems.com/870), accessed
2026-12-05: the problem page (tags number theory and additive basis; source key
[ErNa88]; commentary citing [ErNa79], [Ha56], [Na74] and Problem 868; no
formalized statement), its forum thread of ten comments (5 February to 1
September 2026; its comments frozen since 6 October 2026) and its empty
proof-claims tab. Cite as: T. F. Bloom, Erdős Problem #870,
https://www.erdosproblems.com/870, accessed 2026-12-05.

**References.**

- [ErNa88] Erdős, Paul and Nathanson, Melvyn B., Partitions of bases into
  disjoint unions of bases. J. Number Theory 29 (1988), no. 1, 1--9, DOI
  10.1016/0022-314X(88)90088-1. Part 3, Problem 3 (p. 8) uses the count
  $f(n)$ discussed in the abstract and Theorems 4 and 5 (p. 6). See the
  [[../library/additive_bases/erdos_1988_partitions_bases_into_disjoint_unions_bases/_index|source card]]
  and
  [[../library/additive_bases/erdos_1988_partitions_bases_into_disjoint_unions_bases/problem_3|Problem 3]].
- [ErNa79] Erdős, Paul and Nathanson, Melvyn B., Systems of distinct
  representatives and minimal bases in additive number theory. Number Theory,
  Carbondale 1979, Lecture Notes in Math. 751, Springer (1979), 89--107, DOI
  10.1007/BFb0062704; Theorem 2, p. 100; the remark on orders $h\ge3$, p. 92;
  Lemma 1, p. 92, and the remark after it, p. 95. Library home:
  [[../library/additive_bases/erdos_1979_systems_distinct_representatives_minimal_bases_additive/_index|erdos_1979_systems_distinct_representatives_minimal_bases_additive]];
  result pages
  [[../library/additive_bases/erdos_1979_systems_distinct_representatives_minimal_bases_additive/theorem_2|Theorem 2]]
  and
  [[../library/additive_bases/erdos_1979_systems_distinct_representatives_minimal_bases_additive/lemma_1|Lemma 1]].
- [Ha56] Härtter, Erich, Ein Beitrag zur Theorie der Minimalbasen. J. Reine
  Angew. Math. 196 (1956), 170--204, DOI 10.1515/crll.1956.196.170;
  erdosproblems.com cites it for additive bases with no minimal subbasis. Not
  read here.
- [Na74] Nathanson, Melvyn B., Minimal bases and maximal nonbases in additive
  number theory. J. Number Theory 6 (1974), 324--333, DOI
  10.1016/0022-314X(74)90028-6; erdosproblems.com cites it for the same. Not
  read here.
- [ENT95] Erdős, Paul; Nathanson, Melvyn B.; and Tetali, Prasad, Independence
  of solution sets and minimal asymptotic bases. Acta Arith. 69 (1995), no.
  3, 243--258, DOI 10.4064/aa-69-3-243-258; read as DIMACS Technical Report
  94-3 (January 1994), whose pages the locators give: Theorem 1, p. 2;
  Theorem 3, p. 10; the conclusions, p. 15. Library home:
  [[../library/additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/_index|erdos_1995_independence_solution_sets_minimal_asymptotic_bases]];
  result pages
  [[../library/additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1|Theorem 1]]
  and
  [[../library/additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_3|Theorem 3]].
- [LaLa26] Larsen, Daniel and Larsen, Michael, Robust additive bases without
  minimal subbases. arXiv:2601.18507 (2026), version v1; Theorem 1, p. 1, and
  the constant, p. 8. Library home:
  [[../library/additive_bases/larsen_2026_robust_additive_bases_without_minimal_subbases/_index|larsen_2026_robust_additive_bases_without_minimal_subbases]];
  result page
  [[../library/additive_bases/larsen_2026_robust_additive_bases_without_minimal_subbases/theorem_1|Theorem 1]].
- [Tu26] Turturean, David, A Negative Answer to Erdős Problem #870. Overleaf
  preprint, https://www.overleaf.com/read/gknkvvxrymfv (April 2026, revised 2
  May 2026); Theorem 1.1, p. 2. Revised again as Additive Bases with Many
  Representations and No Minimal Subbasis: A negative answer to Erdős Problem
  #870 (June 2026, 21 pp.), in the claimant's repository at
  [commit a732dee](https://github.com/davidturturean/erdos-870/tree/a732dee4fbbef41e8a300aef264a3bc1bf505862)
  (26 June 2026); Theorem 1.1, p. 2; Propositions 2.1, p. 2, and 2.2, p. 3;
  Lemma 3.1, p. 3; Proposition 3.2, p. 4; Proposition 4.1, p. 6. Library
  home:
  [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/_index|turturean_2026_negative_answer_erdos_problem_870]],
  which records the April edition, whose Propositions 2.3, 3.4 and 5.2 and
  Lemma 5.1 match by content the June edition's Propositions 2.1, 2.2 and 3.2
  and Lemma 3.1; result page
  [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/theorem_1_1|Theorem 1.1]].
- [Ko26] Koch, Bennet Luis, Polynomially many representations in additive bases
  without minimal subbases. Zenodo,
  [version 2.0](https://doi.org/10.5281/zenodo.24667305), 30 November 2026,
  [[../library/additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1|Theorem 1]],
  p. 1.

**Formalization.** erdosproblems.com shows no formalized statement; on
2026-12-05 there was no `ErdosProblems/870.lean` in
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures/tree/2e9a436c2d4d8eda08b3ff28dfe73a61ac7549fd/FormalConjectures/ErdosProblems)
(commit of 2026-12-04), and the community database
([teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/c1515ff370fa57e80c2122d72eeb4489f3529917/data/problems.yaml),
commit of 2026-12-03) records the problem open and unformalized, in an entry
last updated 31 August 2025. Turturean's Lean 4 development, linked on
[[problems/additive_bases/E0870/claims/2026_04_24_turturean|the claim page]],
states the negation of the at-most-$k$ wording as `Erdos870.erdos_870`; its
target definitions were read here, and it has not been built or audited here.
Koch reports no Lean formalization of his theorem.

## Current assessment

**Why no constant suffices.**
[[../library/additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1|Koch's Theorem 1]]
gives a set $A$ of positive integers for which the number of $k$-element
subsets summing to $n$ is at least $n^\gamma$ for all sufficiently
large $n$. These subsets alone give $r(n)/\log n\to\infty$. Yet a
subset $B\subseteq A$ is a basis of order $k$ exactly when $A\setminus B$
is finite. Thus every subbasis remains a basis when one more element
is deleted. The same $A$ works for sums of one to $k$ terms allowing
repetition, exactly $k$ terms allowing repetition and exactly $k$
distinct terms. Infinitely many integers require all $k$ terms.

**How the construction works.** Koch modifies a random set at widely
separated integers. At each selected integer, every representation uses
one of $d$ prescribed summands, where $d$ is any fixed positive integer.
Each of the $d$ summands has many ways to complete the sum using disjoint
sets of $k-1$ further terms. All but finitely many $d$-element subsets
of $A$ occur as prescribed sets. An infinite deletion contains infinitely
many of them and destroys every representation at the corresponding
integers. A finite deletion eventually leaves a prescribed
summand and a completion. At other large integers the number of disjoint
representations tends to infinity.

**The order-two model.** Erdős and Nathanson proved
([[../library/additive_bases/erdos_1979_systems_distinct_representatives_minimal_bases_additive/theorem_2|ErNa79, Theorem 2]],
p. 100) that an asymptotic basis of order 2 with more than $c\log n$
representations $n=a+a'$, $a\le a'$, for some $c>1/\log(4/3)$ and all large $n$
contains a minimal asymptotic basis of order 2. erdosproblems.com writes this
threshold for $1_A\ast1_A(n)$, which counts ordered pairs and is about twice as
large, so in that count the proved threshold is about $2/\log(4/3)$. The
constant comes from a counting lemma for transversals of sets of one or two
elements
([[../library/additive_bases/erdos_1979_systems_distinct_representatives_minimal_bases_additive/lemma_1|ErNa79, Lemma 1]],
p. 92); the paper calls the same estimate for sets of up to $h\ge3$ elements an
open combinatorial problem (p. 95) and results for orders $h\ge3$ unsolved
(p. 92). Some threshold is needed in order 2: Larsen and Larsen
([[../library/additive_bases/larsen_2026_robust_additive_bases_without_minimal_subbases/theorem_1|LaLa26, Theorem 1]])
built an asymptotic basis of order 2 with $r_A(m)>\varepsilon\log m$ for all
large $m$, $\varepsilon=15/(512\log2)$ (p. 8), that contains no minimal
subbasis, which answers Problem 868. erdosproblems.com also cites Härtter
[Ha56] and Nathanson [Na74] for bases with no minimal subbasis at all; neither
was read here.

**The origin.** Erdős and Nathanson posed the question for order $h>2$ in
[ErNa88], Part 3, Problem 3 (p. 8), using $f(n)$ (see the Formulation),
after recalling the order-2 theorem and
remarking that its proof seems to work only for $h=2$
([[../library/additive_bases/erdos_1988_partitions_bases_into_disjoint_unions_bases/problem_3|Problem 3]]).
Erdős, Nathanson and Tetali later wrote that an analogue of the order-2
theorem for bases of order $k>2$ was still open and needed new ideas, and that
"it is possible that $r'_A(n)>c\log n$, for every $c>0$, is sufficient"
([ENT95], p. 15 of the 1994 report).

**What is known in order $k\ge3$.** For sums of exactly $k$ elements counted
with $a_1\le\cdots\le a_k$,
[[../library/additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1|ENT95, Theorem 1]]
(p. 2) gives a minimal and an $\aleph_0$-minimal subbasis of order $k$ whenever
$r_A(n)\to\infty$, each element of $A$ takes part in boundedly many
representations of each $n$, and any two distinct integers have boundedly many
summands in common. The paper notes that the second condition is automatic for
$k=2$ and a real restriction for $k\ge3$, so the theorem trades the
logarithmic threshold for independence conditions and does not answer the
question.
[[../library/additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_3|ENT95, Theorem 3]]
(p. 10) shows that the random basis of Erdős and Tetali, whose count of
representations by $k$ distinct elements is of order $\log n$, meets these
conditions and so contains minimal subbases. Koch's examples explain
why the bound on representations through one element matters. At each
selected integer $N$, every prescribed summand appears in at least
$\lceil N^\gamma\rceil$ different representations.

**Earlier proposed counterexamples.**
[[problems/additive_bases/E0870/claims/2026_04_24_turturean|David Turturean]]
claims a negative answer for all $k\ge3$ and every fixed logarithmic
threshold [Tu26]. His
[[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/theorem_1_1|Theorem 1.1]]
counts nondecreasing representations of length at most $k$. The June
edition uses a construction from an order-two basis for $k\ge4$ and a
separate parity argument for $k=3$. Turturean revised the $k=3$ case
on 2 May 2026 after Daniel Larsen questioned the argument. Koch's proof
does not depend on Turturean's result.

**The disjoint count.** In [Ko26] the maximum number of pairwise
disjoint representations is exactly $d$ at infinitely many integers.
Consequently no positive multiple of $\log n$ eventually bounds it
below. Neither construction settles
[[../library/additive_bases/erdos_1988_partitions_bases_into_disjoint_unions_bases/problem_3|Erdős and Nathanson's Problem 3]]
under the disjoint-count reading. The endpoint $\gamma=1/(k-1)$ lies
outside Koch's theorem.

**Sources.** The 2026-12-05 search covered the two problem sites,
arXiv listings, zbMATH Open, Crossref, web search, formal-conjectures,
the community database and Turturean's repository. The proof of
[Ko26], Theorem 1, was checked in version 2.0. The reading of [Tu26]
excluded the probabilistic arguments in §§5–7 of the June edition.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/erdos_1979_systems_distinct_representatives_minimal_bases_additive/_index|erdos_1979_systems_distinct_representatives_minimal_bases_additive]]
- [[../library/additive_bases/erdos_1979_systems_distinct_representatives_minimal_bases_additive/lemma_1|erdos_1979_systems_distinct_representatives_minimal_bases_additive / lemma_1]]
- [[../library/additive_bases/erdos_1979_systems_distinct_representatives_minimal_bases_additive/theorem_2|erdos_1979_systems_distinct_representatives_minimal_bases_additive / theorem_2]]
- [[../library/additive_bases/erdos_1988_partitions_bases_into_disjoint_unions_bases/_index|erdos_1988_partitions_bases_into_disjoint_unions_bases]]
- [[../library/additive_bases/erdos_1988_partitions_bases_into_disjoint_unions_bases/problem_3|erdos_1988_partitions_bases_into_disjoint_unions_bases / problem_3]]
- [[../library/additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/_index|erdos_1995_independence_solution_sets_minimal_asymptotic_bases]]
- [[../library/additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_1|erdos_1995_independence_solution_sets_minimal_asymptotic_bases / theorem_1]]
- [[../library/additive_bases/erdos_1995_independence_solution_sets_minimal_asymptotic_bases/theorem_3|erdos_1995_independence_solution_sets_minimal_asymptotic_bases / theorem_3]]
- [[../library/additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/_index|koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases]]
- [[../library/additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1|koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases / theorem_1]]
- [[../library/additive_bases/larsen_2026_robust_additive_bases_without_minimal_subbases/_index|larsen_2026_robust_additive_bases_without_minimal_subbases]]
- [[../library/additive_bases/larsen_2026_robust_additive_bases_without_minimal_subbases/theorem_1|larsen_2026_robust_additive_bases_without_minimal_subbases / theorem_1]]
- [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/_index|turturean_2026_negative_answer_erdos_problem_870]]
- [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/lemma_5_1|turturean_2026_negative_answer_erdos_problem_870 / lemma_5_1]]
- [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/proposition_2_3|turturean_2026_negative_answer_erdos_problem_870 / proposition_2_3]]
- [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/proposition_3_4|turturean_2026_negative_answer_erdos_problem_870 / proposition_3_4]]
- [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/proposition_4_1|turturean_2026_negative_answer_erdos_problem_870 / proposition_4_1]]
- [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/proposition_5_2|turturean_2026_negative_answer_erdos_problem_870 / proposition_5_2]]
- [[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/theorem_1_1|turturean_2026_negative_answer_erdos_problem_870 / theorem_1_1]]

<!-- END problem library links -->
