---
name: problems/primes/E1139
title: Problem 1139
desc: |
  Asks whether the sequence $u_1<u_2<\cdots$ of integers with at most two prime
  factors has $\limsup (u_{k+1}-u_k)/\log k=\infty$.
tags:
- Number theory
- Primes
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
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
($\Omega(n)\le2$) read the wording, and the claimed construction uses it,
counting a forced square factor $p^2$ as two prime factors.

**Status.** [[problems/primes/E1139/claims/2026_06_19_price|Liam Price]]
(with GPT Pro) and
[[problems/primes/E1139/claims/2026_10_05_xu|Linmiao Xu]] claim an
affirmative answer using the Green--Tao theorem on linear forms in primes.
[[problems/primes/E1139/claims/2026_11_24_lee|Bruce Lee]] claims the same
result using elementary sieve estimates. Bloom's catalog labeled the problem
OPEN (page last edited 23 January 2026).

**Source.** [erdosproblems.com/1139](https://www.erdosproblems.com/1139),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1139,
https://www.erdosproblems.com/1139.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1139.lean).
Xu's Lean theorem takes the linear-forms estimate as a hypothesis.
Lee's development imports only Mathlib.

## Current assessment

The erdosproblems.com formulation (accessed 2026-09-04; thread accessed
2026-10-07) asks whether the gaps between consecutive integers with at most two
prime factors exceed every constant multiple of $\log k$ infinitely often, $k$
the index; erdosproblems.com states the problem without commentary. Price's
claim is the only entry on the erdosproblems.com proof-claims tab, and its page
records the route (a Chinese-remainder modulus making $N+n$ have at least three
prime factors for every offset $n\le Y$, with the Green--Tao theorem on linear
equations in primes behind the covering) and its standing: a thread comment
reports a screening check with no issues found, which is not a review, and
erdosproblems.com did not accept it.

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

Lee's
[[../library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139|construction]]
also uses the Chinese remainder theorem. It chooses small-prime residues
by averaging, treats groups of larger primes by a second moment estimate
and assigns a prime square to each remaining offset. The aim is to give
each integer in the interval a proper divisor with two prime factors.
Palomar's challenge for Lee includes the infinite limsup.

The thread also holds proposals that are not claims and have no claim page.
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

**Search scope.** The erdosproblems.com problem page, its thread and its
proof-claims tab, and the formal-conjectures statement file at the pinned
commit. The two Palomar entries and the corresponding Lean developments
were also consulted, Lee's on 20 December 2026. Neither Lean proof was
replayed here. There was no wider literature survey.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/_index|lee_2026_erdos_problem_1139_unbounded_gaps]]
- [[../library/primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139|lee_2026_erdos_problem_1139_unbounded_gaps / erdos_1139]]

<!-- END problem library links -->
