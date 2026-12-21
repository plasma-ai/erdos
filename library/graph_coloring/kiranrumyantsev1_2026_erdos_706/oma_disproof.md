---
name: graph_coloring/kiranrumyantsev1_2026_erdos_706/oma_disproof
title: OMA.disproof for Erdős Problem 706
desc: |
  The submitted theorem states that finite sets in the plane with arbitrarily
  many prescribed distances can require more colors than any fixed power of
  the distance count.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/kiranrumyantsev1_2026_erdos_706/_index|KirAnRumyantsev1's submission]],
`proofs/Erdos706.erdos_706.lean`, final theorem `OMA.disproof`, negating the
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/706.lean)
by reference to its type.

**Statement.** For each natural $C$ and arbitrarily large $r$ there are a
finite set $P\subset\mathbb R^2$ and a set $A$ of $r$ positive real
numbers such that the graph on $P$ joining distinct points exactly at
distances in $A$ has chromatic number greater than $r^C$.

**Proof pointer.** In namespace `D706`, `exact_from_rot_spectrum` takes
`rotated_spectrum_from_coloring` and `ergodic_wild_fourier` as inputs.
Its final contradiction compares the growth bound with the spectral
count after passing to a plane coloring by compactness.

**Read status.** Claims checked. The imported target and the end of the
file were read on 20 December 2026. The proof was not verified or built.

**Bears on.** This negates the polynomial bound in
[[../wiki/problems/graph_coloring/E0706/_index|Problem 706]].
