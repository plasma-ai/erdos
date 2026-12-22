---
name: problems/primes/E1059
title: Problem 1059
desc: |
  For every sufficiently large $m$ some prime $2m!<p\le3m!$ has
  $p-k!$ composite for every factorial below $p$.
tags:
- Number theory
- Primes
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:33:45Z
---

# Problem 1059

[[problems/primes/_index|..]]

[[problems/primes/E1059/claims/_index|claims/]]: The 1 claim page of Problem 1059, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Are there infinitely many primes $p$ such that $p-k!$ is
composite for each $k$ such that $1\leq k!<p$?

**Status.** Yes.
[[problems/primes/E1059/claims/2026_09_05_land|Johan Land]]
proves that for every sufficiently large $m$ there is such a prime
in $(2m!,3m!]$. These primes are unbounded.

**Source.** [erdosproblems.com/1059](https://www.erdosproblems.com/1059),
accessed 2026-09-04. Bloom marked the question as beyond finite
computation. Cite as: T. F. Bloom, Erdős Problem #1059,
https://www.erdosproblems.com/1059.

**References.**

- [Gu04] Guy, Richard K., Unsolved problems in number theory, third
  edition, Problem Books in Mathematics, Springer (2004), xviii+437 pp.;
  A2 "Primes connected with factorials", printed p. 11: the question as
  stated here, with the examples $p=101$ and $p=211$ and the suggested
  easier variant on integers $n$ in $(i!,(i+1)!]$ with all prime factors
  above $i$ and every $n-k!$ ($1\le k\le i$) composite. Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].
- [La26] Land, Johan, *A proposed solution to Erdős Problem 1059:
  Prime avoidance for a sparse set of shifts*, 5 September 2026,
  9 pp. Theorem 1 and Corollary 1, p. 1.
  [[../library/primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/_index|Library card]].

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1059.lean).
Land's separate Lean development is described on the
[[problems/primes/E1059/claims/2026_09_05_land|claim page]].

## Current assessment

**Factorial differences.** Guy [Gu04] gives 101 and 211 as
examples. For 101 the factorials below it are $1,2,6,24$. The
differences are $100,99,95,77$, all composite. The distinction
between composite and nonprime matters even at the first prime,
since $2-1!=1$.

Land's [[../library/primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/theorem_1|Theorem 1]]
allows any prescribed $K(X)=o(\log X)$. Once $X$ is sufficiently
large in terms of $K$, for any list of at most $K(X)$ distinct
integers $h$ in $[1,X]$ there is a prime $2X<p\le3X$ for which
all $p-h$ are composite. Land gives primes nonnegative weights
and shows that the weighted mean number of differences with
no divisor among his auxiliary primes is less than one. At some
prime that number is zero. Each auxiliary prime is below $X$,
whereas every difference exceeds $X$.

Take $K(X)$ to count the positive indices $i$ with $i!\le X$.
Since $\log(m!)\ge\lfloor m/2\rfloor\log(m/2)$ for $m\ge2$,
this function satisfies the required growth bound. At $X=m!$
use the shifts $1!,\ldots,m!$. For $m\ge3$ the next factorial
exceeds $3m!$, so these are all factorial values below the prime,
even if $0!=1!$ is allowed. This is
[[../library/primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/corollary_1|Corollary 1]].
It gives existence for every large $m$ without asserting that a
positive proportion of primes have this property.

**The auxiliary question on integers.** Erdős also asked for
integers $n$ in $(i!,(i+1)!]$ whose prime factors all exceed $i$
and whose differences $n-k!$ are composite for $1\le k\le i$.
Land's prime works here as well for every sufficiently large $i$.

Aakash Gurung's
[manuscript](https://drive.google.com/file/d/18avHekSrAVCxwiCqHH5KDerD6JVuUaJt/view)
*Factorial-difference composites with no small prime factors*, filed on
erdosproblems.com's [proof-claims
tab](https://www.erdosproblems.com/forum/thread/1059/proof-claims#proof-claim-191)
on 5 August 2026 and written with ChatGPT 5.6 Sol Max (Codex) and ChatGPT
5.6 Sol Pro, as the tab entry says, states as its Theorem 2.1 that for an
absolute $\eta>0$ and every large $L$ at least $((L+1)!)^{\eta}/(100\log L)$
integers $n$ in $(2L!,(L+1)!]$ have every prime factor above $L$ and every
$n-k!$ ($1\le k\le L$) composite; its sieve input is the published
fundamental lemma of sieve theory (Koukoulopoulos 2019, Theorem 18.11(a)).
The Lean development
[factorial-hypergraph-auxiliary-erdos](https://github.com/GrgAakash/factorial-hypergraph-auxiliary-erdos/tree/67b4088fc84422c84f7e5e205552757c3c0c9a71)
formalizes a different Gurung manuscript, *Factorial-residue hypergraphs and
an auxiliary problem of Erdős*, which reaches the same count through rainbow
covers of a factorial-residue hypergraph. It takes the sieve lemma as an
explicit hypothesis and is registered on the Palomar registry as entry
PALOMAR-2026-08-27-000003 (27 August 2026), whose entry says that it does
not solve the prime problem. The integers counted need not be prime, so the
result by itself does not answer the question about primes.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]
- [[../library/primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/_index|land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts]]
- [[../library/primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/corollary_1|land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts / corollary_1]]
- [[../library/primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/verify/whole_claim/_index|land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts / evidence/verify/whole_claim/_index]]
- [[../library/primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/theorem_1|land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts / theorem_1]]

<!-- END problem library links -->
