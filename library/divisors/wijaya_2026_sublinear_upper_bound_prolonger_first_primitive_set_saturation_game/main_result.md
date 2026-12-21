---
name: divisors/wijaya_2026_sublinear_upper_bound_prolonger_first_primitive_set_saturation_game/main_result
title: Main Result
desc: |
  For every integer $K\ge2$, Wijaya claims that $K L(n)\le8n$ above an
  explicit threshold depending only on $K$, with Prolonger starting.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/wijaya_2026_sublinear_upper_bound_prolonger_first_primitive_set_saturation_game/_index|Wijaya]],
`paper/Erdos872_paper.tex`, theorem under “Main Result” and the subsection
“Disjoint blocks of primes”. The Lean conclusion is `OMA.disproof` in
`lean/Erdos872.erdos_872.parts.i.lean`.

**Statement.** Write $L(n)$ for the minimax length of the primitive
set game on $\{2,\ldots,n\}$ with Prolonger moving first. For each
integer $K\ge2$ put $r=2^{83}K$, $M_0=1$ and, for $1\le j\le r$,

$$
M_j=\left(2^{8M_{j-1}}K^2 M_{j-1}!\right)^{10}.
$$

With $Q=\prod_{p\le M_r}p$ over primes, the manuscript claims
$K L(n)\le8n$ whenever $n\ge K(Q+M_r+1)$. In particular it claims
$L(n)=o(n)$.

**Proof pointer.** For $2\le d\le n$ let $P^-(d)$ be the least prime
factor of $d$. Shortener prefers the least legal $d$ with
$dP^-(d)>n$. Write $E$ for the integers in $[1,n]$ with fewer than $K$
divisors in this family. The Lean proof combines `game_length_bound`
(line 321), giving $K L(n)\le K|E|+4n$, with `exceptional_bound`
(line 901), giving $K|E|\le4n$ eventually. The manuscript uses disjoint
blocks of primes and a variance bound for the latter estimate.

**Read status.** Claims checked on 2026-12-20 in the theorem, formula
for the threshold and Lean statements. The final deduction was read.
The proof was not independently verified or built.
