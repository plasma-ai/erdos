---
name: primes/younis_2024_asymptotics_smooth_numbers_short_intervals
title: "Younis: Asymptotics for smooth numbers in short intervals"
desc: |
  Claims that the y-smooth numbers in (x, x + h] have the density they have
  in [1, x] for x^theta <= h <= x with theta > 17/30, and with theta > 1/2
  under the Riemann hypothesis; an unrefereed arXiv preprint of 2024.
license: CC-BY-4.0
created: 2026-11-25T16:49:41Z
updated: 2026-11-26T20:51:32Z
---

# Younis: Asymptotics for smooth numbers in short intervals

[[primes/_index|..]]

[[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_1|theorem_1_1]]: Claims that for 17/30 < theta <= 1 the y-smooth numbers in (x, x + h]
number h Psi(x, y)/x (1 + O(log(u + 1)/log y)), uniformly for
x^theta <= h <= x and exp(C (log x)^(2/3) (log log x)^(4/3)) <= y <= 2x.

[[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|theorem_1_3]]: Claims under the Riemann hypothesis, a theorem, that for 1/2 < theta <= 1
the y-smooth numbers in (x, x + h] number alpha h Psi(x, y)/x (1 +
O(min{1/u + h log(u + 1)/(x log y), log(u + 1)/log y})), alpha the saddle
point, uniformly for x^theta <= h <= x and (log x)^K <= y <= 2x.

***

Khalid Younis, *Asymptotics for smooth numbers in short intervals*,
[arXiv:2409.05761v1](https://arxiv.org/abs/2409.05761v1) (9 September
2024), 30 pages, read in its HTML rendering. The arXiv record, read on
2026-11-25, lists version 1 only and no journal reference, and names the
Creative Commons Attribution 4.0 license. The library holds no file of the
preprint; the card cites the version it names.

## Overview

Write $\Psi(x,y)$ for the number of integers $n\le x$ with no prime factor above
$y$, and $u=\log x/\log y$. The preprint claims that for $h=x^\theta$ the
$y$-smooth integers in $(x,x+h]$ have asymptotically the density they have in
$[1,x]$, without hypothesis for every $\theta>17/30$ and $y$ as small as
$\exp(C(\log x)^{2/3}(\log\log x)^{4/3})$
([[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_1|Theorem 1.1]]),
with a more complicated main term and a faster-decaying error in Theorem 1.2,
and, under the Riemann hypothesis, an estimate of the same shape with the saddle
point $\alpha(x,y)$ as a factor for every $\theta>1/2$ and $y\ge(\log x)^K$
([[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|Theorem 1.3]]).
The proofs count smooth numbers by a Perron integral moved left of the saddle
point, with Guth and Maynard's zero-density estimate behind the exponent $17/30$
(Sections 2--4), count primes in short intervals when $y$ is near $x$
(Section 5), and combine the ranges (Section 6); Section 7 argues for
Theorem 1.3 under the Riemann hypothesis. Section 5 says that its initial step
is similar to Hildebrand's, and §7.2, "Counting primes", runs that count under
the Riemann hypothesis through the explicit formula: for $y\ge x^{1/100}$ and
$x/y^{1/2-\delta}\le h\le x$ it counts the primes in $(x/r,(x+h)/r]$ for each
cofactor $r\le x/y$ and states $\Psi(x+h,y)-\Psi(x,y)=h(g(x,y)+O(\log x/(\delta
y^{\delta/2})) +O((h+y)/(x\log x)))$, with $g(x,y)$ the sum over the cofactors.
With $h=y=k$ this is the step that Plasma AI's native claim L298 repeats for
$x^{2/3+\delta}\le k\le x^{1-\delta}$, with Schoenfeld's explicit bound in place
of the explicit formula and with explicit constants (Bears on); the argument was
not checked here. The introduction states the earlier range of Hildebrand,
$x/y^{5/12}\le h\le x$ (J. Number Theory 22 (1986), 289--307). The preprint
names no Erdős problem.

The Riemann hypothesis is a theorem
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), so the preprint claims Theorem 1.3
without hypothesis; its proof was not checked here.

**Read status.** Claims checked for Theorems 1.1 and 1.3, the two results
the corpus records: their statements were read clause by clause at the HTML
of v1. No proof was checked, and the preprint is unrefereed.

**Results.**
[[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_1|Theorem 1.1]]
(§1), without hypothesis;
[[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|Theorem 1.3]]
(§1), under the Riemann hypothesis.

**Bears on.**
[[../wiki/problems/primes/E1184/_index|#1184]]: $f(n,k)$ is $k$ minus the number
of $k$-smooth integers in $(n,n+k]$, so Theorem 1.1, with $x=n$ and $h=y=k$,
would give the asserted asymptotic for every $\alpha<30/17$, and Theorem 1.3 for
every $\alpha<2$ (an observation made here, a short deduction for which no claim
of priority is made); the problem is not decided. The account shoonya's post of
2 April 2026 on Problem 685 makes the same application of Theorem 1.1 to the
count of integers in an interval of length $k$ with a prime factor above $k$,
which is $f(n-k,k)$ here, and Jake Weatherhead's preprint, in a file dated
14 July 2026, makes it with Theorem 1.3. A search on 2026-11-25 of the corpus's
library and the problem's sources, the cached erdosproblems.com page and thread,
arXiv, the formal-conjectures files, the community database teorth/erdosproblems
and public repositories of AI-assisted work found no earlier statement of the
observation for Problem 1184 itself; MathSciNet, zbMATH, books and the survey
literature outside the library were not searched. With $x=n$ and $h=y=k$, §7.2
counts the $k$-smooth integers in $(n,n+k]$ under the Riemann hypothesis for
every $\alpha<3/2$, an argument not checked here. Plasma AI's native claim L298
proves that count, and with it the asserted asymptotic for these $\alpha$, with
Schoenfeld's explicit bound in place of the explicit formula and with explicit
constants; the deduction is Younis's, after Hildebrand's.
[[../wiki/problems/factorials_binomials/E0685/_index|#685]]: for $k>\sqrt n$ the
prime factors of $\binom nk$ above $k$ are as many as the integers in $(n-k,n]$
that are not $k$-smooth, as the account shoonya notes, and two pending claims
that the problem page records, shoonya's and Jake Weatherhead's, apply
Theorems 1.1 and 1.3 to that count; the problem is not decided. With $x=n-k$ and
$h=y=k$, §7.2 counts the $k$-smooth integers in $(n-k,n]$ under the Riemann
hypothesis for $k\ge n^{2/(3-2\delta)}$, an argument not checked here. Plasma
AI's native claim L298 proves that count for
$n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$, with Schoenfeld's explicit bound in
place of the explicit formula and with explicit constants; the deduction is
Younis's, after Hildebrand's.
