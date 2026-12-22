---
name: problems/polynomials/E1133
title: Problem 1133
desc: |
  Asks whether each $C>0$ has an $\epsilon>0$ such that, for large $n$ and any
  $x_1,\ldots,x_n\in[-1,1]$, some $y_i\in[-1,1]$ give
  $\max_{[-1,1]}\lvert P\rvert>C$ whenever $\deg P<(1+\epsilon)n$ and
  $P(x_i)=y_i$ for at least $(1-\epsilon)n$ values of $i$.
tags:
- Analysis
- Polynomials
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:57:02Z
---

# Problem 1133

[[problems/polynomials/_index|..]]

[[problems/polynomials/E1133/claims/_index|claims/]]: The 2 claim pages of Problem 1133, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $C>0$. There exists $\epsilon>0$ such that if $n$ is
sufficiently large the following holds.

For any $x_1,\ldots,x_n\in [-1,1]$ there exist $y_1,\ldots,y_n\in [-1,1]$ such
that, if $P$ is a polynomial of degree $m<(1+\epsilon)n$ with $P(x_i)=y_i$ for
at least $(1-\epsilon)n$ many $1\leq i\leq n$, then

$$
\max_{x\in [-1,1]}\lvert P(x)\rvert >C.
$$

**Status.** Yes. The
[[problems/polynomials/E1133/claims/2026_04_29_chojecki|unsigned draft posted by Przemek Chojecki]]
gives the qualitative result for real or complex polynomials, even with
repeated nodes. [[problems/polynomials/E1133/claims/2026_09_13_yang|Yang]]
claims an exponential bound on $\epsilon$ for sign data with any
pointwise error tolerance $0\le\rho<1$.

**Source.** [erdosproblems.com/1133](https://www.erdosproblems.com/1133),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1133,
https://www.erdosproblems.com/1133.

**References.**

- [Er67] Erdős, P., Problems and results on the convergence and divergence
  properties of the Lagrange interpolation polynomials and some extremal
  problems. Mathematica (Cluj) 10 (33) (1968), 65-73.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/3c015386985e74819d9e30929dda3ed181f2d08e/FormalConjectures/ErdosProblems/1133.lean)
cites Yang's Theorem 2.1 at $\rho=0$. Both
[[../library/polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction/erdos_1133|peilinliu66-dev]]
and
[[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1133|Skyler Niedzielski]]
claim Lean proofs of that statement in separate repositories.

## Current assessment

**The question (erdosproblems.com formulation, page last edited 31 December
2025).** For every $C>0$ there is $\epsilon>0$ such that, for all large $n$ and
every $n$ nodes in $[-1,1]$, some labels in $[-1,1]$ force every polynomial of
degree below $(1+\epsilon)n$ that matches at least $(1-\epsilon)n$ of them to
exceed $C$ in absolute value somewhere on $[-1,1]$. The statement fixes
no dependence of $\epsilon$ on $C$.

**Qualitative result.** This is
[[../library/polynomials/anon_2026_bernstein_density_proof_erdos_s_robust/theorem_1_1|Theorem 1.1]]
of the unsigned draft posted by Przemek Chojecki on 29 April 2026.
He credits GPT-5.5 Pro with the argument. In Plasma AI's
[[problems/polynomials/E1133/claims/2026_04_29_chojecki|reconstruction]],
if some list of $L$ real points in $[0,\pi(L+1)]$ admitted all labels
in $[-1,1]$ with a common norm bound in the Bernstein space $B_1$ for
each $L$, a limit of translated lists would interpolate all bounded data
at upper uniform density at least $1/\pi$. Beurling's theorem requires
strictly smaller density. This gives a
[[../library/polynomials/anon_2026_bernstein_density_proof_erdos_s_robust/proposition_3_1|finite obstruction]].
After the substitution $x=\cos\theta$ and rescaling, more than $\epsilon n$
disjoint blocks of indices have short enough angular span to apply it.
A polynomial of degree below $(1+\epsilon)n$ bounded by $C$ on $[-1,1]$
must miss a label in each such block.

