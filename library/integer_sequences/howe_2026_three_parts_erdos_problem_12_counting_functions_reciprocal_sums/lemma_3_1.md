---
name: integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_3_1
title: "Lemma 3.1 (pp. 4–5): a restriction estimate for sifted integers"
desc: |
  States an l^q restriction estimate, q > 2, for exponential sums of
  sequences supported on integers up to N free of the primes of a set P below
  z, at a delta-separated set of frequencies, uniform in P.
created: 2026-11-17T17:10:00Z
updated: 2026-11-29T02:49:37Z
---

***

**Source.** Lemma 3.1, p. 4, with its proof on pp. 4–5, of
Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *The three parts
of Erdős Problem 12: counting functions and reciprocal sums*, manuscript dated 5
November 2026 (16 pp.); the edition read is named on the
[[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/_index|source card]].

## Setting

P. 4. For a set $\mathcal P$ of primes, $h_{\mathcal P}$ is the multiplicative
function on squarefree products of primes of $\mathcal P$ with
$h_{\mathcal P}(d)=\prod_{p\mid d}1/(p-1)$, $h_{\mathcal P}(1)=1$ and $0$
elsewhere; $G_{\mathcal P}(z)=\sum_{d<z}h_{\mathcal P}(d)$ and
$\mathcal S(N,\mathcal P,z)=\{1\le n\le N:p\nmid n\text{ for every }p\in\mathcal P,\ p<z\}$;
$e(t)=\exp(2\pi it)$.

## Statement

**Lemma 3.1** (p. 4). Let $2\le z\le N^{1/4}$, and let
$\mathcal B\subseteq\mathbb R/\mathbb Z$ be a finite $\delta$-separated set. For
every fixed $q>2$ and every complex sequence $(a_n)$ supported on
$\mathcal S(N,\mathcal P,z)$,

$$
\Bigl(\sum_{\xi\in\mathcal B}\Bigl|\sum_{n\le N}a_ne(n\xi)\Bigr|^q\Bigr)^{1/q}\ll_q\Bigl(\frac{N+\delta^{-1}}{G_{\mathcal P}(z)}\sum_{n\le N}|a_n|^2\Bigr)^{1/2}.
$$

The constant is uniform in $\mathcal P$.

## Proof pointer

Pp. 4–5. An enveloping sieve: a nonnegative periodic Selberg-type majorant
$\beta$ equal to $1$ on the sifted set (3.2), whose nonconstant Fourier
coefficients sit at reduced fractions with squarefree denominators below $z^2$
and decay like $1/(G'\sqrt\ell)$ (3.3) once the primes below a parameter $z_0$
are removed (3.4); a band-limited majorant of $[1,N]$ and Poisson summation
give a dual square-sum bound with a $\log(2R)$ loss (3.5), and a level-set
count integrated against $q\lambda^{q-1}$ gives (3.1). The introduction calls
the estimate a special case of Bera and Viswanadham (arXiv:2512.21640).

## Dependencies

None within the manuscript; Poisson summation and Mertens-type bounds.

Read depth: claims checked. The statement was read clause by clause on the
print; the proof was read but not checked line by line.

## Bears on

- [[../wiki/problems/integer_sequences/E0012/_index|Problem 12]]: input to [[integer_sequences/howe_2026_three_parts_erdos_problem_12_counting_functions_reciprocal_sums/lemma_4_1|Lemma 4.1]] and the sieve-mass bounds of
  Lemma 3.2.
