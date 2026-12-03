---
name: problems/factorials_binomials/E0685
title: Problem 685
desc: |
  Asks whether, for $n^\epsilon<k\le n^{1-\epsilon}$, the number of distinct
  prime divisors of $\binom{n}{k}$ is $(1+o(1))k\sum_{k<p<n}1/p$.
tags:
- Number theory
- Primes
- Binomial coefficients
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T00:27:26Z
---

# Problem 685

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0685/claims/_index|claims/]]: The 2 claim pages of Problem 685, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $\epsilon>0$ and $n$ be large depending on $\epsilon$. Is it
true that for all $n^\epsilon<k\leq n^{1-\epsilon}$ the number of distinct prime
divisors of $\binom{n}{k}$ is

$$
(1+o(1))k\sum_{k<p<n}\frac{1}{p}?
$$

Or perhaps even when $k \geq (\log n)^c$?

**Status.** Open. Two pending partial claims, by the account shoonya
([[problems/factorials_binomials/E0685/claims/2026_04_02_shoonya|claim page]])
and by Jake Weatherhead
([[problems/factorials_binomials/E0685/claims/2026_11_25_weatherhead|claim page]]),
claim the asymptotic for ranges of $k$ above $\sqrt n$; the standing derived
from the claim pages is open.

**Source.** [erdosproblems.com/685](https://www.erdosproblems.com/685), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #685,
https://www.erdosproblems.com/685.

**Formalization.** None recorded.

## Current assessment

The erdosproblems.com page (accessed 2026-09-04) remarks that the number of
prime factors trivially exceeds $\log\binom nk/\log n$, and that this
inequality becomes an asymptotic equality when $k>n^{1-o(1)}$.

The erdosproblems.com forum thread, read in a copy saved on 2026-09-06,
holds four comments, two of them mathematical; problem threads were frozen
on 6 October 2026, and none was added. Terence Tao (10 September 2025) notes
that, up to "lower order errors of $O(k)$", the count is the number of
primes between $k$ and $n$ that divide a member of $(n-k,n]$, by Kummer's
formula, and compares the problem with the prime number theorem in short
intervals $[x,x+x^\varepsilon]$. The account shoonya (2 April 2026) notes
that for $k>\sqrt n$ the primes above $k$ that divide $\binom nk$ are as many
as the members of $(n-k,n]$ that are not $k$-smooth, and claims that with
the short-interval asymptotic for smooth numbers of
[[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_1|Younis's
Theorem 1.1]] this "seems to give" the asymptotic uniformly for
$n^{17/30+\delta}\le k\le n^{1-\delta}$
([[problems/factorials_binomials/E0685/claims/2026_04_02_shoonya|claim page]]).
Jake Weatherhead's preprint, in a file dated 14 July 2026 by GitHub's records
and on record as public from 25 November 2026, states the same range,
crediting Younis and shoonya, and states that under the Riemann hypothesis,
a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]),
[[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|Younis's
Theorem 1.3]] reaches $\sqrt n<k<n^{17/30}$ pointwise
([[problems/factorials_binomials/E0685/claims/2026_11_25_weatherhead|claim page]]).
Younis's and Weatherhead's preprints are unrefereed, and none of these
arguments was checked here.

