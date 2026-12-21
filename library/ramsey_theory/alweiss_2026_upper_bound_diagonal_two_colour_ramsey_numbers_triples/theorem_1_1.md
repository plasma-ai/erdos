---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1
title: Theorem 1.1 on the diagonal two-color Ramsey number of triples
desc: |
  Claims $\log\log r_3(n,n)\le C(\log n)^3$ for all sufficiently large
  $n$ and an absolute constant $C$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In
[[ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/_index|Alweiss's preprint]],
Theorem 1.1 (v1 and v2, p. 1), let $r_3(n,n)$ be the least $N$ such that
every red-blue coloring of the triples of $[N]$ has $n$ points with all
triples the same color. For some absolute $C$ and all sufficiently large
$n$, the claimed bound with natural logarithms is

$$
\log\log r_3(n,n)\le C(\log n)^3.
$$

In particular, for each fixed $c>0$ it would give $r_3(n,n)<2^{2^{n^c}}$
for all sufficiently large $n$.

**Proof pointer.** Section 1 of v2 rounds $n$ up to a power of two. Lemma
1.2 splits classes of pairs so that a red clique of half the target size
is rare or can be extended in the parent class, apart from exceptions.
Sections 1.2 and 1.3 iterate the split down to pairs. The resulting bound
on the probability of drawing two distinct vertices contradicts the bound
on the largest atom when $N\ge 10e^{R_0}$, with $\log R_0=O((\log n)^3)$.

**Read status.** Claims checked. The statements in v1 and v2 and the
refinement and induction steps in v2 were read on 2026-12-20. The proof
of the splitting lemma was not checked.
