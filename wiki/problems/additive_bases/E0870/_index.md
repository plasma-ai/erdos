---
name: problems/additive_bases/E0870
title: Problem 870
desc: |
  Asks whether, for $k\ge3$, representation counts $r(n)\ge c\log n$ with a
  suitable constant $c$ force an additive basis of order $k$ to contain a
  minimal one.
tags:
- Number theory
- Additive bases
status: claimed
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:33:13Z
---

# Problem 870

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0870/claims/_index|claims/]]: The 2 claim pages of Problem 870, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $k\geq 3$ and $A$ be an additive basis of order $k$. Does
there exist a constant $c=c(k)>0$ such that if $r(n)\geq c\log n$ for all large
$n$ then $A$ must contain a minimal basis of order $k$? (Here $r(n)$ counts the
number of representations of $n$ as the sum of at most $k$ elements from $A$.)

**Formulation.** erdosproblems.com counts every representation of $n$ as a sum
of at most $k$ elements of $A$, and the standing judges that wording, the only
Statement shown. Whether ordered or unordered sums are counted changes $r(n)$
by a factor of at most $k!$ and does not affect the question. Its source
[ErNa88] (Part 3, Problem 3, p. 8) asks instead whether an asymptotic basis of
order $h>2$, every large integer being a sum of $h$ elements, must contain a
minimal asymptotic basis of order $h$ when $f(n)\ge c\log n$ for a sufficiently
large constant $c$. The problem does not restate $f(n)$ for $h>2$; for that
order the paper's abstract and Theorems 4 and 5 take $f(n)$ to be the largest
number of pairwise disjoint representations of $n$ as a sum of $h$ elements.
For $h=2$ two distinct representations $n=a+a'$ share no element, so $f(n)$ is
the usual count; for $h>2$ it is at most the number of all representations, so
the source's hypothesis is the stronger one and a basis that answers
erdosproblems.com's question no need not answer the source's. Daniel Larsen
argued on the erdosproblems.com forum thread (4 May 2026) that Erdős meant
representations by exactly $k$ terms; the thread holds no reply from the
erdosproblems.com curator, and the wording was not changed.

**Status.**
[[problems/additive_bases/E0870/claims/2026_04_24_turturean|David Turturean]]
claims counterexamples for every $k\ge3$ and every logarithmic threshold.
[[problems/additive_bases/E0870/claims/2026_11_30_koch|Bennet Luis Koch]]
claims counterexamples with polynomially many representations even by exactly
$k$ distinct terms. On the positive side, Erdős and Nathanson
[ErNa79] proved the order-two statement with threshold $c>1/\log(4/3)$, and
Erdős, Nathanson and Tetali [ENT95] proved that in every order $k$ a basis
whose representation count tends to infinity contains a minimal subbasis when
two independence conditions on its representations hold. The source's version,
with pairwise disjoint representations by exactly $h$ elements, has no answer
in the sources searched. Bloom's catalog labeled the problem OPEN.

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
  10.1016/0022-314X(88)90088-1; Part 3, Problem 3, p. 8, is this question;
  the count $f(n)$, abstract and Theorems 4 and 5, p. 6. Library home:
  [[../library/additive_bases/erdos_1988_partitions_bases_into_disjoint_unions_bases/_index|erdos_1988_partitions_bases_into_disjoint_unions_bases]];
  result page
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
  without minimal subbases. Zenodo, version 2.0, 30 November 2026,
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

**The question.** For $k\ge3$, does a lower bound $r(n)\ge c\log n$, with a
constant $c=c(k)$, on the number of representations of $n$ as a sum of at most
$k$ elements of an additive basis $A$ of order $k$ force $A$ to contain a
minimal basis of order $k$, one from which no element can be removed? The case
$k=2$ is the model. Erdős and Nathanson proved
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
[ErNa88], Part 3, Problem 3 (p. 8), with their count of disjoint
representations (see the Formulation), after recalling the order-2 theorem and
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
conditions and so contains minimal subbases. No result that forces a minimal
subbasis from a logarithmic bound alone was found for any $k\ge3$.

