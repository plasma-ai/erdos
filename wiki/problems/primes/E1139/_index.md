---
name: problems/primes/E1139
title: Problem 1139
desc: |
  The increasing sequence $u_1<u_2<\cdots$ of positive integers with at
  most two prime factors counted with multiplicity satisfies
  $\limsup (u_{k+1}-u_k)/\log k=\infty$.
tags:
- Number theory
- Primes
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:05:49Z
---

# Problem 1139

[[problems/primes/_index|..]]

[[problems/primes/E1139/claims/_index|claims/]]: The 3 claim pages of Problem 1139, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $1\leq u_1<u_2<\cdots$ be the sequence of integers with at
most $2$ prime factors. Is it true that

$$
\limsup \frac{u_{k+1}-u_k}{\log k}=\infty?
$$

**Formulation.** Prime factors are counted with multiplicity, so the
sequence consists of $1$, the primes and the products of two primes, equal
or not. This is how the OEIS sequence A037143 that erdosproblems.com links and
the [formal-conjectures
statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/1139.lean)
($\Omega(n)\le2$) read the wording. A forced square factor $p^2$ counts
as two prime factors.

**Status.** Yes.
[[problems/primes/E1139/claims/2026_11_24_lee|Bruce Lee's Lean proof]]
shows unconditionally that for every $B>0$ infinitely many consecutive
gaps $u_{k+1}-u_k$ exceed $B\log k$. It uses elementary sieve estimates.

**Source.** [erdosproblems.com/1139](https://www.erdosproblems.com/1139),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1139,
https://www.erdosproblems.com/1139.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1139.lean).
[[../library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139|Lee's theorem]]
enumerates the sequence from index zero, so its denominator at index $k$
is $\log(k+1)$. It imports only Mathlib. Xu's Lean theorem for the
infinite limsup takes an estimate for linear forms in primes as a
hypothesis.

## Current assessment

For each $0<\eta\le1$, Lee's proof constructs arbitrarily long intervals
$(N,N+y]$ with $N\ge y$ and $\log(N+1)\le\eta y$ that contain no term
of the sequence. It chooses residues for small primes by averaging, uses
a second moment estimate for groups of larger primes and assigns a prime
square to each remaining offset. The Chinese remainder theorem then gives
each integer in the interval a proper divisor with two prime factors.
The remaining cofactor supplies at least a third.

Take $k$ with $u_k\le N<u_{k+1}$. Then $u_{k+1}>N+y$ and
$k\le u_k\le N$. For $k\ge2$ the gap divided by $\log k$ therefore
exceeds $1/\eta$. The indices are unbounded since $N\ge y$ and $y$
can be arbitrarily large.

## Other approaches

[[problems/primes/E1139/claims/2026_06_19_price|Liam Price]]
(with GPT Pro) claims the same answer in the only entry on the
erdosproblems.com proof-claims tab. The argument uses the Green--Tao
theorem on linear forms in primes to count prime patterns for a covering
that forces at least three prime factors at every offset.

Linmiao Xu's Lean development, registered in the Palomar registry on 6
October 2026 and recorded on
[[problems/primes/E1139/claims/2026_10_05_xu|Xu's claim page]], claims the
statement by a route of the same shape. The modulus uses $p^2$ for the
primes $p\le z$ and $p$ for $z<p\le y/z$; the offsets still short of two
forced prime factors, which are $1$, the primes, certain semiprimes and
certain prime powers, are covered by prime patterns counted with the
Green--Tao asymptotic for linear forms in primes; and $z\to\infty$. The
development takes that asymptotic as a hypothesis, stated for the fixed
systems of pairwise independent forms the proof uses. Green and Tao's Main
Theorem (2010), unconditional since Green--Tao and Green--Tao--Ziegler
(2012), proves such statements, so the claim page scopes the claim as full,
resting on a published theorem. The match of the hypothesis to that theorem
was checked here by reading the definitions for the one-pattern systems and
by comparing the paired ones with Green and Tao's statement, with the Jacobian
factor of the shared-target field checked by hand; these readings are the
corpus's own, not a review. Without the hypothesis Xu claims that
the limsup is at least some $A>1$, by extending the double covering of
[[problems/integer_sequences/E0689/_index|Problem 689]]. The registry's
comparison for Xu covers only the unconditional theorems.

The erdosproblems.com thread (accessed 2026-10-07) also holds proposals.
A comment of 2026-01-24 reports that a literature search found no nontrivial
lower bound for the gaps. Przemek Chojecki's posts of 26 to 28 January 2026
propose a route through Maynard's form of the Erdős--Rankin construction,
run twice in the residue classes $1$ and $3$ modulo $4$; the post of
2026-01-28 links an undated and unsigned PDF note whose Theorem 1 rests on a
covering lemma in those two classes (its Lemma 1) that the note asserts with
a remark in place of a proof. Terence Tao found it unlikely that the lemma
would be easy, since only half the primes are available for sieving, and the
author replied that they would concentrate on proving it, so no complete
proof was claimed and the note has no claim page. A covering-reduction
framework posted on 2026-04-29 isolates a sparse multi-covering statement as
the open technical point and claims no proof.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/_index|lee_2026_erdos_problem_1139_unbounded_gaps]]
- [[../library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139|lee_2026_erdos_problem_1139_unbounded_gaps / erdos_1139]]

<!-- END problem library links -->
