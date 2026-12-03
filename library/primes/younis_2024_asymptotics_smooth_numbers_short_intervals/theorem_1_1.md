---
name: primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_1
title: "Theorem 1.1 (§1): smooth numbers in (x, x + h] for h >= x^theta, theta > 17/30"
desc: |
  Claims that for 17/30 < theta <= 1 the y-smooth numbers in (x, x + h]
  number h Psi(x, y)/x (1 + O(log(u + 1)/log y)), uniformly for
  x^theta <= h <= x and exp(C (log x)^(2/3) (log log x)^(4/3)) <= y <= 2x.
created: 2026-11-25T16:49:41Z
updated: 2026-11-26T20:51:32Z
---

***

## Statement

**Theorem 1.1** (§1). Let $17/30<\theta\le1$. There is $C=C(\theta)>0$
such that

$$
\frac{\Psi(x+h,y)-\Psi(x,y)}{h}
=\frac{\Psi(x,y)}{x}\Bigl(1+O_\theta\Bigl(\frac{\log(u+1)}{\log y}\Bigr)\Bigr)
$$

uniformly for $x^\theta\le h\le x$ and
$e^{C(\log x)^{2/3}(\log\log x)^{4/3}}\le y\le2x$. Here $\Psi(x,y)$ counts
the integers $n\le x$ with no prime factor above $y$, and
$u=\log x/\log y$. No hypothesis is assumed.

**Source.** K. Younis, *Asymptotics for smooth numbers in short intervals*,
arXiv:2409.05761v1 (9 September 2024), §1; the
[[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/_index|source card]]
names the version read.

**Read status.** Claims checked: the statement was read clause by clause at
the HTML of v1. The proof was not checked; the preprint is unrefereed.

## Proof pointer

Sections 2--6. The preprint first argues for Theorem 1.2, a form with a
main term $f_\theta(x,y)$ and a faster-decaying error: for
$y\le x^{1/2-\varepsilon}$ by a Perron integral moved onto a contour left of
the saddle point, where Guth and Maynard's zero-density estimate for
$\zeta$ sets the exponent $17/30$ (Sections 2--4), and for $y$ near $x$ by
counting primes in short intervals, with the same estimate (Section 5);
Section 6 combines the ranges. It deduces Theorem 1.1 by taking $h=x$ in
Theorem 1.2 and comparing $f_\theta(x,y)$ with $\Psi(x,y)/x$ through
Hildebrand's short-interval result (Section 6).

## Dependencies

- Guth and Maynard's zero-density estimate for the Riemann zeta function,
  as the preprint cites it.
- Hildebrand's short-interval theorem for smooth numbers (J. Number Theory
  22 (1986), 289--307), as the preprint cites it.
- No hypothesis on the zeros of $\zeta$.

## Bears on

- [[../wiki/problems/primes/E1184/_index|Problem 1184]]: with $x=n$ and $h=y=k$,
  and the classical asymptotic $\Psi(x,y)=(\rho(u)+o(1))x$ for bounded $u$, the
  theorem would give $f(n,k)=(1-\rho(\alpha)+o(1))k$ for every fixed
  $\alpha<30/17$ (an observation made here; the preprint does not name the
  problem). The account shoonya's post of 2 April 2026 on Problem 685 makes the
  same application of the theorem to the count of integers in an interval of
  length $k$ with a prime factor above $k$, which is $f(n-k,k)$ here. No claim
  of priority is made for this short deduction.
  A search on 2026-11-25 of the corpus's
  library and the problem's sources, the cached erdosproblems.com page and
  thread, arXiv, the formal-conjectures files, the community database
  teorth/erdosproblems and public repositories of AI-assisted work found no
  earlier statement of it for Problem 1184 itself; MathSciNet, zbMATH, books and
  the survey literature outside the library were not searched. The problem is
  not decided.
- [[../wiki/problems/factorials_binomials/E0685/_index|Problem 685]]: the
  account shoonya's pending claim, recorded on the problem page, notes that
  for $k>\sqrt n$ the prime factors of $\binom nk$ above $k$ are as many as
  the integers in $(n-k,n]$ that are not $k$-smooth, and applies the theorem
  to that count for $n^{17/30+\delta}\le k\le n^{1-\delta}$. The problem is
  not decided.
