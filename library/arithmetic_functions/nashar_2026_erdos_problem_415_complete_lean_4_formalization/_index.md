---
name: arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization
title: "Erdős Problem #415 (JSP-000342) — Complete Lean 4 Formalization"
desc: |
  Nashar's Lean development proves the two-term threshold for strict totient
  patterns, the counterexample at $826$ and the length-two density comparison.
license: MIT
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T04:33:25Z
---

# Erdős Problem #415 (JSP-000342) — Complete Lean 4 Formalization

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete|erdos_415_complete]]: The two strict thresholds have the same two-term expansion but differ
at $826$. Both strict orders of an adjacent pair have density $1/2$,
and the natural weak order has density zero.

[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 415.

***

**Source.** Midhat Nashar (`midhatn`), *Erdős Problem #415 (JSP-000342)
— Complete Lean 4 Formalization*, 27 November 2026. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5643)
of that day identifies the formalization at
[midhatn/jsp-000342-erdos415-lean](https://github.com/midhatn/jsp-000342-erdos415-lean/tree/97ec99b1de98660944c625dbc999b3eb895364a8),
commit `97ec99b1de98660944c625dbc999b3eb895364a8`.

**Credit.** Nashar wrote the Lean formalization. He credits
[[arithmetic_functions/erdos_1936_problem_chowla_related_problems/theorem_p534|Paul Erdős]]
for the work on adjacent pairs and
[[primes/pollack_et_al_2013_sets_monotonicity_euler_totient_function/_index|Paul Pollack, Carl Pomerance and Enrique Treviño]]
for the length of the longest monotone blocks. Przemek Chojecki's
[*Consecutive Totient Patterns*](https://www.ulam.ai/research/erdos415-sol.pdf)
of 13 July 2026 extends the estimate to all strict patterns, gives the
counterexample at $826$ and applies the pair densities to the natural
weak order.

**Files and license.** The
[archive](evidence/assets/erdos_415_formalization.tar.gz) contains all
16 files of the pinned tree. Lake fetches dependencies separately.
The project's `LICENSE` gives the
[MIT license](evidence/assets/comparator/LICENSE), copyright 2026
midhatn, read 22 December 2026. The archive preserves that notice. A
copy accompanies Plasma AI's
[comparison statement](evidence/assets/comparator/Challenge.lean).

**Digest.** The
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/erdos_415_complete|combined theorem]]
gives a common two-term expansion for the largest length realizing every
strict order and the longest strictly decreasing block. The two lengths
differ at $826$. For adjacent pairs, a tie has density zero and either
strict order has density $1/2$.

**Read status.** Proof verified for `Erdos415.erdos_415_complete` by
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/verify/replay_receipt|kernel replay]]
and
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/verify/statement_fidelity/grade|graded statement review]]
on 22 December 2026. The
[[arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/_index|evidence]]
includes the [replay script](evidence/util/replay.sh) and reproduction
instructions. These checks cover the Lean result. They do not verify
Chojecki's written proof.

**Bears on.** [[../wiki/problems/arithmetic_functions/E0415/_index|Problem 415]]
under the strict and weak ordering conventions there.
