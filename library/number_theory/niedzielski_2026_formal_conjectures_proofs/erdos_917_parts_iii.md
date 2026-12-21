---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_parts_iii
title: Erdos917.erdos_917.parts.iii
desc: |
  The formal statement negates the universal asymptotic formula for
  the maximum edge count of critical graphs.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/f3043aeea679b12dae5f447c0b11adab07bbde77/Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean#L227-L229),
lines 198–212 and 227–229.
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000001&version=1)
was posted on 13 December 2026. The file carries the Apache 2.0 license.

**Statement.** Let $g_k(n)$ be the maximum edge count of a simple graph
of order $n$ and chromatic number $k$ in which deleting any vertex or
any edge lowers the chromatic number. Take zero for an empty class.
The declaration denies that every integer $k\ge6$ satisfies

$$
g_k(n)\sim\frac12\left(1-\frac1{\lfloor k/3\rfloor}\right)n^2
\qquad(n\to\infty).
$$

**Proof pointer.** A single instance such as $k=7$ of the
[[number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_not_asymptotic|pointwise disproof]]
suffices. The statement makes no assertion about $k=6$ in isolation.

**Read status.** Claims checked. The definitions, statement and registry
abstract were read on 20 December 2026. The challenge uses `sorry`.
The registry points to the `ListChromaticSubsetSumFreeAndCriticalGraphs`
solution module. Its proof was neither read nor replayed here.

**Bears on.** [[../wiki/problems/graph_coloring/E0917/_index|Problem 917]]
asks this third question for $f_k(n)\ge g_k(n)$. The strict excess in
the lower construction also refutes the formula for $f_k$ at seven.
