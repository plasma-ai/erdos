---
name: graph_coloring/nistal_2026_maximum_number_edges_critical_graphs_chromatic_number_least_nine/theorem_1
title: Theorem 1 on the deficit at nine or more colors
desc: |
  For fixed $t=k-4\ge5$, Nistal claims a deficit of order $n^{3/2}$
  below $(t-1)n^2/(2t)$ for both criticality conventions.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[graph_coloring/nistal_2026_maximum_number_edges_critical_graphs_chromatic_number_least_nine/_index|Nistal]],
[version 1](https://aixiv.online/pdf/2612.05555v1), Theorem 1, pp. 1–2.

**Statement.** For fixed $k=t+4$, $t\ge5$, put $T_t(n)=(t-1)n^2/(2t)$.
Let $f_k(n)$ be the maximum number of edges in an $n$-vertex simple
$k$-chromatic graph where deleting any edge lowers the chromatic number,
and $f_k^*(n)$ the maximum when every proper subgraph must be
$(k-1)$-colorable. Nistal claims that for some $C_t,c_t>0$ and every
sufficiently large $n$,

$$
T_t(n)-C_t n^{3/2}\le f_k^*(n)\le f_k(n)\le T_t(n)-c_t n^{3/2}.
$$

More precisely, he claims

$$
\frac{\sqrt2}{5}
\le\liminf_n\frac{T_t(n)-f_k(n)}{n^{3/2}/\sqrt t}
\le\limsup_n\frac{T_t(n)-f_k^*(n)}{n^{3/2}/\sqrt t}
\le\frac{4(t-1)}{t}.
$$

**Proof pointer.** The clique bounds in §§2–8 use rational interval
certificates at $k=9,10$. Section 9 extracts a $t$-partite core and
bounds its missing pairs. Section 10 modifies
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_917|Davis's construction]]
and uses Hajós joins to attain prescribed orders without isolates.

**Read status.** Claims checked. The definitions, statement and selected
steps of the core and lower-bound arguments were read. The certificates
and proofs were not checked.
