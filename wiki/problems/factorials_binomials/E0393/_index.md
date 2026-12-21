---
name: problems/factorials_binomials/E0393
title: Problem 393
desc: |
  Asks how $f(n)$ behaves, where $f(n)$ is the least $m\ge1$ such that
  $n!=a_1\cdots a_t$ with $a_1<\cdots<a_t=a_1+m$.
tags:
- Number theory
- Factorials
status: solved
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T03:10:22Z
---

# Problem 393

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0393/claims/_index|claims/]]: The 8 claim pages of Problem 393, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(n)$ denote the minimal $m\geq 1$ such that

$$
n! = a_1\cdots a_t
$$

with $a_1<\cdots <a_t=a_1+m$. What is the behaviour of $f(n)$?

**Status.** Solved. Plasma AI accepted Hartley's Lean proof that
$f(n)/n\to1$. The question is read here as asking for the leading
asymptotic of $f$; the Formal Conjectures statement file reads it as asking
whether $f(n)\to\infty$.
[[problems/factorials_binomials/E0393/claims/2026_12_12_kearney|Kearney]]
claims $f(n)\sim n$ in a paper released on 12 December 2026, using
OpenAI's abc theorem. His second paper, also posted on 12 December,
gives the stronger bound
$n-f(n)\le(1+o(1))\log_2 n$. The Lean submission covers divergence
and finiteness at width one. Both papers remain unrefereed.
[[problems/factorials_binomials/E0393/claims/2026_12_18_hartley|Hartley's preprint]]
of 18 December 2026 claims, with no unproved hypothesis, that $f(n)\sim n$
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|its Theorem I]]),
that $f(n)=1$ only for $n=2,3$, and that the gap $n-f(n)$ is unbounded and at
most $2\log_2n+\log_2\log_2n+1$ for large $n$
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|its Theorem J]]).
Under the abc conjecture,
[[problems/factorials_binomials/E0393/claims/2026_05_03_turturean|Turturean's write-up]]
of 3 May 2026 claims $f(n)=n-O(\log n)$. Hartley's preprint is unrefereed and
rests on a height inequality of the Lean development OpenAI published with its
manuscript on Beal's conjecture. The sharper printed bound on the gap
remains unverified here. Two other claims of December 2026 concern
divergence alone.
[[problems/factorials_binomials/E0393/claims/2026_12_12_prizmic|Prizmic 2026]],
of 12 December 2026, claims a Lean proof of $f(n)\to\infty$, the Formal
Conjectures form of the question, from the Lean proof of the abc conjecture
in OpenAI's repository; the Palomar registry lists it as an entry checked by
two kernels, and that check was not replayed here.
[[problems/factorials_binomials/E0393/claims/2026_12_14_kosters|Kosters 2026]],
of 14 December 2026, has a Lean theorem that gives $f(n)\to\infty$ under an
explicit abc bound taken as a hypothesis, and a file that fills the hypothesis
from a declaration whose proof is a placeholder, so it is not a completed
derivation from OpenAI's proof. Neither gives a rate, so neither settles the
question as read here. Bloom's catalog labeled the problem OPEN when read on
2026-10-07. Its page, last edited 15 December 2026 and read again on
2026-12-18, credits Berend and Osgood, and Bui, Pratt and Zaharescu, with
density and counting bounds for the $n$ with $f(n)=m$, credits Luca with
$f(n)\to\infty$ under the abc conjecture, and says that the resolution of
that conjecture makes Luca's result unconditional; it names no claimant and
lists no proof claim. The accepted partial claims
[[problems/factorials_binomials/E0393/claims/1992_10_01_berend_osgood|Berend and Osgood 1992]]
and
[[problems/factorials_binomials/E0393/claims/2022_04_18_bui_pratt_zaharescu|Bui, Pratt and Zaharescu 2023]]
are refereed bounds on how often $f(n)$ takes a given value. The accepted
conditional claim
[[problems/factorials_binomials/E0393/claims/2002_01_01_luca|Luca 2002]] and the
pending conditional claim
[[problems/factorials_binomials/E0393/claims/2026_05_03_turturean|Turturean 2026]]
are stated under the abc conjecture and derive nothing.

**Source.** [erdosproblems.com/393](https://www.erdosproblems.com/393), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #393,
https://www.erdosproblems.com/393.

**References.**

- [BPZ23] Bui, Hung M. and Pratt, Kyle and Zaharescu, Alexandru, Power savings
  for counting solutions to polynomial-factorial equations. Adv. Math. 422
  (2023), Paper No. 109021, 32.
- [BeOs92] Berend, Daniel and Osgood, Charles F., On the equation $P(x)=n!$ and
  a question of Erdős. J. Number Theory (1992), 189-193.
- [Lu02] Luca, Florian, The Diophantine equation $P(x)=n!$ and a result of M.
  Overholt. Glas. Mat. Ser. III (2002), 269-273.

**Formalization.** The repository of
[[problems/factorials_binomials/E0393/claims/2026_12_18_hartley|Hartley's preprint]]
carries a Lean tree that states several of its results on $f$. All 18
theorems passed the
[[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt_2|offline replay]]
of 21 December 2026. On 20 December a graded review of ten statements
found eight faithful and two weaker than the printed results. Its verdict was
refuted-as-stated
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/grade|grade]]).
A second independent review, on the pages as that grade corrected them and
with the two statements put forward in their weaker forms, found all ten
faithful and the limit $f(n)/n\to1$ to answer the question as read here,
with the verdict refutation-failed
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/grade|grade]]).
The accepted bound on the gap is $n-f(n)\le(2+\delta)\log_2 n$
eventually for each $\delta>0$. The exact secondary terms in the paper
are outside the scope of the Lean proof.
The Palomar registry lists
[[problems/factorials_binomials/E0393/claims/2026_12_12_prizmic|Prizmic's]]
and [[problems/factorials_binomials/E0393/claims/2026_12_12_kearney|Kearney's]]
Lean proofs of $f(n)\to\infty$ as checked by two kernels. Neither check
was replayed here. The
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/393.lean)
statement file, read on 2026-12-18, formalizes the question as whether
$f(n)\to\infty$ and states as a variant the question whether $f(n)=1$
infinitely often, each with a placeholder for its proof.

## Current assessment

The dated erdosproblems.com formulation above asks for the behavior of $f(n)$,
the least spread $m\ge1$ between the smallest and the largest factor when $n!$
is written as a product of distinct increasing integers $a_1<\cdots<a_t=a_1+m$.
The factors are taken to be positive, and no such product exists for $n=1$.
Erdős and Graham asked in particular whether $f(n)=1$ infinitely often, that is,
whether a factorial is the product of two consecutive integers infinitely often.
The factorization $n!=2\cdot3\cdots n$ gives
$f(n)\le n-2$ for $n>2$.

The question specifies no remainder, exact formula or further extremum. A
leading equivalent for $f$ is taken here as an answer to it. An equivalent
$f(n)\sim n$ implies $f(n)\to\infty$, the Formal Conjectures reading, and a
list of the $n$ with $f(n)=1$ answers the question of Erdős and Graham. The
exact levels beyond the first, the order of the largest gaps $n-f(n)$ and
whether the gap returns to $2$ infinitely often are further questions.

The results for a fixed spread pass through one reduction. If $f(n)=m$, the
factors form a set $S\subseteq\{0,\ldots,m\}$ of offsets from $a=a_1\ge1$
containing $0$ and $m$, and $n!=P_S(a)$ with $P_S(X)=\prod_{s\in S}(X+s)$, an
integer polynomial of degree $|S|\ge2$; for fixed $m$ there are finitely many
such $S$. So a theorem about the equation $P(x)=n!$ for a fixed polynomial of
degree at least $2$ bounds $F_m(N)$, the number of $n\le N$ with $f(n)=m$.
[[problems/factorials_binomials/E0393/claims/1992_10_01_berend_osgood|Berend and Osgood 1992]]
prove that the solvable $n$ have density zero for every such $P$ [BeOs92], so
$F_m(N)=o(N)$ for each fixed $m$;
[[problems/factorials_binomials/E0393/claims/2022_04_18_bui_pratt_zaharescu|Bui, Pratt and Zaharescu 2023]]
prove the power saving $F_m(N)\ll_m N^{33/34}$ [BPZ23]. Both are refereed and
enter as accepted partial claims; they bound how often $f(n)$ is small without
deciding whether $f(n)\to\infty$.

Under the abc conjecture more is known.
[[problems/factorials_binomials/E0393/claims/2002_01_01_luca|Luca 2002]] proves
that abc implies finitely many solutions of $P(x)=n!$ for every integer $P$ of
degree at least $2$ [Lu02], so through the reduction $f(n)\to\infty$ and
$f(n)=1$ only finitely often; the page is refereed and accepted as a conditional
claim, which derives nothing for the standing. Two thread sketches of 2025-09-16
and 2025-09-17 by Terence Tao outline an abc-conditional proof that
$f(n)=n-O(\log n)$: a spread below $n-C\log n$ forces, through the power of $2$
in $n!$ and Stirling's formula, only $O(\log n)$ factors, all of size at least
$n^{10}$, and then two nearby factors with radicals too small for abc.
[[problems/factorials_binomials/E0393/claims/2026_05_03_turturean|Turturean 2026]]
is a write-up of that argument, produced by an audit-and-revise scaffold
querying ChatGPT-5.5-Pro, claiming $n-O(\log n)\le f(n)\le n-2$ for all large
$n$ under abc; it is a pending conditional claim with no reviewer's acceptance.

In December 2026 OpenAI's public repository gained Lean developments that
bear on the hypothesis: a merge dated 12 December 2026 adds a Lean proof of
the abc conjecture, and one dated 15 December 2026 (UTC) a Lean proof of
Beal's conjecture that contains a height inequality for a single algebraic
point
([[../library/diophantine_problems/openai_2026_abc_conjecture_lean/_index|abc card]],
[[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|Beal card]]).
Neither is refereed. Three Lean projects claim $f(n)\to\infty$ via abc.
[[problems/factorials_binomials/E0393/claims/2026_12_12_kearney|Kearney]]
applies abc directly to the extreme factors
([[../library/factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_1|Theorem 1]]).
Palomar registered `PALOMAR-2026-12-19-000260` on 19 December and reports
verification on 14 December. In the accompanying paper,
[[../library/factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_3|Theorem 3]]
gives $n-f(n)=O_\varepsilon(n^{1/2+\varepsilon})$ for each $\varepsilon>0$.
Kearney's [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_8|Theorem 8]]
in the 14 December revision gives the sharper bound $(1+o(1))\log_2 n$
by counting the integers omitted from a shortest interval. Neither rate
is a Lean target.
[[problems/factorials_binomials/E0393/claims/2026_12_12_prizmic|Prizmic's]],
in a commit dated 12 December 2026, applies D. Veljjanoski's Lean proof of
Luca's implication, registered in the Palomar registry on 2 November 2026, to
OpenAI's theorem, with OpenAI's files in its tree
([[../library/factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/_index|card]]);
the Palomar registry lists its theorem `Erdos393.erdos_393` as entry
`PALOMAR-2026-12-15-000042`, registered on 15 December 2026 and read on
2026-12-19, and records it as checked by two kernels.
[[problems/factorials_binomials/E0393/claims/2026_12_14_kosters|Kosters's]],
in commits dated 14 December 2026 (UTC), has a theorem under an explicit abc
bound taken as a hypothesis and a separate file that fills the hypothesis
from OpenAI's statement-only challenge file, whose proof is a placeholder, so
that with the imports as written it does not rest on OpenAI's proof
([[../library/factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|card]]).
The registry lists no entry for Kosters's repository. All three were read as
text. None was built or replayed here.
[[problems/factorials_binomials/E0393/claims/2026_12_18_hartley|Hartley 2026]]
uses the height inequality. His results include the list of $n$ with
$f(n)\le5$, namely $2\le n\le8$
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d|its Theorems D and G]]);
$f(n)\ge(0.0892-o(1))\,n$ and $f(n)\sim n$
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|its Theorems H and I]]);
and, by a count of the powers of $2$ and Kummer's theorem,
$n-f(n)\le2\log_2n+\log_2\log_2n+1$ for large $n$
([[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|its Theorem J]]).
It also gives an elementary construction that makes $n-f(n)$ unbounded: for
$k\ge3$, $f(n)\le n-k$ whenever $k!$ divides $n+1$ with quotient $1$ or at
least $k+1$. The preprint is unrefereed and was developed with an AI system.
Its claim page records what a reading of it found: places where the printed
derivation does not deliver an explicit constant, threshold or clause as
stated. Its Lean tree states some of the results in weaker forms and others
not at all. The tree passed the replay on 21 December 2026. The graded
reviews of ten statements found two weaker than the paper's and all ten
faithful to the forms the pages give them. On 20 December 2026 Palomar
registered a later revision with the same statements. The preprint leaves
open the order of the largest gaps $n-f(n)$, which it conjectures to be
$O(\log n/\log\log n)$.

The status search covered the erdosproblems.com problem page and discussion
thread (accessed 2026-10-07; the problem page again on 2026-12-18), the
journal records of the three cited papers and
Luca's text, on 2026-12-18 arXiv, Zenodo and the public repositories named
above, and on 2026-12-19 the Palomar registry. Kearney's two papers,
Lean submission and registry entry were read on 2026-12-20. Only Hartley's
Lean tree was rebuilt and replayed here.

## Finite reductions and uniformity requirements

For each fixed integer $M\ge1$, a factorization of spread at most $M$ has the
form $n!=P_S(a)$, where $0\in S\subseteq\{0,\ldots,M\}$, $|S|\ge2$, and
$P_S(X)=\prod_{s\in S}(X+s)$. There are $2^M-1$ possibilities. Applying
[[../library/factorials_binomials/bui_2023_power_savings_counting_solutions_polynomial_factorial/_index|Bui–Pratt–Zaharescu's
Theorem 1.1]] to each and summing dyadic ranges gives

$$
\#\{n\le X:f(n)\le M\}\ll_M X^{33/34}.
$$

This proves divergence in density, not eventual divergence: the bound permits
infinitely many exceptions at each fixed $M$, and its polynomial-dependent
constants do not give uniform control when $M$ grows. Already $M=1$ asks about
$n!=a(a+1)$, equivalently $(2a+1)^2=4n!+1$. The source was inspected at
statement and proof-outline depth; the abc-conditional finiteness proof remains
uninspected. No unconditional finiteness conclusion is inferred.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/openai_2026_abc_conjecture_lean/_index|openai_2026_abc_conjecture_lean]]
- [[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|openai_2026_abc_conjecture_lean / abc]]
- [[../library/diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound|openai_2026_abc_conjecture_lean / explicit_abc_bound]]
- [[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|openai_2026_beals_conjecture_primes_order_three]]
- [[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/beal|openai_2026_beals_conjecture_primes_order_three / beal]]
- [[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|openai_2026_beals_conjecture_primes_order_three / cyclic_global]]
- [[../library/factorials_binomials/bui_2023_power_savings_counting_solutions_polynomial_factorial/_index|bui_2023_power_savings_counting_solutions_polynomial_factorial]]
- [[../library/factorials_binomials/bui_2023_power_savings_counting_solutions_polynomial_factorial/proposition_3_2|bui_2023_power_savings_counting_solutions_polynomial_factorial / proposition_3_2]]
- [[../library/factorials_binomials/bui_2023_power_savings_counting_solutions_polynomial_factorial/theorem_1_1|bui_2023_power_savings_counting_solutions_polynomial_factorial / theorem_1_1]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_a|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / theorem_a]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_d|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / theorem_d]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / theorem_f]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / theorem_i]]
- [[../library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_j|hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares / theorem_j]]
- [[../library/factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers]]
- [[../library/factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/proposition_4_2|hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers / proposition_4_2]]
- [[../library/factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/_index|kearney_2026_how_close_can_the_factors_of_a_factorial_be]]
- [[../library/factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_1|kearney_2026_how_close_can_the_factors_of_a_factorial_be / theorem_1]]
- [[../library/factorials_binomials/kearney_2026_how_close_can_the_factors_of_a_factorial_be/theorem_3|kearney_2026_how_close_can_the_factors_of_a_factorial_be / theorem_3]]
- [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/_index|kearney_2026_radicals_gaps_and_consecutive_products]]
- [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_8|kearney_2026_radicals_gaps_and_consecutive_products / theorem_8]]
- [[../library/factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|kosters_2026_formal_conjectures_proofs]]
- [[../library/factorials_binomials/kosters_2026_formal_conjectures_proofs/erdos_393|kosters_2026_formal_conjectures_proofs / erdos_393]]
- [[../library/factorials_binomials/kosters_2026_formal_conjectures_proofs/verified_erdos_393|kosters_2026_formal_conjectures_proofs / verified_erdos_393]]
- [[../library/factorials_binomials/luca_2002_diophantine_equation_result_m/_index|luca_2002_diophantine_equation_result_m]]
- [[../library/factorials_binomials/luca_2002_diophantine_equation_result_m/proposition_1|luca_2002_diophantine_equation_result_m / proposition_1]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/_index|prizmic_2026_erdos_problem_393_unconditionally_lean_4]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/erdos_393|prizmic_2026_erdos_problem_393_unconditionally_lean_4 / erdos_393]]

<!-- END problem library links -->
