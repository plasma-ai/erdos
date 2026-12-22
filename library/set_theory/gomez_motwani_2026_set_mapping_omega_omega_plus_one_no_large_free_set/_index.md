---
name: set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set
title: A set mapping on $\omega_{\omega+1}$ with no large free set
desc: |
  Gomez and Motwani use a diamond sequence to disprove the free-set
  assertion under GCH in Lean. Their manuscript claims that the equality
  at $\aleph_\omega$ alone suffices.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T02:30:42Z
---

# A set mapping on $\omega_{\omega+1}$ with no large free set

[[set_theory/_index|..]]

[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1173.

[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|theorem_1]]: Gomez and Motwani claim a map on $\omega_{\omega+1}$ whose values have
small intersections but meet every subset of full size in a backwards
pair.

[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/under_gch|under_gch]]: Under GCH, Gomez and Motwani prove the existence of a set mapping
with small pairwise intersections and no free set of size
$\aleph_{\omega+1}$.

***

Alex Gomez and Divij Motwani, *A set mapping on $\omega_{\omega+1}$ with
no large free set*, December 2026, 3 pp.,
[manuscript](https://github.com/divij-mot/erdos1173/blob/e473185945ca3fc44a9d1c6a1ac49e0924cec2fd/paper.pdf)
and [Lean development](https://github.com/divij-mot/erdos1173). The
[Palomar entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-05-000026&version=1)
of 5 December 2026 identifies the Lean revision as
`cb696ea58bb3a850dffa578944b9546c9e820972`. The authors credit a custom
autoresearch system with the Lean formalization.

**Digest.** The Lean theorem
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/under_gch|Erdos1173.under_GCH]]
answers [[../wiki/problems/set_theory/E1173/_index|Problem 1173]]
negatively under the generalized continuum hypothesis (GCH).
The construction uses a diamond sequence to predict initial segments of a
large set and branches through a tree to control the intersections.
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|Theorem 1]]
of the manuscript claims the same conclusion from the single equality
$2^{\aleph_\omega}=\aleph_{\omega+1}$.

**Held source.** The
[archive](evidence/assets/erdos_1173_formalization.tar.gz) contains the
entire tree at the registered commit. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline. The registered tree's `LICENSE` and
`formalization.yaml` give Apache-2.0, read 22 December 2026.

**Manuscript.** The
[license](https://github.com/divij-mot/erdos1173/blob/e473185945ca3fc44a9d1c6a1ac49e0924cec2fd/LICENSE)
at the manuscript revision gives Apache-2.0, read 20 December 2026.
The PDF prints no separate terms. The registered tree contains no paper,
and no separate copy of the manuscript is held.

**Read status.** Claims checked for the manuscript. Its construction was
read for the main steps. The
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/replay_receipt|kernel replay]]
and
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the negative answer under GCH. The result
under the single equality remains unverified.
