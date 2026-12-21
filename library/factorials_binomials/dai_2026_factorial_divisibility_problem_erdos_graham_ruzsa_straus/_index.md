---
name: factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus
title: On the factorial divisibility problem of Erdős, Graham, Ruzsa and Straus
desc: |
  Tianyue Dai claims arbitrarily long blocks of factorial divisibilities,
  with any fixed extra factor, using a result of Elias.
license: reserved
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# On the factorial divisibility problem of Erdős, Graham, Ruzsa and Straus

[[factorials_binomials/_index|..]]

[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/erdos_727|erdos_727]]: The Lean statement gives infinitely many factorial witnesses for each
fixed shift of at least two.

[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/lemma_2|lemma_2]]: One congruence on the end of a block of individual central binomial
divisibilities is claimed to suffice for factorial divisibility.

[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/theorem_1|theorem_1]]: Dai claims arbitrary blocks of simultaneous solutions even with an extra
fixed positive integer multiplying the squared factorial.

***

Tianyue Dai, *On the factorial divisibility problem of Erdős, Graham, Ruzsa
and Straus*,
[first draft](https://github.com/Timony2008/erdos-727/blob/v1.0.0/paper/Erdos727.pdf),
dated 17 December 2026,
[release v1.0.0](https://github.com/Timony2008/erdos-727/releases/tag/v1.0.0)
published 16 December 2026 UTC. The
[rights notice](https://github.com/Timony2008/erdos-727/blob/v1.0.0/RIGHTS.md)
reads “Copyright © 2026 Tianyue Dai. All rights reserved.” It covers the
manuscript and Dai's code and excludes the external input by Elias (read
2026-12-20). No file of this source is held.

Dai credits OpenAI Codex with assistance on the argument, code and draft.
Section 2 selects a congruence class within a long interval of integers
$m$ satisfying $m\mid\binom{2m}{m}$. The
[Lean development](https://github.com/Timony2008/erdos-727/blob/v1.0.0/lean/Theorem727.lean)
instead takes two valuation properties from the external development for
Problem 396. The quantitative results of Sections 3–6 are separate.

**Read status.** Claims checked against pp. 1–2, with the transfer argument,
the Lean conclusions, selected steps in `Bridge727.lean` and the author's
modular log on 2026-12-20. The proof was not independently verified.

**Results.**
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/theorem_1|Theorem 1]],
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/lemma_2|Lemma 2]]
and
[[factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/erdos_727|the Lean conclusion]].

**Bears on.**
[[../wiki/problems/factorials_binomials/E0727/_index|Problem 727]],
using an intermediate claim from
[[../wiki/problems/factorials_binomials/E0396/_index|Problem 396]].
