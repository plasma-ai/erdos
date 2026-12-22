---
name: set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/under_gch
title: Erdos1173.under_GCH
desc: |
  Under GCH, Gomez and Motwani prove the existence of a set mapping
  with small pairwise intersections and no free set of size
  $\aleph_{\omega+1}$.
created: 2026-12-22T00:58:30Z
updated: 2026-12-22T00:58:30Z
---

***

**Source.**
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/_index|Alex Gomez and Divij Motwani]],
`Challenge.lean` and
[Solution.lean](https://github.com/divij-mot/erdos1173/blob/cb696ea58bb3a850dffa578944b9546c9e820972/Solution.lean#L397-L404),
`Erdos1173.under_GCH`, registered version 1.

**Statement.** Assume the generalized continuum hypothesis (GCH),
$2^{\aleph_\xi}=\aleph_{\xi+1}$ for every ordinal $\xi$. Put
$X=\omega_{\omega+1}$, $\mu=\aleph_\omega$ and $\lambda=\mu^+$.
There is a map $f:X\to\mathcal P(X)$ with $\alpha\notin f(\alpha)$ and
$|f(\alpha)|\le\mu$ for each $\alpha$, and
$|f(\alpha)\cap f(\beta)|<\mu$ whenever $\alpha\ne\beta$, such that
every $Y\subseteq X$ of size $\lambda$ contains distinct $\alpha,\beta$
with $\beta\in f(\alpha)$. The Lean theorem negates the assertion that
every such map has a free set of size $\lambda$.

**Proof pointer.** In `Solution.lean`, `two_power_aleph_omega0` specializes
GCH at $\omega$ and `exists_isDiamond` supplies a diamond sequence $A$.
For $\delta<\alpha$ the map chooses a point below $\delta$ from
$A_\delta$ matching a prescribed prefix of the branch for $\alpha$,
whenever such a point exists. The lemma `isSetMapping_f` gives
self-avoidance and both cardinal bounds. For a set of size $\lambda$,
`exists_mem_f` finds a pair violating freeness.

**Order of the pair.** The
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/report|statement review]]
also derives the ordered pair in the manuscript. If some $Y$ of size
$\lambda$ contained no $x<\alpha$ with $x\in f(\alpha)$, recursively
choose points of $Y$ above all earlier choices and outside their images.
At every stage below $\lambda$, each earlier point excludes at most $\mu$
points in its closed initial segment and image together. There are at
most $\mu$ earlier points, so at most $\mu\cdot\mu=\mu$ points are
excluded. The choices avoid all forward pairs, and $Y$ has no backward
pair by hypothesis. This gives a free set of size $\lambda$.

**Read status.** Proof verified for the negative answer under GCH.
On 2026-12-22 Plasma AI rebuilt the registered tree with Lean
`v4.35.0-rc2`. Comparator accepted the solution and the
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/replay_receipt|kernel replay]]
checked the full proof closure. The
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/grade|graded statement review]]
covers the full problem under GCH. The manuscript's
[[set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1|Theorem 1]]
under $2^\mu=\lambda$ alone remains unverified.

**Bears on.**

- [[../wiki/problems/set_theory/E1173/_index|Problem 1173]] in full.
