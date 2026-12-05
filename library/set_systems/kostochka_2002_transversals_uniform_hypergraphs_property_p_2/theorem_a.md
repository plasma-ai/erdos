---
name: set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_a
title: "Theorem A (p. 276, cited from [1]): f(r,p,t) > rp^{-1/t}, and f(r,p,t) ≤ t⌈r(⌊p^{1/t}⌋ − 1)^{-1}⌉ for r > p > 2^t"
desc: |
  The general bounds of Erdős, Fon-Der-Flaass, Kostochka and Tuza (1992) as
  Kostochka quotes them: f(r,p,t) > rp^{-1/t} always, and
  f(r,p,t) ≤ t⌈r/(⌊p^{1/t}⌋ − 1)⌉ for r > p > 2^t; for t = 2 and p ≥ 16 the
  upper bound is at most 2⌈r/3⌉, for families with at least p members.
created: 2026-12-05T06:53:35Z
updated: 2026-12-05T06:53:35Z
---

***

**Source.** Theorem A, p. 276, of Alexandr V. Kostochka, *Transversals in
uniform hypergraphs with property $(p,2)$*, Combinatorica 22 (2002), 275--285,
DOI 10.1007/s004930200013, where it is cited from [1], P. Erdős,
D. G. Fon-Der-Flaass, A. V. Kostochka and Zs. Tuza, *Small transversals in
uniform hypergraphs*, Siberian Adv. Math. 2 (1992), 82--88, which the library
does not hold. The edition read is named on the
[[set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/_index|source card]].

## Statement

Notation (p. 275): $\tau$ is the transversal number; a family has property
$(p,t)$ if every subfamily of exactly $p$ members has a transversal of at most
$t$ points; for $p>t\ge1$ and $r\ge2$, $f(r,p,t)$ is the largest transversal
number of an $r$-uniform family with property $(p,t)$.

**Theorem A** [1] (p. 276, quoted). "(i) For every $r,p$ and $t$,
$f(r,p,t)>rp^{-1/t}$; (ii) for $r>p>2^t$,
$f(r,p,t)\leq t\left\lceil r(\lfloor p^{1/t}\rfloor-1)^{-1}\right\rceil$."

The paper's summary after Theorem 1 (p. 276), for $t=2$: "Theorem A gives
$\frac{r}{\sqrt p}<f(r,p,2)\leq\frac{2r}{\sqrt p-o(\sqrt p)}$ and the lower
bound is given by $h(r,p,2)$", where $h(r,p,t)$ is the largest $n$ for which
the complete $r$-uniform hypergraph on $n$ vertices has the property. The
same paragraph of [1] is cited for the exact values of $f(r,p,2)$ for
$3\le p\le6$, "in particular, $f(r,6,2)=r$" (p. 276).

**The case $t=2$.** Part (ii) reads
$f(r,p,2)\le2\lceil r/(\lfloor\sqrt p\rfloor-1)\rceil$ for $r>p>4$: the bound
is $2r$ for $5\le p\le8$, $2\lceil r/2\rceil$ for $9\le p\le15$,
$2\lceil r/3\rceil$ for $16\le p\le24$, and $2r/(\sqrt p-O(1))$ in general.

**Range.** Part (ii) is printed for $r>p>2^t$ and part (i) for all $r,p,t$.
The definition tests exactly $p$ members, so a family of $p-1$ pairwise
disjoint $r$-sets has property $(p,t)$ vacuously and transversal number
$p-1$; thus $f(r,p,t)\ge p-1$ (the corpus's observation; the paper does not
state it). At $t=2$ the right side of (ii) falls below $p-1$ for some
admissible $r$, for example at $(r,p)=(17,16)$, where it is
$2\lceil17/3\rceil=12$ while fifteen disjoint 17-sets need 15 points. So (ii)
as printed holds only for families with at least $p$ members, or with the
floor $p-1$ added; the paper does not say which reading [1] uses, and [1] was
not read. The printed value $f(r,6,2)=r$ has the same gap at $r\le4$, where
five disjoint $r$-sets need five points.

## Proof pointer

Not in this paper. It says (p. 276) that the lower bound (i) "also was
obtained from bounds on $h(r,p,t)$", that is, from complete hypergraphs.

## Read depth

Claims checked: the statement and the summary after Theorem 1 were read
clause by clause on the page image of p. 276. The paper gives no proof, and
the 1992 paper was not read, so the statement is recorded as Kostochka
quotes it. Nothing here is independently reviewed.

## Dependencies

The 1992 paper of Erdős, Fon-Der-Flaass, Kostochka and Tuza, not held; its
exact values are recorded on the
[[../wiki/problems/set_systems/E0644/claims/1992_01_01_erdos_fon_der_flaass_kostochka_tuza|claim page]]
of Problem 644.

## Bears on

- [[../wiki/problems/set_systems/E0644/_index|Problem 644]]: with the
  problem's $f(k,r)$ equal to the paper's $f(k,r,2)$ (set size $k$, $r$ sets
  tested together), part (i) gives $f(k,r)>k/\sqrt r$ for all $k$ and $r$,
  and part (ii), read for families with at least $r$ members, gives
  $f(k,r)\le\max\{2\lceil k/(\lfloor\sqrt r\rfloor-1)\rceil,\ r-1\}$ for
  $k>r>4$, the maximum covering families of fewer than $r$ members. For
  $9\le r\le15$ this is about $k$; for $r\ge16$ it is at most
  $\max\{2\lceil k/3\rceil,r-1\}$. A family with at least $r$ members whose
  every $r$ members have a two-point transversal has the same property for
  every smaller number of members, so (ii) also applies with any $p$ between
  5 and $\min\{r,k-1\}$ in place of $r$. Neither part decides whether
  $f(k,r)/k$ converges.
