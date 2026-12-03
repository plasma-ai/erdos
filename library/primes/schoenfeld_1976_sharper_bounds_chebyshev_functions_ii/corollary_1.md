---
name: primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1
title: "Corollary 1: under RH, |pi(x) - li(x)| < sqrt(x) log x/(8 pi) for x >= 2657"
desc: |
  If the Riemann hypothesis holds, then |pi(x) - li(x)| < sqrt(x) log x/(8 pi)
  for every x >= 2657, and pi(x) - li(x) < sqrt(x) log x/(8 pi) for every
  x >= 3/2: the explicit form of von Koch's bound, read at the print.
created: 2026-11-25T11:40:54Z
updated: 2026-11-25T17:17:52Z
---

***

## Statement

**Corollary 1** (p. 339). The corollary reads "If the Riemann hypothesis
holds, then", followed by the two displays

$$
|\pi(x)-\operatorname{li}(x)|<\frac{\sqrt x\log x}{8\pi}
\qquad\text{if }2{,}657\le x,
\tag{6.18}
$$

$$
\pi(x)-\operatorname{li}(x)<\frac{\sqrt x\log x}{8\pi}
\qquad\text{if }3/2\le x.
\tag{6.19}
$$

Here $x$ is real, as the range of (6.19) shows, logarithms are natural,
$\pi(x)$ is the number of primes up to $x$ and $\operatorname{li}(x)$ the
logarithmic integral. The paper keeps the notation of its first part, Rosser
and Schoenfeld (Math. Comp. 29 (1975), 243--269), and does not define these
functions itself; that paper's definitions were not read here. Axler (2018),
which restates (6.18) under the corollary's label, defines
$\operatorname{li}(x)$ as the principal value of $\int_0^x dt/\log t$;
Chahal et al. restate it with $\operatorname{li}(x)=\int_2^x du/\log u$, which
is smaller by $\operatorname{li}(2)=1.045\ldots$. A difference
$\operatorname{li}(y)-\operatorname{li}(x)$ is the same under both.

This is the explicit form of von Koch's theorem (Acta Math. 24 (1901),
159--182) that the Riemann hypothesis gives
$\pi(x)=\operatorname{li}(x)+O(\sqrt x\log x)$: Section 6 of the paper opens
(p. 337) by saying that its result is of the strength of von Koch's estimate,
which had an unspecified constant where Schoenfeld has $1/(8\pi)$, and Axler
calls the corollary "an explicit version of von Koch's result".

The Riemann hypothesis is a theorem
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), so the bound holds unconditionally
for every $x\ge2657$. Applied at both ends of an interval $(x,y]$ with
$2657\le x<y$, and with $\sqrt t\log t$ increasing, it gives

$$
\Bigl|\pi(y)-\pi(x)-\int_x^y\frac{dt}{\log t}\Bigr|<\frac1{4\pi}\sqrt y\log y.
$$

**Source.** Corollary 1 of L. Schoenfeld, Sharper bounds for the Chebyshev
functions $\theta(x)$ and $\psi(x)$. II, Math. Comp. 30 (1976), 337--360,
p. 339, in Section 6, "Estimates under the Riemann Hypothesis"; the copy read
is the archived publisher's PDF named on the
[[primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/_index|source card]].

