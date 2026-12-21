---
name: analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/erdos995_disproof
title: "Erdos995.erdos995_disproof"
desc: |
  Høystad claims the negation of the universal almost-everywhere
  $o(N\sqrt{\log\log N})$ bound for centered square-integrable functions.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Let $S_N(\alpha)=\sum_{j<N} f(\{\alpha n_j\})$ with
indices starting at zero. The theorem negates the assertion that
$S_N=o(N\sqrt{\log\log N})$ for Lebesgue-almost every $\alpha\in[0,1]$
for every sequence $n:\mathbb N\to\mathbb N$ with $n_{j+1}>c n_j$
eventually for some $c>1$, and every real $f$ square-integrable on
$[0,1]$ with integral zero there.

**Source.**
[[analysis/hoystad_2026_erdos_problem_995_lean_disproof_sharp_universal_growth_scale/_index|Høystad]],
version 1.0.1, `Erdos/Problem995/Final.lean`, line 61, with
`Erdos995Statement` in `Defs.lean`.

**Proof.** The proof uses `exists_large_partialSums` with
$b(N)=\sqrt{\log\log N}$. At arbitrarily large $N$ the construction
would force at least twice the proposed scale, contradicting little-o.

**Read status.** Claims checked. The definitions, theorem and last
contradiction were read on 2026-12-20 without a Lean replay.

**Bears on.** The centered counterexample suffices for
[[../wiki/problems/discrepancy/E0995/_index|Problem 995]] after discarding
a finite initial segment of the sequence.
