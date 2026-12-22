---
name: ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/erdos_181
title: Erdos181.erdos_181
desc: |
  A single positive constant $C$ gives $R(Q_n)\le C2^n$ for every
  $n\ge0$. The monochromatic copy of the cube need not be induced.
created: 2026-12-22T04:33:25Z
updated: 2026-12-22T04:33:25Z
---

***

**Source.**
[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/_index|Yao Xu]],
version 1.0.0, `HypercubeRamsey/Main.lean`, lines 14–17,
`Erdos181.erdos_181`. The comparison statement is in
`Challenge.lean`, lines 62–64.

**Statement.** There is a real constant $C>0$ such that

$$
R(Q_n)\le C2^n\qquad(n\ge0).
$$

The vertices of $Q_n$ are the binary words of length $n$. Two words
are adjacent if they differ in exactly one coordinate. The Ramsey
number is the least $M$ such that every red-blue edge coloring of
$K_M$ contains a monochromatic copy of $Q_n$.

In `HypercubeRamsey/FormalConjectures.lean`, `diagonalGraphRamsey`
applies `graphRamsey` with the same graph in both colors. The red
edges form a simple graph and the blue edges form its complement.
`IsContained` requires an injective map preserving edges. Extra edges
between image vertices are allowed. A monochromatic clique on $2^n$
vertices contains the cube, so finite Ramsey theory ensures that
the infimum defining `graphRamsey` is over a nonempty set of sizes.
For $n=0$ the single empty word gives $R(Q_0)=1$.

**Proof pointer.** The imported `OAI.Combinatorics.Ramsey.Hypercube`
supplies `counterexample_sequence_of_not_linear`, Lemma 2.1 of
[[ramsey_theory/openai_2026_hypercube_ramsey_number_has_linear_order/theorem_1_1|the preprint's argument]].
An unbounded ratio $R(Q_n)/2^n$ would give a sequence of red-blue
colorings of $K_{N,N}$ with $n\to\infty$, $N/2^n\to\infty$ and
$N\le n2^n$, with no monochromatic $Q_n$.

In `HypercubeRamsey/Interface.lean`, `no_badSeq` combines the density
estimates and the exclusion of clusters with `partC_main` to derive a
contradiction. The embedding assigns distinct vertices to words of
odd parity. Hall's theorem then matches each even word to a distinct
vertex joined in the chosen color to the images of all its neighbors.
This gives `linear_bound`. In `HypercubeRamsey/Bridge.lean`,
`diagonalGraphRamsey_hypercube` identifies the two Ramsey numbers,
and `erdos_181_of_linear` transfers the bound to the stated definitions.

**Read status.** Proof verified for `Erdos181.erdos_181`. The
[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 used Lean `v4.34.1`. The
[[ramsey_theory/xu_2026_hypercube_ramsey_number_has_linear_order_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day confirms the definition of a copy, the minimum over host
sizes and the single constant for all dimensions.

**Bears on.** This is the upper bound in
[[../wiki/problems/ramsey_theory/E0181/_index|Problem 181]].
The elementary lower bound $R(Q_n)\ge2^n$ gives the matching order.
The declaration gives no numerical constant or limit of $R(Q_n)/2^n$.
