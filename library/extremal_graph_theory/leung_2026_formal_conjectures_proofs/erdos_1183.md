---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1183
title: Erdos1183.erdos_1183.parts.iii
desc: |
  Mira Leung claims a Lean proof that the guaranteed size of a monochromatic
  union-closed family grows faster than every power and slower than every
  exponential of base greater than one.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[erdos-1183-parts-iii](https://github.com/miraleung/formal-conjectures-proofs/tree/685fd7877cffea5a0bbdba88015276fabf0b84c0/erdos-1183-parts-iii).
The
[public announcement](https://github.com/google-deepmind/formal-conjectures/pull/9332)
is dated 6 December 2026. The version read is the one
[registered with Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000008&version=1)
on 10 December. The project metadata and solution header give Apache 2.0
(read 2026-12-20). Leung credits Gemini with assistance.

**Statement.** Let $F(n)$ be the greatest size guaranteed for a
monochromatic family closed under pairwise unions in any two-coloring of
the power set of an $n$-element set. In `Solution.lean` the theorem
`erdos_1183.parts.iii` asserts that for each real $c$, eventually
$n^c<F(n)$, and for each real $\varepsilon>0$, eventually
$F(n)<(1+\varepsilon)^n$. The definition in `Erdos1183/Defs.lean` uses
the supremum of the guaranteed sizes.

**Proof pointer.** The solution uses `exists_poly_lower_bound` in
`Lower.lean` and `exists_coloring_card_lt` in `Upper.lean`.
The lower argument counts monochromatic cubes and aligns permutations.
The upper coloring alternates between bands of consecutive set sizes.
A dimension bound and Sauer–Shelah control the family size.

**Read status.** Claims checked. The definition, target, final argument
and proof outlines were read on 2026-12-20. The imported proofs were not
verified. No build or replay was performed here.

**Bears on.** Both definite questions in
[[../wiki/problems/ramsey_theory/E1183/_index|Problem 1183]] concern $F(n)$.
