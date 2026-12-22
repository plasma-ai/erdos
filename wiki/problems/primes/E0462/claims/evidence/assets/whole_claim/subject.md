# Mathematical subject for Problem 462

Frozen 2026-12-22 00:30 UTC.

# wiki/problems/primes/E0462/_index.md

**Statement.** Let $p(n)$ denote the least prime factor of $n$. There is a
constant $c>0$ such that

$$
\sum_{\substack{n<x\\ n\textrm{ not prime}}}\frac{p(n)}{n}\sim c\frac{x^{1/2}}{(\log x)^2}.
$$

Is it true that there exists a constant $C>0$ such that

$$
\sum_{x\leq n\leq x+Cx^{1/2}(\log x)^2}\frac{p(n)}{n} \gg 1
$$

for all large $x$?

**Formulation.** erdosproblems.com's second sum, unlike its first, does not
exclude primes. The [formal-conjectures
statement](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/462.lean),
at its commit of 18 September 2026, sums $p(n)/n$ over every $n$ in the
window. Terence Tao's comment of 28 September 2025 in the erdosproblems.com
discussion thread says that the source is ambiguous on whether primes are
excluded: with primes included the question is essentially a weaker form of
Legendre's conjecture, and with primes excluded it concerns the semiprimes $pq$
with $p,q=x^{1/2}(\log x)^{O(1)}$ in intervals of length $O(x^{1/2}(\log x)^2)$.
This page's standing concerns the erdosproblems.com wording, which includes
primes. A prime $n$ contributes $p(n)/n=1$, so an affirmative answer for
composites alone gives an affirmative answer as worded.

# wiki/problems/primes/E0462/claims/1920_01_01_cramer.md

**Claim.** The sum in [[problems/primes/E0462/_index|Problem 462]] is at least
one for every sufficiently large $x$ with $C=1$.

**Argument.** Cramér proved $p_{n+1}-p_n\ll\sqrt{p_n}\log p_n$ under the
Riemann hypothesis in *Some theorems concerning prime numbers* (*Arkiv för
Matematik, Astronomi och Fysik* 15 (1920), no. 5;
[reprinted](https://doi.org/10.1007/978-3-642-40986-8_9) in his *Collected
Works* I, Springer, 1994, 138–170).
Cramér restates the bound as (3) in his
[[../library/primes/cramer_1936_order_magnitude_difference_between_consecutive_prime/_index|1936
paper]]. Carneiro, Milinovich and Soundararajan's
[[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|Theorem 5]]
(*Commentarii Mathematici Helvetici* 94 (2019), 533–568) gives the explicit
RH bound of a prime in $[x,x+(22/25)\sqrt{x}\log x]$ for every $x\ge4$.
For $p_n\le x<p_{n+1}$, the next prime $q=p_{n+1}$ satisfies
$q-x\le p_{n+1}-p_n\ll\sqrt{x}\log x$. For sufficiently large $x$ this
puts $q$ in $[x,x+\sqrt{x}(\log x)^2]$. The erdosproblems.com wording counts
primes in the window sum, so the term at $q$ is $p(q)/q=1$ and all terms are
nonnegative.

## Premise boundary

# library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5.md

## Statement

**Theorem 5** (§1.2, quoted). "Assume the Riemann hypothesis. Then, for
$x\ge4$, there is always a prime number in the interval
$[x,\,x+\frac{22}{25}\sqrt{x}\log x]$."

Here $x$ is real and $\log$ is the natural logarithm. The paper states the
consequence just before the theorem:
$p_{n+1}-p_n\le\frac{22}{25}\sqrt{p_n}\log p_n$ for every prime $p_n>3$.


**Source.** E. Carneiro, M. B. Milinovich, K. Soundararajan, Fourier
optimization and prime gaps, arXiv:1708.04122v2 (2018); Comment. Math. Helv.
94 (2019), no. 3, 533--568, doi:10.4171/CMH/467. Labels and sections are
those of the arXiv v2 copy named on the
[[primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/_index|source card]]:
the theorem and the paragraph after it in §1.2, the proof in §6.

Use RH as a given input. Assess only the printed window question and identify any change if primes are excluded.
