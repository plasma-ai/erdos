---
name: diophantine_problems/guillabert_2026_erdos_problem_936_four_variants
desc: |
  Max Guillabert's Lean development claims all four finiteness statements
  of Problem 936 from the constant form of abc in OpenAI's development.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/guillabert_2026_erdos_problem_936_four_variants

[[diophantine_problems/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936|erdos_936]]: Guillabert claims in Lean that for all sufficiently large $n$ none
of $2^n+1$, $2^n-1$, $n!+1$ and $n!-1$ is powerful.

***

Max Guillabert, *Erdős Problem 936, four variants*, 12 December 2026,
[version 2](https://github.com/max-otc/crx-erdos-936/tree/bc8f84e5f5aa38826af2c1759cad6a37704e4c2f),
Lean 4.35.0-rc2, the version registered as
[PALOMAR-2026-12-15-000038](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000038&version=1).

The
[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936|four statements]]
cover both signs in each family of
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].
The README distinguishes the deduction assuming abc, dated 8 December,
from this version, which supplies abc through OpenAI's unrefereed Lean
development. The header of `Solution.lean` calls the copy verbatim. The
README and Palomar's review of 13 December describe compatibility edits
listed in `OAI/PATCHES.md`.

**License.** The repository's `LICENSE` and README, read on 2026-12-20,
give Apache-2.0. No file of this source is held.

**Read status.** Claims checked. The statements in `Solution.lean` and
their definitions and abc input in `Derivations.lean` were read as text.
Nothing was built or replayed.

Source: <https://github.com/max-otc/crx-erdos-936>.
