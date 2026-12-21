---
name: diophantine_problems/guillabert_2026_erdos_problem_782_ii
title: "Erdős Problem #782 (ii): negative answer"
desc: |
  Max Guillabert's Lean development claims a bound on the dimension
  of Hilbert cubes of squares with nonzero integer generators from a
  bound on rectangles of square sums.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Erdős Problem #782 (ii): negative answer

[[diophantine_problems/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii|not_erdos_782_ii]]: Guillabert's Lean statement denies the existence of Hilbert cubes
of squares with nonzero integer generators in every dimension.

***

Max Guillabert, *Erdős Problem #782 (ii): negative answer*,
[Lean development](https://github.com/max-otc/crx-erdos-782/tree/79c61ae5e8ebd8569e16489f0112ef675d856b59),
revision of 16 December 2026 recorded by
[Palomar, version 2](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000017&version=2).
The
[revision examined by Papex](https://github.com/max-otc/crx-erdos-782/tree/5963ea671c48632623a740ffb9e18551007b6729)
differs only in `README.md` and `formalization.yaml`. The README credits
Claude and GPT with writing the Lean proof.

The
[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii|cube theorem]]
uses a polynomial obstruction to large grids of square sums. It imports
OpenAI's Vojta development with four changes for Mathlib recorded in
`OAI/PATCHES.md`. Version 1 of the registration took a uniform bound on
four simultaneous square translates as a hypothesis.

**License.** The README and Palomar's source record specify Apache-2.0,
read on 2026-12-20. No file of this source is held.

**Read status.** Claims checked against the definitions and final theorem
in version 2. The reduction in `Solution.lean` and the README's description
of the arithmetic input were read. Version 1 was read only at registry
depth. Nothing was built or replayed here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0782/_index|#782]] asks about
  cubes in part (ii). Guillabert expressly excludes part (i) from the claim.
