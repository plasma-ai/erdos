---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_not_asymptotic
title: Erdos917.erdos_917.variants.not_asymptotic
desc: |
  The pointwise disproof in Lean covers each $k\ge6$ not divisible
  by three.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/f3043aeea679b12dae5f447c0b11adab07bbde77/Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean#L223-L225),
lines 198–212 and 223–225.
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000001&version=1)
was posted on 13 December 2026. The file carries the Apache 2.0 license.

**Statement.** Let $g_k(n)$ be the maximum edge count of a simple graph
of order $n$ and chromatic number $k$ in which deleting any vertex or
any edge lowers the chromatic number. Take zero for an empty class.
For each fixed integer $k\ge6$ with $3\nmid k$, the declaration asserts

$$
g_k(n)\not\sim\frac12\left(1-\frac1{\lfloor k/3\rfloor}\right)n^2
\qquad(n\to\infty).
$$

**Proof pointer.** The
[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_lower_construction|lower construction]]
gives a strictly larger coefficient for arbitrarily large $n$, so the
ratio to the proposed expression cannot tend to one.

**Read status.** Claims checked. The definitions, statement and registry
abstract were read on 20 December 2026. The challenge uses `sorry`.
The registry points to the `ListChromaticSubsetSumFreeAndCriticalGraphs`
solution module. Its proof was neither read nor replayed here.

**Bears on.** [[../wiki/problems/graph_coloring/E0917/_index|Problem 917]]
uses the larger maximum $f_k(n)$. The same strict lower bound transfers
to it. The negation of asymptotic equivalence alone would not suffice.
