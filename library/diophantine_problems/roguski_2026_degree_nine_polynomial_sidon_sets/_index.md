---
name: diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets
title: Degree-Nine Polynomial Sidon Sets and Rational Pair Injections
desc: |
  Grzegorz Roguski claims that every sufficiently large progression
  step works at each degree at least nine. A separate Lean file applies
  OpenAI's sharp higher abc theorem to the existence question.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Degree-Nine Polynomial Sidon Sets and Rational Pair Injections

[[diophantine_problems/_index|..]]

[[diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/erdos_324|erdos_324]]: Roguski states the polynomial existence theorem in Lean with no
hypothesis by applying the sharp higher abc theorem from OpenAI.

[[diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/theorem_1_2|theorem_1_2]]: Assuming two cases of sharp higher abc, Roguski claims that all
sufficiently large steps work at each fixed degree at least nine.

***

Grzegorz Roguski, *Degree-Nine Polynomial Sidon Sets, Diagonal Rational
Pair Injections, and Higher-Order Sum Uniqueness*,
[Zenodo release v1.0.0](https://doi.org/10.5281/zenodo.25206448),
14 December 2026, containing the
[paper and Lean sources](https://github.com/gdroguski/erdos-324/tree/v1.0.0).
The paper credits Google Gemini and OpenAI Codex with assistance.

The paper's
[[diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/theorem_1_2|Theorem 1.2]]
assumes the three- and four-term cases of sharp higher abc. The numbering
is that of the paper, whose Definition 1.1 precedes the theorem. The
[[diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/erdos_324|Lean existence statement]]
in `lean-openai` supplies the hypothesis by importing the theorem.
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000134&version=1)
records a separate, conditional formulation in `lean-standalone`.

**License.** Zenodo and the archive's `LICENSE` give Apache-2.0, read
on 2026-12-20. No file of this source is held.

**Read status.** Claims checked against pp. 2–3 of the printed paper and
the final declarations of the two Lean files in v1.0.0. The deduction
at the end of §2 and the acknowledgments were read in the TeX source.
The Palomar revision was read through its registry entry only. No proof
verification, build or replay here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] asks for
  one polynomial distinguishing strict pairs.
