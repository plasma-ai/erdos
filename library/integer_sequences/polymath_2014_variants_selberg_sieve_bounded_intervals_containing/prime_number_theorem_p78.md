---
name: integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/prime_number_theorem_p78
title: The prime number theorem used on page 78
desc: |
  Polymath uses the prime number theorem in the form
  $\pi(x)=x/\log x+O(x/\log^2 x)$.
created: 2026-12-22T07:07:59Z
updated: 2026-12-22T07:07:59Z
---

***

**Source.** D. H. J. Polymath,
[[integer_sequences/polymath_2014_variants_selberg_sieve_bounded_intervals_containing/_index|Variants of the Selberg sieve, and bounded intervals containing many primes]],
*Research in the Mathematical Sciences* **1** (2014), article 12,
[DOI 10.1186/s40687-014-0012-7](https://doi.org/10.1186/s40687-014-0012-7).
See p. 78 of the journal edition, under “Sieving methods” in
the paragraph on the sieve of Eratosthenes. The estimate is
the second of the two forms of the prime number theorem
immediately before (149).

**Read depth.** Claims checked. The statement was checked on
the journal page on 22 December 2026. Its proof was not checked.

## Statement

If $\pi(x)$ counts primes at most $x$, then as $x\to\infty$,

$$
\pi(x)=\frac{x}{\log x}+O\!\left(\frac{x}{(\log x)^2}\right).
$$

## Proof pointer

The paper invokes this classical estimate without proof. It
also uses an expansion for the $k$th prime to obtain (149),
an upper bound for the diameter of an admissible tuple.
Only the estimate for $\pi(x)$ is needed here.

## Bears on

- For [[../wiki/problems/arithmetic_functions/E0456/_index|Problem 456]]
  the sieve reconstruction applies the estimate at $aX+1$ and
  $2aX+1$ for each fixed $a=36^j$, $1\le j\le54$. The difference
  in prime counts is asymptotic to $aX/\log X$. The bound
  $\pi(y)\ll y/\log y$ for $y\ge2$ also enters the exclusion
  of small prime factors.