The erdosproblems.com commentary credits Erdős with a weaker statement
([Er67], Theorem 4, p. 72). For every $C>0$ there is $\epsilon>0$ such
that for large $n$ and any $m=\lfloor(1+\epsilon)n\rfloor$ nodes in
$[-1,1]$, some polynomial of degree $n$ is bounded by $1$ at the nodes
and exceeds $C$ in modulus somewhere on the interval. Erdős says he had
stated this without proof and could not prove the robust assertion even
for $m=n$.

**Quantitative claim.**
[[problems/polynomials/E1133/claims/2026_09_13_yang|Yang]]
submitted a manuscript to the proof-claims tab on 13 September 2026,
disclosing use of GPT-6, and posted it the same day as arXiv:2609.14769.
Yang claims the obstruction for sign data at any pointwise tolerance
$0\le\rho<1$, with $\epsilon$ of optimal exponential order in $C/(1-\rho)$.
For full Chebyshev–Lobatto grids Yang claims the sharp coefficient $\pi/2$.
The corresponding coefficient for arbitrary nodes is left open. Yang
credits the earlier note for the angular reduction and grouping and uses
a quantitative estimate of Olevskii and Ulanovskii.

**Lean proofs.** The September development by peilinliu66-dev follows the
two manuscripts in passing from a finite obstruction to groups of points in
angular coordinates. Niedzielski's December proof uses a spectral argument
for a Chebyshev evaluation matrix. Both state the qualitative conclusion for
real polynomials, with repeated nodes allowed. This suffices for complex
polynomials as well. Taking the real part preserves every exact match to a
real label and cannot increase the degree or the norm. Neither statement
asserts Yang's quantitative results.

**Search scope.** The erdosproblems.com problem page, its thread (three posts by
2026-10-07, of 29 April and 13 September 2026), and its proof-claims tab with
Yang's claim; the community database at teorth/erdosproblems; the
formal-conjectures file at the pinned commit; the note at ulam.ai through
its card and Yang's manuscript at its pinned commit. On 20 December 2026
the two Lean statements and selected proof steps, Justin Sun Prize
submission 4589 and the Palomar record for Niedzielski's development were
also read. Neither Lean proof was built or replayed here. The written
proof of the qualitative result gives no estimate of $\epsilon(C)$.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/_index|niedzielski_2026_formal_conjectures_proofs]]
- [[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_1133|niedzielski_2026_formal_conjectures_proofs / erdos_1133]]
- [[../library/polynomials/anon_2026_bernstein_density_proof_erdos_s_robust/_index|anon_2026_bernstein_density_proof_erdos_s_robust]]
- [[../library/polynomials/anon_2026_bernstein_density_proof_erdos_s_robust/lemma_3_2|anon_2026_bernstein_density_proof_erdos_s_robust / lemma_3_2]]
- [[../library/polynomials/anon_2026_bernstein_density_proof_erdos_s_robust/lemma_4_1|anon_2026_bernstein_density_proof_erdos_s_robust / lemma_4_1]]
- [[../library/polynomials/anon_2026_bernstein_density_proof_erdos_s_robust/proposition_3_1|anon_2026_bernstein_density_proof_erdos_s_robust / proposition_3_1]]
- [[../library/polynomials/anon_2026_bernstein_density_proof_erdos_s_robust/theorem_1_1|anon_2026_bernstein_density_proof_erdos_s_robust / theorem_1_1]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/_index|erdos_1967_problems_results_convergence_divergence_properties_lagrange]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/conjecture_p72|erdos_1967_problems_results_convergence_divergence_properties_lagrange / conjecture_p72]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/theorem_3|erdos_1967_problems_results_convergence_divergence_properties_lagrange / theorem_3]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/theorem_4|erdos_1967_problems_results_convergence_divergence_properties_lagrange / theorem_4]]
- [[../library/polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction/_index|peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction]]
- [[../library/polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction/erdos_1133|peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction / erdos_1133]]

<!-- END problem library links -->
