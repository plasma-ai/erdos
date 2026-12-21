---
name: analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path/length_variant
title: Erdos514.LengthPublication.length_variant
desc: |
  States that the length of one escaping path inside the open disk,
  including all returns, is $o(M_f(r)^\varepsilon)$ for every
  $\varepsilon>0$, with superpolynomial growth along that path.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Statement.** In
[[analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path/_index|Benson's development]],
`Challenge.lean` defines `LengthStatement` for the declaration
`Erdos514.LengthPublication.length_variant`. For every transcendental
entire $f$ it asserts the existence of a continuous
$\gamma:\mathbb R\to\mathbb C$ whose variation on each $[a,b]$ with
$0\le a\le b$ is $b-a$. As $t\to+\infty$, $|\gamma(t)|\to\infty$ and
$|f(\gamma(t))/\gamma(t)^n|\to\infty$ for every natural $n$.
For every $\varepsilon,\delta>0$ and all sufficiently large $r$,

$$
\operatorname{meas}\{t\ge0:|\gamma(t)|<r\}
\le\delta M_f(r)^\varepsilon,\qquad M_f(r)=\max_{|z|=r}|f(z)|.
$$

The left side counts all visits to the open disk. Since $M_f(r)\to\infty$,
a big-O bound for every positive exponent on this path gives the same
estimate by using $\varepsilon/2$. This addresses both `path` and
`length` of [[../wiki/problems/analysis/E0514/_index|Problem 514]].

**Proof pointer.** The registry names `Solution.lean` as the proof file
and describes a construction using angular selection, length estimates
for radial curves under univalent maps and parametrization by arc length.

**Read status.** Claims checked in `Challenge.lean` and the registered
description. The proof file was not read and no build was made here.
