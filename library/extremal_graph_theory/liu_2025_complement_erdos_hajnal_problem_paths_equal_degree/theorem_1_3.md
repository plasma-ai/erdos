---
name: extremal_graph_theory/liu_2025_complement_erdos_hajnal_problem_paths_equal_degree/theorem_1_3
title: "Theorem 1.3: for n ≥ 2, K_{n,n+1} is the unique (2n+1)-vertex graph with at least n^2+n edges and no equal-degree pair joined by a path of length three"
desc: |
  For every n at least 2, every graph with 2n + 1 vertices and at least n
  squared plus n edges other than the complete bipartite graph with parts n
  and n + 1 has two vertices of the same degree joined by a path of length
  three.
created: 2026-10-08T15:11:47Z
updated: 2026-12-22T04:15:29Z
---

***

## Statement

**Theorem 1.3** (p. 1). "Let $n\ge2$. The unique $(2n+1)$-vertex graph
with at least $n^2+n$ edges, that does not contain two vertices of the same
degree joined by a path of length three, is the complete bipartite graph
$K_{n,n+1}$."

In particular, for $n\ge2$, a graph on $2n+1$ vertices with at least
$n^2+n$ edges that is not $K_{n,n+1}$ has two vertices of equal degree
joined by a path of length three. Since $K_{n,n+1}$ has exactly $n^2+n$
edges, every $(2n+1)$-vertex graph with at least $n^2+n+1$ edges has such
a pair, which is how the concluding remarks (p. 10) restate the result.

The theorem extends Chen and Ma's theorem, quoted in the paper as Theorem
1.2 (p. 1) with the range $n\ge600$, to every $n\ge2$; it answers the
paper's Problem 1.1 (p. 1), which it attributes to Erdős (its reference
[3], the Kalamazoo paper of 1991) and introduces as a question of Erdős and
Hajnal. The authors say their method "is different and useful for graphs
with large equal degrees" (p. 1).

**Source.** Z. Liu and Q. Zeng, *A complement of the Erdős-Hajnal problem
on paths with equal-degree endpoints*, arXiv:2505.00523v2 (4 August 2025),
14 pages; Theorem 1.3 on p. 1, read on the page image. A preprint; the
edition is identified in the
[[extremal_graph_theory/liu_2025_complement_erdos_hajnal_problem_paths_equal_degree/_index|source digest]].

**Read depth.** Proof verified with local corrections for Theorem 1.3.
The
[[../wiki/problems/extremal_graph_theory/E0816/claims/evidence/verify/whole_claim/report|review of 22 December 2026 UTC]]
and its
[[../wiki/problems/extremal_graph_theory/E0816/claims/evidence/verify/whole_claim/grade|independent grade]]
cover the statement on p. 1, the notation on p. 2 and §2 through the top
of p. 6 of [arXiv:2505.00523v2](https://arxiv.org/pdf/2505.00523v2).
The proof of the even-order Theorem 1.5 lies outside this check.

## Proof pointer

Suppose $G$ avoids the path. There are at most $n^2$ missing edges.
Let $\beta$ be the largest repeated degree and take $u,v$ of degree
$\beta$. Write $h=\mathbf1_{uv}$, $m=\beta-h$, $c=m-n$, $B$ for the
common neighbors and $D$ for the other vertices adjacent to neither.
Then $x=|B|$ and $d=|D|=x-2c-1$. Each vertex of the pair has $m-x$
neighbors outside $B\cup\{u,v\}$.

**Missing edges, pp. 2–4.** Equation (1) forbids every possible middle
edge of a path between $u$ and $v$. The count following (1) omits
missing edges inside each of the two private neighborhoods. Read it
and its substitution in (2) as lower bounds. When $c\ge1$, let $\gamma$
be the largest repeated number of neighbors in $D$ among vertices of
$B$. Such a repeat exists since $x\ge d+3$. Keeping the remainders
from (4) and (5) gives
$$
  e(\overline G)\ge n^2+c^2-c-h+
  2(c+1)(m-x)+(2c+1)(d-\gamma).
$$
If $\beta\ge n+1$ and $h=0$, equality forces $c=1$, $x=m=n+1$ and
$\gamma=d=n-2$. Both bounds contributing to the sum must be attained.
Thus every pair across $B,D$ is an edge and $D$ is independent.
Together with (1) this gives the bipartition $B,D\cup\{u,v\}$ of
$K_{n,n+1}$. If $\beta\ge n+1$ and $h=1$, equal degrees in $B$ give
a path through $uv$. Hence $c=0$ and the numbers of neighbors in $D$
run once through $0,\ldots,d$. Now (2) gives at least $n^2+2n-x-2$
missing edges. Only $x=n=2$ survives. The common neighbors $b_2,b_3$
then have degrees 2 and 3, and $b_3vb_2u$ has both ends of degree 3.

**Degree sum, p. 4.** It remains to exclude $\beta\le n$. For $n\ge5$,
Lemma 2.3 and the average degree force $\Delta=n+1$. Exactly one
vertex attains this maximum. The other degrees are at most $n$.
A degree strictly between $\beta$ and $\Delta$ could occur once, so
replace the printed $2n\beta+\Delta$ by the sufficient bound
$2e(G)\le 2n^2+n+1<2n(n+1)$.

**Small orders, pp. 5–6.** Lemma 2.4 gives $\beta\ge3$, excluding
$n=2$ in this remaining case. Lemma 2.5 needs the standing path
exclusion, as $K_4$ shows. Lemma 2.6 uses the reduction $\beta\le n$
at the top of p. 5, as $K_{2,3}$ shows. A universal vertex is impossible
by applying Lemma 2.5 to its neighbors of degree $\beta$.

Suppose $\Delta=2n-1$. For (*) consider three vertices sharing a
degree at least 3. Choose the sole nonneighbor of the maximum vertex
first if it belongs to the triple. Both other vertices are neighbors
of the maximum vertex, and at most one is the chosen intermediate
vertex. The resulting path rules out such a triple. Thus for $n=3,4$
the degree sums are at most 21 and 36, respectively, below the
required 24 and 40. This proves $\Delta\le2n-2$ in the reduced case.
For $\Delta\le n+1$ the preceding sum bound applies. For $n=4$ and
$\Delta=6$ the sum is at most $6+5+7\cdot4=39$.

## Dependencies

Lemmas 2.5 and 2.3 use Lemmas 4 and 5, respectively, in the proof of
[[extremal_graph_theory/chen_2025_problem_erdos_hajnal_paths_equal_degree/theorem_2|Chen and Ma's Theorem 2]].
Both proofs were verified in [arXiv:2503.19569v1](https://arxiv.org/pdf/2503.19569v1),
pp. 2–7. Chen and Ma assume $n\ge600$ in §2. The review derives
Lemma 5 for $n\ge5$ by checking all three degree maximizations. The
root comparison after their (16) holds for $n\ge6$. At $n=5$ the
smaller root $(87-\sqrt{249})/10$ exceeds $71/10$ but is less than 8.
Integrality gives $\Delta\le7<71/10$, which suffices for (17).

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0816/_index|Problem 816]].
  For every $n\ge2$, the unique extremal graph $K_{n,n+1}$ has exactly
  $n^2+n$ edges. Every larger edge count forces the path, including the
  count in the modified Statement. The theorem says nothing about $n=1$.
