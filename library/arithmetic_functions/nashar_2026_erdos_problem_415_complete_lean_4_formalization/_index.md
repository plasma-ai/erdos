---
name: arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization
title: "Erdős Problem #415 (JSP-000342) — Complete Lean 4 Formalization"
desc: |
  Nashar's Lean development claims the two-term threshold for strict totient
  patterns, the counterexample at $826$ and the length-two density comparison.
license: MIT
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# Erdős Problem #415 (JSP-000342) — Complete Lean 4 Formalization

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete|erdos_415_complete]]: States a common asymptotic for the universal and decreasing thresholds,
distinguishes them at $826$ and compares the three pair densities.

***

MIDHAT NASHAR (commit byline, account `midhatn`),
[Erdős Problem #415 (JSP-000342) — Complete Lean 4 Formalization](https://github.com/midhatn/jsp-000342-erdos415-lean),
27 November 2026. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5643)
of that day credits the mathematics to Erdős, Pollack, Pomerance and Treviño,
and Chojecki. The repository's `LICENSE` gives the MIT license (read
2026-12-20). No file of this source is held.

The main declaration combines an asymptotic for the longest decreasing
block and the length up to which all strict orders occur, a finite test of
the first missing order and a separate comparison that permits ties.

**Read status.** Claims checked against the definitions and the conjunction in
`Erdos415.lean` on 2026-12-20. The development was not built here.

**Result.**
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete|The three answers]].

**Bears on.** [[../wiki/problems/arithmetic_functions/E0415/_index|Problem 415]]
under the strict and weak ordering conventions there.
