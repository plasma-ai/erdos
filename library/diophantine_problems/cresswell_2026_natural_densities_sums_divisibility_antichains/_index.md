---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains
desc: |
  Ben Cresswell's Lean proof gives the exact densities of antichain
  sums and an infinite pairwise coprime family of exceptions passing
  every congruence test outside $\{2,3\}$.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T02:30:42Z
---

# diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains

[[diophantine_problems/_index|..]]

[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities|densities]]: Cresswell's registered Lean theorem states the two complementary
natural densities of represented and non-represented integers.

[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1110.

[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem|full_problem]]: Cresswell's combined Lean statement adds a finite congruence test and
an infinite pairwise coprime family of locally represented exceptions
to the density classification.

***

Ben Cresswell, *Natural densities of sums of divisibility antichains*,
[Zenodo 25131993](https://doi.org/10.5281/zenodo.25131993), version 1.0.0,
12 December 2026. The
[registered revision](https://github.com/ben-cresswell4-crypto/erdos-1110/tree/25c1ef556d896db530e0aec65791ab985abbfff1)
uses Lean 4.36.0 and Mathlib. The project metadata, Zenodo and
[Palomar entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000016&version=1)
give Apache 2.0 (read 20 December 2026).

[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities|ErdosLewin.densities]]
formalizes the
[[diophantine_problems/cresswell_2026_density_sums_divisibility_antichains/theorem|density theorem]].
The separate
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem|ErdosLewin.full_problem]]
adds the
[[diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_1|local criterion]]
and
[[diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_2|coprime exceptions]].
The project credits
OpenAI Codex (GPT-6) with substantial work on the proof, formalization
and exposition.

**Held source.** The
[archive](evidence/assets/erdos_1110_formalization.tar.gz) contains the
complete tree of `ben-cresswell4-crypto/erdos-1110` at
`25c1ef556d896db530e0aec65791ab985abbfff1`, including `LICENSE`
(Apache 2.0, read 22 December 2026) and `NOTICE`. The
[density replay](evidence/util/replay.sh) uses the registered challenge.
The [combined replay](evidence/util/replay_2.sh) uses the corpus's
[statement](evidence/assets/comparator/Challenge.lean) and
[configuration](evidence/assets/comparator/comparator.json) for
`Companion.lean`.

**Read status.** Claims checked in `Solution.lean` and `Companion.lean`.
Plasma AI checked both proofs on 22 December 2026 by kernel replay.
The
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/replay_receipt|first replay]]
and its
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity/grade|graded statement review]]
cover the density classification alone. The
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/replay_receipt_2|second replay]]
and its
[[diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity_2/grade|graded statement review]]
cover the full theorem, including the congruence criterion and the
infinite coprime family.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  asks both questions addressed by the combined theorem.
