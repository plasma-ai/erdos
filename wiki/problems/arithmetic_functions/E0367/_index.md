---
name: problems/arithmetic_functions/E0367
title: Problem 367
desc: |
  For each fixed $k$ the product of the powerful parts of $k$ consecutive
  integers starting at $n$ is at most $n^{2+o(1)}$. The bound $O_k(n^2)$
  holds exactly for $k=1,2$.
tags:
- Number theory
- Powerful numbers
status: solved
claim: answered
erdosproblems_label: open
parts: [weak_bound, strong_bound]
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:14:29Z
---

# Problem 367

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0367/claims/_index|claims/]]: The 9 claim pages of Problem 367, one per claimant's result. The problem's
standing derives from them.

[[problems/arithmetic_functions/E0367/evidence/_index|evidence/]]: Evidence for Problem 367. The counterexamples concern the stronger bound for
each fixed number of factors at least three.

***

**Statement.** Let $B_2(n)$ be the $2$-full part of $n$ (that is, $B_2(n)=n/n'$
where $n'$ is the product of all primes that divide $n$ exactly once). Is it
true that, for every fixed $k\geq 1$,

$$
\prod_{n\leq m<n+k}B_2(m) \ll n^{2+o(1)}?
$$

Or perhaps even $\ll_k n^2$?

**Status.** Yes to the first question. Max Guillabert proved the
$n^{2+o(1)}$ bound for every fixed $k$ using OpenAI's abc theorem.
The quadratic bound holds for $k\le2$ and fails for every $k\ge3$.
Wouter van Doorn's construction, completed by Terence Tao with assistance
from Gemini Deepthink, gives a product $\gg n^2\log n$ infinitely often
already for three consecutive integers.

**Source.** [erdosproblems.com/367](https://www.erdosproblems.com/367), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #367,
https://www.erdosproblems.com/367.

**Formalization.** The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/367.lean)
calls the two statements `erdos_367.parts.i` and `erdos_367.parts.ii`.
The Lean developments below address the first with a vanishing exponent
and the second by the failure of the bound for triples.

## Current assessment

Write $D_k(n)=\prod_{n\le m<n+k}B_2(m)$ and $Q=n(n+1)\cdots(n+k-1)$.
The first question asks whether $D_k(n)\ll_{k,\varepsilon}n^{2+\varepsilon}$
for every $\varepsilon>0$. Equivalently, for each fixed $k$ there should
be a single $e(n)\to0$ with $D_k(n)\le n^{2+e(n)}$ eventually. Indeed one
can take $e(n)=\max(0,\log D_k(n)/\log n-2)$ for $n>1$.

In his proof of 12 December 2026,
[[problems/arithmetic_functions/E0367/claims/2026_12_12_guillabert|Guillabert]]
uses the argument of de Weger and van de Woestijne. His
[[../library/arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_i|Lean proof]]
includes the extra factor $n+k$ in the product $R=Q\cdot(n+k)$ and gives
$\operatorname{rad}(R)\gg_{k,\eta}n^{k-\eta}$ for every $\eta>0$.
Since $D_k(n)$ divides $B_2(R)$ and $B_2(R)\le(R/\operatorname{rad}(R))^2$,
taking $\eta=\varepsilon/4$ gives $D_k(n)<n^{2+\varepsilon}$ eventually
for every $\varepsilon>0$.

For the second question $D_k(n)\le n(n+1)\le2n^2$ for $1\le k\le2$.
For $k\ge3$ one has $D_k(n)\ge D_3(n)$.
[[problems/arithmetic_functions/E0367/claims/2025_11_20_van_doorn|Van Doorn and Tao]]
show that $D_3(n)\gg n^2\log n$ infinitely often. Let
$x_j+y_j\sqrt8=(3+\sqrt8)^j$ and $n_j=8y_j^2$ for $j\ge1$. Both $n_j$ and
$n_j+1=x_j^2$ are powerful. Tao, with Gemini Deepthink, supplied the
congruence $5^t\mid n_{j_t}+2$ at $j_t=(3\cdot5^{t-1}-1)/2$ that
van Doorn assumed. For $t\ge2$ this gives
$D_3(n_{j_t})\ge n_{j_t}(n_{j_t}+1)5^t$. Since
$\log n_{j_t}<2j_t\log(3+\sqrt8)$, the ratio to $n_{j_t}^2$ is unbounded.
The logarithmic gain is compatible with the first bound.

## Known Results

**Other arguments for the upper bound.**
[[problems/arithmetic_functions/E0367/claims/2026_06_10_hughes_conditional|Scott Hughes]]
claims the first estimate under the Granville–Langevin lower bound
$\operatorname{rad}(Q)\gg_{k,\eta}n^{k-1-\eta}$ for every $\eta>0$.
Several authors also claim unconditional proofs.

- On 12 December 2026, before Guillabert's posting,
  [[problems/arithmetic_functions/E0367/claims/2026_12_12_liu|Peilin Liu]] and
  [[problems/arithmetic_functions/E0367/claims/2026_12_12_prizmic|Mark Vladimir Prizmic]]
  each claimed the first bound. They use $D_k(n)\le B_2(Q)$, connecting
  it to [[problems/diophantine_problems/E0935/_index|Problem 935]].
  Prizmic uses OpenAI's abc theorem. Liu uses a bound for
  linear forms from OpenAI's Vojta development.
- In the edition of 16 December,
  [[problems/arithmetic_functions/E0367/claims/2026_12_16_alpoge_claude_sutherland|Andrew Sutherland]]
  identifies an estimate for $D_k(n+1)$ in the work of Levent Alpöge,
  an anonymous collaborator and Claude. It has exponent $2+1/(j+1)$
  for each integer $j\ge0$ and a constant depending on $k,j$.
- Two registrations of 19 December give further arguments.
  [[problems/arithmetic_functions/E0367/claims/2026_12_13_hoystad|Sigurd Høystad]]
  claims Hughes's radical estimate with an explicit constant via an
  effective Granville inequality.
  [[problems/arithmetic_functions/E0367/claims/2026_12_12_kearney|Steven Kearney]]
  uses OpenAI's abc theorem through Problem 935 to bound
  $D_k(n)^r\le n^{2r+1}$ eventually for each positive integer $r$.

Kearney's [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_4|Theorem 4]]
of 12 December 2026 claims both answers. For the second it uses
Veljjanoski's variant of the Pell construction. Kearney's Lean
submission for this problem concerns only the first bound.

**Lower bounds for triples.**
[[problems/arithmetic_functions/E0367/claims/2026_06_10_hughes|Hughes]]
claims an unbounded ratio $D_3(n)/(n^2\log n)$ by imposing the Pell
congruences at several primes $p\equiv5\pmod8$ at once. His key lemma
carries the assertion, since the headline inequality is vacuous at $n=1$.
Yi Yu's [abstract of 1 December 2026](https://doi.org/10.5281/zenodo.24721146)
claims $D_3(n)\gg n^2(\log n)^2$ infinitely often. The
[3 December abstract](https://doi.org/10.5281/zenodo.24765776)
claims a further factor of $\log^*n$
([second posting](https://doi.org/10.5281/zenodo.24765784)).
[[../library/number_theory/liu_2026_number_theory_notes/erdos_367|Liu's note]]
also claims the squared logarithm by selecting Pell indices $t$ for which
$t^2\mid x_t$.

**Higher full parts.** Let $B_r(m)$ retain the whole power of each prime
whose exponent in $m$ is at least $r$. The erdosproblems.com commentary
asks whether $\prod_{n\le m<n+k}B_r(m)/n^{1+\varepsilon}$ has infinite
limit superior.
Taken for every $\varepsilon>0$ this is false since $B_r(m)\mid m$ bounds
the product by $O_k(n^k)$. The intended question asks for some
$\varepsilon=\varepsilon(r,k)>0$. For $r\ge3$ and $k\ge2$, Guillabert
and Liu cite
[Shuichi Kusaba's formalization](https://github.com/kusasyu36/erdos367-higher-full-parts).
Guillabert takes $n=(2^j+1)^r-1$ and Liu's Lean proof takes
$n=(t^r+1)^r-1$. Both claim the result with $\varepsilon=1/(2r)$.

Hughes claims the result for $r,k\ge2$ and $0<\varepsilon<(r+1)/r^2$.
His Lean theorem `erdos367_iv` covers odd $r$ only, taking
$n=(q^r-1)^r$. The even case rests on a paper cited in his README.
He also claims $40/27\le E_3\le3/2$ for
$E_3=\limsup\log(B_3(n)B_3(n+1))/\log n$, the upper bound under abc.
His formalization of the lower bound assumes a supply of primes.

Manan Gupta's
[registry abstract of 9 December](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000004&version=1)
claims that for $k\ge2$ and every $\eta>0$ the product is at least
$n^{\theta-\eta}$ infinitely often, with $\theta=r/(r-1)$ for even
$r\ge2$ and for $r=3,5$. For odd $r\ge7$ it gives
$\theta=1+(r^2+1)/(r(r^2-r+1))$. The abstract includes $r=5$ in this
last formula too, giving a weaker bound there. His
[12 December entry](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000010&version=1)
claims under abc that the ratio tends to zero for $k=2$, $r\ge2$ and
$\varepsilon>1/(r-1)$. Liu's note claims an upper exponent
$r/(r-1)+o(1)$ for all fixed $k\ge1$ and $r\ge2$ using Theorem B of
OpenAI's abc preprint.

The accounts of Yu's and Gupta's results rest on the Zenodo and
registry records read on 20 December 2026.

## Prime-factor and interval interface

For a prime power $p^e$, its contribution to $B_2$ is one when $e=1$, and
$p^e\le p^{2(e-1)}$ when $e\ge2$. Consequently, writing
$Q=\prod_{i=0}^{k-1}(n+i)$,

$$
\prod_{i=0}^{k-1}B_2(n+i)
 \le\left(\frac{Q}{\prod_{i=0}^{k-1}\operatorname{rad}(n+i)}\right)^2
 \le\left(\frac{Q}{\operatorname{rad}(Q)}\right)^2.
$$

Each prime appears at least once in the product of the individual radicals,
even if it divides several terms. Since $Q\le(kn)^k$ for $k,n\ge1$, the
[[../library/arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/radical_consecutive_product_lower|radical estimate claimed by Høystad]],
$\operatorname{rad}(Q)\ge e^{-A(k,\eta)}n^{k-1-\eta}$, would give

$$
D_k(n)\le k^{2k} e^{2A(k,\eta)}n^{2+2\eta}.
$$

For each fixed $\eta>0$ this gives the required exponent up to $2\eta$.
It gives no uniform constant as $\eta$ tends to zero.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/guillabert_2026_erdos_problem_367/_index|guillabert_2026_erdos_problem_367]]
- [[../library/arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_i|guillabert_2026_erdos_problem_367 / erdos_367_parts_i]]
- [[../library/arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_ii|guillabert_2026_erdos_problem_367 / erdos_367_parts_ii]]
- [[../library/arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/_index|hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products]]
- [[../library/arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/erdos_367_parts_i|hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products / erdos_367_parts_i]]
- [[../library/arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/powerful_part_product_effective_upper|hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products / powerful_part_product_effective_upper]]
- [[../library/arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/radical_consecutive_product_lower|hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products / radical_consecutive_product_lower]]
- [[../library/arithmetic_functions/kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers/_index|kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers]]
- [[../library/arithmetic_functions/kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers/erdos_367_parts_i|kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers / erdos_367_parts_i]]
- [[../library/diophantine_problems/hoystad_2026_effective_granville_ridout_roth_inequalities/_index|hoystad_2026_effective_granville_ridout_roth_inequalities]]
- [[../library/diophantine_problems/hoystad_2026_effective_granville_ridout_roth_inequalities/effective_granville_additive|hoystad_2026_effective_granville_ridout_roth_inequalities / effective_granville_additive]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/_index|feng_2026_semi_autonomous_mathematics_discovery_gemini_case]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/solution_p22|feng_2026_semi_autonomous_mathematics_discovery_gemini_case / solution_p22]]
- [[../library/distance_problems/feng_2026_semi_autonomous_mathematics_discovery_gemini_case/source_digest|feng_2026_semi_autonomous_mathematics_discovery_gemini_case / source_digest]]
- [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/_index|kearney_2026_radicals_gaps_and_consecutive_products]]
- [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_4|kearney_2026_radicals_gaps_and_consecutive_products / theorem_4]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|prizmic_2026_erdos_problem_373_abc_consequences_lean]]
- [[../library/factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_367|prizmic_2026_erdos_problem_373_abc_consequences_lean / erdos_367]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_367|liu_2026_number_theory_notes / erdos_367]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_367_lean|liu_2026_number_theory_notes / erdos_367_lean]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_367_parts_ii|liu_2026_number_theory_notes / erdos_367_parts_ii]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|sutherland_2026_verification_alpoge_anonymous_claude]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_367|sutherland_2026_verification_alpoge_anonymous_claude / erdos_367]]

<!-- END problem library links -->
