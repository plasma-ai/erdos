---
name: analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_general_lower
title: "Erdos995.erdos995_general_lower"
desc: |
  Høystad claims a lacunary counterexample for every real
  $b(N)=o(\sqrt{\log N})$ at the scale $N\max(1,b(N))$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Given $b:\mathbb N\to\mathbb R$ with
$b(N)=o(\sqrt{\log N})$, Høystad claims there are
$n:\mathbb N\to\mathbb N$, with $n_{j+1}>c n_j$ eventually for some
$c>1$, and a real $f\in L^2([0,1])$ of integral zero such that for
Lebesgue-almost every $\alpha\in[0,1]$,

$$
\limsup_{N\to\infty}
\frac{\sum_{j=0}^{N-1} f(\{\alpha n_j\})}{N\max(1,b(N))}=+\infty.
$$

**Source.**
[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/_index|Høystad]],
version 1.0.1, `Erdos/Problem995/Final.lean`, line 51, and `Defs.lean`.

**Proof.** In `Lower.lean`, `exists_large_partialSums` chooses the
stage parameters from $b$, centers the spike function and uses successful
trials to give arbitrarily large normalized sums. In `Final.lean`,
`limsup_of_bounds` gives the conclusion.

**Read status.** Claims checked. The statement and parts of the final
construction were read on 2026-12-20 without a Lean replay.

**Bears on.** This would show sharpness in
[[../wiki/problems/discrepancy/E0995/_index|Problem 995]], with a pair
that may depend on the chosen scale.
