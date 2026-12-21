---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_parts_i
title: Erdos917.erdos_917.parts.i
desc: |
  For each $k\ge4$ the maximum edge count is at least quadratic in
  the order under both vertex and edge criticality.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/f3043aeea679b12dae5f447c0b11adab07bbde77/Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean#L214-L216),
lines 198–212 and 214–216.
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000001&version=1)
was posted on 13 December 2026. The file carries the Apache 2.0 license.

**Statement.** Let $g_k(n)$ be the maximum edge count of a simple graph
of order $n$ and chromatic number $k$ in which deleting any vertex or
any edge lowers the chromatic number. Take zero for an empty class.
For each integer $k\ge4$ the declaration asserts that some $c>0$
depending on $k$ satisfies $g_k(n)\ge cn^2$ for all sufficiently large
integers $n$.

**Proof pointer.** The registry attributes the bound to Toft's 1970
construction. The statement requires only eventual growth and does
not specify a value of $c$.

**Read status.** Claims checked. The definitions, statement and registry
abstract were read on 20 December 2026. The challenge uses `sorry`.
The registry points to the `ListChromaticSubsetSumFreeAndCriticalGraphs`
solution module. Its proof was neither read nor replayed here.

**Bears on.** [[../wiki/problems/graph_coloring/E0917/_index|Problem 917]]
asks this first for the edge-critical maximum $f_k(n)\ge g_k(n)$.
