---
name: diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/erdos_324
title: Roguski's Erdos324.erdos_324
desc: |
  Roguski states the polynomial existence theorem in Lean with no
  hypothesis by applying the sharp higher abc theorem from OpenAI.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

**`Erdos324.erdos_324`** in
[`lean-openai/Erdos324Unconditional.lean`, lines 8089–8091](https://github.com/gdroguski/erdos-324/blob/v1.0.0/lean-openai/Erdos324Unconditional.lean#L8089-L8091)
of
[[diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/_index|Roguski's release]].
The theorem states that some $f\in\mathbb Z[X]$ makes
$(a,b)\mapsto f(a)+f(b)$ injective on natural number pairs $a<b$,
including $a=0$. It takes no hypothesis.

## Proof pointer

The final line applies `erdos_324_of_sharpHigherAbc` to OpenAI's
`OAI.NumberTheory.Vojta.Unbounded.sharp_higher_abc`. The construction
uses `powerPoly` (lines 4676–4677) with exponent nine. The companion
`lean-standalone/Erdos324FromSharpHigherAbc.lean`, lines 8163–8167,
takes the higher abc statement as an argument. The paper's
[[diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/theorem_1_2|Theorem 1.2]]
also allows equal entries in each pair.

**Read status.** Claims checked on 2026-12-20 against the import,
definition of the target and final declarations of the two files in
the release. No build, replay or verification of the imported result here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] is the
  hypothesis-free conclusion in the OpenAI-dependent file.
