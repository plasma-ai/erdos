---
name: problems/polynomials/E1131
title: Problem 1131
desc: |
  Asks for the minimum over $x_1,\ldots,x_n\in[-1,1]$ of
  $I=\int_{-1}^1\sum_k\lvert l_k(x)\rvert^2\,dx$, where the $l_k$ are the
  Lagrange basis polynomials, and whether $\min I=2-(1+o(1))/n$.
tags:
- Analysis
- Polynomials
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 1131

[[problems/polynomials/_index|..]]

[[problems/polynomials/E1131/claims/_index|claims/]]: The 3 claim pages of Problem 1131, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** For $x_1,\ldots,x_n\in [-1,1]$ let

$$
l_k(x)=\frac{\prod_{i\neq k}(x-x_i)}{\prod_{i\neq k}(x_k-x_i)},
$$

which are such that $l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\neq k$.

What is the minimal value of

$$
I(x_1,\ldots,x_n)=\int_{-1}^1 \sum_k \lvert l_k(x)\rvert^2\mathrm{d}x?
$$

In particular, is it true that

$$
\min I =2-(1+o(1))\frac{1}{n}?
$$

**Status.** The exact minimum remains open in this record. The proposed
asymptotic is false.
[[problems/polynomials/E1131/claims/2026_04_26_price|Price]]
posted a disproof claim in April 2026. Two October manuscripts state the
sharp first-order asymptotic, and
[[problems/polynomials/E1131/claims/2026_12_01_plasma_ai|Plasma AI's Lean proof]]
establishes $n(2-\min I)\to\Gamma(1/4)^4/(16\pi^2)=1.0942\ldots$.
[[problems/polynomials/E1131/claims/2026_12_04_arun|Arun]]
claims a disproof using a specific family of nodes.

**Source.** [erdosproblems.com/1131](https://www.erdosproblems.com/1131),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1131,
https://www.erdosproblems.com/1131.

**References.**

- [ESVV94] Erdős, P. and Szabados, J. and Varma, A. K. and Vértesi, P., On an
  interpolation theoretical extremal problem. Studia Sci. Math. Hungar. (1994),
  55-60.
- [Fe32] Fejér, Leopold, Bestimmung derjenigen Abszissen eines Intervalles, für
  welche die Quadratsumme der Grundfunktionen der Lagrangeschen Interpolation im
  Intervalle ein Möglichst kleines Maximum Besitzt. Ann. Scuola Norm. Super.
  Pisa Cl. Sci. (2) 1(3) (1932), 263-276.
- [Sz66] Szabados, J., On a problem of P. Erdős. Acta Math. Acad. Sci. Hungar.
  (1966), 155-157.
- [BrTo97] Brutman, L. and Toledano, D., An extremal problem of Erdős in
  interpolation theory. Comput. Math. Appl. 34 (1997), no. 12, 37-47.

**Formalization.** Plasma AI's separate Lean development
([[../library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/_index|card]])
states five theorems from Mathlib alone and proves them: the limit
$n(2-\min I)\to\Gamma(1/4)^4/(16\pi^2)$, its matching upper and lower bounds,
that the limit is not $1$, and $I\ge2-807/n$ for every node set. A Lean file
of 23 July 2026 by another author, linked from the card, states that the scaled
defect does not tend to $1$; it was opened at its final statements and not
built. On 2026-10-07 the community database listed the problem as unformalized
and no formal-conjectures statement file existed for it; neither was read
again. Arun's Lean file covers arithmetic steps in his construction. It
does not formalize the asymptotic estimate.

## Current assessment

**The question (erdosproblems.com formulation, page last edited 2026-01-23).**
For $n$ nodes in $[-1,1]$ with Lagrange basis polynomials $l_k$, the least value
of $I=\int_{-1}^1\sum_k|l_k(x)|^2\,dx$, and whether $\min I=2-(1+o(1))/n$.
Bloom's catalog labeled the problem OPEN. Erdős at first conjectured that the
minimum is attained at the roots of the integral of the Legendre polynomial, the
nodes Fejér [Fe32] had shown to minimize $\max_{x\in[-1,1]}\sum_k|l_k(x)|^2$;
Szabados [Sz66] disproved that conjecture for every $n>3$. Erdős, Szabados,
Varma and Vértesi [ESVV94] proved

$$
2-O\left(\frac{(\log n)^2}{n}\right)\le\min I\le 2-\frac{2}{2n-1},
$$

the upper bound attained at the roots of the integral of the Legendre
polynomial.

**The proposed coefficient.**
[[problems/polynomials/E1131/claims/2026_04_26_price|Price 2026]], a write-up
posted in the erdosproblems.com discussion thread on 2026-04-26, credits GPT-5.5
Pro with a disproof of the displayed asymptotic; a reply by Nat Sothanaphan on
2026-04-27 reports that a standard check found no issues, and the
erdosproblems.com label was unchanged. The claim would answer the second
question no and leaves the first open. The numerical study of Brutman and
Toledano [BrTo97], raised in the thread on 2026-04-07 and again in the
reply of 2026-04-27, had earlier pointed against the asymptotic. A thread
comment of 2026-08-14 reports its estimate of the limit of $n(2-\min I)$
as about $1.094$. The study offers numerical evidence only.

**Rafik's manuscript, not paged as a claim.** Zeraoulia Rafik announced in
the thread on 2026-01-10 a manuscript, *Asymptotics of Erdős's $L^2$
Lagrange interpolation problem: arcsine distribution and Airy endpoint
universality* (Zenodo records created 2026-01-11 and, revised, 2026-01-18;
posted on preprints.org on 2026-01-13), which claims unconditionally that
any asymptotically minimizing sequence of nodes equidistributes with respect
to the arcsine measure and that the lower bound improves to
$\min I\ge 2-O(1/n)$, and, under an endpoint universality conjecture, that
$\min I=2-c/n+o(1/n)$ for an explicit constant $c$ given through the Airy
kernel, with numerics suggesting $c=2$. The unconditional part is a bound
that settles neither question. The conditional part leaves $c$ unevaluated,
and the manuscript's own numerical statements conflict, since asymptotic
optimality of the Legendre-integral nodes, which it also asserts, would give
$c=1$ and not $2$, as the thread comment of 2026-08-14 observes. The
manuscript therefore decides neither question even under its hypothesis,
and it is recorded here rather than as a claim page. The thread comment of
2026-08-14, by the user mzn, reports certified two-sided brackets for
$\min I$ at $n\le5$ and exact rational upper witnesses through $n=10$,
computed by branch and bound in exact rational arithmetic with Fable and
ChatGPT 5.6 Sol named as checking tools; it confirms Szabados's result with
explicit witnesses for $4\le n\le5$ and finds $n(2-\min I)$ decreasing
from about $1.333$ at $n=2$ toward the Brutman--Toledano value. It is a
thread post and not a dated manuscript, so it gets no page.

**The sharp asymptotic.** Three works state
$\min I=2-c^*/n+o(1/n)$ with $c^*=\Gamma(1/4)^4/(16\pi^2)=1.0942198\ldots$, the
value the numerical study [BrTo97] pointed to. Two are manuscripts of October
2026 with proofs on paper: an unsigned one, *Sharp asymptotics for quadratic
Lagrange interpolation*, committed to a public repository on 23 October, which
Plasma AI's README attributes to Liam Price, and Kaiwen Jin's *Sharp
first-order asymptotics for the squared Lagrange interpolation integral*,
dated 24 October. The third is
[[problems/polynomials/E1131/claims/2026_12_01_plasma_ai|Plasma AI's Lean proof]],
public since 1 December 2026, whose README credits both manuscripts with the
result and claims the first Lean proof of the sharp limit, to its authors'
knowledge after a search of 25 November 2026. The manuscripts were opened here
on 2026-12-02 at their abstracts and main theorems, which state the limit;
their proofs were not read. Neither has a claim page here: this page knows of
no submission of either as a claim to erdosproblems.com or erdosproblems.ai.
The
[[../library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/_index|source card]]
gives the links and what each states. The same README reports a preprint of
November 2026 by Howe, Huffman, Kohlmeyer and Kruer with an exact algebraic
construction of the minimum for each $n$ and a Lean proof; it was not opened
here, and it is the only work named on this page that addresses the exact
minimal value.

**A specific perturbation.**
[[../library/polynomials/arun_2026_unconditional_disproof_erdos_problem_1131/theorem_1|Arun's Theorem 1]]
claims that at the zeros of $P_n-\tfrac89 P_{n-2}-\tfrac19 P_{n-4}$,
where the $P_j$ are Legendre polynomials, the lower limit of $n(2-I)$
is at least $3-(73/24)\arctan(3/4)=1.04268\ldots$. Arun uses orthogonality
and uniform asymptotics for the interior roots. This would also exclude
coefficient $1$, without giving the sharp constant.

**Lean coverage.** Plasma AI's development proves the five theorems the
Formalization paragraph lists. This corpus built it on its pinned toolchain, ran
Comparator and replayed the five theorems from an empty kernel environment on
2026-12-02
([[../library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/replay_receipt|receipt]]).
A
[[../library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/evidence/verify/statement_fidelity/grade|graded statement review]]
of the same day found the five statements faithful, and Plasma AI's claim lists
`formalized` evidence on that basis. The accepted theorem that the limit is not
$1$ is the sentence that Price's April claim states, that the displayed
asymptotic is false; that page's standing is unchanged here, and whether it
should list the same evidence is a follow-up.

**Search scope.** The erdosproblems.com problem page (last edited 2026-01-23)
and its discussion thread of six comments, accessed 2026-10-07; the Zenodo and
preprints.org records of Rafik's manuscript and the Crossref record of
[BrTo97], read 2026-10-07; the proof-claims tab, which lists no claim for
the problem. Price's write-up was read from its link on 2026-10-14
([[../library/polynomials/price_2026_perturbed_lobatto_nodes/_index|its card]]).
On 2026-12-02 the two October manuscripts and the July Lean file were opened
at the places the source card names; no search was made that day, and the
works discussed there are those Plasma AI's README lists. The
erdosproblems.ai submission of 4 December, Theorem 1 of Arun's paper and
selected Lean statements were read on 20 December 2026. Arun's proof
was not verified here.

**A deduction and its scope.**
[[research/erdos_1131/symmetric_four_node_test|An exact four-node integral comparison]] gives the author-recorded
argument and source boundaries: a rational symmetric node choice improves on the Fejér integral at four nodes; the exact calculation gives no all-cardinality asymptotic.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/polynomials/arun_2026_unconditional_disproof_erdos_problem_1131/_index|arun_2026_unconditional_disproof_erdos_problem_1131]]
- [[../library/polynomials/arun_2026_unconditional_disproof_erdos_problem_1131/theorem_1|arun_2026_unconditional_disproof_erdos_problem_1131 / theorem_1]]
- [[../library/polynomials/erdos_1961_problems_results_interpolation_ii/_index|erdos_1961_problems_results_interpolation_ii]]
- [[../library/polynomials/erdos_1961_problems_results_interpolation_ii/theorem_4|erdos_1961_problems_results_interpolation_ii / theorem_4]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/_index|erdos_1967_problems_results_convergence_divergence_properties_lagrange]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/equation_5|erdos_1967_problems_results_convergence_divergence_properties_lagrange / equation_5]]
- [[../library/polynomials/fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles/_index|fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles]]
- [[../library/polynomials/fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles/equation_59|fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles / equation_59]]
- [[../library/polynomials/fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles/equation_69|fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles / equation_69]]
- [[../library/polynomials/fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles/equation_97|fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles / equation_97]]
- [[../library/polynomials/fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles/main_theorem|fejer_1932_bestimmung_derjenigen_abszissen_eines_intervalles / main_theorem]]
- [[../library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/_index|plasma_ai_2026_sum_squared_norms_lagrange_basis]]
- [[../library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/explicit_lower_bound|plasma_ai_2026_sum_squared_norms_lagrange_basis / explicit_lower_bound]]
- [[../library/polynomials/plasma_ai_2026_sum_squared_norms_lagrange_basis/sharp_asymptotic|plasma_ai_2026_sum_squared_norms_lagrange_basis / sharp_asymptotic]]
- [[../library/polynomials/price_2026_perturbed_lobatto_nodes/_index|price_2026_perturbed_lobatto_nodes]]
- [[../library/polynomials/price_2026_perturbed_lobatto_nodes/theorem_1|price_2026_perturbed_lobatto_nodes / theorem_1]]

<!-- END problem library links -->
