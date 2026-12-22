---
name: divisors/xu_2026_erdos_1054_lean/small_ratio_count_le_cubic
title: Erdos1054.Palomar.small_ratio_count_le_cubic
desc: |
  Xu proves a uniform upper bound of $C\delta^3 X$ on the count of
  represented $n\le X$ with $f(n)\le\delta n$.
created: 2026-12-22T03:14:38Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.** [[divisors/xu_2026_erdos_1054_lean/_index|Linmiao Xu]],
`erdos-1054/Challenge.lean`, Section 3, and `erdos-1054/Solution.lean`,
lines 234–275, in `Erdos1054.Palomar`.

**Statement.** Let $f$ be the
[[divisors/xu_2026_erdos_1054_lean/limsup_on_every_density_one|least modulus]]
for sums of initial segments of divisors, set to zero on unrepresented
inputs. There is a constant $C>0$ such that for every real $\delta>0$
and every integer $X\ge0$,

$$
\#\{n\le X:0<f(n)\le\delta n\}\le C\delta^3 X.
$$

The corresponding upper density is at most $C\delta^3$
(`small_ratio_upper_density_le_cubic`). For any set $S$ on which
$f(n)=o(n)$, the represented members of $S$ have density zero among
all integers (`littleO_on_subtype_imp_represented_density_zero`).

**Proof pointer.** In `erdos-1054/Proofs/SmallRatioKovac1054.lean`,
each counted $n$ has $m=f(n)\le\delta X$. If the prefix ends at $m/e$,
then $\sum_{r\mid m,\,r\ge e}1/r=n/m\ge1/\delta$. The sum of the
squares of these divisor sums over $1\le m\le\delta X$ and $e\mid m$
is $O(\delta X)$, giving the other factor $\delta^2$ in the count.
For fixed $\delta$, all but finitely many represented members of $S$
meet this bound on the ratio. Now let $\delta$ decrease to zero.

**Read status.** Proof verified for all three Section 3 targets by
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/replay_receipt|kernel replay]]
on 22 December 2026. The
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
checks that the count excludes zeros and that the bound holds for every $X$.

**Bears on.** [[../wiki/problems/divisors/E1054/_index|Problem 1054]].
The bound limits how many represented inputs can belong to a set
on which the ratio tends to zero.
