---
name: additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers
desc: |
  The Lean proof posted by Xihe Qiu establishes the integer sum-product
  bound with exponent $2-\epsilon$ using entropy and arithmetic estimates.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T03:05:59Z
---

# additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 52.

[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/integer_sum_product|integer_sum_product]]: The sum-product bound holds for all finite integer sets, including
the empty set, when $0<\epsilon<1$.

[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/sum_product_all_positive|sum_product_all_positive]]: States the integer sum-product estimate for every positive exponent loss
on nonempty finite sets.

***

Xihe Qiu ([jxzd123452](https://github.com/jxzd123452)),
[*The Erdős–Szemerédi sum–product bound for finite sets of integers*](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000108&version=1),
[release v11](https://github.com/jxzd123452/erdos-52-lean/releases/tag/v11)
of 14 December 2026 on Lean 4.34.1 and the
[Lean 4.35.0 port](https://github.com/jxzd123452/erdos-52-lean/tree/82bf06a5a58cb4b6a9390ceec41bb42fb70d13ef)
registered by Palomar on 18 December. The submission names `jxzd123452`
as author and maintainer and credits OpenAI Codex and Antigravity with
work on the mathematics and the Lean proofs.

The
[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/integer_sum_product|registered theorem]]
proves the bound in
[[../wiki/problems/additive_combinatorics/E0052/_index|Problem 52]]
for $0<\epsilon<1$ with a single constant for all finite sets. The
[[additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/sum_product_all_positive|nonempty-set form]]
allows every $\epsilon>0$.

**Held source.** The
[archive](evidence/assets/erdos_52_formalization.tar.gz) contains the
whole tree of `jxzd123452/erdos-52-lean` at the registered commit
`82bf06a5a58cb4b6a9390ceec41bb42fb70d13ef`. It includes 585 OpenAI
modules under `OAI/`. The port is described in `PORT.md`. Both `LICENSE`
and `OPENAI-LICENSE.txt` give Apache-2.0 (read 2026-12-22). The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline.

**Read status.** Proof verified for `Erdos52Registry.integer_sum_product`
by the [kernel replay](evidence/verify/replay_receipt.md) and
[graded statement review](evidence/verify/statement_fidelity/grade.md)
of 2026-12-22. The review also verifies the elementary deduction for
$\epsilon\ge1$ on nonempty sets. The separate Lean declaration
`Erdos52.sum_product_all_positive` was outside the replay.
