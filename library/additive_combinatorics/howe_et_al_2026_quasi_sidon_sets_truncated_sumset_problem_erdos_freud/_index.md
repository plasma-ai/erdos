---
name: additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud
title: Quasi-Sidon sets and the truncated sumset problem of Erdős and Freud
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim two proofs of the sharp
  asymptotic $N/2$ for Problem 819, one by arithmetic progressions and
  one by constructing large quasi-Sidon sets.
license: unstated
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# Quasi-Sidon sets and the truncated sumset problem of Erdős and Freud

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_1|theorem_1_1]]: Howe and coauthors claim that the maximum count of distinct sums in
$[1,N]$ for a set of $\lfloor\sqrt N\rfloor$ elements is asymptotic
to $N/2$.

[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_2|theorem_1_2]]: Howe and coauthors claim quasi-Sidon sets of size
$(3/2+o(1))\sqrt M$ for every sufficiently large interval length $M$.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[Quasi-Sidon sets and the truncated sumset problem of Erdős and Freud](https://github.com/Ghuffy1/erdos-819/blob/6f96d3046bfd1a40bde9b8958a702502212a2aa1/paper/Sumsets.pdf),
12 December 2026. The
[repository](https://github.com/Ghuffy1/erdos-819/tree/6f96d3046bfd1a40bde9b8958a702502212a2aa1)
includes the Lean proof. `AUTHORS.md` credits all four authors equally and
records assistance from OpenAI Codex and ChatGPT, with Codex writing the
formal proof.

**Digest.** Two constructions give
[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_1|Theorem 1.1]].
The progression construction uses
[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2|Discovery Lab's cyclic construction]].
The paper's own
[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_2|Theorem 1.2]]
uses Jacobi sums to obtain a family large enough to thin to the exact
cardinality. The authors cite Davis and Discovery Lab for earlier claims
of the same asymptotic.

**License.** `NOTICE.md`, read 20 December 2026, grants no new rights.
No license for the authors' own work was found. The notice preserves the
terms on the included Discovery Lab modules. No file is held.

**Read status.** Claims checked on 20 December 2026 against pp. 1–2,
`TruncatedSums.lean` and the authors'
[submission](https://github.com/TheJustinSunPrize/awards/pull/5759).
The proofs were read for the reductions on p. 2. The constructions were
not verified and the Lean development was not built here.

**Bears on.** Either proof would give the leading term in
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]].
