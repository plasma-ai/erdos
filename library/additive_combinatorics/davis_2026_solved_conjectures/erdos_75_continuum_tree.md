---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_75_continuum_tree
title: The continuum tree for the linear independence bound
desc: |
  Davis's tree graph has order the continuum, chromatic number $\aleph_1$
  and independence number at least $(n+1)/3$ on every nonempty set of
  $n$ vertices.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.** Cinna Davis,
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[the independence-ratio problem](https://github.com/1337isnot1337/solved-conjectures/tree/8ebd7c689eba7df9732e9f3011c379deb9e5b403/results/erdos-hajnal-szemeredi-independence),
`continuum-tree.md`, opening statement, 12 December 2026. The repository's
`LICENSE` gives MIT (read 20 December 2026).

**Statement.** In ZFC there is a simple graph $G$ with
$|V(G)|=2^{\aleph_0}$, $\chi(G)=\aleph_1$ and
$\alpha(G[X])\ge(|X|+1)/3$ for each nonempty finite vertex set $X$.

**Construction.** Take all sequences of ordinals below $2^{\aleph_0}$
of countable ordinal length, ordered by extension. Each nonzero level
has size continuum, as does the whole tree. For each node $t$ inject
the cone above its zero child $t0$, including $t0$, into the nonzero
digits by $j_t$. For each $q$ in the cone draw arcs from the sibling
$t j_t(q)$ to the interval $[t0,q]$. Take the underlying simple graph.
Arcs decrease lexicographic order and each source's targets lie on one
chain. Length and a bit indicating a final zero give $\aleph_1$ colors.

**Chromatic number.** Suppose the colors are natural numbers. Starting
at $t0$, visit an extension of color $m$ at step $m$ if possible,
allowing equality. The union $r$ of the chain has countable length.
Every color available in the cone of $r$ was available at its own step
and appears on $[t0,r]$. The color of $t j_t(r)$ thus disappears from
the cone when passing from $t$ to $r$. Taking unions at limits cannot
restore a color. Repeating for $\omega_1$ steps would lose uncountably
many different colors.

**Finite bound.** For a set of $n>0$ vertices let $L$ be the number of
maximal vertices. Retain the maxima and their pairwise longest common
prefixes. At each branching node $t$, the number $d(t)$ of occupied
child cones equals its degree down this finite tree. Counting edges
gives $\sum_t(d(t)-1)=L-1$ over the branching nodes. A selected source
of an internal arc is an immediate nonzero child whose parent's zero
cone is occupied. Charging each source once costs at most $d(t)-1$ per
parent. Thus the sinks form an independent set of size at least $n-L+1$.

On the maxima each outdegree is at most one. Any undirected cycle would
then be directed, contradicting lexicographic decrease. A bipartition of
this forest gives an independent set of size at least $L/2$. The larger
bound dominates their weighted average,

$$
\max(n-L+1,L/2)\ge\frac{n-L+1+2(L/2)}{3}=\frac{n+1}{3}.
$$

**Read status.** Proof verified by the
[[../wiki/problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/report|review]]
of 22 December 2026, covering `continuum-tree.md`, lines 1–31.

**Bears on.** Under the continuum hypothesis the order is $\aleph_1$,
giving the positive direction of the
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_75|independence result]]
for [[../wiki/problems/graph_coloring/E0075/_index|Problem 75]].
