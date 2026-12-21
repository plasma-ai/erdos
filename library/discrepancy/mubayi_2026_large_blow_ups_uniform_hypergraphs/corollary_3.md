---
name: discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/corollary_3
title: "Corollary 3: the order at positive densities"
desc: |
  Mubayi claims the order $(\log n)^{1/(k-1)}$ for every fixed density
  between zero and one half and every $k\ge2$, with the only jump at zero
  for $k\ge4$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Let $F_2^{(k)}(n,\alpha)$ be the least $s$ for which
a red-blue coloring of the $k$-sets of $[n]$ gives each color more than
$\alpha\binom{|S|}{k}$ edges on every $S$ of size at least $s$. For each
integer $k\ge2$ and fixed $0<\alpha<1/2$, the corollary claims

$$
F_2^{(k)}(n,\alpha)=\Theta_{k,\alpha}((\log n)^{1/(k-1)}).
$$

For $k\ge4$ it states that the order changes only at zero on $[0,1/2)$.

**Source.**
[[discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/_index|Mubayi]],
arXiv:2611.33108v1, Corollary 3 and the definition above it, p. 2.

**Proof.** Section 4, p. 11. Counting monochromatic cliques in transversals
of a fixed number of parts and applying
[[discrepancy/mubayi_2026_large_blow_ups_uniform_hypergraphs/theorem_1|Theorem 1]]
gives a monochromatic blow-up in (13). Choose $h$ with $\binom{k}{2}/h\le
\alpha$. At least a fraction $1-\alpha$ of the $k$-sets in the union of
the $h$ classes meet $k$ different classes. This gives the lower bound.
The upper bound uses a Chernoff estimate for an independent coloring and
averages over subsets of the threshold size. At zero, stepping up gives
$F_2^{(k)}(n,0)=O_k(\log\log n)$ for $k\ge4$.

**Read status.** Claims checked. The statement, definition and proof were
read on 2026-12-20. The argument rests on the preprint's Theorem 1, whose
proof was not verified.

**Bears on.** This would answer
[[../wiki/problems/discrepancy/E0161/_index|Problem 161]] for $k\ge4$.
The discussion on p. 3 leaves the jump at zero for triples open.
