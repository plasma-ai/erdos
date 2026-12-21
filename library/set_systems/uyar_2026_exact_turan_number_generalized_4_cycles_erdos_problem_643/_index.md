---
name: set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643
desc: |
  Uyar's note describes a Lean formalization of the eventual exact
  extremal number for uniformities at least four from Huang, Ma and Yang.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643

[[set_systems/_index|..]]

[[set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643/exact_t_ge_four|exact_t_ge_four]]: The Lean target states an eventual maximum of
$\binom{n-1}{t-1}+\lfloor(n-1)/t\rfloor$ edges without a repeated
disjoint union, for each fixed $t\ge4$.

***

Ali Uyar, *The Exact Turán Number for Generalized 4-Cycles, $t\ge4$
(Erdős Problem 643): A Complete Lean 4 Proof*, November 2026, revised
December 2026, [Zenodo](https://doi.org/10.5281/zenodo.24765133),
3 December 2026. The
[archive](https://github.com/aliuyar1234/lean4-landmark-formalizations/tree/main/10-erdos-643-hypergraph-turan)
identifies the Lean file with
[Open Math Agents submission 37257](https://github.com/lefttosolve2/open-math-agents/pull/37257).
The note reports a Left to Solve check and a merge on 28 November 2026.

**Digest.** The
[[set_systems/uyar_2026_exact_turan_number_generalized_4_cycles_erdos_problem_643/exact_t_ge_four|exact count]]
formalizes the extremal value in Huang, Ma and Yang's Theorem 1.2. The
file credits `justusklocke-cloud` and `peyton-thalman` with components of
the proof. The Zenodo description credits AI assistance and mentions a
bound adapted from Zhang's charging argument.

**License.** The Zenodo record gives CC BY 4.0. The Lean header describes
the source components as Apache 2.0. Both were read on 2026-12-20. No
file is held.

**Read status.** Claims checked against p. 1 of the note and the Lean
target. The archive manifest and the final application in `OMA.solution`
were read. The submission and reported check were not examined separately.
No build or replay here.

**Bears on.** For [[../wiki/problems/set_systems/E0643/_index|Problem 643]]
the formalization covers the exact maximum for $t\ge4$ and large $n$.
It states no classification of the maximizing families.
