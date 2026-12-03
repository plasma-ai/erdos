---
name: problems/primes/E1184
title: Problem 1184
desc: |
  Asks whether, for $n=k^{\alpha+o(1)}$ with $\alpha>1$, the number of integers
  among $n+1,\ldots,n+k$ whose largest prime factor exceeds $k$ is
  $(1-\rho(\alpha)+o(1))k$, with $\rho$ the Dickman function.
tags:
- Number theory
- Primes
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T20:50:55Z
---

# Problem 1184

[[problems/primes/_index|..]]

***

**Statement.** Let $f(n,k)$ count the number of $1\leq i\leq k$ such that
$P(n+i)>k$ (where $P(m)$ is the largest prime divisor of $m$). Is it true that,
if $\alpha>1$ is such that $n=k^{\alpha+o(1)}$, then

$$
f(n,k)=(1-\rho(\alpha)+o(1))k,
$$

where $\rho$ is the Dickman function?

**Status.** Open.

**Source.** [erdosproblems.com/1184](https://www.erdosproblems.com/1184),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1184,
https://www.erdosproblems.com/1184.

**References.**

- [Er76e] Erdős, P., Problems and results on consecutive integers. Publ. Math.
  Debrecen (1976), 271-282.
- [RST75b] Ramachandra, K. and Shorey, T. N. and Tijdeman, R., On Grimm's
  problem relating to factorisation of a block of consecutive integers. II. J.
  Reine Angew. Math. (1976), 192-201.

**Formalization.** None recorded.

## Current assessment

The inspected statements of
[[../library/primes/erdos_1976_problems_results_consecutive_integers/_index|Erdős's
Theorems 1 and 3]] give, along $n=k^{\alpha+o(1)}$,

$$
1-1/\alpha\le\liminf f(n,k)/k
 \le\limsup f(n,k)/k\le\min(\alpha-1,1).
$$

Apply their strict ranges first with $1<\beta<\alpha<\gamma$ and then let
$\beta\uparrow\alpha$, $\gamma\downarrow\alpha$. In contrast,
[[../library/primes/ramachandra_1976_grimm_s_problem_relating_factorisation_block/theorem_2|Ramachandra–Shorey–Tijdeman's
Theorem 2]] requires $\log n\ge C(\log k)^2$, outside every fixed-$\alpha$
regime eventually. Neither theorem proof was audited.

For $1<\alpha<2$, eventually $n+k<k^2$, so a term has at most one prime factor
greater than $k$. Consequently

$$
f(n,k)=\sum_{1\le a<(n+k)/k}
 \#\{q>k\text{ prime}:n/a<q\le(n+k)/a\}.
$$

This is exact: each eligible term is counted once with its cofactor. Cofactors
reach size $k^{\alpha-1+o(1)}$, giving intervals as short as
$k^{2-\alpha+o(1)}$ near $k$. The author reduction identifies the needed
summable uniform errors and supplies no estimate itself. Global Dickman counts
or the disjoint logarithmic range do not settle these fixed blocks.

Younis's unrefereed preprint of 9 September 2024,
[[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/_index|*Asymptotics
for smooth numbers in short intervals*]], claims in its
[[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_1|Theorem 1.1]],
without hypothesis, that the $y$-smooth integers in $(x,x+h]$ number
$(h/x)\Psi(x,y)(1+O(\log(u+1)/\log y))$ for $x^\theta\le h\le x$ with
$\theta>17/30$, and in its
[[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|Theorem 1.3]]
a form of this for every $\theta>1/2$ under the Riemann hypothesis, a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]). Since $f(n,k)$ is $k$ minus the number
of $k$-smooth integers in $(n,n+k]$, and $\Psi(n,k)=(\rho(\alpha)+o(1))n$ when
$n=k^{\alpha+o(1)}$, Theorem 1.1 would give the asserted asymptotic for every
$\alpha<30/17$, and Theorem 1.3 for every $\alpha<2$ (an observation made here,
a short deduction for which no claim of
priority is made; the preprint does not name
the problem, and its proofs were not checked here). The account shoonya's post
of 2 April 2026 on Problem 685
([[problems/factorials_binomials/E0685/claims/2026_04_02_shoonya|its claim
page]]) makes the same application of Theorem 1.1 to the count of integers in an
interval of length $k$ with a prime factor above $k$, which is $f(n-k,k)$ here,
and Jake Weatherhead's preprint, in a file dated 14 July 2026
([[problems/factorials_binomials/E0685/claims/2026_11_25_weatherhead|its claim
page]]), makes it with Theorem 1.3. Hildebrand and Tenenbaum's survey (J. Théor.
Nombres Bordeaux 5 (1993), §5, p. 448), which the library does not hold, says
that work of Granville of 1993 "indicates" that the exponent $5/12$ of
Hildebrand's range for smooth numbers in short intervals "can be increased,
possibly to $1-\epsilon$", and Granville's survey
[[../library/integer_sequences/granville_2008_smooth_numbers_computational_number_theory/_index|*Smooth
numbers: computational number theory and beyond*]] (2008, §4.1) says, with no
proof, that the range "can be improved to the range $x\geq z\geq x/y^{1-o(1)}$",
which would reach every $\alpha<2$ without hypothesis.

