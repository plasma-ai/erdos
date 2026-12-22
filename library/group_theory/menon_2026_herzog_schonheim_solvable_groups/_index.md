---
name: group_theory/menon_2026_herzog_schonheim_solvable_groups
title: The Herzog–Schönheim conjecture for solvable groups
desc: |
  Murali Menon's Lean proof that in any finite partition of a solvable
  group into at least two left cosets, two parts have equal subgroup
  indices and two have equal cardinalities.
license: Apache-2.0
created: 2026-12-22T06:48:42Z
updated: 2026-12-22T07:29:50Z
---

# The Herzog–Schönheim conjecture for solvable groups

[[group_theory/_index|..]]

[[group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/_index|evidence/]]: Lean source and verification records for Problem 274.

[[group_theory/menon_2026_herzog_schonheim_solvable_groups/solvable_groups|solvable_groups]]: A finite partition of a solvable group into two or more left cosets
has two distinct parts with equal subgroup indices and therefore
equal cardinalities.

***

Murali Menon, *The Herzog–Schönheim conjecture for solvable groups*,
Lean 4 formalization registered on 2 October 2026 as
[PALOMAR-2026-10-02-000004, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-10-02-000004&version=1).
The [source archive](evidence/assets/erdos_274_formalization.tar.gz)
contains all 51 files of
[Jostamon/erdos274-hs-solvable](https://github.com/Jostamon/erdos274-hs-solvable/tree/d701decf37c225a3e5326fade4bd92121b1f93d4)
at commit `d701decf37c225a3e5326fade4bd92121b1f93d4`. Nothing was
omitted. The archive includes the Apache License 2.0 in `LICENSE`,
also declared in `formalization.yaml`, checked on 22 December 2026.

The metadata credits Claude with writing much of the development
and OpenAI Codex with work on the cyclotomic divisibility argument
and review. Menon directed the project. The covering definition
in `Erdos274/Defs.lean` credits Google DeepMind's Formal Conjectures
project. Menon's
[[group_theory/menon_2026_two_questions_g_harmonic_tuples/_index|note on harmonic tuples]]
is a different work.

## Digest

The [[group_theory/menon_2026_herzog_schonheim_solvable_groups/solvable_groups|two conclusions]]
answer [[../wiki/problems/covering_systems/E0274/_index|Problem 274]]
negatively for solvable groups of any cardinality. Only the number
of cosets must be finite. The subgroups can repeat and need not be
normal.

The proof passes to the finite solvable quotient by the normal core
of the intersection of the covering subgroups. The descended partition
has the same subgroup indices. The finite argument analyzes a least
counterexample by its largest prime divisor, with divisibility
constraints from a primitive solvable quotient and a separate argument
for the prime 7. The equal-index pair also has equal cardinalities.

## Verification

On 22 December 2026 UTC Plasma AI checked both selected declarations
in Lean 4.35.0-rc2. The
[[group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/replay_receipt|replay receipt]]
records the build, comparison, two kernel replays and the reversible
separation of an interrupted build line in the combined log. The
[[group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/statement_fidelity/_index|graded statement review]]
checks both translations, including infinite groups. The evidence
covers this version and these two solvable-group statements only.
It gives no decision about novelty or arbitrary groups.
