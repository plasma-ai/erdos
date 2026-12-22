# Problem 274 statement review

The subject was frozen on 2026-12-22 UTC.
The assignment concerns the two theorems named by `comparator.json`
in `Jostamon/erdos274-hs-solvable` at
`d701decf37c225a3e5326fade4bd92121b1f93d4` (Lean 4.35.0-rc2,
Mathlib `065356127b1dc0016f66b7283ce0ce2c4055aa55`).
The file `Challenge.lean` retains all declarations and imports.
The introductory comment on lines 10–42 was replaced with blank lines
for isolation. The source archive is
`evidence/assets/erdos_274_formalization.tar.gz` on the proposed card
`library/group_theory/menon_2026_herzog_schonheim_solvable_groups/`.
The verification guide is `docs/verification.md`.

## Problem

From `wiki/problems/covering_systems/E0274/_index.md`, lines 24–26
and the first two sentences of Formulation, lines 28–31.

The Statement asks whether more than one coset can partition a group
with all parts of different sizes. The Formulation takes a finite
partition by left cosets and asks for pairwise different sizes.

## Claim

From `wiki/problems/covering_systems/E0274/claims/2026_10_02_menon.md`,
lines 31–35, first sentence.

**Claim.** A Lean 4 development by Murali Menon, "The Herzog–Schönheim
conjecture for solvable groups", proves that if a solvable group, finite or
infinite, is partitioned into finitely many left cosets of subgroups, at least
two of them, then two of the subgroups have the same index, and so the same
cardinality.

## Proposed result

Mathematical text for `solvable_groups.md` on the proposed card.

Let $G$ be a solvable group, finite or infinite. Suppose that
$(g_iH_i)_{i\in I}$ is a partition of $G$ into left cosets of subgroups,
where $I$ is finite and $|I|\ge 2$.

- **Index.** There are distinct $i,j\in I$ with $[G:H_i]=[G:H_j]$.
- **Cardinality.** There are distinct $i,j\in I$ with $|H_i|=|H_j|$.
  Thus the cosets cannot all have pairwise different cardinalities.

The selected declarations in `Challenge.lean` are
`Erdos274.Palomar.herzog_schonheim_solvable` (lines 67–71) and
`Erdos274.Palomar.erdos_274_solvable` (lines 76–80).
The covering structure is on lines 53–61.
