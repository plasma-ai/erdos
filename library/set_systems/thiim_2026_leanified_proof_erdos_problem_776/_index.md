---
name: set_systems/thiim_2026_leanified_proof_erdos_problem_776
desc: |
  M. Thiim's Lean formalization gives the exact threshold for the maximum
  number of occupied levels at multiplicities of at least 378 and relates
  the maximum to the existence of an extremal family.
license: MIT
created: 2026-12-22T04:51:51Z
updated: 2026-12-22T05:33:55Z
---

# set_systems/thiim_2026_leanified_proof_erdos_problem_776

[[set_systems/_index|..]]

[[set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 776.

[[set_systems/thiim_2026_leanified_proof_erdos_problem_776/is_erdos_threshold_of_ge_378|is_erdos_threshold_of_ge_378]]: The least strict cutoff is $2r+5$ for $r\ge378$. For $r\ge4$ and
$n\ge r+1$, maximum equality is equivalent to attaining $n-3$ sizes.

***

**Source.** M. Thiim,
[*A Leanified Proof of Erdős Problem 776*](https://github.com/mthiim/erdos_776/tree/1ca43203123642edaac45bf00b6fc333c848b4c9),
tag `v0.4.1-proof-claim`, submitted 17 July 2026, Lean 4.30.0.
The [contribution record](https://github.com/mthiim/erdos_776/blob/1ca43203123642edaac45bf00b6fc333c848b4c9/docs/AI_ASSISTANCE_AND_CREDITS.md)
credits Thiim with coordinating the work and language models with
developing the arguments and the formalization.

**Digest.** The
[uniform threshold and its existence criterion](is_erdos_threshold_of_ge_378.md)
give a strict cutoff of $2r+5$ for $r\ge378$. The first guaranteed
order is therefore $2r+6$. The maximum uses
[[set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/definition_1_3|He and Tang's definition]].
The exact values for smaller multiplicities lie outside this comparison.

**Read status.** Proof verified for both symbolic statements by the
[[set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence/verify/replay_receipt|kernel replay]]
and
[[set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The finite certificates and manuscript proof
remain unchecked.

**Held source.** The
[archive](evidence/assets/erdos_776_formalization.tar.gz) contains
`LICENSE`, `lean-toolchain`, `lakefile.lean`, `lake-manifest.json`,
`Erdos776.lean` and the `Erdos776` directory from `mthiim/erdos_776`
at `1ca43203123642edaac45bf00b6fc333c848b4c9`.
It includes the finite certificate modules. It omits the paper,
separate examples, scripts, documentation, logs and repository
metadata. The [reproduction script](evidence/util/replay.sh) obtains
the dependencies separately and checks the selected declarations
against the [standalone statements](evidence/assets/comparator/Challenge.lean).

**License.** The [project license](https://github.com/mthiim/erdos_776/blob/1ca43203123642edaac45bf00b6fc333c848b4c9/LICENSE),
read 22 December 2026, gives the MIT terms, copyright 2026 mthiim and
contributors.

**Bears on.**

- [[../wiki/problems/set_systems/E0776/_index|#776]] asks for an
  estimate in $r$. The uniform range determines the exact eventual
  formula and hence its asymptotic growth.
