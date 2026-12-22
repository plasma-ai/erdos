---
name: group_theory/menon_2026_herzog_schonheim_solvable_groups/solvable_groups
title: Equal indices and cardinalities for solvable groups
desc: |
  A finite partition of a solvable group into two or more left cosets
  has two distinct parts with equal subgroup indices and therefore
  equal cardinalities.
created: 2026-12-22T06:48:42Z
updated: 2026-12-22T06:48:42Z
---

***

## Statement

Let $G$ be a solvable group, finite or infinite. Suppose that
$(g_iH_i)_{i\in I}$ is a partition of $G$ into left cosets of subgroups,
where $I$ is finite and $|I|\ge 2$.

- **Index.** There are distinct $i,j\in I$ with $[G:H_i]=[G:H_j]$.
- **Cardinality.** There are distinct $i,j\in I$ with $|H_i|=|H_j|$.
  Thus the cosets cannot all have pairwise different cardinalities.

Here distinct labels need not designate distinct subgroups. Each
coset has the cardinality of its subgroup by left multiplication.
The conclusion on coset sizes gives the negative answer to
[[../wiki/problems/covering_systems/E0274/_index|Problem 274]]
for solvable groups.

## Lean statements

In [[group_theory/menon_2026_herzog_schonheim_solvable_groups/_index|Menon's formalization]],
`Challenge.lean` lines 53–61 define `Erdos274.Group.ExactCovering`.
The label type is finite. Disjointness and coverage give unique
membership. Two labels force two distinct representatives, so
the additional group-size hypothesis loses no case.

- `Erdos274.Palomar.herzog_schonheim_solvable` at lines 67–71
  compares natural subgroup indices.
- `Erdos274.Palomar.erdos_274_solvable` at lines 76–80 compares
  the cardinals of the full subgroup carriers.

The [[group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/statement_fidelity/report|statement review]]
proves that each subgroup in a finite exact partition has finite
index. This matters because Lean's natural index vanishes on an
infinite quotient. The two existential statements bind their pairs
separately. The same pair works for both conclusions since equal
positive finite indices give equal cardinalities. For finite groups
one cancels the index. For infinite groups each finite-index subgroup
has the cardinality of the whole group.

**Proof pointer.** In `Solution.lean` the two declarations apply
`Erdos274.herzog_schonheim.variants.solvable` and
`Erdos274.erdos_274.variants.solvable` in
`Erdos274/KnownCases/Solvable.lean`. The former applies the finite
case in the common-core quotient. The latter uses the equal-index
pair from the former.

**Read status.** Proof verified for these two declarations by
external Lean replay and graded statement review on 22 December
2026 UTC. See the
[[group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/replay_receipt|receipt]]
and [[group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/statement_fidelity/grade|grade]].
The upstream metadata mentions three compared theorems and lists
zero placeholders for the challenge entries. The configuration
selects exactly the two statements above. Their challenge bodies
are placeholders. The solution supplies both proofs. The separate
`solvable_fintype` variant is outside this comparison.