Hildebrand's refereed theorem on smooth numbers in short intervals (J. Number
Theory 22 (1986)), which was not read here, is restated by
[[../library/integer_sequences/friedlander_lagarias_1987_short_intervals_smooth_integers/_index|Friedlander
and Lagarias]] as the asymptotic for the $x^\gamma$-smooth integers in
$(x-x^\beta,x]$ when $\beta>1-\frac5{12}\gamma$, and by Hildebrand and
Tenenbaum's survey, cited above, for $(x,x+z]$ and $xy^{-5/12}\le z\le x$ with
relative error $O(\log(u+1)/\log y)$ (Theorem 5.1, p. 447); with $x=n$ and
$z=y=k$ that range covers $\alpha<17/12$. Its method counts the integers with
one large prime factor through the prime number theorem in short intervals, as
Younis's introduction describes it. Younis's preprint carries out that count
under the Riemann hypothesis, through the explicit formula, in the subsection
"Counting primes" (§7.2) of its proof of Theorem 1.3, for $y\ge x^{1/100}$ and
$x/y^{1/2-\delta}\le h\le x$; with $x=n$ and $h=y=k$ that reaches every
$\alpha<3/2$. The preprint is unrefereed, and that argument was not checked
here. For $\alpha<3/2$ the corpus has its own proof along that route.
[[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|Schoenfeld's
Corollary 1]] (p. 339) proves an explicit form of von Koch's bound under the
Riemann hypothesis. For each cofactor $a\le n/k$ it counts the primes of the
term with an error $O(\sqrt{n/a}\log n)$, and these error bounds sum over $a$ to
$o(k)$ when $\alpha<3/2$, and not when $\alpha>3/2$. This is Plasma AI's native
claim
[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index|L298]],
part (a), at tier 1. The deduction under the Riemann hypothesis is Younis's,
after Hildebrand's; the written proof, with Schoenfeld's explicit bound in place
of the explicit formula and with explicit constants, is Plasma AI's. Against the
refereed range it extends $17/12$ to $3/2$; against Younis's theorems, which
would give more, it adds no range, only a proof with explicit constants, from
one refereed literature input and the Lean theorem `riemannHypothesis`, which
the library accepts on public verification records and which is not refereed,
that a review recorded on its card examined. No accepted or refereed result
reaches $\alpha\ge3/2$.

A search of 2026-11-25 for statements of the asymptotic covered the
corpus's own library and the problem's sources, the cached erdosproblems.com
page and thread, arXiv, the formal-conjectures files, the community database
and public repositories of AI-assisted work; it did not cover MathSciNet,
zbMATH, books or the survey literature outside the library. It found no
earlier statement of the asymptotic for this problem in any range of
$\alpha$; Erdős states it as a conjecture.

## Known Results

Not yet compiled.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / riemann_hypothesis]]
- [[../library/primes/erdos_1976_problems_results_consecutive_integers/_index|erdos_1976_problems_results_consecutive_integers]]
- [[../library/primes/ramachandra_1976_grimm_s_problem_relating_factorisation_block/_index|ramachandra_1976_grimm_s_problem_relating_factorisation_block]]
- [[../library/primes/ramachandra_1976_grimm_s_problem_relating_factorisation_block/theorem_2|ramachandra_1976_grimm_s_problem_relating_factorisation_block / theorem_2]]
- [[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/_index|schoenfeld_1976_sharper_bounds_chebyshev_functions_ii]]
- [[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|schoenfeld_1976_sharper_bounds_chebyshev_functions_ii / corollary_1]]
- [[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/_index|younis_2024_asymptotics_smooth_numbers_short_intervals]]
- [[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_1|younis_2024_asymptotics_smooth_numbers_short_intervals / theorem_1_1]]
- [[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|younis_2024_asymptotics_smooth_numbers_short_intervals / theorem_1_3]]

<!-- END problem library links -->
