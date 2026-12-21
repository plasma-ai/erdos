---
name: set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_1
title: Theorem 1.1 on the two covering thresholds
desc: |
  The paper claims eventual gaps above $\log_2 n$ of at most $1317$
  for unrestricted maps and $1318$ under the outside-input convention.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1.1 (p. 1). Use the thresholds of
[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/lemma_2_1|Lemma 2.1]].

**Statement.** For every sufficiently large integer $n$, the paper states

$$
\log_2 n\le H_0(n)\le\log_2 n+1317,\qquad
\log_2 n\le H(n)\le\log_2 n+1318.
$$

**Proof pointer.** In the final section take the least multiple $d$ of
$100$ with $2^d\ge n$. Restrict the coloring of
[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_2|Theorem 1.2]]
to $n$ points and map its palette onto those points. The increase from
$\log_2 n$ to $d$ is less than $100$, and the change of convention costs
at most one. An $h$-set can supply at most $2^h$ colors.

**Read status.** Claims checked on pp. 1 and 6, and
for the upper bounds in `Erdos624/Bounds.lean`, `eventual_constant_bounds`.
No check of the underlying construction.

## Bears on

- [[../wiki/problems/set_systems/E0624/_index|Problem 624]].
  The first bound contradicts the proposed
  divergence for the unrestricted threshold.
