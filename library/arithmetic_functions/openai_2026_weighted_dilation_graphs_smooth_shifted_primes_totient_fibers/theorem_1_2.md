---
name: arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2
title: "Theorem 1.2: x^(1-o(1)) primes p in (2x,5x] with P^+(p-1) ≤ x^δ"
desc: |
  For every fixed $\delta>0$, at least $x^{1-o(1)}$ primes $p$ in
  $(2x,5x]$ have no prime factor of $p-1$ above $x^\delta$. This is
  the arithmetic input to OpenAI's proof of Theorem 1.1.
created: 2026-10-06T23:57:54Z
updated: 2026-12-22T04:03:00Z
---

***

## Statement

For $m>1$ let $P^+(m)$ be the largest prime factor of $m$. **Theorem 1.2.**
For every fixed $0<\delta<1/4$, as $x\to\infty$,

$$
\#\{p:\ p\text{ prime},\ 2x<p\le5x,\ P^+(p-1)\le x^\delta\}\ge x^{1-o(1)},
$$

where the $o(1)$ may depend on $\delta$ (display (1.1), p. 1).

In other words, for each $\nu>0$ the count is at least $x^{1-\nu}$
for all sufficiently large real $x$. The threshold may depend on
$\delta$ and $\nu$. Using a smaller exponent extends the count to
every fixed $\delta>0$. Since $p>2x$, for every $\varepsilon>0$
there are infinitely many primes with $P^+(p-1)\le p^\varepsilon$.
There is no uniform assertion as $\delta\to0$ and no conclusion
about a positive limiting proportion.

**Source.** OpenAI,
[[arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|Weighted dilation graphs, smooth shifted primes and totient fibers]],
24 September 2026, p. 1, (1.1) and the following paragraph
(`sections/00-introduction.tex`, lines 38–53). Figure 1 on p. 4 gives
the order of implication. Section 7, pp. 53–65, proves the count using
the results of §§2–6, pp. 4–53.

