---
name: primes/lixiang90_2026_jsp_375_selberg_semiprimes/erdos_462
title: "JSP375.erdos_462 on the weighted composite sum"
desc: |
  States that for some positive C and c the composite sum over the closed
  window with coefficient C is at least c for every sufficiently large
  real starting point.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

In the
[[primes/lixiang90_2026_jsp_375_selberg_semiprimes/_index|Lean submission]],
`SelbergSemiprimes.lean` states `JSP375.erdos_462` without hypotheses.
Expanding `Erdos462` in `SelbergSemiprimes/Deduction.lean` and
`compositeMass` in `SelbergSemiprimes/Counting.lean`, there are
$C,c>0$ and $x_0\in\mathbb R$ such that every real $x\ge x_0$ satisfies

$$
\sum_{\substack{x\le m\le x+C\sqrt x(\log x)^2\\m>1,\ m\ \mathrm{not\ prime}}}
\frac{p(m)}{m}\ge c,
$$

where $p(m)$ is the least prime factor of $m$.

## Proof pointer

The file takes
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the Riemann hypothesis]]
from the compact edition included in the repository. The estimate for
integer windows comes from Lean Lab. The argument passes from prime
powers to primes, then to real endpoints. For the resulting Selberg
mean-square constant $K$, the paired-interval count in
`Deduction.lean` uses $C=1+640K$ and $c=C/1920$.

**Read status.** Claims checked against the named files on 20 December
2026. The last steps and proof outline were read. The dependencies were
not audited and the proof was not replayed.

## Bears on

- [[../wiki/problems/primes/E0462/_index|Problem 462]] including its
  composite-only reading.
