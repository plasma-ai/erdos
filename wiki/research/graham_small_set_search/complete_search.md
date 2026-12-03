---
name: research/graham_small_set_search/complete_search
title: A complete search for the zero-sum lifting step
desc: |
  A search with exact integer certificates that branches on every short
  cyclic arc of an ordering with no arc forced to vanish. It confirms the
  zero-sum lifting step of the small-set sequencing argument in every
  abelian group up to size ten.
created: 2026-10-29T16:09:03Z
updated: 2026-10-29T16:09:03Z
---

***

This page is author-recorded and has had no independent review. It belongs to
the [[research/graham_small_set_search/_index|audit of a small-set sequencing
search]].

## Target

The zero-sum lifting step at size $k$, the first case of Proposition 4.1 of
the audited source. In an abelian group let $a_1,a_2,x_2,\ldots,x_{k-1}$ be
$k$ distinct nonzero elements summing to $0$, let $x_1=a_1+a_2$ differ from
every $x_j$, and suppose that no proper arc of the cyclic order
$(x_1,\ldots,x_{k-1})$ sums to $0$, so that this order sequences the
zero-sum set $A'=\{x_1,\ldots,x_{k-1}\}$. Then
$A=\{a_1,a_2,x_2,\ldots,x_{k-1}\}$ has a sequencing.

## The search

The proof is by contradiction, as a search over lattices. A node is the
lattice $L\subseteq\mathbb Z^k$ of integer vectors $u$ for which $u\cdot a=0$
has been forced, and the root is spanned by the all-ones vector. The quotient
$\mathbb Z^k/L$ is the universal group of the forced relations, so a known
non-equality fails in every group satisfying them exactly when its vector lies
in $L$. A node closes when $L$ contains some $e_i$, some $e_i-e_j$, a proper
arc of the $A'$ cycle or some $x_1-x_j$, and this membership test is exact.

Otherwise the search chooses a cyclic ordering of $A$ none of whose proper
arcs lies in $L$. A counterexample has a zero-sum proper arc in that ordering.
Its complement is a zero-sum proper arc too, so one of the two has length at
most $k/2$, and length $1$ is impossible. The node's children add each arc of
length $2$ to $\lfloor k/2\rfloor$, taking one arc of each complementary pair
at length $k/2$. Each child adds a relation outside $L$, so the lattices
strictly increase along a branch, and every branch is finite because
$\mathbb Z^k$ is Noetherian. Lattices are memoized by Hermite normal form.

The ordering only steers the search: every choice keeps the case split
complete. The implementation starts from the parent's ordering and repairs it
by an adjacent swap, or by a seeded backtracking search, when one of its arcs
lies in $L$. It then swaps pairs of elements while that lowers the number of
arcs not refuted at once. A node with no usable ordering would end the search
with a failure; none occurs.

## Results

The search refutes every counterexample for $4\le k\le10$:

| $k$ | nodes | depth |
|---|---|---|
| 4 | 5 | 2 |
| 5 | 15 | 2 |
| 6 | 69 | 3 |
| 7 | 399 | 5 |
| 8 | 3516 | 7 |
| 9 | 32274 | 9 |
| 10 | 460344 | 10 |

The counts depend on the seeded ordering heuristic. They grew by factors of
$5.8$, $8.8$, $9.2$ and $14.3$ from $k=6$ to $k=10$; at nine- to fourteenfold
per size the size $22$ of the audited source would need about $10^{17}$ to
$10^{19}$ nodes.

## Consequences and limits

With the source's Recursive Lemma (Corollary 2.5), the subgroup case it cites,
and the sequenceability of sets of at most nine elements that it attributes to
Alspach and Liversidge, the case $k=10$ gives that every zero-sum set of ten
nonzero elements of an abelian group is sequenceable; none of these inputs is
checked here. For [[problems/additive_combinatorics/E0475/_index|Problem 475]]
this adds nothing, since the sizes $t\le12$ are known at every prime. The
non-zero-sum lifting step, Proposition 4.2 with its $k-1$ positions of the
merged element, is not implemented, nor is the case without inverse pairs.

## Verification

Clause 4 of [the entry point](evidence/main.py) runs the search for
$4\le k\le10$, checks that it refutes every counterexample and never meets a
node without a usable ordering, and prints the node counts. The search is
[util/complete_search.py](evidence/util/complete_search.py) on the exact
lattice arithmetic of [util/lattice.py](evidence/util/lattice.py).
