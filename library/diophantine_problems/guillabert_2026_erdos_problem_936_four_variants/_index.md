---
name: diophantine_problems/guillabert_2026_erdos_problem_936_four_variants
desc: |
  Max Guillabert proves all four finiteness statements of Problem 936
  in Lean using the constant form of abc from OpenAI's development.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:47:05Z
---

# diophantine_problems/guillabert_2026_erdos_problem_936_four_variants

[[diophantine_problems/_index|..]]

[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936|erdos_936]]: Guillabert proves in Lean that for all sufficiently large $n$ none
of $2^n+1$, $2^n-1$, $n!+1$ and $n!-1$ is powerful.

[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 936.

***

Max Guillabert, *Erdős Problem 936, four variants*, 12 December 2026,
[version 2](https://github.com/max-otc/crx-erdos-936/tree/bc8f84e5f5aa38826af2c1759cad6a37704e4c2f)
on the `palomar-v2` branch, Lean `v4.35.0-rc2`, registered on 15 December
2026 as
[PALOMAR-2026-12-15-000038 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000038&version=1).

The
[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936|four theorems]]
cover both signs in each family of
[[../wiki/problems/diophantine_problems/E0936/_index|Problem 936]].
The README distinguishes the deduction assuming abc, dated 8 December,
from this version, which supplies abc through OpenAI's unrefereed Lean
development. The header of `Solution.lean` calls the copy verbatim. The
README and Palomar's review of 13 December describe compatibility edits
listed in `OAI/PATCHES.md`.

The README credits senamakel with earlier Lean proofs of the four
implications from abc. It credits Cushing and Pascoe for the factorial
cases and CrowdMath for both signs of $2^n\pm1$. As the
[[../wiki/problems/diophantine_problems/E0936/claims/2020_05_15_crowdmath|CrowdMath claim page]]
explains, Theorem 2.3 requires a positive shift. Guillabert's deduction
for $2^n-1$ applies abc directly to $(2^n-1)+1=2^n$.

**Held source.** The
[archive](evidence/assets/erdos_936_formalization.tar.gz) contains the
entire registered tree, including OpenAI's code under `OAI/` and its
license. The [replay script](evidence/util/replay.sh) fetches the pinned
dependencies and checks the proofs offline.

**License.** The repository's `LICENSE` and `OAI/LICENSE` give Apache-2.0.
The README records the same license for the definitions and statements
from Formal Conjectures (read 22 December 2026).

**Read status.** Proof verified for the four registered theorems.
The
[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers their full dependencies, including the
port of OpenAI's proof. The
[[diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers all four finiteness statements. It gives no separate
verdict on the abc statement.

Source: <https://github.com/max-otc/crx-erdos-936>.