**Read status.** Claims checked: the corollary, both displays and its
hypothesis were read clause by clause on the page image of p. 339 of the
archived copy of the publisher's PDF named on the source card; the proof
(pp. 339--340) was read on the page images for its structure and not checked.
The corrigendum (Math. Comp. 30 (1976), 900), read on its page image,
corrects nothing on pp. 337--340. Two papers on the library's cards restate
(6.18) with a citation and agree with the print in its inequality and range,
[[primes/axler_2018_new_estimates_some_functions_defined_over_primes/_index|Axler's
refereed 2018 paper]], display (3.4) in §3.1 ("[33, Corollary 1]"), and
[[primes/chahal_et_al_2025_second_hardy_littlewood_conjecture/_index|Chahal
et al.'s preprint]], display (1.8) in §1 ("as shown by Schoenfeld [19]",
without a label), both with $<$ and $x\ge2657$; Büthe (arXiv:1410.7015v4,
introduction) states it with $\le$ for $x>2657$. Nothing here is
independently reviewed.

## Proof pointer

Pp. 339--340. For $x\ge23\cdot10^8$ the proof writes $\pi(x)-\pi(\xi)$
through $\theta$ by partial summation, from $\xi=10^8$, with (4.17) and (7.6)
of Rosser and Schoenfeld's 1962 paper, and bounds the result by (6.1) and
(6.3) of Theorem 10, the paper's bounds for $\psi(x)-x$ and $\theta(x)-x$
under the Riemann hypothesis (p. 337). For $5\cdot10^7\le x\le49\cdot10^8$ it
uses Brent's tables of $\operatorname{li}(p)-\pi(p)$ at primes and of prime
gaps; for $2{,}659\le x\le5\cdot10^7$ the Appel--Rosser table, through the
bound (6.20) on $\{\operatorname{li}(x)-\pi(x)\}(\log x)/\sqrt x$; and for
$2{,}657\le x<2{,}659$ a direct calculation. (6.19) then follows from
$\pi(x)<\operatorname{li}(x)$ for $2\le x\le2{,}657$, (4.2) of the 1962
paper. None of these steps was checked here.

## Dependencies

The Riemann hypothesis, as a hypothesis, in the paper's words "If the Riemann
hypothesis holds"; the proof uses it through Theorem 10, which assumes it in
the same words. It is proved as `riemannHypothesis`
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), whose statement, that every zero of
$\zeta$ other than $-2,-4,-6,\ldots$ has real part $1/2$, is the Riemann
hypothesis in its usual sense. The proof also cites J. B. Rosser and L.
Schoenfeld, Approximate formulas for some functions of prime numbers,
Illinois J. Math. 6 (1962), 64--94; R. P. Brent's tables (Math. Comp. 27
(1973), 959--963, and 29 (1975), 43--56); and the Appel--Rosser table.

## Bears on

- [[../wiki/problems/primes/E0950/_index|Problem 950]]: with $A_n(t)$ the
  number of primes $p<n$ with $n-p\le t$, the summation-by-parts identity
  that the page links writes $f(n)$ through the counts $A_n(t)$, with the
  largest weights on the smallest $t$. The corollary gives
  $A_n(t)=\int_{n-t-1}^{n-1}du/\log u$ with error less than
  $\sqrt n\log n/(4\pi)$ whenever $n-t-1\ge2657$, an asymptotic count once
  $t$ is large against $\sqrt n(\log n)^2$. It says nothing about smaller
  $t$, and the problem is not decided.
- [[../wiki/problems/primes/E1184/_index|Problem 1184]]: for $1<\alpha<2$
  the page writes $f(n,k)$ as a sum, over cofactors $a<(n+k)/k$, of the
  number of primes $q>k$ in $(n/a,(n+k)/a]$. For $k\ge2657$ and $a\le n/k$
  the corollary gives each count as $\int_{n/a}^{(n+k)/a}du/\log u$ with error
  less than $\sqrt{(n+k)/a}\,\log(n+k)/(4\pi)$, and these error bounds sum
  over $a\le n/k$ to $O(n\log n/\sqrt k)$, which for $n=k^{\alpha+o(1)}$ is
  $o(k)$ when $\alpha<3/2$ and not when $\alpha>3/2$. The problem is not
  decided.
- [[../wiki/problems/factorials_binomials/E0685/_index|Problem 685]]: a
  prime $p>k$ divides $\binom nk$ exactly when it divides one of
  $n-k+1,\ldots,n$, and it divides at most one of them; when $k>\sqrt n$ each
  of them has at most one prime factor above $k$. So, with $x=n-k$, the prime
  factors of $\binom nk$ above $k$ are as many as the $m\in(x,x+k]$ with a
  prime factor above $k$, the reduction that Tao's and shoonya's posts in
  the problem's thread make. That count is a sum over cofactors as on the
  Problem 1184 page, and the corollary gives it with summed error
  $O(n\log n/\sqrt k)$, which is $o(k)$ when $k\ge n^{2/3+\epsilon}$. The
  prime factors up to $k$ number at most $\pi(k)$. Smaller $k$, down to the
  problem's $n^\epsilon$, are not reached, and the problem is not decided.
