---
name: integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_4_3
title: "Theorem 4.3 (p. 10): A(x) >= x exp(-(1/(2 sqrt(log 2)) + o(1)) sqrt(log x) log log x)"
desc: |
  Li's constructive lower bound for the count A(x) of n up to x satisfying
  the Sylow divisor condition: A(x) is at least
  x exp(-(1/(2 sqrt(log 2)) + o(1)) sqrt(log x) log log x) as x tends to
  infinity.
created: 2026-10-08T17:47:53Z
updated: 2026-12-22T04:48:32Z
---

***

## Statement

Setting as on
[[integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_1_1|Theorem 1.1]]:
$A(x)$ counts the $n\le x$ such that every prime $p\mid n$ has a divisor
$d>1$ of $n$ with $d\equiv1\pmod p$.

**Theorem 4.3** (Lower bound, p. 10, quoted). "As $x\to\infty$,

$$
A(x)\ge x\exp\biggl(-\biggl(\frac{1}{2\sqrt{\log2}}+o(1)\biggr)
\sqrt{\log x}\,\log\log x\biggr)."
$$

## Proof pointer

Section 4, pp. 7--10. With $\alpha=\log2$ and a large integer $r$, the paper
takes $r$ disjoint prime layers $\mathcal P_j$ of primes in
$(e^{u_j-\delta},e^{u_j}]$, where $v=\alpha(r-1)-10\log r$,
$\delta=8\alpha/\log r$ and $u_j=v-(r-j)\delta$ ((4.1), (4.2), p. 7), and
counts them by the prime number theorem in short logarithmic intervals
(Lemma 2.7, p. 6). Lemma 4.2 (p. 8) uses the multiplicative large sieve
(Theorem 2.6, p. 5) in a fourth-moment bound to discard at most
$\exp(o(r))$ target primes at which some layer has a large character sum.
Choosing one prime from each cleaned layer at random, Lemma 3.1 (p. 6), a
second-moment bound for subset products in a finite abelian group, shows that
for all but a proportion $o(1)$ of the tuples, every chosen prime $p_i$ has a
nonempty product of the other chosen primes congruent to $1\pmod{p_i}$, so
the product $n=p_1\cdots p_r$ lies in $\mathcal A$ (p. 9). Counting these
products gives (4.12) at $x=e^{L_r}$, $L_r=\sum_ju_j$ (p. 10), and
monotonicity of $A$ fills the gaps between consecutive $L_r$.

## Read depth

Proof verified for the lower count in v2. The
[[../wiki/problems/integer_sequences/E0768/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/integer_sequences/E0768/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC cover the argument through Theorem 4.3.
Lemma 4.2 gives the uniform upper bound
$|\mathcal B_j|\le\exp(o(r))$. The argument does not establish
eventual nonemptiness of any exceptional set. Even the union over
all layers removes at most a proportion $\exp(-\alpha r+o(r))$ from
each layer. Conditioning on a chosen target prime leaves the other
choices independent, so the second moment applies to subset products
without assuming that different subsets are independent.

## Dependencies

For Lemma 2.7 the review uses
[[primes/johnston_yang_2022_some_explicit_estimates_error_term_prime_number_theorem/corollary_1_3|Johnston and Yang's Corollary 1.3]]
(arXiv:2204.01980v2, p. 2, (1.6)). The error is
$O(y\exp(-\sqrt{\log y}/2))$. At $e^{u-\delta}$ and $e^u$ this gives
a combined error relative to the main term of
$O(u^3\exp(-\sqrt u/2))=o(1)$ uniformly for $u^{-2}\le\delta\le1$.

For Theorem 2.6 the estimate in
[Bombieri and Davenport](https://www.numdam.org/item/ASNSP_1969_3_23_2_223_0.pdf)
(1969, p. 223, (3)) is additive. The review applies it to reduced
fractions of denominator $q\le Q$, with circular separation at least
$Q^{-2}$. Gauss sums and character orthogonality give the weight
$q/\varphi(q)$ for primitive characters and the required absolute
bound of order $N+Q^2$ times the coefficient square sum. The review
also derives a sufficient additive bound by integrating on disjoint
arcs. The outside statements and their uses were checked. Their
proofs and Li's [7] and [10] were outside the review.

**Source.** Eric Li, A Resolution of Erdős Problem 768: the Sylow Divisor
Condition, arXiv:2606.24872v2 (13 July 2026); the edition read is named on the
[[integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/_index|source card]].

## Bears on

- [[../wiki/problems/integer_sequences/E0768/_index|Problem 768]]: the
  lower half of the problem's asymptotic, with the constant
  $1/(2\sqrt{\log2})$; with
  [[integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_8_3|Theorem 8.3]]
  it gives
  [[integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/theorem_1_1|Theorem 1.1]].
