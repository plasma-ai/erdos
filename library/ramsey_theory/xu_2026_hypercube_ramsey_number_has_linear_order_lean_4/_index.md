---
name: ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4
title: The hypercube Ramsey number has linear order, in Lean 4
desc: |
  Yao Xu formalizes OpenAI's proof that the two-color Ramsey number
  of the $n$-dimensional cube is at most $C2^n$ for a single absolute
  constant $C$ and every $n\ge0$.
license: Apache-2.0
created: 2026-12-22T04:33:25Z
updated: 2026-12-22T04:33:25Z
---

# The hypercube Ramsey number has linear order, in Lean 4

[[ramsey_theory/_index|..]]

[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/erdos_181|erdos_181]]: A single positive constant $C$ gives $R(Q_n)\le C2^n$ for every
$n\ge0$. The monochromatic copy of the cube need not be induced.

[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 181.

***

Yao Xu, *The hypercube Ramsey number has linear order, in Lean 4*,
[version 1.0.0](https://github.com/cadamcat/hypercube-ramsey-lean4/tree/v1.0.0),
8 October 2026. The release's `AUTHORS.md` credits OpenAI with the
mathematical result. Xu directed and reviewed the formalization.
Claude Opus 5.5 coordinated the work and wrote the proof outline.
GPT-6 Luna and GPT-6.1 Sol wrote most of the Lean proofs. Claude
Opus 5.5 and Gemini 3.8 Flash also contributed proofs.

**Digest.** Xu's
[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/erdos_181|linear bound]]
formalizes
[[ramsey_theory/openai_2026_hypercube_ramsey_number_has_linear_order/theorem_1_1|OpenAI's Theorem 1.1]].
OpenAI's Lean library supplies finite Ramsey bounds and the reduction
to a sequence of bipartite colorings without monochromatic cubes.
Xu's development rules out such a sequence by controlling the two
color densities and embedding the cube one parity class at a time.

**Held source.** The
[archive](evidence/assets/erdos_181_formalization.tar.gz) holds all
773 files of
[cadamcat/hypercube-ramsey-lean4](https://github.com/cadamcat/hypercube-ramsey-lean4/tree/ad206e1bf8240c28b538dfe72f10364cbc1591da)
at `ad206e1bf8240c28b538dfe72f10364cbc1591da`. It retains Xu's
`LICENSE`, `AUTHORS.md`, `NOTICE` and `THIRD_PARTY.md`. The release
and the statement and definitions copied from
[the Formal Conjectures Authors](https://github.com/google-deepmind/formal-conjectures/tree/9d259649abe0b02d7a25f7589b872db679b35e21)
are under Apache-2.0 (`LICENSE` and `NOTICE`, read 22 December 2026).

The
[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence/_index|reproduction instructions]]
give the separate dependency fetch and offline check. The additional
sources include one module of
[OpenAI's Lean library](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean)
and six modules of
[harfe's fixed-point library](https://github.com/harfe/fixed-point-theorems-lean4/tree/770940ddf9878cf61952ed53d910b92bca841838)
with OpenAI's compatibility patch. Their `LICENSE` files give
Apache-2.0 and MIT respectively (read 22 December 2026).
Xu's `THIRD_PARTY.md` also credits the Mathlib authors and
identifies Mathlib's license as Apache-2.0.

**Read status.** Proof verified for `Erdos181.erdos_181`. The
[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers the Lean theorem and its dependencies.
The
[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
of the same day covers the uniform upper bound. The written proof in
OpenAI's preprint was outside these checks.

**Bears on.** The theorem settles
[[../wiki/problems/ramsey_theory/E0181/_index|Problem 181]]
for ordinary two-color Ramsey numbers.
