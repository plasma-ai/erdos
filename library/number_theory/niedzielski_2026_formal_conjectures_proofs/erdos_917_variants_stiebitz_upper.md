---
name: number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_917_variants_stiebitz_upper
title: Erdos917.erdos_917.variants.stiebitz_upper
desc: |
  For each $k\ge4$ the formal upper bound is strictly below the
  extremal number for a clique of order $k-1$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.** Skyler Niedzielski,
[[number_theory/niedzielski_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean](https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/f3043aeea679b12dae5f447c0b11adab07bbde77/Palomar/GraphColoringCriticalityAndGeometryI/Challenge.lean#L231-L234),
lines 198–212 and 231–234.
[Palomar version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-13-000001&version=1)
was posted on 13 December 2026. The file carries the Apache 2.0 license.

**Statement.** Let $g_k(n)$ be the maximum edge count of a simple graph
of order $n$ and chromatic number $k$ in which deleting any vertex or
any edge lowers the chromatic number. Take zero for an empty class.
For each fixed integer $k\ge4$ the declaration asserts that for all
sufficiently large $n$,

$$
g_k(n)<\operatorname{ex}(n,K_{k-1}),
$$

where the right side is the largest size of a graph of order $n$ with
no clique on $k-1$ vertices.

**Proof pointer.** The abstract describes a proof of Stiebitz's bound
using Kővári–Sós–Turán, Erdős–Stone stability and Simonovits's refinement
of a maximum cut.

**Read status.** Claims checked. The definitions, statement and registry
abstract were read on 20 December 2026. The challenge uses `sorry`.
The registry points to the `ListChromaticSubsetSumFreeAndCriticalGraphs`
solution module. Its proof was neither read nor replayed here.

**Bears on.** [[../wiki/problems/graph_coloring/E0917/_index|Problem 917]]
has $f_k(n)=\max_{m\le n}g_k(m)$. For large $m$ use monotonicity of
the extremal number. The finitely many smaller orders have bounded
edge counts, eventually below the same threshold.
