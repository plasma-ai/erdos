---
name: analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_sharp_upper
title: "Erdos995.erdos995_sharp_upper"
desc: |
  Høystad claims the almost sure $o(N\sqrt{\log N})$ bound for all
  sequences of positive integers and all real square-integrable functions.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** For any sequence $(n_j)_{j\ge0}$ of positive integers and
any real function $f$ in $L^2([0,1])$, Høystad claims

$$
\sum_{j=0}^{N-1} f(\{\alpha n_j\})=o(N\sqrt{\log N})
$$

for Lebesgue-almost every $\alpha\in[0,1]$. The sequence may repeat and
the integral of $f$ is unrestricted.

**Source.**
[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/_index|Høystad]],
version 1.0.1, `Erdos/Problem995/Final.lean`, line 45, with `partialSum`
in `Defs.lean`.

**Proof.** See `ae_partialSum_log` in `Upper.lean`, which uses estimates
for the excess over a cutoff at dyadic lengths for a countable sequence
of cutoffs tending to zero after normalization.

**Read status.** Claims checked. The theorem and the start of the proof
in `Upper.lean` were read on 2026-12-20 without a Lean replay.

**Bears on.** This is the upper bound in the growth question of
[[../wiki/problems/discrepancy/E0995/_index|Problem 995]].
