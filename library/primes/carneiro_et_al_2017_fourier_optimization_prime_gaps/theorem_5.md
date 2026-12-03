---
name: primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5
title: "Theorem 5 (§1.2): under RH, a prime in [x, x + (22/25) sqrt(x) log x] for every x >= 4"
desc: |
  If the Riemann hypothesis holds, then for every real x >= 4 the interval
  [x, x + (22/25) sqrt(x) log x] contains a prime; for x <= 4*10^18 the paper
  rests this on the prime-gap computation of Oliveira e Silva, Herzog and
  Pardi.
created: 2026-11-25T11:40:54Z
updated: 2026-11-25T11:40:54Z
---

***

## Statement

**Theorem 5** (§1.2, quoted). "Assume the Riemann hypothesis. Then, for
$x\ge4$, there is always a prime number in the interval
$[x,\,x+\frac{22}{25}\sqrt{x}\log x]$."

Here $x$ is real and $\log$ is the natural logarithm. The paper states the
consequence just before the theorem:
$p_{n+1}-p_n\le\frac{22}{25}\sqrt{p_n}\log p_n$ for every prime $p_n>3$.

The Riemann hypothesis is a theorem
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), so the theorem holds
unconditionally: for every real $x\ge4$ the interval
$[x,x+\frac{22}{25}\sqrt x\log x]$ contains a prime.

**Source.** E. Carneiro, M. B. Milinovich, K. Soundararajan, Fourier
optimization and prime gaps, arXiv:1708.04122v2 (2018); Comment. Math. Helv.
94 (2019), no. 3, 533--568, doi:10.4171/CMH/467. Labels and sections are
those of the arXiv v2 copy named on the
[[primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/_index|source card]]:
the theorem and the paragraph after it in §1.2, the proof in §6.

**Read status.** Claims checked: the theorem and the paragraph after it were
read clause by clause at the HTML of arXiv v2; the proof in §6 was read for
where it uses the Riemann hypothesis and its other inputs, not checked line by
line. The computation behind (1.15) was not checked, and neither v1 nor the
journal version was compared. Nothing here is independently reviewed.

## Proof pointer

§1.2 and §6. For $4\le x\le4\cdot10^{18}$ the paper says that (1.15), the
bound $p_{n+1}-p_n<\log^2p_n$ for all primes $11\le p_n\le4\cdot10^{18}$
verified by Oliveira e Silva, Herzog and Pardi (Math. Comp. 83 (2014),
2033--2060, Section 2.2), "plainly implies" the theorem. For
$x\ge4\cdot10^{18}$, §6 supposes that $[x,x+c\sqrt x\log x]$ holds no prime,
for some $\frac12\le c\le1$, with the parameters of (5.6)--(5.8). Lemma 7 is
a Mellin-transform form of the explicit formula over the nontrivial zeros of
$\zeta$, used with the test function $H(x/\lambda)$, $\lambda=0.9$,
$H(x)=\cos(2\pi x)/(1-16x^2)$. Section 6.1 bounds the sum over the zeros,
assuming the Riemann hypothesis, through Trudgian's explicit bound for the
number of zeros up to height $T$ (Lemma 9); §6.2 bounds the primes near the
ends of the window by Montgomery and Vaughan's Brun--Titchmarsh inequality
$\pi(x+y)-\pi(x)<2y/\log y$ for $x,y>1$ (6.10); §6.3 combines the bounds into
an inequality that fails for $c=1/J(F)$, where $J(F)=1.1405\ldots>25/22$
(6.11). So $[x,x+\frac{22}{25}\sqrt x\log x]$ contains a prime.

## Dependencies

- The Riemann hypothesis, as a hypothesis ("Assume the Riemann
  hypothesis"); the proof uses it in §6.1, where every nontrivial zero of
  $\zeta$ is $\frac12+i\gamma$ with $\gamma$ real. It is proved as
  `riemannHypothesis`
  ([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
  Lean proof of the Riemann hypothesis]]), whose statement, that every zero
  of $\zeta$ other than $-2,-4,-6,\ldots$ has real part $1/2$, gives this.
- The computation (1.15) of Oliveira e Silva, Herzog and Pardi, for
  $4\le x\le4\cdot10^{18}$.
- Unconditional inputs cited by the paper: Montgomery and Vaughan's
  Brun--Titchmarsh inequality (Mathematika 20 (1973), 119--134, Theorem 2)
  and Trudgian's bound for the zero-counting function (J. Number Theory 134
  (2014), 280--292, Corollary 1).

## Bears on

- [[../wiki/problems/factorials_binomials/E0683/_index|Problem 683]]: let
  $1+\frac{22}{25}\sqrt n\log n\le k\le n/2$, which forces $n\ge53$, and
  $x=n-k+1$, so $x\ge n/2+1\ge4$ and, as $\sqrt t\log t$ increases for
  $t\ge1$, $\frac{22}{25}\sqrt x\log x\le\frac{22}{25}\sqrt n\log n\le k-1$.
  The theorem puts a prime $p$ in $[x,n]$, and $p\ge n-k+1>k$, so $p$ divides
  $n(n-1)\cdots(n-k+1)=k!\binom nk$ but not $k!$, and the largest prime
  factor $P(\binom nk)$ is at least $n-k+1$: the problem's inequality holds
  at these pairs for every $c>0$. This is the reduction that the problem's
  Erdős 1955 claim page uses. Pairs with smaller $k$ are not covered, and the
  problem is not decided.
