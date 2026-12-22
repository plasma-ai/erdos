# A tree construction for the linear independence question

**Conditional result for [issue #836](https://github.com/1337isnot1337/solved-conjectures/issues/836), 12 December 2026.** The graph below has order the continuum and chromatic number exactly $\aleph_1$. Every nonempty finite vertex set of size $n$ contains an independent set of size at least $(n+1)/3$. Thus **under the continuum hypothesis** it answers [Erdős, Hajnal and Szemerédi, Problem 2, p. 120](https://users.renyi.hu/~p_erdos/1982-11.pdf#page=4) affirmatively. The [iteration proof](iteration.md) gives the opposite consistency direction at the specified order.

## Construction

Write $\kappa=2^{\aleph_0}$ and take the tree $T$ of all sequences of ordinals below $\kappa$ of countable ordinal length, including the empty sequence. Order it by extension. There are $\kappa$ nodes, since each nonzero countable level has size $\kappa$ and there are $\aleph_1$ levels. Write $t i$ for the child obtained by appending $i$ to $t$, and $C(t)$ for all extensions of $t$, including $t$ itself.

For each $t$ choose an injection $j_t$ from $C(t0)$ into the nonzero ordinals below $\kappa$. For each $q$ in this cone, draw arcs from the one node $t j_t(q)$ to **all** nodes of the closed tree interval $[t0,q]$. These are all arcs. Use the underlying simple graph. Each source has a unique parent, and injectivity at that parent makes its outneighbors a chain. All arcs decrease lexicographic order at the first differing entry. Nodes of the same length joined by an edge must be siblings with one final entry zero and the other nonzero. Thus the length and a bit indicating a final zero give a proper coloring using at most $\aleph_1$ colors.

## Why countably many colors fail

Suppose $f$ is a proper coloring into the natural numbers. Write $P(t)=f[C(t)]$. For each $t$ we can find a strict extension $r$ such that $P(r)$ is a proper subset of $P(t)$.

Indeed start at $u_0=t0$. At step $m$, if color $m$ occurs in $C(u_m)$ choose an extension $u_{m+1}$ of that color, allowing equality. Otherwise keep the current node. The union $r$ of this chain has countable length. Every color in $P(r)$ was available at its step, hence appears somewhere on $[t0,r]$. The sibling $t j_t(r)$ is adjacent to that whole interval. Its color belongs to $P(t)$ and is missing from $P(r)$.

Iterate this strict decrease for $\omega_1$ steps from the empty sequence, taking unions at limit stages. Every such limit below $\omega_1$ is countable, so these unions are nodes and their palettes lie inside all previous palettes. The colors lost at successor steps are pairwise distinct, an impossibility.

## The finite bound

Let $S$ be a nonempty finite set of $n$ nodes with $L$ maximal elements in the extension order. For a node $t$ let $d(t)$ count its child cones meeting $S$. Only finitely many $t$ have $d(t)\ge2$, since each is the longest common prefix of two distinct maximal elements. Their total branching excess is

```math
 \sum_{t:\ d(t)\ge2}(d(t)-1)=L-1.
```

Indeed take the finite tree consisting of the maximal elements and their pairwise longest common prefixes, with each node joined to its closest retained strict ancestor when there is one. Its leaves are the maximal elements, and each branching node has exactly $d(t)$ children in this tree. Counting edges proves the identity, also when $L=1$.

Each node in $S$ with an outgoing arc inside $S$ is a nonpreferred child of some $t$ whose preferred child cone also meets $S$. At most $d(t)-1$ such nodes are charged to that parent. Thus at least $n-L+1$ nodes have no outgoing arc inside $S$, and these form an independent set.

On the $L$ maximal nodes every outdegree is at most one, since the targets from any one node form a chain. This induced graph is a forest. A cycle would force every vertex on it to send one arc along the cycle, giving a directed cycle contrary to strict lexicographic decrease. A bipartition therefore gives an independent set of size at least $L/2$. Taking the larger of the two bounds gives at least $(n+1)/3$.
