---
name: divisors/xu_2026_erdos_1054_lean/quantitative_odd_sharp_second_moment_logarithmic_endpoint
title: quantitative_odd_sharp_second_moment_logarithmic_endpoint
desc: |
  For all real $A\ge1$ the odd $n$ with $f(n)>An$ have lower density
  at least $c/[A^3(1+\log A)^4]$ with one absolute $c>0$.
created: 2026-12-22T03:14:38Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.** [[divisors/xu_2026_erdos_1054_lean/_index|Linmiao Xu]],
`erdos-1054/Challenge.lean`, Section 2, and `erdos-1054/Solution.lean`,
lines 150–232, in `Erdos1054.Palomar`.

**Statement.** Let $f$ be the
[[divisors/xu_2026_erdos_1054_lean/limsup_on_every_density_one|least modulus]]
for sums of initial segments of divisors. There is a constant $c>0$
such that for every set $S$ missing only $o(X)$ odd integers through
$X$ and every real $A\ge1$,

$$
\liminf_{X\to\infty}
\frac{\#\{n\le X:n\in S,\ n\text{ odd},\ f(n)>An\}}{X}
\ge\frac{c}{A^3(1+\log A)^4}.
$$

The denominator counts all positive integers through $X$. In
`quantitative_odd_sharp_second_moment_logarithmic_endpoint_eventual_count`
the count itself is at least $cX/[A^3(1+\log A)^4]$ for all sufficiently
large natural $X$, with a possibly smaller absolute constant. The cutoff
may depend on $S$ and $A$. For each real $\varepsilon>0$,
`quantitative_odd_almost_full_three_plus_epsilon` gives a lower density
of at least $c_\varepsilon/A^{3+\varepsilon}$ with $c_\varepsilon>0$.
`quantitative_odd_pure_power_six` gives $c'/A^6$ with $c'>0$ absolute.

**Proof pointer.** If the last divisor used is $d$ and $e=m/d$, pairing
divisors of $m$ gives $n/m=\sum_{r\mid m,\,r\ge e}1/r$. In
`erdos-1054/Proofs/SecondMoment1054.lean` a sieve handles bounded $e$,
and a second moment of this sum over pairs $e\mid m$ bounds contributions
from larger $e$ with $m\le An$. `SharpSecondMoment1054.lean` chooses
the cutoff for $e$ of order $A^3(1+\log A)^4$. Omitting $o(X)$ odd
integers does not change the lower density.

**Read status.** Proof verified for all four Section 2 targets by
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/replay_receipt|kernel replay]]
on 22 December 2026. The
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
checks the normalization and the dependence of the constants and cutoffs.
These bounds give no optimality assertion.

**Bears on.** [[../wiki/problems/divisors/E1054/_index|Problem 1054]].
For each fixed $A$, arbitrarily large odd witnesses survive in every
set of natural density one.
