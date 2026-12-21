---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1189_parts_iii
title: Erdos1189.erdos_1189.parts.iii
desc: |
  Mira Leung claims a Lean proof that the largest reciprocal sum for $k$
  irreducible covering moduli has order $\log k$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|formal-conjectures-proofs]],
[erdos-1189-parts-iii](https://github.com/miraleung/formal-conjectures-proofs/tree/c1c94d8ad5cf4b2b9718d0fc8488249825257322/erdos-1189-parts-iii),
`Solution.lean` and `Erdos1189/Defs.lean`. The
[6 December posting](https://github.com/miraleung/formal-conjectures-proofs/tree/ed416f4311997edd98cee870993cfc810252fd2f/erdos-1189-parts-iii)
has the same statement and proof as the version registered by
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000013&version=1)
on 12 December 2026. The project's `formalization.yaml` and the header
of `Erdos1189/Proof.lean` specify Apache-2.0 (read 2026-12-20).

**Statement.** Let $R(k)$ be the supremum of $\sum_{m\in M}1/m$ over
$k$-element sets $M$ of integers greater than one such that some choice
of one residue for each modulus covers $\mathbb Z$ and no proper subset
admits any such choice. Use zero for the supremum of the empty set.
The theorem states $R(k)=\Theta(\log k)$ as $k\to\infty$.

**Proof.** In `Erdos1189/Proof.lean` the upper bound
(`maxReciprocalSum_le_two_mul_log`, line 128) compares each sum with
$\sum_{i=2}^{k+1}1/i\le\log(k+1)\le2\log k$ for $k\ge2$. For the lower
bound (`maxReciprocalSum_ge_const_mul_log`, line 1450),
`exists_iterated_covering` supplies a set with exactly $k$ moduli by
varying the starting size and the number of successive prime steps.
A lower estimate for $\sum_{p\le x}(\log p)/p$ gives
$R(k)\ge(\log k)/64$ for $k\ge262144$. The definitions import Mathlib.

**Read status.** Claims checked. The definitions, final theorem,
two estimates and selected steps of the construction were read. The
proof was neither built nor replayed here.

**Bears on.**

- [[../wiki/problems/covering_systems/E1189/_index|Problem 1189]] asks for this
  maximum for sets of
  fixed size.
