---
name: problems/factorials_binomials/E0683
title: Problem 683
desc: |
  Asks whether, for some constant $c>0$, the largest prime divisor of
  $\binom{n}{k}$ is at least $\min(n-k+1,k^{1+c})$ for all $1\le k\le n$.
tags:
- Number theory
- Primes
- Binomial coefficients
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-03T07:48:35Z
---

# Problem 683

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0683/claims/_index|claims/]]: The 4 claim pages of Problem 683, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Is it true that for every $1\leq k\leq n$ the largest prime
divisor of $\binom{n}{k}$, say $P(\binom{n}{k})$, satisfies

$$
P\left(\binom{n}{k}\right)\geq \min(n-k+1, k^{1+c})
$$

for some constant $c>0$?

**Formulation.** The erdosproblems.com wording (page last edited 31
December 2025) is the target of this page's standing. Erdős's display (6) in
[Er79d, p. 74] has the strict inequality $P(\binom nk)>\min\{n-k+1,k^{1+c}\}$.
That form fails for $n=2^t$, $k=n-1$, where $\binom n{n-1}=2^t$ and $P=2$.
erdosproblems.com's non-strict inequality corrects it, after the thread of 3
December 2025, where the curator adds that the question is meant for $k\le n/2$.
At $k=n$ the coefficient is $1$, which has no prime factor, so this page reads
the question for $1\le k\le n-1$. For $n/2\le k\le n-1$ the inequality holds for
every $c$, by the Sylvester-Schur theorem and $\binom nk=\binom n{n-k}$. The
open content is therefore the range $k\le n/2$, which is the range of the
formal-conjectures statement.

