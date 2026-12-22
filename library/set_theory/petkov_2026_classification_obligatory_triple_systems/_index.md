---
name: set_theory/petkov_2026_classification_obligatory_triple_systems
title: "Erdős Problem 593: classification of obligatory triple systems"
desc: |
  Petkov proves the classification of obligatory finite triple systems
  in Lean using linearity, bridges and cycle lengths.
license: CC-BY-4.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T03:05:59Z
---

# Erdős Problem 593: classification of obligatory triple systems

[[set_theory/_index|..]]

[[set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 593.

[[set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic|is_obligatory_iff_isolated_reduction_intrinsic]]: Petkov characterizes obligatory finite simple triple systems by
linearity, bridges and cycle lengths after deletion of isolated vertices.

***

**Source.** Samuil Petkov, *Erdős Problem 593: classification of obligatory
triple systems*,
[Palomar entry of 16 November 2026](https://palomar-registry.org/entry?id=PALOMAR-2026-11-16-000018&version=1),
version 1, and the
[registered Lean development](https://github.com/SamPetkov/Erdos593-formalization/tree/ea81bf26158876b457845f7998277fe47aa0fd02).

**Held version and license.** The
[archive](evidence/assets/erdos_593_formalization.tar.gz) holds the full
tree of `SamPetkov/Erdos593-formalization` at the registered commit
`ea81bf26158876b457845f7998277fe47aa0fd02`. Copyright © 2026 Samuil
Petkov. `CITATION.cff` gives the title *Obligatory Triple Systems: An
Alternative Proof and Lean Verification*. The root `LICENSE` and
`LICENSE_SCOPE.md`, read 22 December 2026, give
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), without
warranties, for Petkov's original material unless otherwise marked.
This license excludes the cited works and dependencies.

**Digest.** The
[[set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic|classification theorem]]
formalizes Petkov's answer to
[[../wiki/problems/set_theory/E0593/_index|Problem 593]]. Only the system
to be found must be finite. Petkov credits
[[set_theory/li_2026_resolution_erdos_problems_593_1177_obligatory/theorem_1_1|Eric Li's Theorem 1.1]]
([arXiv:2606.24882](https://arxiv.org/abs/2606.24882)) with the first
public proof and credits Li for the sequence lift and bridge argument.
The registered `formalization.yaml` credits Codex and Aristotle with
assistance.

**Comparison.** Petkov's `Challenge.lean` leaves `isolatedReduction`
undefined. In the
[comparison statement](evidence/assets/comparator/Challenge.lean)
Plasma AI supplied Petkov's definition from
`Erdos593/TripleSystem/Isolated.lean`. Both theorem statements, the
[configuration](evidence/assets/comparator/comparator.json) and the
solution are unchanged.

**Read status.** Proof verified for the incidence lemma and the
classification on 22 December 2026 UTC. The
[[set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/verify/replay_receipt|Lean 4.35.0 replay]]
records the failed comparison with the original challenge and the
successful checks with the explicit definition. The
[[set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/verify/statement_fidelity/grade|graded statement review]]
covers both targets. The
[[set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/_index|reproduction instructions]]
give the commands.
