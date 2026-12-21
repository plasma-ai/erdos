---
name: set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set
title: A set mapping on $\omega_{\omega+1}$ with no large free set
desc: |
  Gomez and Motwani claim a counterexample to the free-set question from
  $2^{\aleph_\omega}=\aleph_{\omega+1}$ using a diamond sequence. Their Lean
  development states the negative answer under GCH.
license: Apache-2.0
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

# A set mapping on $\omega_{\omega+1}$ with no large free set

[[set_theory/_index|..]]

[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|theorem_1]]: Gomez and Motwani claim a map on $\omega_{\omega+1}$ whose values have
small intersections but meet every subset of full size in a backwards
pair.

***

Alex Gomez and Divij Motwani, *A set mapping on $\omega_{\omega+1}$ with
no large free set*, December 2026, 3 pp.,
[manuscript](https://github.com/divij-mot/erdos1173/blob/e473185945ca3fc44a9d1c6a1ac49e0924cec2fd/paper.pdf)
and [Lean development](https://github.com/divij-mot/erdos1173). The
[Palomar entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-05-000026&version=1)
of 5 December 2026 identifies the Lean revision.

[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|Theorem 1]]
claims a negative answer to
[[../wiki/problems/set_theory/E1173/_index|Problem 1173]].
The construction uses a diamond sequence to predict initial segments of a
large set and branches through a tree to control the intersections.

**License.** Read 20 December 2026. The repository's
[license](https://github.com/divij-mot/erdos1173/blob/e473185945ca3fc44a9d1c6a1ac49e0924cec2fd/LICENSE)
and formalization metadata give Apache-2.0. The PDF prints no separate
terms. No file of this source is held.

**Read status.** Claims checked on 20 December 2026 against the printed
statement and the Lean declaration. The construction was read for its main
steps. No proof was verified or rebuilt.
