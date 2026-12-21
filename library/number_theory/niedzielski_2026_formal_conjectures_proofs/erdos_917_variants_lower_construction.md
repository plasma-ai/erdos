---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_lower_construction
title: Erdos917.erdos_917.variants.lower_construction
desc: |
  The Lean statement gives the residue-dependent lower bound of Toft
  for arbitrarily large orders at each $k\ge6$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/f3043aeea679b12dae5f447c0b11adab07bbde77/Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean#L218-L221),
lines 198–212 and 218–221.
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000001&version=1)
was posted on 13 December 2026. The file carries the Apache 2.0 license.

**Statement.** Let $g_k(n)$ be the maximum edge count of a simple graph
of order $n$ and chromatic number $k$ in which deleting any vertex or
any edge lowers the chromatic number. Take zero for an empty class.
For each integer $k\ge6$ the declaration asserts that arbitrarily large
integers $n$ satisfy

$$
g_k(n)\ge\frac12\left(1-\frac1{\lfloor k/3\rfloor+\delta_k}\right)n^2,
\qquad(\delta_{3m},\delta_{3m+1},\delta_{3m+2})=(0,1/7,24/69).
$$

**Proof pointer.** The registry cites the constructions of Toft and
Stiebitz. The last increment is $24/69=8/23$. For $3\nmid k$ the positive
increment increases the coefficient by a constant depending only on $k$.

**Read status.** Claims checked. The definitions, statement and registry
abstract were read on 20 December 2026. The challenge uses `sorry`.
The registry points to the `ListChromaticSubsetSumFreeAndCriticalGraphs`
solution module. Its proof was neither read nor replayed here.

**Bears on.** [[../wiki/problems/graph_coloring/E0917/_index|Problem 917]]
asks about the edge-critical maximum $f_k(n)\ge g_k(n)$. The strict gain
for $3\nmid k$ also refutes the proposed asymptotic for that maximum.
