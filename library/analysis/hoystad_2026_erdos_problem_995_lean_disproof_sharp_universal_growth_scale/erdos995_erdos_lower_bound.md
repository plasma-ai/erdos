---
name: analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_erdos_lower_bound
title: "Erdos995.erdos995_erdos_lower_bound"
desc: |
  Høystad claims one centered example with infinite normalized limsup for
  every positive loss in the double-logarithm exponent.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** The theorem claims a sequence $n:\mathbb N\to\mathbb N$
with $n_{j+1}>c n_j$ eventually for some $c>1$ and a real mean-zero
$f\in L^2([0,1])$ such that for each $\varepsilon>0$ and
Lebesgue-almost every $\alpha\in[0,1]$,

$$
\limsup_{N\to\infty}
\frac{\sum_{j=0}^{N-1}f(\{\alpha n_j\})}
     {N(\log\log N)^{1/2-\varepsilon}}=+\infty.
$$

**Source.**
[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/_index|Høystad]],
version 1.0.1, `Erdos/Problem995/Final.lean`, line 78, and `Defs.lean`.

**Proof.** The proof takes the pair given by `exists_large_partialSums`
for $\sqrt{\log\log N}$ and compares the denominators once $\log\log N$
is at least one.

**Read status.** Claims checked. The statement and comparison were read
on 2026-12-20 without a Lean replay.

**Bears on.** This is the lower estimate attributed to Erdős in
[[../wiki/problems/discrepancy/E0995/_index|Problem 995]].
