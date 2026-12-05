---
name: primes/leung_2024_moments_primes_progressions_large_modulus
title: "Leung: Moments of primes in progressions to a large modulus"
desc: |
  Shows, under a uniform q-variant of the prime k-tuple conjecture, that the
  prime counts in the reduced classes mod q are asymptotically Gaussian or
  Poisson as the class varies, and that the least prime of a class, scaled by
  phi(q) log q, is exponentially distributed.
license: CC-BY-4.0
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

# Leung: Moments of primes in progressions to a large modulus

[[primes/_index|..]]

[[primes/leung_2024_moments_primes_progressions_large_modulus/corollary_1_3|corollary_1_3]]: Leung's corollary that, under his uniform q-variant of the prime k-tuple
conjecture, the proportion of reduced classes a mod q whose least prime is
at most t phi(q) log q tends to 1 - e^{-t} for each fixed t > 0.

***

Sun-Kai Leung, *Moments of primes in progressions to a large modulus*, Forum
Math., published online 9 July 2025, doi:10.1515/forum-2024-0292;
[arXiv:2402.07941](https://arxiv.org/abs/2402.07941) (v1 8 February 2024, v2
5 July 2025). The copy read for this card is arXiv v2, 25 pages, whose comment
line reads "to appear in Forum Math"; the journal version was not read, and the
page numbers below are those of arXiv v2. The arXiv record of v2, read on
2026-12-05, names the Creative Commons Attribution 4.0 license, and so does the
Crossref record of the journal version, read the same day. The library holds no
file of the paper; the card cites the version it names.

## Digest

For a large modulus $q$, the paper studies how the primes up to $N$ spread over
the reduced residue classes $a\bmod q$, under Conjecture 1.1 (p. 2), a uniform
$q$-variant of the Hardy–Littlewood prime $k$-tuple conjecture modeled on
Montgomery and Soundararajan's uniform conjecture: for $k$ distinct multiples
$d$ of $q$ in $[1,D]$, with $D\le N$ and $\phi(q)\le N/\log N$, the sum of
$\prod_d\Lambda(n+d)$ over $n\le x$ coprime to $q$ equals a singular series
$\mathfrak S(\mathcal D;q)$ times the number of such $n$, up to an error
$O_{k,\delta}(N^{1-\delta})$ with an absolute $\delta\in(0,1/2)$.

Under this hypothesis, Theorem 1.1 (p. 2) computes the moments of the
normalized deviation of $\psi(N;q,a)$ from its mean and Corollary 1.1
(p. 3) deduces a Gaussian law when $N^{1-\epsilon}\le\phi(q)\le\epsilon
N/\log N$. When $\phi(q)\asymp N/\log N$, Theorem 1.2 (p. 3) shows that the
$k$-th moment of $\pi(N;q,a)$ over the reduced classes is, up to
$O(\log\log N/\log N)$, the $k$-th moment of a Poisson variable with mean
$N/(\phi(q)\log N)$, and Corollary 1.2 (p. 3) gives the Poisson law for the
number of classes holding exactly $k$ primes.
[[primes/leung_2024_moments_primes_progressions_large_modulus/corollary_1_3|Corollary 1.3]]
(p. 4) draws the consequence for the least prime $p(q,a)$ of a class: for each
fixed $t>0$ the proportion of reduced classes with $p(q,a)\le t\phi(q)\log q$
tends to $1-e^{-t}$, and the mean of $p(q,a)$ over the reduced classes is
$(1+o(1))\phi(q)\log q$. Remark 1.1 (p. 4) sets this beside Erdős's
unconditional Theorem 2 of 1949, which keeps the proportion of classes with
$p(q,a)\le t\phi(q)\log q$ bounded away from $0$ for each fixed $t>0$.

Section 6 (pp. 21–22) compares the exponential law with the least primes for
$q=2023$, $5749$ and $30030$. Section 7 (pp. 22–23) explains the visible
discrepancy for the smooth modulus $30030$: below $x=q$ every prime up to $x$
is the least prime of its class, and beyond it Leung's modified prediction,
built from the singular series of prime pairs, is a piecewise linear
distribution function whose slope changes at the multiples of
$q/(\phi(q)\log q)$, a step that tends to $0$ as $q\to\infty$ and so does not
affect the limit.

**Read status.** Claims checked for Conjecture 1.1 (p. 2) and for
Corollary 1.3 with Remark 1.1 (p. 4), read clause by clause on the page images
of arXiv v2; Theorems 1.1 and 1.2, Corollaries 1.1 and 1.2 and Section 7 were
read in the PDF's text layer for their content. No proof was checked. Nothing
here is independently reviewed.

**Results.**
[[primes/leung_2024_moments_primes_progressions_large_modulus/corollary_1_3|Corollary 1.3]]
(p. 4), under Conjecture 1.1.

**Bears on.** [[../wiki/problems/integer_sequences/E0971/_index|#971]]:
[[primes/leung_2024_moments_primes_progressions_large_modulus/corollary_1_3|Corollary 1.3]]
with $t=1+c$ gives, under Conjecture 1.1, that for every fixed $c>0$ the
proportion of reduced classes $a\bmod d$ with $p(a,d)>(1+c)\phi(d)\log d$
tends to $e^{-(1+c)}$, so the problem's answer is yes on that hypothesis. The
paper does not name the problem.
