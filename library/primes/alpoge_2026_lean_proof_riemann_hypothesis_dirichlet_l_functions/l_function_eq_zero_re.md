---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re
title: "LFunction_eq_zero_re: the Riemann hypothesis for every Dirichlet L-function"
desc: |
  For every modulus N >= 1 and every Dirichlet character chi mod N, primitive
  or not, every zero of L(s, chi) with 0 < Re s < 1 has real part 1/2.
created: 2026-11-25T05:15:46Z
updated: 2026-11-29T04:09:10Z
---

***

**Source.** `theorem LFunction_eq_zero_re` in `src/Main.lean` of the
development on the
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
with its type `DirichletLZerosOnLine` defined in `src/Statements.lean`; the
theorem's name and type and the definition are the same at both of the
card's commits.

**Read status.** Claims checked: the statement was read against the
definition in `src/Statements.lean` and Mathlib's definitions of
`DirichletCharacter.LFunction` and `riemannZeta`; the proof was not read,
and nothing was built here.

## Statement

For every integer $N\ge1$, every Dirichlet character $\chi$ modulo $N$ with
complex values and every complex $s$ with $0<\operatorname{Re}s<1$ and
$L(s,\chi)=0$, $\operatorname{Re}s=1/2$. Here $L(s,\chi)$ is Mathlib's
`DirichletCharacter.LFunction χ s`, the continuation of
$\sum_{n\ge1}\chi(n)n^{-s}$ for $\chi$ itself, so the statement covers every
character, primitive or not, and for $N=1$ the Riemann zeta function.

The declaration's header, quoted from `src/Main.lean`, and the header of the
definition its type names, quoted from `src/Statements.lean`, read as follows;
the statement above gives the definition's body in mathematical words.

```lean
theorem LFunction_eq_zero_re : DirichletLZerosOnLine

def DirichletLZerosOnLine : Prop
```

## Standing

Accepted on the public verification records named on the source card,
without a rebuild or kernel replay here. For this theorem the record is the
kernel checks, the axiom report and the independent rebuild on Sutherland's
page; the joint certification of the Lean FRO and the Mathlib Initiative
does not discuss it.

## Bears on

- [[../wiki/problems/additive_bases/E0010/_index|Problem 10]]: Johnston and
  Trudgian's preprint claims two primes and six powers of $2$ under the
  generalized Riemann hypothesis, which its proof uses only for Dirichlet
  $L$-functions, and so claims them without hypothesis; its proof was not
  checked here. The problem asks for one prime, so nothing is decided.
- [[../wiki/problems/diophantine_problems/E0676/_index|Problem 676]]:
  Zeraoulia's preprint claims that only finitely many integers lack the form
  $ap^2+b$, under the generalized Riemann hypothesis for Dirichlet
  $L$-functions, and so claims it without hypothesis, a pending full claim;
  its derivation is disputed in the erdosproblems.com thread and was not
  checked here.
- [[../wiki/problems/integer_sequences/E0695/_index|Problem 695]]: Lamzouri,
  Li and Soundararajan's Corollary 1.2, the bound $(\varphi(q)\log q)^2$ for
  the least prime in a reduced residue class modulo $q>3$, proved under the
  generalized Riemann hypothesis for Dirichlet $L$-functions and the Riemann
  hypothesis, holds unconditionally; with it, Erdős's and Ford, Konyagin and
  Luca's deduction for the chain of least primes gives $\log p_k=O(2^k)$, and
  the page records the arithmetic, with no native claim.
- [[../wiki/problems/discrete_geometry/E0769/_index|Problem 769]]: Korsky's
  manuscript claims the polylogarithmic form of its upper bound, a pending
  partial claim, under the generalized Riemann hypothesis for Dirichlet
  $L$-functions, and so claims it without hypothesis; its proof was not
  checked here.
- [[../wiki/problems/integer_sequences/E0770/_index|Problem 770]]: the bound
  in the notes of Korsky's proof-claim post, claimed under the same
  hypothesis, would answer the third question for every fixed $\epsilon>0$, a
  pending partial claim on the unrefereed argument of his manuscript as
  applied in the notes; the note results/0770 of Manan Gupta's erdos-notes
  collection claims it with every constant $A>4$, under this hypothesis and
  the Riemann hypothesis, crediting the deduction to Korsky, another pending
  partial claim. The argument is credited to Korsky for the subgroup and
  product-counting argument and to Lamzouri, Li and Soundararajan's Theorem
  1.1 for the analytic input. By the dates, the product count with a
  character-nonresidue bound is Korsky's; the subgroup step is in Erdős's
  1974 lemma and Zeng's claim of 24 July 2026. Following the note's argument,
  through that refereed theorem, part (2), which this theorem and
  `riemannHypothesis` discharge, Plasma AI's native claim L293, at tier 1,
  proves the note's bound. Dillon MacKenzie's preprint of 21 November 2026
  ([[../wiki/problems/integer_sequences/E0770/claims/2026_11_21_mackenzie|its claim page]])
  states the answer yes to the third question by another route, a bound for
  the least prime primitive root under this hypothesis, which it says
  Alpöge's proof supplies; its proof was not checked here.
- [[../wiki/problems/integer_sequences/E0820/_index|Problem 820]]: Fan and
  Pollack's golden-ratio lower bound for the shifted-prime divisor function,
  proved under the generalized Riemann hypothesis for Dirichlet
  $L$-functions, holds unconditionally, a pending partial claim on the lower
  growth constant.
- [[../wiki/problems/integer_sequences/E0985/_index|Problem 985]]: McGown,
  Treviño and Trudgian's Theorem 1, proved under the generalized Riemann
  hypothesis, holds unconditionally: every prime $p>2791$ has a prime
  primitive root below $\sqrt p-2$. With a direct check of the odd primes
  through $2791$ it answers the modified Statement, a pending full claim.

The row for Problem 770 names a native claim of this corpus. A search of
2026-11-25 for earlier statements covered the corpus's own library and the
problem's sources, the cached erdosproblems.com pages and threads, arXiv,
the formal-conjectures files, the community database, public repositories
of AI-assisted work, and GitHub's public repositories and code on the
problem; it did not cover MathSciNet, zbMATH, books or the survey
literature outside the library. It found no statement of a polylogarithmic
bound for $h(n)$ before Korsky's post, and none of that bound with an
explicit constant, or with its hypotheses discharged by the Lean theorems,
before the note. The card of L293 records what
it found. No claim of priority is made for L293.
