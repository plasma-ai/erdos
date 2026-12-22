---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/lemma_6
title: Lemma 6 on quadratic roots in the sieve interval
desc: |
  A lower bound uniform in nonsquare discriminants of polynomial
  height, with the nonvanishing step supplied by Alpöge's theorem.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

***

**Statement.**
[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/_index|Howe, Huffman, Kohlmeyer and Kruer]],
[Lemma 6 in §4.1, p. 9](https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf).
Write $M=\log N$, $L=\log M$, $y=M^{100}$ and $z=\exp(L^{24})$.
For every fixed $C>0$ and all sufficiently large $N$, uniformly
over nonsquare integers $\Delta$ with $|\Delta|\le N^C$,

$$
\sum_{\substack{y<\ell\le z\\ \ell\ \mathrm{prime}}}
\frac{1+(\Delta/\ell)}{\ell}\ge20\log L-O_C(1).
$$

The Legendre symbol is zero at prime divisors of $\Delta$.
Negative discriminants and nonsquares with square factors are
included.

## The nonvanishing input

The printed proof invokes the Dirichlet case of
[[primes/openai_2026_quasi_riemann_hypothesis_zero_free_half_plane_7_8/theorem_1_1|OpenAI's Theorem 1.1]]
in [5]. Here the argument uses
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|Alpöge's Dirichlet theorem]]
of 20 November 2026. For a complex Dirichlet character $\chi$ of any
positive modulus it gives $L(s,\chi)\ne0$ for $\Re s>1/2$ except
at the pair consisting of the principal character and $s=1$,
where it makes no assertion.

Quadratic reciprocity gives the real character $\chi(n)=(4\Delta/n)$
modulo $Q=4|\Delta|$, with the Kronecker symbol on the right.
It agrees with $(\Delta/\ell)$ at every odd prime. If an odd prime
occurs to an odd power in $\Delta$, choose a nonresidue there and
1 modulo 8 and every other odd prime divisor. This yields a unit
of character value $-1$. Otherwise the odd part of $|\Delta|$ is a
square. For odd 2-adic valuation choose 5 modulo 8. For even valuation
nonsquareness forces a negative sign, detected by 3 modulo 8. Impose
1 at every odd prime divisor in both cases. Thus $\chi$ is nonprincipal.
Its continuation is holomorphic even at 1. The theorem covers $\chi$
itself, including the imprimitive case. Since $|s-2|<9/8$ implies
$\Re s>7/8>1/2$, the function is nonzero throughout this disk.

## Deduction and use

Normalize the holomorphic logarithm $f$ by the Euler product at 2.
Period cancellation bounds the character sums by $Q$, so partial
summation gives $|L(s,\chi)|\ll Q$ on the closed disk of radius
$1.10$ about 2. Borel–Carathéodory gives $|f|\ll_C M$ at radius
$1.05$. At radius $1-1/L$ the Euler product gives $|f|\ll\log L$.
Three-circles at $1+1/L$ puts weight $O(1/L)$ on the outer bound,
so $|f|\ll_C\log L$ there. Cauchy's estimate gives
$|f'|\ll_C L\log L$ between $1+\delta$ and $1+\epsilon$ for
$\delta=L^{-23}$ and $\epsilon=L^{-3}$. The change is $o_C(1)$.

Subtracting the two logarithms of $\zeta(s)L(s,\chi)$ in that
order gives $20\log L+o_C(1)$. Higher prime powers cost $O(1)$.
First powers up to $y$ and above $z$ cost
$O(\epsilon\log^2 y+z^{-\delta}/\delta)=o(1)$. Each remaining
weight $\ell^{-1-\delta}-\ell^{-1-\epsilon}$ lies in $[0,1/\ell]$,
so replacing it by $1/\ell$ gives the stated lower bound.

In Lemma 7 the polynomials of (29) have height at most $N^5$
eventually, so $C=11$ works at once for all the irreducible
quadratics. At allowed primes each has $1+(\Delta/\ell)$ roots.
The resultants ensure disjoint root sets. The error summed over
$k$ polynomials is $O(k)$, and omitting primes dividing the leading
coefficient or the resultants costs $O(k^3M/y)=o(1)$. This leaves
the lower bound $19k\log L$ in (30). The
[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|proof of Theorem 1]]
uses this estimate to bound concentration on quadratic graphs.

**Read status.** Proof verified with the stated substitution on
22 December 2026. The [focused review](evidence/verify/lemma_6/review.md)
and [grade](evidence/verify/lemma_6/grade.md) stop at Lemma 6.
The [whole-claim review](evidence/verify/whole_claim/review.md)
and [grade](evidence/verify/whole_claim/grade.md) include its use
in Lemma 7. They take Alpöge's theorem at statement depth and
exclude the proof of [5].
