---
name: set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/theorem_1_1
title: Theorem 1.1
desc: |
  Every finite coloring of pairs from $\omega_1^2$ is claimed to give a
  color-zero copy of $\omega_1\cdot\omega$ or a triangle of a single
  nonzero color.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** In
[[set_theory/howe_et_al_2026_finite_color_partition_relation_omega_1_squared/_index|version 1]]
(p. 1) the authors claim in ZFC that for every $k<\omega$ and
$c:[\omega_1^2]^2\to\{0,\ldots,k\}$, either some subset has inherited
order type $\omega_1\cdot\omega$ and all its pairs colored $0$, or three
distinct points have their three pairs colored alike in some color
$i\in\{1,\ldots,k\}$.

**Proof pointer.** Sections 2–3 organize the ordinal square into rows and
reduce to colorings with nested nonzero edges. Section 4 uses an induction
on the positive colors under the assumption that at most $\aleph_1$ dense
open sets in Baire space always have a common point. In §5 the authors
force this assumption with $\omega_2$ Cohen coordinates. A finite
monochromatic triangle would already exist in the ground model. For the
other alternative they use a $\Delta$-system argument on conditions
witnessing membership in the homogeneous set to recover uncountable
slices in an increasing sequence of rows. The proof concludes on p. 6.

**Read status.** Claims checked on 20 December 2026 against p. 1. The
structure of the proof and the final forcing argument were read, without
independent verification.

**Bears on.**

- [[../wiki/problems/set_theory/E1171/_index|Problem 1171]] for every finite
  $k$.
