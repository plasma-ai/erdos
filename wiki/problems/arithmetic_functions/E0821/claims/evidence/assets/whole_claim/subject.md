# Written mathematical subject for Problem 821

Frozen 2026-12-22T03:45:09Z. The line numbers refer to that reading.
No native L-claim is used.

## Problem

Source `wiki/problems/arithmetic_functions/E0821/_index.md`, lines 24–29

**Statement.** Let $g(n)$ count the number of $m$ such that $\phi(m)=n$. Is it
true that, for every $\epsilon>0$, there exist infinitely many $n$ such that

$$
g(n) > n^{1-\epsilon}?
$$

Here $m,n$ range over positive integers, $\phi=\varphi$ denotes Euler's
totient, and $\epsilon$ is real.

## Claim and result

Source `wiki/problems/arithmetic_functions/E0821/claims/2026_10_06_openai.md`, lines 28–48 (ends within last line)

**Claim.** Let $g(n)=\#\{m\ge1:\phi(m)=n\}$. For every $\varepsilon>0$ there
are infinitely many positive integers $n$ with

$$
g(n)>n^{1-\varepsilon}
$$

(Theorem 1.1 of the release's manuscript *Weighted dilation graphs, smooth
shifted primes and totient fibers*, 2026-09-24, filed as the library's
[[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|intake card]]).
This is the question of
[[problems/arithmetic_functions/E0821/_index|Problem 821]] answered yes, and
no exponent above $1$ is possible, since $g(n)\ll_\eta n^{1+\eta}$ for every
$\eta>0$ (Lemma 8.1 of the manuscript). The arithmetic input is the
manuscript's Theorem 1.2: for every fixed $0<\delta<1/4$, the number of primes
$p$ with $2x<p\le5x$ and
$P^+(p-1)\le x^\delta$ is at least $x^{1-o(1)}$ as $x\to\infty$, where $P^+$
is the largest prime factor and the $o(1)$ may depend on $\delta$; the
manuscript notes that the same count holds for every fixed $\delta>0$ by
using a smaller exponent, so there are infinitely many primes $p$ with
$P^+(p-1)\le p^\varepsilon$ for every $\varepsilon>0$.

Source `library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_1.md`, lines 17–20

Let $g(n)=\#\{m\ge1:\varphi(m)=n\}$ be the number of preimages of $n$ under
Euler's function (p. 1). **Theorem 1.1** (p. 1): "For every real
$\varepsilon>0$, there are infinitely many positive integers $n$ such that
$g(n)>n^{1-\varepsilon}$."

Source `library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2.md`, lines 19–26

For $m>1$ let $P^+(m)$ be the largest prime factor of $m$. **Theorem 1.2.**
For every fixed $0<\delta<1/4$, as $x\to\infty$,

$$
\#\{p:\ p\text{ prime},\ 2x<p\le5x,\ P^+(p-1)\le x^\delta\}\ge x^{1-o(1)},
$$

where the $o(1)$ may depend on $\delta$ (display (1.1), p. 1).

## Original proof

OpenAI, *Weighted dilation graphs, smooth shifted primes and totient
fibers*, dated 24 September 2026. In the source directory
`library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/`
the controlling print is
`openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers.pdf`.
The file of the same name with suffix `.md` is the searchable text.

The subject is the argument for Theorem 1.1 on p. 1, including the
proof of its arithmetic input Theorem 1.2. Section 1 and Figure 1 give
the formulation and order of the implications. Sections 2–8 are included.
The outside estimates are identified below.
The companion paper on the Poisson–Dirichlet law is outside this subject.

| Section | Printed pages | Statements |
| --- | --- | --- |
| 2 | 4–10 | Convention 2.1, 2.2–2.10 |
| 3 | 10–27 | Definitions 3.1–3.3, 3.4–3.11 |
| 4 | 27–35 | 4.1–4.3 |
| 5 | 35–45 | 5.1–5.4 |
| 6 | 45–53 | 6.1 |
| 7 | 53–65 | 7.1–7.4 and the proof of 1.2 |
| 8 | 65–66 | 8.1 and the proof of 1.1 |