The corpus has its own proof of the narrower range
$n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$, with relative error
$O_\epsilon(1/\log n)$: Plasma AI's native claim
[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index|L298]],
part (b), at tier 1. After the reduction above, it counts the members of the
block with a prime factor above $k$ by
[[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|an
explicit form of von Koch's bound]], which Schoenfeld's Corollary 1 (p. 339)
proves under the Riemann hypothesis, and it bounds the prime factors up to $k$
by $\pi(k)$. The method is Hildebrand's. His refereed theorem on smooth numbers
in short intervals (J. Number Theory 22 (1986)), which was not read here, is
restated by
[[../library/integer_sequences/friedlander_lagarias_1987_short_intervals_smooth_integers/_index|Friedlander
and Lagarias]] as the asymptotic for the $x^\gamma$-smooth integers in
$(x-x^\beta,x]$ when $\beta>1-\frac5{12}\gamma$, and by Hildebrand and
Tenenbaum's survey, cited below, for $(x,x+z]$ and $xy^{-5/12}\le z\le x$ with
relative error $O(\log(u+1)/\log y)$ (Theorem 5.1, p. 447); through the same
reduction, with the block $(n-k,n]$ as the interval and $z=y=k$, that range
covers $k\ge n^{12/17+\delta}$. Younis's preprint carries out Hildebrand's count
under the Riemann hypothesis, through the explicit formula, in the subsection
"Counting primes" (§7.2) of its proof of Theorem 1.3, for $y\ge x^{1/100}$ and
$x/y^{1/2-\delta}\le h\le x$; with $x=n-k$ and $h=y=k$ that reaches
$k\ge n^{2/(3-2\delta)}$, the range of L298. The preprint is unrefereed, and
that argument was not checked here. The deduction under the Riemann hypothesis
is Younis's, after Hildebrand's; the written proof of L298, with Schoenfeld's
explicit bound in place of the explicit formula and with explicit constants, is
Plasma AI's. Against the refereed range L298 extends $12/17$ to $2/3$; against
the claims above it adds no range, and what it adds to them is a proof with
explicit constants, from one refereed literature input and the Lean theorem
`riemannHypothesis`, which the library accepts on public verification records
and which is not refereed, that a review recorded on its card examined.
Hildebrand and Tenenbaum's survey (J. Théor. Nombres Bordeaux 5 (1993), §5,
p. 448), which the library does not hold, says that work of Granville of 1993
"indicates" that Hildebrand's exponent $5/12$ "can be increased, possibly to
$1-\epsilon$", and Granville's survey
[[../library/integer_sequences/granville_2008_smooth_numbers_computational_number_theory/_index|*Smooth
numbers: computational number theory and beyond*]] (2008, §4.1) says, with no
proof, that Hildebrand's range "can be improved to the range
$x\geq z\geq x/y^{1-o(1)}$", which would reach $k\ge n^{1/2+o(1)}$ without
hypothesis.

Open: no claim reaches $k\le\sqrt n$ pointwise, and none touches the second
question, $k\ge(\log n)^c$. Erdős conjectured the asymptotic no later than
1976, for $k=n^{\alpha+o(1)}$ with fixed $\alpha<1$, in
[[../library/primes/erdos_1976_problems_results_consecutive_integers/_index|the
paper that is the source of Problem 1184]] (its display (16)), writing that
it "if true is certainly deep", and asked it, also in 1976, in
[[../library/diophantine_problems/erdos_1976_problems_results_number_theoretic_properties_consecutive/_index|his
Manitoba survey]], citing his paper on the number of prime factors of
$\binom nk$ (Arch. Math. 24 (1973)), which the library does not hold. He
posed the problem as stated above in 1979
([[../library/arithmetic_functions/erdos_1979_unconventional_problems_number_theory/_index|his
paper]]), writing that he could not prove it "if $k>n^\varepsilon$". A
search of 2026-11-25 for statements of the asymptotic covered the corpus's
own library and the problem's sources, the cached erdosproblems.com pages
and threads, arXiv, the formal-conjectures files, the community database
and public repositories of AI-assisted work; it did not cover MathSciNet,
zbMATH, books or the survey literature outside the library. It found no
statement for this problem other than those recorded here.

## Known Results

Jake Weatherhead's preprint
([[problems/factorials_binomials/E0685/claims/2026_11_25_weatherhead|claim page]])
claims density-one forms of the asymptotic, for all $n$ outside a set of
density zero that may depend on the choice of $k$: for
$k=\lfloor n^\theta\rfloor$ with any fixed $\theta\in(0,1)$, and for slowly
varying $k$ with $k\ge(\log n)^{1+\delta}$ and $\sum_{k<p\le n}1/p\to\infty$.
From them it claims, for every fixed $\alpha>1$, the second-moment
asymptotic

$$
\sum_{k\le n\le k^\alpha}\omega\Bigl(\binom nk\Bigr)^2
=(1+o(1))k^{2+\alpha}(\log\alpha)^2
$$

that Erdős, Gupta and Khare conjectured in 1976, as the preprint reports. A
density-one form settles no instance of the question, which asks for every
$n$, and the preprint says that the pointwise problem remains open. Its
repository holds a Lean development that, by its README, covers every
theorem of the paper with three declared axioms (Mertens' second theorem,
the Turán–Kubilius inequality and the Matomäki–Radziwiłł theorem), on Lean
v4.31.0, which is within the range whose kernel could accept a forged proof
under the bug disclosed on 2 August 2026, so the README's account does not
exclude one; it was not built here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / riemann_hypothesis]]
- [[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/_index|schoenfeld_1976_sharper_bounds_chebyshev_functions_ii]]
- [[../library/primes/schoenfeld_1976_sharper_bounds_chebyshev_functions_ii/corollary_1|schoenfeld_1976_sharper_bounds_chebyshev_functions_ii / corollary_1]]
- [[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/_index|younis_2024_asymptotics_smooth_numbers_short_intervals]]
- [[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_1|younis_2024_asymptotics_smooth_numbers_short_intervals / theorem_1_1]]
- [[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|younis_2024_asymptotics_smooth_numbers_short_intervals / theorem_1_3]]

<!-- END problem library links -->
