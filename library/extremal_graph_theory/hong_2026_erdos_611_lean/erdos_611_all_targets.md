---
name: extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets
title: JSP496.erdos_611_all_targets
desc: |
  The bundled Lean theorem claims the negation of the sublinear bound,
  counterexamples at every fixed density strictly between zero and one and
  a linear threshold for every fixed saving fraction in that range.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/hong_2026_erdos_611_lean/_index|Erdős Problem 611 in Lean]],
`src/JSP496/Targets.lean` and `R03_Closure.lean`, main version of
18 December 2026.

**Statement.** Let $q$ be the minimum size of an inclusion-maximal clique
and $T$ the fewest vertices meeting all maximal cliques of size at least
two. The graphs below are simple graphs on $\mathrm{Fin}\,n$. The theorem
asserts all three of the following.

- It is false that for every $c,\epsilon>0$, for all sufficiently large
  $n$, every graph with $q\ge cn$ satisfies $T\le\epsilon n$.
- For every $0<c<1$ there exists $\delta>0$ such that for each sufficiently
  large $n$ some graph satisfies $q\ge cn$ and $T\ge\delta n$.
- For each fixed $0<c<1$, the infimum of natural numbers $k$ for which
  $q\ge k$ implies $T<(1-c)n$ for every such graph is $\Theta_c(n)$.

**Proof pointer.** `R03_Closure.lean` uses `O04_linear_all_c` both in
the complement argument for `R01_strong` and in the threshold construction
for `R02_theta`. The first conclusion follows from the second. The
definitions of `cliqueSizes` and `IsBigMaximalClique` distinguish the
cliques used for $q$ and $T$. In the counterexamples $q\ge2$ for large $n$.

**Read status.** Claims checked on 2026-12-20 against the definitions and
final proof steps. No build, replay or verification of the inputs here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0611/_index|Problem 611]]. This is a
  formalization of the two answers claimed by Davis.
