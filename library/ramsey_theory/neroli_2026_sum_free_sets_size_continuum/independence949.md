---
name: ramsey_theory/neroli_2026_sum_free_sets_size_continuum/independence949
title: E949.independence949 in Lean
desc: |
  Claims that satisfiability of ZFC implies satisfiability both with
  the first-order avoidance sentence and with its negation.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.**
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/_index|Neroli's development]],
`Lean/Sentence949.lean`, definitions `avoidSumF` through `Independence949`,
and `Lean/Erdos949.lean`, theorem `E949.independence949`. For each complete
ordered field $R$ within the model, `sentence949` asks that for every
$S\subseteq R$ disjoint from $S+S$ some $A\subseteq R$ equipotent to $R$
misses $S$ together with $A+A$. Both sums include repeated terms.
The theorem states that if ZFC has a model then both ZFC with that
sentence and ZFC with its negation have models.

**Proof pointer.** `Erdos1127/Syntax.lean` defines `Consistent` as
satisfiability. `erdos949` pairs `CH.positive` with `negative`. The latter
uses `independence_of_preparation` with `prepared`, which takes no
consistency hypothesis. The package incorporates an adaptation of
Chucheng Xiang's forcing library. Its target concerns models in Lean's
foundations. The paper's
[[ramsey_theory/neroli_2026_sum_free_sets_size_continuum/corollary_8_1|Corollary 8.1]]
states the relative independence conclusion in ordinary set theory.

**Read status.** Claims checked. The listed definitions and final theorem
and applications were read on 2026-12-20. The underlying development and
the identification of the encoded sentence with the question about
$\mathbb R$ were not independently verified. No code was built.