**Logarithmic examples.** David Turturean claims the answer no for every $k\ge3$
in the at-most-$k$ wording.
[[../library/additive_bases/turturean_2026_negative_answer_erdos_problem_870/theorem_1_1|Theorem 1.1]]
of [Tu26] (p. 2 of the April and the June editions) states that for every
integer $k\ge3$ and every real $C>0$ there is a set $E$ of positive integers
such that every large integer is a sum of at most $k$ elements of $E$, the
number $R_{E,k}(n)$ of nondecreasing representations of $n$ by at most $k$
elements is at least $C\log n$ for all large $n$, and no subset of $E$ is a
minimal basis of order $k$. In the June edition the input is the Larsen–Larsen
order-2 basis restated for sums of one or two elements, with a deletable
element in every order-2 subbasis (Proposition 2.1). For $k\ge4$ (Lemma 3.1
and Proposition 3.2) the basis is $E=M\cdot A\cup([1,N]\cap\mathbb N)$ with
$N<M$: one residue class modulo $M$ is reached only by sums of at least $k-2$
of the finitely many fillers, which leaves at most two summands from $M\cdot A$,
so that, as the paper says, every subbasis of $E$ projects to an order-2
subbasis of $A$; the fillers also multiply the representation count. For $k=3$
only one filler summand is free, and Proposition 4.1 instead uses a parity
reduction with the clustered input of Proposition 2.2, a modified random
construction in which one random center produces a finite cluster of fragile
elements, so that all the finitely many shifts the reduction creates are
controlled at once. The acknowledgments of the June edition say that the
natural-language proof was developed with the assistance of GPT-5.4-Pro and
then GPT-5.5-Pro, and the Lean development with GPT-5.5-Pro, Codex and Claude
Code, and that the author is responsible for the final claims.

Turturean posted the first write-up on the erdosproblems.com forum thread on
24 April 2026. Daniel Larsen replied on 25 April 2026 that one claim in it
looked quite questionable to Larsen, and Turturean revised the case $k=3$ on
2 May 2026. The June edition and the Lean development sit in the claimant's
repository, whose own continuous-integration build of the commit of 26 June
2026 is recorded there as successful, with the declared kernel dependencies
`propext`, `Classical.choice` and `Quot.sound`. Johan Land wrote on the thread
on 1 September 2026 that the formalization, which Land had validated, is a
full solution of the at-most-$k$ reading. The target `Erdos870Target` in the
repository's `Defs.lean`, read here, states the negation of the
erdosproblems.com wording, with representations counted as multisets of at
most $k$ positive elements; the proofs were not built or checked here, and no
referee has examined the paper. The claim page records the details.

**Polynomial examples.** Koch [Ko26] claims that for any $k\ge3$ and
$0<\gamma<1/(k-1)$ a basis can have at least $n^\gamma$ representations of
every large $n$ by $k$ distinct elements, yet lose the basis property on
every infinite deletion and retain it on every finite deletion. Every
subbasis can therefore lose one more element. The same set is claimed to
work for at most $k$ terms and for exactly $k$ terms, even allowing repeats.

**What remains open.** Neither construction answers the question in [ErNa88]
with a growing disjoint count. In Koch's construction the maximum number of
pairwise disjoint representations is a fixed positive integer infinitely
often. No answer to that question was found in the sources searched.

**Search scope and read depth.** The search of 2026-12-05 covered the
erdosproblems.com pages as saved that day; the problem's discussion record on
erdosproblems.ai (no claim beyond the one recorded here); arXiv's listing
search for "minimal subbasis", "minimal subbases" and "minimal asymptotic
basis" (eight records, of which only [LaLa26] concerns representation counts,
in order 2) and its abstract search for "minimal basis" with "additive";
zbMATH Open's title search for minimal bases (122 records); the Crossref
records of [ErNa79], [ErNa88], [Ha56], [Na74] and of Erdős and Nathanson's 1987
survey of minimal bases; general web searches for the problem; the
formal-conjectures collection and the community database named under
Formalization; and the claimant's repository at its single commit. Not
searched: MathSciNet, Google Scholar and X; arXiv's programmatic interface
refused requests that day. Read depth: [ENT95] Theorem 1 with its proof and
the conclusions, and Theorem 3 as a statement, in the 1994 report; the June
edition of [Tu26] for its introduction, the statements of Theorem 1.1 and of
Propositions 2.1, 2.2, 3.2 and 4.1, Lemma 3.1 with its proof and the
formalization appendix, not the probabilistic Sections 5 to 7; [ErNa79],
[ErNa88] and [LaLa26] at the depth their library pages record; [Ha56] and
[Na74] not read. Theorem 1 of both Zenodo editions of [Ko26] was read on
2026-12-20, with the proof outline in version 2.0. Nothing on this page is
independently reviewed.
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
