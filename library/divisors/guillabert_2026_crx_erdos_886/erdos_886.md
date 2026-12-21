---
name: divisors/guillabert_2026_crx_erdos_886/erdos_886
title: Erdos886.erdos_886
desc: |
  Guillabert's Lean theorem states that for each $\epsilon>0$ all large
  $n$ have boundedly many divisors in the upper window of length
  $n^{1/2-\epsilon}$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** [[divisors/guillabert_2026_crx_erdos_886/_index|Guillabert]],
`Solution.lean`, `Erdos886.erdos_886` and `Erdos886Divisors`.

**Statement.** For every real $\epsilon>0$ the theorem asserts the
existence of a natural number $K$ such that, for all sufficiently large
positive integers $n$, at most $K$ positive divisors $d$ of $n$ satisfy
$\sqrt n<d<\sqrt n+n^{1/2-\epsilon}$.

**Proof pointer.** `Erdos886Route.main` in `Derivations.lean` takes a
joint radical bound as a hypothesis. `Solution.lean` supplies OpenAI's
unrefereed `jointRadicalBound`. The proof considers ratios of divisors
to the least one. For $k=\lceil4/\epsilon\rceil+1$, a $k$-tuple of
ratios avoiding a fixed nonzero polynomial $P$ would bound $\log n$.
If more than $\deg P$ ratios other than one were available, polynomial
interpolation on the product of the ratio sets would give such a tuple.
The claimed bound is $\deg P+1$.

**Read status.** Claims checked. The statement, the final application and
the choice of parameters and ratios were read on 2026-12-20. No proof
verification or build.

**Bears on.** This is the affirmative statement of
[[../wiki/problems/divisors/E0886/_index|Problem 886]].
