---
name: ramsey_theory/lazebnik_mubayi_2002_new_lower_bounds_ramsey_numbers_graphs_hypergraphs/theorem_1
title: "Theorem 1: t k^2 + 1 ≤ r_k(K_{2,t+1}) ≤ t k^2 + k + 2, and r_k(C_4) ≥ k^2 + 2 for every prime power k"
desc: |
  Lazebnik and Mubayi's bracket t k^2 + 1 ≤ r_k(K_{2,t+1}) ≤ t k^2 + k + 2,
  the lower bound for t and k powers of one prime, with the four-cycle bound
  r_k(C_4) ≥ k^2 + 2 for every prime power k, odd or even.
created: 2026-12-04T01:56:32Z
updated: 2026-12-04T01:56:32Z
---

***

**Source.** Theorem 1 on p. 2 of F. Lazebnik and D. Mubayi, *New lower bounds
for Ramsey numbers of graphs and hypergraphs*, Advances in Applied Mathematics
28 (2002), in the authors' manuscript dated June 11, 2005, as identified on the
[[ramsey_theory/lazebnik_mubayi_2002_new_lower_bounds_ramsey_numbers_graphs_hypergraphs/_index|source card]];
its lower bounds are proved as Theorem 4 on p. 3. Pages and labels are the
manuscript's; the journal version was not read.

**Read depth.** Claims checked: Theorems 1 and 4 and the definitions they use
(pp. 1--3) were read clause by clause on the page images of pp. 2 and 3 and in
the text layer. The proof of Theorem 4 (pp. 3--5) and the proof of the upper
bound (Lemma 5 and the paragraph after it, pp. 5--6) were read for the pointer
below but not checked step by step. Nothing here is independently reviewed.

## Statement

**Theorem 1** (p. 2). Let $p$ be a prime. Then

$$
tk^2+1\le r_k(K_{2,t+1})\le tk^2+k+2,
$$

where the lower bound holds when $t$ and $k$ are both powers of $p$. If $k$
is a prime power, then

$$
r_k(C_4)\ge k^2+2.
$$

Here $r_k(G)$ is the least $n$ such that every coloring of the edges of $K_n$
with $k$ colors has a monochromatic copy of $G$ (pp. 1--2), the convention of
the problem pages, and $C_4=K_{2,2}$ is the case $t=1$. The theorem attaches
the prime $p$ to the lower bound only; the upper bound is proved in Section 3
for all positive integers $t$ and $k$. The second statement needs only that
$k$ is a prime power, odd or even.

**Theorem 4** (p. 3), which proves the lower bounds: let $k$, $r$, $t$ be
positive integers with $k$ and $t$ powers of a prime $p$. Then
$r_k(\mathcal H^{(r)}(2,t+1))$ is at least $tk^2-k+1$ when $r\ge3$, at least
$tk^2+1$ when $r=2$, and at least $k^2+2$ when $r=2$ and $t=1$. Here
$\mathcal H^{(r)}(2,t+1)$ is the complete $r$-partite $r$-graph with $r-2$
parts of size $1$, one of size $2$ and one of size $t+1$ (p. 2), and
$\mathcal H^{(2)}(2,t+1)=K_{2,t+1}$ (p. 3). The proof takes $q=tk$ and, when
$t=1$, lets $q=k$ be any prime power, so $t=1$ is admitted.

## Proof pointer

Lower bounds (pp. 3--5). Let $F$ be the field of $q=tk$ elements and $H$ an
additive subgroup of order $t$, with cosets $H_1,\ldots,H_k$. For $r=2$ the
$n=q^2/t=tk^2$ vertices are the classes of $F\times F$ under
$(a,b)\sim(a,b+\alpha)$, $\alpha\in H$, and the edge between the classes of
$(a_1,b_1)$ and $(a_2,b_2)$ gets color $j$ when $a_1a_2-b_1-b_2\in H_j$. Two
distinct vertices have at most $t$ common neighbors in one color: for each of
the $t^2$ choices of the two values in $H_j$, the two linear conditions on a
common neighbor $(x,y)$ have at most one solution, and the solutions fall into
classes of size $t$. So no color class contains $K_{2,t+1}$, and
$r_k(K_{2,t+1})\ge tk^2+1$. For $t=1$ the cosets are
single field elements and the colors are indexed by $F$. One more vertex $v$
is joined to each vertex $(a,b)$ in color $a$. A monochromatic $C_4$ through
$v$ in color $a$ would contain two vertices $(a,b)$ and $(a,b')$ with a
common neighbor $(x_1,x_2)$ in color $a$, so $ax_1-b-x_2=ax_1-b'-x_2$ and
$b=b'$. The $k$-coloring of $K_{k^2+1}$ so obtained has no monochromatic
$C_4$, so $r_k(C_4)\ge k^2+2$; the argument uses no parity of $q$.

Upper bound (pp. 5--6). Lemma 5 at $r=2$ is the Kővári--Sós--Turán bound
$\mathrm{ex}(n,K_{2,t+1})\le\sqrt t\,n^{3/2}/2+n/4$. A $k$-coloring of
$K_n$ with $n=tk^2+k+2$ has a color class with at least $\binom n2/k$ edges,
and this exceeds the bound, since the comparison reduces to
$k^2/4+k+1>0$; so the class contains $K_{2,t+1}$.

In these proofs the manuscript's references to its own displays run one ahead
of the printed labels; read with that shift the steps match.

## Dependencies

- The Kővári--Sós--Turán bound (the paper's [10]) for the upper bound.
- The added vertex for $t=1$ follows Lazebnik and Woldar (the paper's [11]);
  the argument is written out in full on p. 5.

## Bears on

- [[../wiki/problems/ramsey_theory/E0555/_index|Problem 555]]: the case $n=2$,
  where $R_k(C_4)\ge k^2+2$ holds for every prime power $k$, odd or even; it
  determines no instance for every $k$.
- [[../wiki/problems/ramsey_theory/E0558/_index|Problem 558]]: the case $s=2$,
  pinned to within $k+1$ when $t$ and $k$ are powers of the same prime.
