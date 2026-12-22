---
name: distance_problems/tripodo_2026_erdos_670_r29/erdos_670
title: Erdos670.erdos_670
desc: |
  In some fixed dimension the proposed asymptotic lower bound on the
  diameter of sets with separated distances fails.
created: 2026-12-22T02:47:05Z
updated: 2026-12-22T02:47:05Z
---

***

**Source.**
[[distance_problems/tripodo_2026_erdos_670_r29/_index|John Tripodo]],
`Solution.lean`, `Erdos670.erdos_670`, registered version 1.

**Statement.** For some fixed integer $d\ge1$ and some fixed real
$\varepsilon>0$, arbitrarily large integers $n$ admit an $n$-point
set $A\subseteq\mathbb R^d$ with separated distances and

$$
\operatorname{diam} A<(1-\varepsilon)n^2.
$$

Separation means that the lengths of different unordered pairs of
distinct points differ by at least one. The pairs may share a point.

**Proof pointer.** The theorem negates the eventual lower bound without
specifying $d$ or $\varepsilon$. In `Solution.lean` Tripodo takes $d=29$ and
$\varepsilon=1/1000$. Given any cutoff $N$, `r29_sets_600` supplies
the same sets as the
[[distance_problems/tripodo_2026_erdos_670_r29/erdos_670_variants_tripodo|quantitative theorem]]
at some $n\ge\max\{N,600\}$. Their diameters are below $(499/500)n^2$,
which is strictly less than the required $(999/1000)n^2$.

**Read status.** Claims checked in `Challenge.lean` and `Solution.lean`,
including the separation predicate and the final argument. The
[[distance_problems/tripodo_2026_erdos_670_r29/evidence/verify/replay_receipt|kernel replay]]
and
[[distance_problems/tripodo_2026_erdos_670_r29/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the negation.

**Bears on.** This disproves
[[../wiki/problems/distance_problems/E0670/_index|Problem 670]] even
when the rate in the $o(1)$ term may depend on $d$.