## Outside estimates

The original input listed the estimates in OpenAI, (2.2), Theorems
2.2–2.3 and Lemma 2.7, pp. 5–7 (reading text lines 130–144 and
177–183). It gave six pages from five separate sources. The review
checked their statements and the specializations in the report. The
cited editions of [15], [21] and [22] were outside the supplied text.
In the list below, the line numbers refer to reading texts under
`library/`, with the same name as the source folder and suffix `.md`,
except for the Tao summary.

### Prime counts and Mertens estimates

- [22] is T. Tao, 254A Notes 2 (9 December 2014), Corollary 39 and
  Exercises 40 and 64. Benli, Cesana, Dartyge, Dombrowsky and Thompson,
  [arXiv:2307.12859v1](https://arxiv.org/abs/2307.12859v1), p. 6,
  Lemma 3.1, gives the log-weighted count in reduced residue classes
  with modulus at most any fixed power of the logarithm. Partial
  summation supplies the unweighted estimate in Theorem 2.2. Modulus
  one gives the prime number theorem. The text excerpt was lines
  214–220 under
  `arithmetic_functions/benli_2023_sums_proper_divisors_missing_digits/`.
- [21] is T. Tao, 254A Notes 1 (23 November 2014), Theorems 15 and 26.
  The secondary summary was
  `number_theory/tao_2014_254a_notes_1_elementary_multiplicative_number_theory/_index.md`,
  lines 67–74 through the constants and lines 92–95. Lichtman,
  [arXiv:2202.02384v4](https://arxiv.org/abs/2202.02384v4), p. 6,
  (2.1) and the preceding sentence give the Mertens product limit.
  Taking logarithms gives the reciprocal-prime estimate needed here.
  The source card is
  `divisors/lichtman_2022_proof_erdos_primitive_set_conjecture/_index.md`.

### Large sieve and derivative tests

[15] is the undated Montgomery–Vaughan draft *Multiplicative number
theory II*, Theorem 19.16, Corollary 16.6 and Theorem 16.7.

- Li, [arXiv:2606.24872v2](https://arxiv.org/abs/2606.24872v2),
  pp. 5–6, Theorem 2.6, gives the large sieve for primitive characters
  with coefficients on a positive initial segment. Padding both dyads
  with zeros suffices for Proposition 7.2 on p. 56. The text excerpt
  was lines 290–298 under
  `integer_sequences/li_2026_resolution_erdos_problem_768_sylow_divisor/`.
- Granville and Ramaré, *Explicit bounds on exponential sums and the
  scarcity of squarefree binomial coefficients*,
  [author preprint](https://dms.umontreal.ca/~andrew/1996.php), p. 30,
  Lemma 8.4, treats a monotone derivative bounded below by a positive
  constant and above by one half. The text excerpt was lines 921–925
  under
  `factorials_binomials/granville_1996_explicit_bounds_exponential_sums_scarcity_squarefree/`.
- Bergelson and Richter,
  [arXiv:1611.08044v2](https://arxiv.org/abs/1611.08044v2), p. 9,
  Theorem 10, gives the second derivative test with a strict lower
  bound. Halving the lower bound suffices. The two derivative tests
  enter on pp. 43–44 of the manuscript. The text excerpt was lines
  357–361 under
  `integer_sequences/bergelson_2017_density_coprime_tuples_form_where_are/`.

### Other named ingredients

The manuscript gives the product projections [5] on p. 33 before
(4.22), the sieve argument [8] in Lemma 2.9 on pp. 8–10, the integral
identity [4] on pp. 59–60 and the passage to totients [19] on pp. 65–66.
The bibliography occupies pp. 66–68.
