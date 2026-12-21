---
name: integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/r1_main
title: The discrete reduction of the density question
desc: |
  Reduces the density statement to covering a divisor distribution by
  balanced cubes and a finite-group progression bound.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.** `OMA.R_Erdos536_erdos_536_R1.main` in
[[integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/_index|Wijaya's Lean file]],
line 345, copied from
[the reduction submitted by MrSeizy](https://github.com/lefttosolve2/open-math-agents/pull/7573)
on 27 November 2026, `reductions/Erdos536.erdos_536.R1.lean`, line 341.
Wijaya credits AndrewG179. The original file names neither account.

**Statement.** The following two conditions imply the density conclusion
of
[[integer_sequences/wijaya_2026_pairwise_equal_least_common_multiples_dense_sets/main_result|the main result]].
Write $W=(\mathbb Z/3\mathbb Z)^h$.

1. For every $h\ge0$ and $\eta>0$ there are an integer $Q>0$ and a finite
   family of injections $c:W\to\{d:d\mid Q,\ d>0\}$ of nonnegative masses
   $m_c$ totaling at most one. For all $w$, $c(0)/2\le c(w)\le2c(0)$.
   When $x+y=2z$ the three pairwise least common multiples of
   $c(x),c(y),c(z)$ agree. Put $q(d)=\sum_c m_c|c^{-1}(d)|/|W|$. The
   required overlap is
   $\sum_{d\mid Q}\min(\varphi(Q)/(dQ),q(d))\ge1-\eta$.
2. For every $\alpha>0$ there is an $h$ for which each subset of $W$
   with no nontrivial three-term progression has size at most $\alpha|W|$.

**Proof pointer.** In the absence of an lcm triangle, each section of $A$
on a dilated cube is progression-free. The proof chooses
$\alpha=\varepsilon/16$ and $\eta=\varepsilon/4$, then counts complete
blocks of reduced residues with an error independent of $N$. The source
derives the second condition from Roth's theorem. The first is the
hypothesis supplied by Wijaya.

**Read status.** Claims checked against `H1`, `H2`, `roth_bound` and
`main` on 2026-12-20. The counting proof was not verified.
