---
name: additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_1
title: Theorem 1.1 on truncated sumsets
desc: |
  Howe and coauthors claim that the maximum count of distinct sums in
  $[1,N]$ for a set of $\lfloor\sqrt N\rfloor$ elements is asymptotic
  to $N/2$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Let $[N]=\{1,\ldots,N\}$ and take the maximum $f(N)$ of
$|(A+A)\cap[N]|$ over $A\subseteq[N]$ with $|A|=\lfloor\sqrt N\rfloor$.
Both summands may be equal. Theorem 1.1 of
[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/_index|Howe and coauthors]],
p. 1, with (1.1), claims $f(N)\sim N/2$ through all positive integers.

**Proof pointer.** In Section 2 take $M=\lfloor N/2\rfloor$ in
[[additive_combinatorics/howe_et_al_2026_quasi_sidon_sets_truncated_sumset_problem_erdos_freud/theorem_1_2|Theorem 1.2]].
Since $3/2>\sqrt2$, one may delete elements to reach the target size.
Deleting a point cannot increase the number of pairs in excess of one
per sum. All sums fit in $[N]$, so this would attain the pair-counting
upper bound up to $o(N)$.

Section 3 instead takes the distinct summands supplied by
[[additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2|Discovery Lab's Proposition 2.2]].
The summand residues index arithmetic progressions whose steps, after a
common factor is removed, are pairwise coprime. This lets the authors
distinguish the sums from two progressions as the lengths increase.

**Read status.** Claims checked on 20 December 2026 against pp. 1–2 and
`Truncated.erdos_819` in `TruncatedSums.lean`. The Lean proof uses
`optimal` and `cyclic_input`, which calls `E819.seed`. The reductions were
read for structure. No proof was verified or built here.

**Bears on.** The asymptotic would answer
[[../wiki/problems/additive_combinatorics/E0819/_index|Problem 819]].
