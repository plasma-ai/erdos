---
name: polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets
desc: |
  Zhu Jiaqi claims a cover of the closed polynomial sublevel set at
  level ε^n by at most n disks of total radius strictly below 2ε and
  sharpness of the uniform constant for finite covers.
license: Apache-2.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets

[[polynomials/_index|..]]

[[polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets/erdos_509|erdos_509]]: States that for a monic polynomial of degree n at least one and any
positive ε the closed sublevel set at ε^n has a cover by at most n
closed disks of total radius strictly below 2ε.

[[polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets/unit_scale_sharp|unit_scale_sharp]]: Claims that for every real C below two some closed unit lemniscate
requires total radius greater than C for any finite disk cover.

***

Zhu Jiaqi, *A formal Lean proof of Erdős Problem 509 for monic polynomial
sublevel sets*, Lean 4.37.0-rc1 with Mathlib. The edition read is
[v1.1.1](https://github.com/ZENUE12/erdos-509-palomar/tree/v1.1.1),
the revision in
[Palomar 000277 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000277&version=1),
19 December 2026. The source's `AI_DISCLOSURE.md` credits OpenAI Codex
with the argument and formalization, ChatGPT with an audit and Anthropic
Claude with review, rebuilding and preparation of the Palomar submission.

The
[[polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets/erdos_509|strict covering bound]]
uses projected measures, matching to intervals, an energy comparison
and induction on the number of connected pieces. The separate
[[polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets/unit_scale_sharp|sharpness statement]]
concerns finite covers at unit scale. Only the covering bound is a target
of the registry comparison.

**License.** The repository's `LICENSE` and `CITATION.cff` read on
2026-12-20 give Apache 2.0. No file of this source is held.

**Read status.** Claims checked for the two theorems in the Lean source.
The top-level deductions and the README's proof outline were read. No
build, replay or independent proof check was made here.

**Bears on.** [[../wiki/problems/polynomials/E0509/_index|Problem 509]],
by setting $\varepsilon=1$.
