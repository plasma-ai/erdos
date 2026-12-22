---
name: problems/diophantine_problems/E0935
title: Problem 935
desc: |
  For fixed $\ell\ge1$ the powerful part of $n(n+1)\cdots(n+\ell)$ is
  eventually below $n^{2+\epsilon}$ for each $\epsilon>0$. For fixed
  $\ell\ge2$ its ratio to $n^2$ has infinite limsup and its ratio to
  $n^{\ell+1}$ tends to zero.
tags:
- Number theory
- Powerful numbers
parts:
- upper_bound
- limsup
- limit
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:46:57Z
---

# Problem 935

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0935/claims/_index|claims/]]: The 7 claim pages of Problem 935, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** For any integer $n=\prod p^{k_p}$ let $Q_2(n)$ be the powerful
part of $n$, so that

$$
Q_2(n) = \prod_{\substack{p\\ k_p\geq 2}}p^{k_p}.
$$

Is it true that, for every $\epsilon>0$ and $\ell\geq 1$, if $n$ is sufficiently
large then

$$
Q_2(n(n+1)\cdots(n+\ell))<n^{2+\epsilon}?
$$

If $\ell\geq 2$ then is

$$
\limsup_{n\to \infty}\frac{Q_2(n(n+1)\cdots(n+\ell))}{n^2}
$$

infinite?

If $\ell\geq 2$ then is

$$
\lim_{n\to \infty}\frac{Q_2(n(n+1)\cdots(n+\ell))}{n^{\ell+1}}=0?
$$

**Status.** Yes to all three questions for each fixed $\ell$ in the
stated range.
[[problems/diophantine_problems/E0935/claims/2026_12_12_kearney|Steven Kearney]]
proved the upper bound and the zero limit using OpenAI's Lean proof of
abc. For the infinite limsup he adapted Daniel Veljjanoski's Pell
construction. Wouter van Doorn and Terence Tao gave an earlier Pell
argument.

