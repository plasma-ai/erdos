---
name: additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819
title: An asymptotic solution to Erdős Problem 819
desc: |
  Discovery Lab claims the sharp leading term $N/2$ for the truncated
  sumset problem by covering almost all of a cyclic group with sums.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# An asymptotic solution to Erdős Problem 819

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2|proposition_2_2]]: Discovery Lab claims that almost all residues modulo a suitable $L$ are
sums of differently colored members of a set of size near $\sqrt{2L}$.

[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/theorem_1_1|theorem_1_1]]: Discovery Lab claims that the maximum count of distinct sums up to $N$
from $\lfloor\sqrt N\rfloor$ positive integers up to $N$ is asymptotic
to $N/2$.

***

**Source.** Discovery Lab, *An asymptotic solution to Erdős Problem 819*,
[manuscript v1.1.1](https://github.com/yukari-C-byte/erdos-problem-819/blob/df4fa1527bdb4d3989f414476bf090aad1dd6de7/paper/erdos-problem-819.pdf)
dated 13 December 2026 and
[Lean development](https://github.com/yukari-C-byte/erdos-problem-819/tree/df4fa1527bdb4d3989f414476bf090aad1dd6de7).
The
[first release](https://github.com/yukari-C-byte/erdos-problem-819/releases/tag/v1.0.0)
was on 12 December. Page 2 credits Cinna Davis's 11 December announcement.
`CREDITS.md` assigns the proof and Lean work to Codex under human
supervision and credits ChatGPT with review and research.

**Digest.** In
[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2|Proposition 2.2]]
most residues have a representation by summands of different colors.
An enlargement using the colors gives control of the size of the group.
Integer representatives then give
[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/theorem_1_1|Theorem 1.1]],
the claimed limit for every large cutoff.

The paper draws on Discovery Lab's *A Continuous Variational Principle
for Restricted Additive 2-Bases*
[version 1.2.0](https://github.com/yukari-C-byte/restricted-additive-2-bases/releases/tag/v1.2.0)
for the phase distribution and the construction with shared subspaces and
carries. The Lean modules `Model.lean` and `ROCore` come from version 1.1.0
of that work, credited to GPT Astra. The limit theorem takes no external
hypothesis.

**License.** The repository's `LICENSE.md`, read 20 December 2026, gives
CC BY 4.0 for the manuscript and documentation and Apache 2.0 for the code,
effective on authorized public release. The inherited Lean sources retain
Apache 2.0. No file is held.

**Read status.** Claims checked. The statements on pp. 1 and 3, the outline
on p. 2 and the opening of Section 3 were read on 20 December 2026, together
with the corresponding definitions and theorem statements in Lean. The
proofs were not verified and no Lean build was made here.

**Bears on.** Theorem 1.1 would give the asymptotic maximum in
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]].
Howe and coauthors also use Proposition 2.2 in their
[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_1|progression proof]].
