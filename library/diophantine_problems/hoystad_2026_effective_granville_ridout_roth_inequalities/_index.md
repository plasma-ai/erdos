---
name: diophantine_problems/hoystad_2026_effective_granville_ridout_roth_inequalities
title: "Høystad (2026): effective Granville, Ridout and Roth inequalities"
desc: |
  Sigurd Høystad claims an explicit bound on the radical of a squarefree
  binary form at coprime arguments. Its additive error is uniform in the
  coefficients after allowing for their height.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Høystad (2026): effective Granville, Ridout and Roth inequalities

[[diophantine_problems/_index|..]]

[[diophantine_problems/hoystad_2026_effective_granville_ridout_roth_inequalities/effective_granville_additive|effective_granville_additive]]: Høystad states a lower bound for the logarithm of the radical of a
binary form in terms of the height of its argument, with an explicit
additive loss.

***

Sigurd Høystad,
[*Effective Granville, Ridout, and Roth inequalities via whole-value scalar Bézout clearing*](https://github.com/saasom/effective-granville-ridout-roth/tree/c9639a711c8d4546fa6b61c793086f47a74edbe7),
Lean package `GranvilleRidout` 1.0.0, the revision used for Problem 367.
The README credits Gemini Neon and GPT-6.3 Astra with assistance.
`formalization.yaml` gives Apache-2.0, read on 2026-12-20. No file of
this source is held.

The
[[diophantine_problems/hoystad_2026_effective_granville_ridout_roth_inequalities/effective_granville_additive|additive form]]
of the radical bound holds at every height according to the source.
The README describes a proof using the network obstruction in OpenAI's
`EffectiveVojta` modules, without assuming an abc inequality. It reports
12 compatibility edits among 499 imported OpenAI modules.

**Read status.** Claims checked on 2026-12-20 for the additive inequality
in `Solution.lean`. The proof outline was read in the README. The other
endpoints, the proof and its dependencies were not verified here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] uses
  the specialization to $Y\prod_{i=0}^{k-1}(X+iY)$ in
  [[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/radical_consecutive_product_lower|Høystad's radical bound]].
