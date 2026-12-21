---
name: integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial
title: Good sequences eventually exceed every power
desc: |
  For each good sequence and each natural k, the nth modulus eventually
  exceeds the kth power of n.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Statement.**
[[integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/_index|Kruer and Kohlmeyer]],
`Main.lean`, `Sieve1101.Finish.superpolynomial` (line 13417). For every
$u:\mathbb N\to\mathbb N$ satisfying `Erdos1101.IsGood` and each
$k\in\mathbb N$, one has $u_n>n^k$ for all sufficiently large $n$.
Here goodness requires strict increase, pairwise coprimality, summable
reciprocals and the eventual bound of
[[../wiki/problems/integer_sequences/E1101/_index|Problem 1101]] for every
$\epsilon>0$ and every gap with left endpoint below $x$. The index starts
at zero and $t_x$ counts factors, so reindexing preserves the conclusion
by taking a larger power. The lemma `modulus_ge_two` excludes $0$ and $1$.

**Proof pointer.** If $u_n\le n^k$ infinitely often, `blocks` produces,
for some $\epsilon>0$ and infinitely many $r$, a block $b+1,\ldots,b+h$
of excluded integers with $1\le b<\prod_{i<r}u_i$ and
$h\ge(1+\epsilon)r/\prod_i(1-1/u_i)$. The argument uses a finite Fourier
estimate and a lattice obstruction. This contradicts `no_large_blocks`.
The final `target` uses `no_polynomial`, which absorbs a constant factor
by increasing the exponent.

**Read status.** Claims checked on 2026-12-20 against the definitions,
the closing steps and the target. The audit patch in
[conjectures-tasks](https://github.com/conjectures-io/conjectures-tasks)
changes the form of the question in `1101.lean` and leaves `IsGood`
unchanged. The full proof was not checked.
