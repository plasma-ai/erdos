---
name: distance_problems/veljjanoski_2026_erdos_654_distinct_distances_point/erdos_654
title: Veljjanoski's even and odd intercepts
desc: |
  For $m\ge10$ the development claims $4m$ points, no four on a circle,
  with fewer than $3m$ distinct distances from every point.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Daniel Veljjanoski's
[[distance_problems/veljjanoski_2026_erdos_654_distinct_distances_point/_index|Lean development]],
`Challenge.lean`, `Erdos654.erdos_654.variants.feng` and
`Erdos654.erdos_654.parts.i`.

**Statement.** For each integer $m\ge10$ there is a set $A$ of $4m$ points
in the Euclidean plane, no four concyclic, for which

$$
\left|\{|x-y|:y\in A\setminus\{x\}\}\right|<3m\qquad(x\in A).
$$

This rules out the eventual guarantee of more than $(1-\varepsilon)n$
distances at some point for every $\varepsilon>0$, the first question of
[[../wiki/problems/distance_problems/E0654/_index|Problem 654]].

**Proof pointer.** In `Solution.lean` the auxiliary `Erdos654Proof.feng`
states the same bound for every $m\ge1$.
Take $(\pm2i,0)$ and $(0,\pm(2i-1))$ for $1\le i\le m$. Four points on a
circle would require two on each axis. The products of the signed intercepts
must coincide by the power of the origin, but one is even and one odd.
A point sees at most $2m-1$ distances on its own axis and at most $m$ on
the other by symmetry.

**Read status.** Claims checked on 20 December 2026. Read the challenge,
the README's construction, the definitions, distance bound and concluding
steps in `Solution.lean`. The proof was not verified or replayed.
