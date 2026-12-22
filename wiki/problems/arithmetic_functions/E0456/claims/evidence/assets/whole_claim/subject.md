# Problem 456

Frozen 2026-12-22 04:57:19 UTC. The contract was `docs/verification.md`.
No native L-claims are consumed. External results were used at statement
depth unless otherwise specified. Formal replay was outside the review.

## wiki/problems/arithmetic_functions/E0456/_index.md

**Statement.** Let $p_n$ be the smallest prime $\equiv 1\pmod{n}$ and let $m_n$
be the smallest integer such that $n\mid \phi(m_n)$.

Is it true that $m_n<p_n$ for almost all $n$? Does $p_n/m_n\to \infty$ for
almost all $n$? Are there infinitely many primes $p$ such that $p-1$ is the only
$n$ for which $m_n=p$?

## wiki/problems/arithmetic_functions/E0456/claims/2026_05_04_turturean.md

**Claim.** With $p_n$ the least prime $\equiv1\pmod n$ and $m_n$ the least
integer with $n\mid\varphi(m_n)$ (so $m_n\le p_n$ always), David Turturean,
*A positive-density equality set in Erdős Problem 456, and a
Dickson-conditional family of uniqueness primes*, a 71-page manuscript posted
to the problem's thread on 4 May 2026 and digested on
[[../library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/_index|its card]],
proves in its Theorem 1.1 that $\#\{n\le x:m_n=p_n\}\ge cx$ for some $c>0$
and all large $x$. Its Corollary 1.2 deduces that the first two questions of
[[problems/arithmetic_functions/E0456/_index|Problem 456]] have the answer
no: $m_n<p_n$ fails on a positive proportion of $n$, and $p_n/m_n$, equal
to $1$ there, does not tend to infinity for almost all $n$.

## Written scope and premises

Partial subject. David Turturean, A positive-density equality set in
Erdős Problem 456, and a Dickson-conditional family of uniqueness primes.
The reading copy was `turturean.pdf`, May 2026 edition posted 4 May,
71 pages including Appendices A–C, excluding the p. 1 process acknowledgment.
https://www.overleaf.com/read/hqwctkrwwkgx identifies the posting.
The source card is
`library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/_index.md`.
The review covers Theorem 1.1, Corollary 1.2 and the conditional Theorem 1.4.
The latter assumes infinitely many simultaneous primes t, 2t+1
and 8t+1. This is a conjecture. The separate September claim of
unconditional uniqueness is outside scope.

- Fan and Pomerance, Shifted-prime divisors, arXiv:2401.10427v5,
  19 March 2024, fan.pdf pp. 1–6, Theorem 2. The positive-integer
  level sets of the number of shifted-prime divisors have natural
  densities summing to one. The weighted transfer belongs to Appendix C.
- Vaughan, The Bombieri–Vinogradov Theorem, November 2005,
  https://personal.science.psu.edu/rcv4/Bombieri.pdf,
  vaughan.pdf pp. 1–3 supplies notation, Siegel–Walfisz and the maximal
  Bombieri–Vinogradov estimate. The Brun–Titchmarsh input is Montgomery
  and Vaughan, The large sieve (1973), in the form
  π(x;q,a) ≤ 2x/(φ(q) log(x/q)) for x > q ≥ 1 and gcd(a,q) = 1.
  The original page for that inequality is absent.
- Richert, Lectures on Sieve Methods (1976), richert.pdf, printed
  pp. 107–113 and 133–137, including Theorems 9.1 and 11.1,
  https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr55.pdf.
  The review includes the reduction to the claimed uniform interval bounds, with
  all error terms and exceptional local factors. The standard
  Mertens product is the product of (1−1/p) over primes up to x
  asymptotic to exp(−Euler's constant)/log x.

## library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_4.md

Notation (p. 1): $m_n$ is the least $m\ge1$ with $n\mid\varphi(m)$.

**Definition 1.3** (p. 2, quoted). "A prime $p$ is called a uniqueness prime
if $p-1$ is the unique integer $n$ satisfying $m_n=p$."

Dickson's conjecture (p. 9). Integral linear forms $L_i(t)=a_it+b_i$
($1\le i\le k$, $a_i>0$) are admissible if for every prime $\rho$ some
integer $t$ makes none of $L_1(t),\dots,L_k(t)$ divisible by $\rho$; the
conjecture asserts that every admissible family is simultaneously prime for
infinitely many positive integers $t$.

**Theorem 1.4** (pp. 2--3). Assume Dickson's conjecture for the triple
$t$, $2t+1$, $8t+1$. Then there are infinitely many uniqueness primes. More
precisely, for every prime $\ell$ such that $2\ell+1$ and $8\ell+1$ are also
prime, the prime $p=8\ell+1$ is a uniqueness prime; the triple is
admissible, so Dickson's conjecture gives infinitely many such $\ell$.

The "more precisely" clause does not use the conjecture: the paper proves it
unconditionally as Corollary 3.2 (p. 10), "If $\ell$, $2\ell+1$, and
$8\ell+1$ are prime, then $p=8\ell+1$ is a uniqueness prime." The conjecture
enters only to make such $\ell$ infinite in number. The paper states (p. 2)
that it does not claim an unconditional proof of the third question.
