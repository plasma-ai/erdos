---
name: analysis/bessa_2026_erdos_1166_favorite_sites/oma_solution
title: OMA.solution for Erdős Problem 1166
desc: |
  Bessa's Lean file claims that the union of the favorite sets of the
  planar walk has size at most $(\log n)^5$ eventually almost surely.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[analysis/bessa_2026_erdos_1166_favorite_sites/_index|Pedro Bessa's Open Math Agents submission]],
`proofs/Erdos1166.erdos_1166.lean`, `erdos_1166_canonical` (line 3083),
`main_from_et` and `OMA.solution` (lines 3287–3289 for the last).
The target is `Erdos1166.erdos_1166` in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1166.lean).

**Statement.** On any probability space let $s_0=0$ and let the steps of
the walk in $\mathbb Z^2$ be independent and uniform on the four signed
coordinate vectors. Write $T_k$ for the largest visit count to a single
site through time $k$, counting time zero, and $F(k)$ for all sites with
$T_k$ visits. There exists a natural number $C$ such that almost surely,
for every sufficiently large $n$,

$$
\left|\bigcup_{0\le k\le n} F(k)\right|\le(\log n)^C.
$$

The file chooses $C=5$.

**Proof pointer.** The path count in `prob_fav_bound` (line 2927) uses
insertions of $(1,0),(-1,0)$ and a split by parity. With
$N_m=\lfloor\exp(6\sqrt m)\rfloor$, the bound for some $t\le N_m$ to
satisfy $T_t=m$ and $|F(t)|\ge68m+2$ is
$2(N_m+1)(16/17)^{34m}$. Summing over $m$ and applying Borel–Cantelli
gives `ae_fav_linear_bound` (line 3061).

The Erdős–Taylor lower bound ensures $t\le N_{T_t}$ eventually. At each
level $m$ it suffices to count favorites at the last time up to $n$ with
$T_t=m$. The resulting bound is a finite path-dependent constant plus
$(T_n+1)(68T_n+1)$. The Erdős–Taylor upper bound makes this
$O((\log n)^4)$, which is eventually at most $(\log n)^5$. The file
supplies both Erdős–Taylor bounds through `canonical` applied to `h1`,
`h2` and `h3`.

**Read status.** Claims checked on 2026-12-20. The target, the
[walk and favorite-set definitions](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1165.lean),
the bounds above and the closing argument were read. The path count and
the derivation of the Erdős–Taylor estimates were not verified. No rebuild
or replay was made here.

## Bears on

- [[../wiki/problems/analysis/E1166/_index|Problem 1166]] asks for any
  fixed exponent. This route avoids a uniform bound on the number of ties.
