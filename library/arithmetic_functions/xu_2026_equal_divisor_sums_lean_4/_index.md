---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4
title: "equal-divisor-sums-lean4: A Lean 4 proof of Erdős Problem 824"
desc: |
  Yao Xu proves in Lean that the number of coprime pairs $1\le a<b<x$
  with equal divisor sums exceeds $x^{2-\varepsilon}$ for every fixed
  $\varepsilon>0$ and all sufficiently large $x$.
license: Apache-2.0
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

# equal-divisor-sums-lean4: A Lean 4 proof of Erdős Problem 824

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824|erdos_824]]: The number of coprime pairs $1\le a<b<x$ with equal sums of positive
divisors exceeds $x^{2-\varepsilon}$ for every fixed $\varepsilon>0$
and all sufficiently large integers $x$.

[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 824.

***

**Source.** Yao Xu (`cadamcat`),
[equal-divisor-sums-lean4](https://github.com/cadamcat/equal-divisor-sums-lean4/tree/6280393739de142f3c54160ce7083110ed55f194),
version 1.0.0, 14 October 2026. The verified revision of
`cadamcat/equal-divisor-sums-lean4` is
`6280393739de142f3c54160ce7083110ed55f194`.

**Credit.** Xu's
[authorship statement](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/AUTHORS.md)
credits Shisheng Li and Zhong Zhuang with the mathematics. Their
[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_3|reduction]]
follows Paul Pollack and Carl Pomerance. Their
[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_4|argument for the supply of primes]]
adapts OpenAI's
[[arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2|weighted dilation graph argument]]
from $p-1$ to $p+1$. Xu claims formalization credit and reports
assistance from Claude Code and Codex.

**Digest.** The
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824|theorem]]
gives the strict lower bound for all sufficiently large natural cutoffs.
Xu ports Li and Zhuang's conditional Lean proof and proves the required
supply of primes with smooth successors inside the development. The
final theorem has no supply hypothesis.

**Files and license.** The
[archive](evidence/assets/erdos_824_formalization.tar.gz) holds all 1,007
files of the pinned tree without omissions. The project `LICENSE` and
`CITATION.cff` give Apache-2.0. The archive preserves `NOTICE` and
[`THIRD_PARTY.md`](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/THIRD_PARTY.md).
The definition and statement follow Google DeepMind's Formal Conjectures.
The `Erdos821/` modules come from Xu's
[totient-fibers-lean4](https://github.com/cadamcat/totient-fibers-lean4/tree/dfce35707a67fce7362cb2bd95af8b80a0b0373e).
Both sources use Apache-2.0. The port in `Erdos824/LiZhuang/` retains
the source headers and MIT license of
[Li and Zhuang's code](https://github.com/daizisheng/erdos-824/tree/b4b7099bb8ab9c1c7fc61dae18a73cdbe503fe5a),
copyright 2026 Shisheng Li and Zhong Zhuang. The licenses and notices
were read on 22 December 2026. The build fetches Mathlib and
[OpenAI's Lean library](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean)
separately.

**Read status.** Proof verified for `Erdos824.erdos_824` by
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.34.1` and two graded statement reviews on 22 December 2026.
The
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/grade|first review]]
covered the problem and claim excerpts. The
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/grade|second review]]
also covered the full statement on the result page. The
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/_index|evidence]]
includes the [replay script](evidence/util/replay.sh) and a
[separate check of the counting function](evidence/util/CompareH.lean).
The selected theorem proves the pair count. Neither the supply estimate
nor a theorem on Problem 821 was a separate comparison target.

**Bears on.**
[[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]],
including the formulation with a real cutoff.
