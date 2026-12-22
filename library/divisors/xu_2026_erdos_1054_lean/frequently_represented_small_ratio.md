---
name: divisors/xu_2026_erdos_1054_lean/frequently_represented_small_ratio
title: Erdos1054.Palomar.frequently_represented_small_ratio
desc: |
  Xu proves that $f(n)/n$ has liminf zero along the represented integers.
created: 2026-12-22T03:14:38Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.** [[divisors/xu_2026_erdos_1054_lean/_index|Linmiao Xu]],
`erdos-1054/Challenge.lean`, Section 4, and `erdos-1054/Solution.lean`,
lines 279–295, in `Erdos1054.Palomar`.

**Statement.** Let $f$ denote the
[[divisors/xu_2026_erdos_1054_lean/limsup_on_every_density_one|least modulus]]
and $\sigma(m)$ the sum of all positive divisors of $m$. For $m\ge1$,
$0<f(\sigma(m))\le m$ (`f_sigma_le`). For every real $\varepsilon>0$
and natural $B$, some $n\ge B$ satisfies $0<f(n)<\varepsilon n$.

**Proof pointer.** The full divisor list is an allowed initial segment.
`erdos-1054/Proofs/AliquotEquivalence1054.lean` uses the unboundedness
of $\sigma(m)/m$ to obtain the witnesses. For instance, choosing $m=k!$
gives $\sigma(m)/m=\sum_{d\mid m}1/d\ge\sum_{j=1}^k1/j$. Then
$n=\sigma(m)$ exceeds the prescribed cutoff for large $k$ and
$f(n)/n\le m/\sigma(m)$ tends to zero.

**Read status.** Proof verified for both targets by
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/replay_receipt|kernel replay]]
on 22 December 2026. The
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
checks that the witnesses are represented and arbitrarily large.

**Bears on.** [[../wiki/problems/divisors/E1054/_index|Problem 1054]].
The ratio has arbitrarily small positive values as well as infinite limsup.
