---
name: set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles
title: A classification of countable partition ordinals for triangles
desc: |
  The standalone Lean port proves the draft's classification of the
  countable exponents giving the triangle partition relation.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T10:47:48Z
---

# A classification of countable partition ordinals for triangles

[[set_theory/_index|..]]

[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/_index|evidence/]]: Source, reproduction and review of the Problem 592 formalization.

[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1|theorem_1_1]]: The Lean proof classifies the countable exponents, with the three-term
case holding exactly when each summand is one or an epsilon number.

***

**Source.** *A classification of countable partition ordinals for
triangles*,
[15 December 2026 draft and Lean 4.34.1 development](https://github.com/JoaFoschiatti/erdos-592-lean/tree/b6c438f492801be37ade1e77672deb34932993a9).
The
[18 December review release](https://github.com/JoaFoschiatti/erdos-592-lean/releases/tag/review-2026-12-18)
identifies Joaquín Sanchez Foschiatti as the person who chose the problem
and posted the work. It leaves academic authorship unassigned.

**Held version.** *Countable partition ordinals for triangles*,
[JoaFoschiatti/erdos-592-palomar](https://github.com/JoaFoschiatti/erdos-592-palomar/tree/61f09883ff124fd1f89a752eedf6a4b7effb2203)
at `61f09883ff124fd1f89a752eedf6a4b7effb2203`, retrieved on 22 December
2026 UTC. The [archive](evidence/assets/erdos_592_formalization.tar.gz)
holds all 559 files of that revision without omissions. This standalone
port to Lean 4.37.0 separates the challenge from the solution and
regenerates the certificate data during the build.

**Credit.** The port names Sanchez Foschiatti as project lead and
maintainer. He directed the work and sought feedback. He says he has
not independently verified the mathematics. The port credits OpenAI
Codex (`gpt-6.3-astra`) with the argument, manuscript, formal proof,
certificate generation, checks and port. It acknowledges the Plasma AI
notes and Ali Uyar's related work on successor trees. It imports neither.

**License.** The port's
[README](https://github.com/JoaFoschiatti/erdos-592-palomar/blob/61f09883ff124fd1f89a752eedf6a4b7effb2203/README.md#provenance),
[formalization.yaml](https://github.com/JoaFoschiatti/erdos-592-palomar/blob/61f09883ff124fd1f89a752eedf6a4b7effb2203/formalization.yaml)
and [LICENSE](https://github.com/JoaFoschiatti/erdos-592-palomar/blob/61f09883ff124fd1f89a752eedf6a4b7effb2203/LICENSE),
read on 22 December 2026 UTC, give Apache 2.0 for the held snapshot.
`Challenge.lean` and `Ordinal592/Ramsey.lean` retain the 2025 notices
of the Formal Conjectures Authors on the imported predicate. Cited works
and external dependencies retain their own terms.

The original project's root, README and manuscript, read on 20 December
2026, give no terms for the draft or original proof. The README identifies
the predicate's license separately. The 18 December review release also
has unstated terms. Neither version is held.

**Digest.** The port proves
[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1|Theorem 1.1]],
the full answer to [[../wiki/problems/set_theory/E0592/_index|Problem 592]].
For three summands the proof separates an obstruction using the order of
branch points from a positive argument coupling three games. The finite
part of the latter uses a computer-assisted bound.

**Read status.** Proof verified for the port's `Erdos592.erdos_592`
on 22 December 2026 UTC. The
[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/verify/replay_receipt|kernel replay]],
[[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/verify/statement_fidelity/_index|graded statement review]]
and [[set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/_index|reproduction instructions]]
concern this version alone. The original manuscript and Lean development
were read at statement depth, with the proof outline and finite lemma
also read. Their proofs and certificates remain unchecked here.