**Source.** [erdosproblems.com/935](https://www.erdosproblems.com/935), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #935,
https://www.erdosproblems.com/935.

**References.**

- [Er76d] Erdős, P., Problems and results on number theoretic properties of
  consecutive integers and related questions. Proceedings of the Fifth Manitoba
  Conference on Numerical Mathematics (Univ. Manitoba, Winnipeg, Man., 1975)
  (1976), 25-44.
- [Fe26] T. Feng et al, Semi-Autonomous Mathematics Discovery with Gemini: A
  Case Study on the Erdős Problems. arXiv:2601.22401 (2026).

**Formalization.** Kearney's `palomar935` proves the
[[../library/diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_i|upper bound]],
the
[[../library/diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_ii|infinite limsup]]
and the
[[../library/diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_iii|zero limit]]
in Lean.
[[problems/diophantine_problems/E0935/claims/2026_12_12_liu|Peilin Liu]]
also claims all three parts in a separate development.

## Current assessment

Put $M=n(n+1)\cdots(n+\ell)$. For each fixed $\ell\ge2$, every power
$n^{2+\epsilon}$ with $\epsilon>0$ eventually bounds $Q_2(M)$, while
every constant multiple of $n^2$ fails to do so. The zero limit follows
already from the first bound with $\epsilon=1/2$, since then
$Q_2(M)/n^{\ell+1}$ is eventually below $n^{-1/2}$.

Kearney uses $Q_2(M)\operatorname{rad}(M)^2\le M^2$, where the radical
is the product of the distinct prime divisors. The inequality holds
prime by prime. An exponent $e=1$ contributes $2$ on each side, and
$e\ge2$ gives $e+2\le2e$. Applying
abc to polynomial values a fixed distance apart gives
$\operatorname{rad}(M)\gg_{\ell,\delta}n^{\ell-\delta}$ for each $\delta>0$.
Taking $2\delta<\epsilon$ gives the upper bound. A separate proof of the
zero limit applies abc to $1+n(n+2)=(n+1)^2$ and controls the primes
shared by these first three factors and the rest of the block.

The infinite limsup needs no abc estimate. Repeatedly cubing
$3+\sqrt8$ gives solutions of $x^2-8y^2=1$ with $x$ divisible by
arbitrarily high powers of three. For $n=x-1$, the product $n(n+2)=8y^2$
is powerful. Whenever $3^k\mid n+1$ with $k\ge2$, the powerful divisor
$3^k n(n+2)$ of $M$ exceeds $3^k n^2$. The exponent $k$ is unbounded.

## Known Results

Erdős [Er76d] wrote that a proof of the first assertion would be very
difficult. The remarks at erdosproblems.com, read on 4 September 2026,
credit a theorem of Mahler with a limsup of at least $1$ for every
$\ell\ge1$. They also ask the analogous questions with $Q_r$, retaining
the prime powers of exponent at least $r$.

On 20 November 2025 Wouter van Doorn posted a Pell construction and Terence
Tao supplied the divisibility argument on the thread for
[[problems/arithmetic_functions/E0367/claims/2025_11_20_van_doorn|Problem 367]].
They claim that the product of three powerful parts is at least
$c n^2\log n$ infinitely often for some $c>0$. This product divides
$Q_2(M)$ for $\ell\ge2$. A Lean formalization of the unbounded ratio,
produced with Aristotle, appeared on 22 November.
[[problems/diophantine_problems/E0935/claims/2026_01_29_feng|Feng and coauthors]]
report Aletheia's rediscovery of the Pell construction. With
$x^2-8y^2=1$ they take $n=8y^2$, so $n$ and $n+1$ are powerful, and
arrange for $n+2$ to have an arbitrarily large square divisor. Their
Remark 4.2 states without proof that abc implies the third assertion.
[[problems/diophantine_problems/E0935/claims/2026_11_01_veljjanoski|Daniel Veljjanoski]]
claims a Lean proof of the infinite limsup using $n=x-1$ and forcing
large powers of $3$ into $x$.

For the third question, a
[Left to Solve contribution](https://github.com/lefttosolve2/open-math-agents/blob/8afb54f7fbd1707e55a938c10322e1ec0c97665f/reductions/Erdos935.erdos_935.parts.iii.R1.H2.R1.H2.R1.lean)
dated 4 December 2026 applies abc to $1+n(n+2)=(n+1)^2$ for the
three-factor case of the limit. On 8 December Mark Vladimir Prizmic and
Max Guillabert each gave Lean deductions of (i) and (iii) assuming abc.

Four works dated 12 December 2026 address the upper bounds without an
abc hypothesis.

- [[problems/diophantine_problems/E0935/claims/2026_12_12_liu|Peilin Liu]]
  claims all three parts. His upper bound allows a fixed number of
  distinct shifts in $[0,H]$ with $\log(1+H)=o(\log n)$. His Lean proof
  uses OpenAI's bound for linear forms for a fixed consecutive block.
- [[problems/diophantine_problems/E0935/claims/2026_12_12_prizmic|Mark Vladimir Prizmic]]
  claims (i) and (iii) from OpenAI's Lean abc theorem. For (iii) he
  extends the three-factor case by adjoining one factor at a time.
- [[problems/diophantine_problems/E0935/claims/2026_12_12_kearney|Steven Kearney]]
  proves all three parts. He combines his polynomial argument for (i)
  with Veljjanoski's proof for (ii) and work from Left to Solve for (iii).
- [[problems/diophantine_problems/E0935/claims/2026_12_12_guillabert|Max Guillabert]]
  claims (i) and (iii) using OpenAI's Lean abc theorem. Like Prizmic he
  uses products over alternating shifts for the radical estimate.

In his edition dated 16 December 2026,
[[problems/diophantine_problems/E0935/claims/2026_12_16_alpoge_claude_sutherland|Andrew Sutherland]]
claims (i) from a bound in the Alpöge–Anonymous–Claude development for
the product of the individual powerful parts. For a fixed block the
powerful part of the product is at most a constant times that product of
parts, since only primes at most $\ell$ can divide two entries.

## Scoped deduction

The [[research/powerful_numbers_and_products/_index|Pell reconstruction]]
records the explicit exponent $k=(p(p+1)+2)/4$ for primes
$p\equiv5\pmod8$, checks the distinct unbounded input sequence and
preserves the middle-part-only scope. It also shows that the first upper
estimate implies the third conclusion for each $\ell\ge2$.
This author reconstruction changes no source claim's standing.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/guillabert_2026_crx_erdos_935/_index|guillabert_2026_crx_erdos_935]]
- [[../library/diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_i|guillabert_2026_crx_erdos_935 / erdos_935_parts_i]]
- [[../library/diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_iii|guillabert_2026_crx_erdos_935 / erdos_935_parts_iii]]
- [[../library/diophantine_problems/kearney_2026_open_math_agents/_index|kearney_2026_open_math_agents]]
- [[../library/diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_i|kearney_2026_open_math_agents / erdos_935_parts_i]]
- [[../library/diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_ii|kearney_2026_open_math_agents / erdos_935_parts_ii]]
- [[../library/diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_iii|kearney_2026_open_math_agents / erdos_935_parts_iii]]
- [[../library/diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers/_index|veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers]]
- [[../library/diophantine_problems/veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers/erdos_935_parts_ii|veljjanoski_2026_erdos_935_powerful_parts_products_consecutive_integers / erdos_935_parts_ii]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/_index|feng_2026_semi_autonomous_mathematics_discovery_gemini_case]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p22|feng_2026_semi_autonomous_mathematics_discovery_gemini_case / solution_p22]]
- [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/_index|kearney_2026_radicals_gaps_and_consecutive_products]]
- [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_4|kearney_2026_radicals_gaps_and_consecutive_products / theorem_4]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|prizmic_2026_erdos_problem_373_abc_consequences_lean]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_935|prizmic_2026_erdos_problem_373_abc_consequences_lean / erdos_935]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_935|liu_2026_number_theory_notes / erdos_935]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_935_parts_i|liu_2026_number_theory_notes / erdos_935_parts_i]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_935_parts_ii|liu_2026_number_theory_notes / erdos_935_parts_ii]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_935_parts_iii|liu_2026_number_theory_notes / erdos_935_parts_iii]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_935_theorem_2|liu_2026_number_theory_notes / erdos_935_theorem_2]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|sutherland_2026_verification_alpoge_anonymous_claude]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_935|sutherland_2026_verification_alpoge_anonymous_claude / erdos_935]]

<!-- END problem library links -->
