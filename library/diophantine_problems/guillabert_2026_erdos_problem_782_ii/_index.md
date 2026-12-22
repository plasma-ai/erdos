---
name: diophantine_problems/guillabert_2026_erdos_problem_782_ii
title: "Erdős Problem #782 (ii): negative answer"
desc: |
  Max Guillabert's Lean development bounds the dimension
  of Hilbert cubes of squares with nonzero integer generators from a
  bound on rectangles of square sums.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:14:38Z
---

# Erdős Problem #782 (ii): negative answer

[[diophantine_problems/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 782.

[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii|not_erdos_782_ii]]: Guillabert proves in Lean that there are no Hilbert cubes
of squares with nonzero integer generators beyond a fixed dimension.

***

Max Guillabert, *Erdős Problem #782 (ii): negative answer*,
[Lean development](https://github.com/max-otc/crx-erdos-782/tree/79c61ae5e8ebd8569e16489f0112ef675d856b59),
revision of 16 December 2026 recorded by
[Palomar, version 2](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000017&version=2).
The
[revision examined by Papex](https://github.com/max-otc/crx-erdos-782/tree/5963ea671c48632623a740ffb9e18551007b6729)
differs only in `README.md` and `formalization.yaml`. The README credits
Claude and GPT with writing the Lean proof.

The [archive](evidence/assets/erdos_782_formalization.tar.gz) holds
the entire revision registered as version 2, including the port of
OpenAI's code under `OAI/` and its license. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline on Lean `v4.35.0-rc2`.

The
[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii|cube theorem]]
uses a polynomial obstruction to large grids of square sums. It imports
OpenAI's Vojta development with four changes for Mathlib recorded in
`OAI/PATCHES.md`. Version 1 of the registration took a uniform bound on
four simultaneous square translates as a hypothesis.

**License.** The registered revision's `LICENSE`, `OAI/LICENSE` and
`formalization.yaml` give Apache-2.0 (read 22 December 2026). The README
records the same license for the definitions and statements from Formal
Conjectures.

**Read status.** Proof verified for `Erdos782.not_erdos_782_ii` in
version 2. The
[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 includes the dependencies from OpenAI's development.
The
[[diophantine_problems/guillabert_2026_erdos_problem_782_ii/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the cube question alone. Version 1 was read only at
registry depth.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0782/_index|#782]] asks about
  cubes in part (ii). Guillabert expressly excludes part (i) from the claim.
