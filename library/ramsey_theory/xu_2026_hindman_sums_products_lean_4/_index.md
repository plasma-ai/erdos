---
name: ramsey_theory/xu_2026_hindman_sums_products_lean_4
title: Hindman sums and products in Lean 4
desc: |
  Yao Xu formalizes OpenAI's affirmative answer to Hindman's finite
  sums and products question for every finite coloring of the
  positive integers.
license: Apache-2.0
created: 2026-12-22T05:33:55Z
updated: 2026-12-22T05:33:55Z
---

# Hindman sums and products in Lean 4

[[ramsey_theory/_index|..]]

[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 172.

[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/hindman_finite_sums_products|hindman_finite_sums_products]]: For every finite coloring and every $m$, some set of $m$ positive
integers has all its nonempty subset sums and products in one color.

***

Yao Xu, *Hindman sums and products in Lean 4*,
[revision of 10 October 2026](https://github.com/cadamcat/hindman-sums-products-lean4/tree/3064cac5f9133a968482886ab1c7a1d69c16207f).
The project's `AUTHORS.md` credits OpenAI with the mathematical result.
Xu planned, directed and reviewed the formalization. Claude Opus 5.5,
GPT-6 Luna and GPT-6.1 Sol assisted with formalization and review.

**Digest.** Xu proves the
[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/hindman_finite_sums_products|finite sums and products theorem]],
the common-color conclusion of
[[ramsey_theory/openai_2026_monochromatic_finite_sums_products_positive_integers/theorem_1_1|OpenAI's Theorem 1.1]].
A Ramsey argument selects blocks whose products have one color.
Prediction and alignment let the proof arrange that all nonempty
sums of these products have that same color. The proof uses OpenAI's
Lean library for alignment and a cyclic inverse theorem. It uses
concatenation of box norms from Kravitz, Kuca and Leng in place of
the paper's Tao–Ziegler concatenation step.

**Held source.** The
[archive](evidence/assets/erdos_172_formalization.tar.gz)
contains all 101 files of
[cadamcat/hindman-sums-products-lean4](https://github.com/cadamcat/hindman-sums-products-lean4/tree/3064cac5f9133a968482886ab1c7a1d69c16207f)
at `3064cac5f9133a968482886ab1c7a1d69c16207f`, including `LICENSE`,
`NOTICE`, `AUTHORS.md` and `THIRD_PARTY.md`. Xu's project uses
Apache-2.0 (`LICENSE` and `CITATION.cff`, read 22 December 2026).
Xu identifies adaptations from OpenAI's Lean library and credits the
[Formal Conjectures Authors](https://github.com/google-deepmind/formal-conjectures/tree/9d259649abe0b02d7a25f7589b872db679b35e21)
for the catalog statement copied into two separate audit files.

The [[ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/_index|reproduction instructions]]
give the separate dependency fetch and offline check. The imported
sources include Mathlib,
[OpenAI's Lean library](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean)
and PrimeNumberTheoremAnd, all under Apache-2.0. The pinned StrongPNT
tree lacks a root license file. All seven imported StrongPNT modules
are additions from OpenAI's compatibility patch. The
[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/verify/replay_receipt|receipt]]
records the revisions, patches and build configuration.

**Read status.** Proof verified for
`HindmanSumsProducts.hindman_finite_sums_products`.
The kernel replay and the
[[ramsey_theory/xu_2026_hindman_sums_products_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover the Lean proof and the finite common-color
statement. They leave the written proof and the preprint's additional
separation and distinctness assertions unchecked.

**Bears on.** The theorem answers
[[../wiki/problems/ramsey_theory/E0172/_index|Problem 172]]
for every finite size and every finite coloring.