**Read status.** Proof verified for Theorem 1.2. The
[[../wiki/problems/arithmetic_functions/E0821/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/arithmetic_functions/E0821/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC cover the full analytic deduction and the
consequences above. The outside estimates were checked at statement
and application level in the editions identified below.

## Proof sketch

**Candidates.** Write $L=\log x$, $T=\log L$ and $W=\exp(\sqrt L)$.
Section 7 counts $N_u=2u+1$ with weight $A(u)\Psi(u/x)$ supported
on $u$ near $x$. The weight $A(u)=a_Q(u_*)W_1(u)$ prescribes a
factorization using primes in geometric bands, a factor with all
prime divisors above $W$, and marked prime divisors in two separate
ranges. The bands have logarithmic size $s_j=s'2^{-j}L$, with
$s'=1/(r_0(c_1+c_2))$, $c_1=1$, $c_2=6/5$ and $c_2s'<\delta$.
The marked groups have prime logarithms in $[L^{1/10},L^{1/5}]$ or
$[L^{3/10},L^{2/5}]$. On the support every prime factor of $u$ lies
in $[L^{20},x^\delta]$. A free prime in the largest band localizes
the product near $x$. Proposition 7.1, (7.2)–(7.3), gives

$$
X_A=\sum_u A(u)\Psi(u/x)\gg xL^{-C_A},\qquad
A(u)\le\exp(C\sqrt L)\quad (u\asymp x).
$$

**Cancellation.** Theorem 3.5 transfers a norm bound on independent
prime labels to an averaged return estimate for integers with marked
divisors. A repeated prime on a walk incurs one reciprocal factor,
even when its active visits are separated. The proof records its
residue between visits and enforces distinct initial choices in
(3.41)–(3.47). Corollary 3.11 gives a pairing bound. Theorem 4.1
supplies the required norm estimate for a signed family of comparison
operators, using interval groups of large primes. Theorem 5.1 combines
the two results to bound shifted correlations. The comparison terms
are treated separately by Fourier analysis and Mellin inversion.
The discrepancy bound (5.4) is needed at low frequencies.

Theorem 6.1 uses this cancellation in a Type II estimate for
$mn=2u+1$. Splitting $u=eh$ and applying Cauchy–Schwarz gives two
factorizations with common $e,n$. Off the diagonal they satisfy
$m'-m=2ek$, $h'-h=kn$ and $mh'-m'h=k$. The shifted correlation
then retains the original coefficient satisfying (5.4).
The bounds on both coefficients precede the cell precision in §7.

**Removing composites.** Proposition 7.2 controls the sum of the
progression errors over odd squarefree moduli up to $x^\vartheta$,
$\vartheta<1/2$. The block sieve of Lemma 2.9 gives (7.11) for
$N_u$ free of prime divisors up to $x^{b_1}$. Next group the
composites by their least prime factor up to $x^{1/2-\kappa}$.
Lemmas 7.3–7.4 control the discrepancy and densities of the local
averages used to replace the roughness test in each group. Theorem
6.1 bounds the cost of the replacement. For Buchstab's rough-number
densities $D_\gamma(w)$ in logarithmic coordinates (7.15), the identity

$$
\int_{b_1}^{1/2}D_\alpha(1-\alpha)\,\frac{d\alpha}{\alpha}
=D_{b_1}(1)-1
$$

and the upper bound on $D_{b_1}(1)$ yield the subtraction in
(7.21)–(7.22). For small enough $b_1$ the primes and remaining
composites carry at least $\mathfrak S X_A/(2L)$, with
$\mathfrak S=2\prod_{p\ge3}(1-(p-1)^{-2})>0$.

The remaining composites each have two prime factors near $\sqrt x$,
possibly equal. Two applications of Theorem 6.1 and a two-variable
sieve give the bound
$C_{\rm bal}(\kappa+1/L)X_A/L+o(X_A/L)$ in (7.31).
The constant is independent of $\kappa$ and the later parameters.
Thus one can first take $C_{\rm bal}\kappa<\mathfrak S/4$, then fix
$b_1$, the band for the rough factor and the mesh. The Type II saving
precedes the discrepancy target and the cell precision comes last
(pp. 64–65).

The positive mass $\gg X_A/L$ left on primes and the pointwise
bound (7.2) give at least $xL^{-C_A-1}\exp(-O(\sqrt L))=x^{1-o(1)}$
distinct primes. Indeed $u\mapsto 2u+1$ is injective. They lie in
$(2x,4x+1]\subseteq(2x,5x]$ for large $x$ and
$P^+(p-1)=\max(2,P^+(u))\le x^\delta$.

## Dependencies

The original editions of Montgomery and Vaughan [15] and Tao [21],
[22] were outside the review. The
[[../wiki/problems/arithmetic_functions/E0821/claims/evidence/verify/whole_claim/_index|review inputs]]
identify the following alternative statements.

- Benli et al., arXiv:2307.12859v1, p. 6, Lemma 3.1, gives the
  log-weighted prime sum for reduced residue classes. Partial summation
  gives Theorem 2.2 and the modulus-one prime number theorem.
- Lichtman, arXiv:2202.02384v4, p. 6, (2.1) and the preceding sentence,
  gives the Mertens product limit. Taking logarithms gives the
  reciprocal-prime estimate needed in (2.2).
- Li, arXiv:2606.24872v2, pp. 5–6, Theorem 2.6, gives the multiplicative
  large sieve for a positive initial segment. Extending by zero suffices
  for the two dyads in Proposition 7.2, p. 56. This checks the use of
  Theorem 2.3 without establishing its full translated-interval form.
- Granville and Ramaré, author preprint, p. 30, Lemma 8.4, and
  Bergelson and Richter, arXiv:1611.08044v2, p. 9, Theorem 10, supply
  the two derivative tests used on pp. 43–44. One can choose the sign
  in the first test and halve the lower bound for strictness in the
  second.

The report checks the block sieve, orthogonal product projections
and integral identity within the manuscript.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0821/_index|Problem 821]]
  follows via
  [[arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_1|Theorem 1.1]].
- [[../wiki/problems/integer_sequences/E1057/_index|Problem 1057]]: background. The
  Alford--Granville--Pomerance count $C(x)\ge x^{EB}$ needs a positive
  proportion of primes $p\le x$ with $P^+(p-1)\le x^{1-E}$; this theorem
  gives $x^{1-o(1)}$ such primes, a weaker hypothesis, and the manuscript
  claims nothing about Carmichael numbers. The page's status rests on its
  own acceptance evidence.
- [[arithmetic_functions/baker_1998_shifted_primes_without_large_prime_factors/_index|Baker and Harman 1998]]
  and
  [[arithmetic_functions/lichtman_2022_primes_arithmetic_progressions_large_moduli_shifted/_index|Lichtman 2022]]:
  these fixed-exponent results use the stronger count $x/(\log x)^C$.
  Theorem 1.2 extends the range of exponents with a weaker count.
