---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_counting_consequences
title: Counting consequences for Problem 1186
desc: |
  OpenAI Codex claims an upper bound for the monochromatic progression
  density from a periodic coloring of prime period.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** OpenAI Codex,
[Monochromatic progression densities on intervals and cycles](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/progressions/),
Sections 2 and 3, in
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Cinna Davis's collection]].
The
[12 December 2026 version](https://github.com/1337isnot1337/solved-conjectures/blob/01c5f04e82915f67819b70af9a4b714a5119623b/results/costello-elvin-interval-limit/PROGRESSIONS.md)
is under the repository's MIT license (`LICENSE` read 20 December 2026).

**Statement.** If $A(n,k)$ is the least number of monochromatic $k$-term
progressions of positive step in any two-coloring of $[1,n]$, the claim
for [[../wiki/problems/additive_combinatorics/E1186/_index|Problem 1186]]
is that some absolute $c>0$ gives, for all sufficiently large $k$,

$$
\delta_k=\liminf_{n\to\infty}\frac{A(n,k)}{n^2}
\le \frac{\exp(-c k^{3/2}/\sqrt{\log k})}{2(k-1)}.
$$

**Proof pointer.** Section 2 adapts the construction for
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_176|proportional discrepancy]]
to a signing $X$ of the circle. With $\varepsilon=1/2$ in (1), a
monochromatic progression must have step $t$ with $\|ht\|<1/(2M)$ for
some integer $1\le h<k$, where $M\ge\exp(c k^{3/2}/\sqrt{\log k})$ and
$\|\cdot\|$ denotes distance to the nearest integer. Choose a prime
$M<p<2M$ and use $X(a/p)$ at integer $a$. For $p>k$ only steps divisible
by $p$ can contribute. Counting these gives
$A(n,k)\le n^2/(2(k-1)p)$ for every $n$. This argument does not need the
[[additive_combinatorics/davis_2026_solved_conjectures/erdos_1186_fixed_length|limit claim]].

**Read status.** Claims checked on 20 December 2026 against Sections 2–3.
The circle adaptation and counting argument were read. The underlying
construction and the proof were not verified.