**Status.** Open, the erdosproblems.com label. The derived standing is `open`
with claim `none`, because no claim settles the problem or is pending to settle
it. erdosproblems.com credits two classical results. Each is an accepted partial
claim with refereed evidence. The first is the Sylvester-Schur theorem in the
binomial form of [Er34],
[[problems/factorials_binomials/E0683/claims/1934_10_01_erdos|Erdős 1934]]. It
settles the range $n/2\le k\le n-1$ for every $c$. The second is Theorem 1 of
[Er55d],
[[problems/factorials_binomials/E0683/claims/1955_01_01_erdos|Erdős 1955]]. It
gives $P(\binom nk)\gg\min(n-k+1,k\log k)$ for $k\le n/2$, and so settles the
instances with $n-k$ at most a constant multiple of $k\log k$. A third
accepted partial claim with refereed evidence,
[[problems/factorials_binomials/E0683/claims/1973_01_01_jutila_ramachandra_shorey|Jutila, Ramachandra and Shorey]],
carries their bound on the function of Problem 961 to binomial coefficients
by the same deduction. It gives
$P(\binom nk)\gg\min(n-k+1,k\log k\log\log k/\log\log\log k)$ for $k\le n/2$,
and so settles the instances with $n-k$ at most a constant multiple of
$k\log k\log\log k/\log\log\log k$. A pending partial claim,
[[problems/factorials_binomials/E0683/claims/2026_12_03_plasma_ai|Plasma AI's]],
would settle every instance with $1+\frac{22}{25}\sqrt n\log n\le k\le n/2$,
for every $c$, through its native claim L297 at tier 1, from a prime-gap
theorem proved under the Riemann hypothesis, a theorem. None of the four gives a
bound of the form $k^{1+c}$.

**Source.** [erdosproblems.com/683](https://www.erdosproblems.com/683), accessed
2026-09-04 and 2026-10-07 (problem page last edited 31 December 2025; its
discussion thread held six posts); its proof-claims page listed no claim.
Cite as: T. F. Bloom, Erdős Problem #683, https://www.erdosproblems.com/683.

**References.**

- [Er34] Erdős, Paul, A Theorem of Sylvester and Schur. J. London Math. Soc. 9
  (1934), no. 4, 282-288.
- [Er55d] Erdős, P., On consecutive integers. Nieuw Arch. Wisk. (3) 3 (1955),
  124-128.
- [Er76d] Erdős, P., Problems and results on number theoretic properties of
  consecutive integers and related questions. Proceedings of the Fifth Manitoba
  Conference on Numerical Mathematics (Univ. Manitoba, Winnipeg, Man., 1975)
  (1976), 25-44.
- [Er79d] Erdős, P., Some unconventional problems in number theory. Acta Math.
  Acad. Sci. Hungar. 33 (1979), 71-80.

**Formalization.** The formal-conjectures file
[`FormalConjectures/ErdosProblems/683.lean`](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/683.lean)
states the question as `erdos_683` for $0<k\le n/2$, with the answer and the
proof left as `sorry`, and records the two classical results as the variants
`erdos_683.variant.sylvester_schur` and `erdos_683.variant.erdos_log`, tagged
research solved with `sorry` bodies; its docstring notes that the minimum in
the second cannot be dropped, since $P(\binom{2k}k)\le2k$. A statement file is
not a formalization of a result. Nothing has been built here.

## Current assessment

The question, as erdosproblems.com states it (page last edited 31 December
2025): is there a constant $c>0$ such that $P(\binom nk)\ge\min(n-k+1,k^{1+c})$
for every $1\le k\le n$? The Formulation above records the defects of the
wording and the reading this page uses. erdosproblems.com says the problem is
essentially the same as Problem 961, which asks for the least length of a block
of consecutive integers above $k$ forced to contain a prime factor greater than
$k$; the formal-conjectures file carries the same remark.

What is known. The Sylvester-Schur theorem ([Er34], claim page
[[problems/factorials_binomials/E0683/claims/1934_10_01_erdos|Erdős 1934]])
gives $P(\binom nk)>k$ for $n\ge2k$, and with the symmetry
$\binom nk=\binom n{n-k}$ it gives $P(\binom nk)\ge n-k+1$ for
$n/2\le k\le n-1$. Theorem 1 of [Er55d] (claim page
[[problems/factorials_binomials/E0683/claims/1955_01_01_erdos|Erdős 1955]])
sharpens the first to blocks of about $k/\log k$ consecutive integers, which
gives $P(\binom nk)\gg\min(n-k+1,k\log k)$ for $k\le n/2$; erdosproblems.com
prints this bound without the minimum, a form that fails at $n=2k$. The best
known bound comes from Problem 961, which erdosproblems.com calls essentially
equivalent: the bound $f(m)\ll m\log\log\log m/(\log m\log\log m)$ of Jutila,
Ramachandra and Shorey (Acta Arith. 24 (1973) and 25 (1974), J. Indian Math.
Soc. 38 (1974)), accepted on
[[problems/integer_sequences/E0961/claims/1973_01_01_jutila_ramachandra_shorey|Problem 961's claim page]]
from Erdős's 1976 attestation, gives by the same deduction
$P(\binom nk)\gg\min(n-k+1,k\log k\log\log k/\log\log\log k)$ for $k\le n/2$
(claim page
[[problems/factorials_binomials/E0683/claims/1973_01_01_jutila_ramachandra_shorey|Jutila, Ramachandra and Shorey]]).
The erdosproblems.com commentary on this problem cites only [Er55d]. In [Er79d]
Erdős writes that the inequality with $k^{1+c}$ seems certain to hold for every
$c>0$ with finitely many exceptions depending on $c$, and erdosproblems.com adds
that standard heuristics on prime gaps suggest $P(\binom nk)>e^{c\sqrt k}$ for
$k\le n/2$. A prime in the block $n-k+1,\ldots,n$ also comes from prime-gap
bounds without any hypothesis: Erdős's proof of Theorem 1 of [Er55d] (p. 125)
finds one from Ingham's gap bound when $n-k\le k^{3/2}$ and $k$ is large, and
[[../library/factorials_binomials/shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients/binomial_greatest_prime_factor_p5|Shorey and Tijdeman's survey]]
concludes from
[[../library/primes/baker_2001_difference_between_consecutive_primes/theorem_1|Baker, Harman and Pintz's Theorem 1]]
that $P(\binom nk)\ge n-k+1$ whenever $n-k+1<k^{1.9}$ and $k$ is large
(§1.1, pp. 2--3, and §1.4). Under the Riemann hypothesis, which is a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]),
[[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|Carneiro,
Milinovich and Soundararajan's Theorem 5]] (claims checked here; below
$4\cdot10^{18}$ it rests on a computation not checked here) gives a prime in
$[n-k+1,n]$ once $1+\frac{22}{25}\sqrt n\log n\le k\le n/2$, and so
$P(\binom nk)\ge n-k+1$ there
([[theory/number_theory/L297_binomial_prime_factor_root_log_range/_index|L297]],
at tier 1;
[[problems/factorials_binomials/E0683/claims/2026_12_03_plasma_ai|claim page]]).

For the question as asked, with some $c>0$, L297 adds nothing beyond the
results held here. For the product $\triangle_1=x(x+1)\cdots(x+k-1)$ with
larger $x$, the survey also reports Sander's bound: for $\lambda>0$ there are
$\delta,k_0>0$ with
$P(\triangle_1)\gg_\lambda k^{1+c'(\log k/\log x)^2}$, for some $c'>0$, when
$k>k_0$ and $k^{1+\lambda}\le x\le k^{\delta(\log k/\log\log k)^{1/2}}$
(§1.1, p. 3, known here only through that report). With $x=n-k+1$ and
$\lambda=0.9$, this bound and the range $n-k+1<k^{1.9}$ above give, for each
fixed $A$, some $c>0$ with $P(\binom nk)\ge\min(n-k+1,k^{1+c})$ at every pair
with $k\le n/2$, $n\le k^A$ and $k$ large, and the Sylvester-Schur theorem
$P(\binom nk)>k$ covers the finitely many smaller $k$ once $c$ is small
enough. So the question with some $c$ is open only for $n$ beyond every fixed
power of $k$, which L297 does not reach. This deduction is the page's own
observation and was not reviewed. L297 advances only the question read with
every $c$, at the instances with $n$ between about $k^{1.9}$ and
$k^2/(\log k)^2$. No result gives a bound of the form $k^{1+c}$ at every
pair. Read with every $c$, the open content is the instances with $k\le n/2$
and $k<1+\frac{22}{25}\sqrt n\log n$, apart from those with
$n-k+1<k^{1.9}$ that the survey covers for large $k$; for large $k$ these
instances lie beyond the reach of the Jutila, Ramachandra and Shorey bound.

Search scope. On 2026-10-07 the erdosproblems.com discussion thread held six
posts, all on the wording (the $2^t$ counterexample of 3 December 2025, the
restriction to $k\le n-1$ of 31 December 2025, and the location of the problem
on p. 74 of [Er79d]), and its proof-claims page listed no claim. No preprint or
paper claiming the inequality was found. A search of 2026-11-25 for L297's
statement covered the corpus's own library and the problem's sources, the
cached erdosproblems.com pages and threads of Problems 683 and 961, arXiv, the
formal-conjectures files, the community database and public repositories of
AI-assisted work; it did not cover MathSciNet, zbMATH, books or the survey
literature on $P(x(x+1)\cdots(x+k-1))$ beyond Shorey and Tijdeman's survey,
where a statement under the Riemann hypothesis could exist. It found the
unconditional deductions of [Er55d] and of that survey, Cramér's gap bound
under the Riemann hypothesis and Carneiro, Milinovich and Soundararajan's
Theorem 5, and it found no statement of L297's range, nor of any range of
this kind under the Riemann hypothesis. The library cards of [Er34] and [Er55d]
record the two theorems, and Erdős's 1976 survey attests the Jutila,
Ramachandra and Shorey bound, whose papers are not held; neither search nor
these readings of the sources is independently reviewed.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/factorials_binomials/erdos_1934_theorem_sylvester_schur/_index|erdos_1934_theorem_sylvester_schur]]
- [[../library/factorials_binomials/erdos_1934_theorem_sylvester_schur/theorem|erdos_1934_theorem_sylvester_schur / theorem]]
- [[../library/factorials_binomials/erdos_1955_consecutive_integers/_index|erdos_1955_consecutive_integers]]
- [[../library/factorials_binomials/erdos_1955_consecutive_integers/theorem_1|erdos_1955_consecutive_integers / theorem_1]]
- [[../library/factorials_binomials/shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients/_index|shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients]]
- [[../library/factorials_binomials/shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients/binomial_greatest_prime_factor_p5|shorey_tijdeman_2007_prime_factors_arithmetic_progressions_binomial_coefficients / binomial_greatest_prime_factor_p5]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / riemann_hypothesis]]
- [[../library/primes/baker_2001_difference_between_consecutive_primes/_index|baker_2001_difference_between_consecutive_primes]]
- [[../library/primes/baker_2001_difference_between_consecutive_primes/theorem_1|baker_2001_difference_between_consecutive_primes / theorem_1]]
- [[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/_index|carneiro_et_al_2017_fourier_optimization_prime_gaps]]
- [[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|carneiro_et_al_2017_fourier_optimization_prime_gaps / theorem_5]]

<!-- END problem library links -->
