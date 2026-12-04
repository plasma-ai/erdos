---
name: problems/polynomials/E1132
title: Problem 1132
desc: |
  For a sequence of nodes in $[-1,1]$, let
  $L_n(x)=\sum_{k\le n}\lvert l_k(x)\rvert$. Asks whether some $x\in(-1,1)$ has
  $L_n(x)>\frac{2}{\pi}\log n-O(1)$ for infinitely many $n$, and whether
  $\limsup_n L_n(x)/\log n\ge 2/\pi$ for almost all $x$.
tags:
- Analysis
- Polynomials
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-04T01:53:06Z
---

# Problem 1132

[[problems/polynomials/_index|..]]

[[problems/polynomials/E1132/claims/_index|claims/]]: The 2 claim pages of Problem 1132, one per claimant's result; the problem's standing derives from them.

***

**Statement.** For $x_1,\ldots,x_n\in [-1,1]$ let

$$
l_k(x)=\frac{\prod_{i\neq k}(x-x_i)}{\prod_{i\neq k}(x_k-x_i)},
$$

which are such that $l_k(x_k)=1$ and $l_k(x_i)=0$ for $i\neq k$.

Let $x_1,x_2,\ldots\in [-1,1]$ be an infinite sequence, and let

$$
L_n(x) = \sum_{1\leq k\leq n}\lvert l_k(x)\rvert,
$$

where each $l_k(x)$ is defined above with respect to $x_1,\ldots,x_n$.

Must there exist $x\in (-1,1)$ such that

$$
L_n(x) >\frac{2}{\pi}\log n-O(1)
$$

for infinitely many $n$?

Is it true that

$$
\limsup_{n\to \infty}\frac{L_n(x)}{\log n}\geq \frac{2}{\pi}
$$

for almost all $x\in (-1,1)$?

**Formulation.** The Statement does not say whether the constant in the
$O(1)$ term may depend on $x$ or on the sequence, a gap Tao [Ta26b, Remark
1.12] notes. Erdős's sources read it as one absolute constant. The booklet
[Va99, 2.43] asks for the bound "with some absolute constant $c$", and
[Er67, p. 68] writes an unadorned $c$, as for the absolute constants
$c_1,\ldots,c_4$ of pp. 66-67. This page reads the first question so: is
there an absolute $c$ such that every sequence has a point $x\in(-1,1)$ with
$L_n(x)>\frac2\pi\log n-c$ for infinitely many $n$? Both sources pose the
question for an arbitrary triangular array, of which the Statement's single
sequence is a special case; for non-nested arrays Gu's companion note claims
the answer no.

**Status.** Bloom's catalog labeled the problem OPEN (page last edited 01 April
2026). The derived standing in the frontmatter is open. The tab carried one
proof claim, submitted as full, by Qiyuan Gu (using GPT-6 Astra, GPT-5.6 Sol,
Claude Opus 5, as the tab writes it). It was posted 2026-09-05 with a Zenodo
write-up. It claims the almost-everywhere $\limsup$ bound as asked. It also
claims the first question with a constant that may depend on the point $x$. A
companion note by the same claimant states that for a non-nested triangular
array no constant uniform in the array can serve. For a single sequence, as the
Statement is posed, Gu's documents do not settle the uniform reading. A comment
on the claim objects that only the weaker, point-dependent variant is answered.
The Statement does not fix the dependence of the $O(1)$ term, a point Tao
[Ta26b] had already raised. In the reading of the Formulation the claim would
settle only the second question. It is recorded, unadopted, as a partial claim
on [[problems/polynomials/E1132/claims/2026_09_05_gu|its claim page]]. Tao
[Ta26b] proves, for every $\omega(n)\to\infty$, a dense set of $x$ with
$L_n(x)\ge\frac2\pi\log n-\omega(n)$ for infinitely many $n$. This falls short
of the constant the question asks for. A second partial claim,
[[problems/polynomials/E1132/claims/2026_12_01_plasma_ai|Plasma AI's Lean-checked theorem]],
public since 2026-12-01, claims that constant for a single sequence: the excess
$L_n(x)-\frac2\pi\log n$ is unbounded above on a comeager subset of $(-1,1)$, so
the first question, in the reading of the Formulation, has the answer yes with
the constant $0$. That claim is accepted: this corpus built its Lean proof and
replayed it in the kernel on 2026-12-02, and a graded statement review found
that the Lean statement says what the claim says.

**Source.** [erdosproblems.com/1132](https://www.erdosproblems.com/1132),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1132,
https://www.erdosproblems.com/1132.

**References.**

- [Be31] S. Bernstein, Sur la limitation des valeurs d'un polynome $P_n(x)$ de
  degré n sur tout un segment par ses valeurs en $(n+1)$ points du segment. Izv.
  Akad. Nauk. SSSR (1931), 1025-1050.
- [Er61c] Erdős, P., Problems and results on the theory of interpolation. II.
  Acta Math. Acad. Sci. Hungar. (1961), 235-244.
- [Er67] Erdős, P.,
  [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/_index|Problems and results on the convergence and divergence properties of the Lagrange interpolation polynomials and some extremal problems]].
  Mathematica (Cluj) 10 (33) (1968), 65-73.
- [Ta26b] T. Tao, Local Bernstein theory, and lower bounds for Lebesgue
  constants. arXiv:2603.21453 (2026).
- [Va99] Various, Some of Paul's favorite problems. Booklet produced for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999 (1999).

**Formalization.** On 2026-10-07 no formal-conjectures statement file existed
for the problem, and the erdosproblems.com page reported no formalized
statement. The claimant's Zenodo record carries a Lean 4 archive said to
formalize the claimed theorems, linked from the claim page; as a whole it is
not built or audited in this repository. Plasma AI's separate Lean development
([[../library/polynomials/plasma_ai_2026_nested_interpolation_nodes/_index|card]])
states the unbounded-excess theorem from Mathlib alone and proves it. It
vendors 88 modules of that archive, ported to its toolchain, and its build
compiles the almost-everywhere bound for the prefixes of a sequence from the
archive's array theorem. Its documentation says that its definition of the
Lebesgue function follows a formal-conjectures statement file for the problem;
that file was not opened here.

## Current assessment

**The question (erdosproblems.com formulation, page last edited 01 April
2026).** For one infinite sequence of nodes in $[-1,1]$, with $L_n$ the Lebesgue
function of its first $n$ terms: must some $x\in(-1,1)$ have
$L_n(x)>\frac2\pi\log n-O(1)$ for infinitely many $n$, and is
$\limsup L_n(x)/\log n\ge2/\pi$ for almost every $x$? OPEN. The first
question is read, as the Formulation records, with one absolute constant.
The rows of $L_n$ are nested, so the Statement is a special case of Erdős's
question for an arbitrary triangular array in [Er67], and results for arrays
transfer to it while counterexamples built from non-nested arrays do not.

**Known results.** The erdosproblems.com commentary records that a result of
Bernstein [Be31] implies that the set of $x$ with
$\limsup L_n(x)/\log n\ge2/\pi$ is everywhere dense, that Erdős [Er61c]
proved $\max_{[-1,1]}L_n>\frac2\pi\log n-O(1)$ for every fixed row of
nodes, and that Tao [Ta26b]
([[../library/polynomials/tao_2026_local_bernstein_theory_lower_bounds_lebesgue/_index|card]])
proved, for every $\omega(n)\to\infty$, a dense set of $x$ with
$L_n(x)\ge\frac2\pi\log n-\omega(n)$ for infinitely many $n$, which falls
short of a constant loss.

**Claims.** Two partial claims, the first pending and the second accepted. The
first is [[problems/polynomials/E1132/claims/2026_09_05_gu|Gu 2026]], a Zenodo
write-up submitted to the erdosproblems.com proof-claims tab on 2026-09-05,
produced with GPT-6 Astra, GPT-5.6 Sol and Claude Opus 5 as the tab discloses.
It states, for every triangular array, the almost-everywhere $\limsup$ bound and
a dense set of points where $L_n(x)>\frac2\pi\log n-C(x)$ infinitely often with
a point-dependent constant; a companion note states that for non-nested arrays
no constant independent of the array can serve. It claims the second question.
Whether one absolute constant serves for a single sequence, the first question
as the Formulation reads it, is settled by neither document, and a comment on
the claim objects that only the point-dependent variant is answered. The claim
is neither reviewed nor refereed; the claimant's Lean 4 archive as a whole is
not built or audited in this repository.

The second is
[[problems/polynomials/E1132/claims/2026_12_01_plasma_ai|Plasma AI 2026]], a
separate Lean development public since 2026-12-01. It states, for the first $n$
terms of every sequence of distinct nodes, that
$\limsup_n\bigl(L_n(x)-\frac2\pi\log n\bigr)=+\infty$ at every point of a
comeager subset of $(-1,1)$. A comeager subset of $(-1,1)$ is not empty, so this
claims the first question as the Formulation reads it, with the absolute
constant $0$ for every sequence. Its README states the theorem as new to its
authors' knowledge, after a search of 25 November 2026 whose scope the claim
page gives. It uses local estimates from Tao [Ta26b] and from the Lean archive
of Gu's write-up, 88 modules of which it vendors. This corpus built the
development on its pinned toolchain and replayed the theorem from an empty
kernel environment on 2026-12-02
([[../library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/replay_receipt|receipt]]);
a
[[../library/polynomials/plasma_ai_2026_nested_interpolation_nodes/evidence/verify/statement_fidelity/grade|graded statement review]]
of the same day found that its Lean statement says what the claim says, and the
claim is accepted on that basis. The same build compiles the almost-everywhere
bound of the second question for the prefixes of a sequence, as a specialization
of the array theorem in the vendored modules; that is evidence for Gu's claim,
whose standing is unchanged here.

The second claim is accepted and the first is not, and both are partial, so the
derived standing is `open`. The two claims cover one question each. Were both
accepted, and the Statement's two questions listed as the parts of the problem,
the standing would derive `solved`; neither step is taken here.

**Search scope.** The erdosproblems.com problem page and its proof-claims
tab with its one claim and one comment; the community database at
teorth/erdosproblems, which lists the problem as open and unformalized; the
formal-conjectures tree; the Zenodo record's version 9 and its companion
note; Tao's arXiv preprint through its card. On 2026-12-02 Plasma AI's Lean
development was read as its
[[../library/polynomials/plasma_ai_2026_nested_interpolation_nodes/_index|card]]
records; no search was made that day.

## Category, measure, and nested nodes

The proof of [[../library/polynomials/tao_2026_local_bernstein_theory_lower_bounds_lebesgue/corollary_1_11|Tao's Corollary 1.11]]
uses the interval-dependent error $O_I(1)$ from Theorem 1.10 and a diverging
loss $\omega(n)$. A constant cannot simply replace $\omega$: the interval
provided by the Baire argument is obtained only after a proposed constant is
fixed, and its error need not be bounded by that constant.
Taking $\omega(n)=o(\log n)$ does give the normalized limsup bound on a
comeager set, by Remark 1.12. It does not imply the measure conclusion.
Indeed choose dense open sets $U_j\subset(-1,1)$ with measure below $2^{-j}$
by taking sufficiently short neighborhoods of every rational point. Their
intersection is comeager and null.

The sequence formulation also requires nested prefixes. Positive theorems for
all triangular arrays apply to those prefixes, but a counterexample with
independently chosen rows need not: retaining old nodes changes every later
Lagrange denominator. The proof of the corollary and the statement of
Theorem 1.10 are inspected at those scopes; the full local Bernstein argument
and Gu's companion counterexample are not checked here. A quantitative
measure estimate or a construction preserving every old node would address
these gaps. Unbounded additive loss, category alone, and unrelated rows do not.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/polynomials/bernstein_1931_limitation_values_polynomial_segment/_index|bernstein_1931_limitation_values_polynomial_segment]]
- [[../library/polynomials/bernstein_1931_limitation_values_polynomial_segment/equation_34_local_growth|bernstein_1931_limitation_values_polynomial_segment / equation_34_local_growth]]
- [[../library/polynomials/bernstein_1931_limitation_values_polynomial_segment/source_proof_scope|bernstein_1931_limitation_values_polynomial_segment / source_proof_scope]]
- [[../library/polynomials/bernstein_1931_limitation_values_polynomial_segment/theorem|bernstein_1931_limitation_values_polynomial_segment / theorem]]
- [[../library/polynomials/erdos_1961_extremal_problem_theory_interpolation/_index|erdos_1961_extremal_problem_theory_interpolation]]
- [[../library/polynomials/erdos_1961_extremal_problem_theory_interpolation/theorem_ii|erdos_1961_extremal_problem_theory_interpolation / theorem_ii]]
- [[../library/polynomials/erdos_1961_problems_results_interpolation_ii/_index|erdos_1961_problems_results_interpolation_ii]]
- [[../library/polynomials/erdos_1961_problems_results_interpolation_ii/theorem_1|erdos_1961_problems_results_interpolation_ii / theorem_1]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/_index|erdos_1967_problems_results_convergence_divergence_properties_lagrange]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/equations_1_2|erdos_1967_problems_results_convergence_divergence_properties_lagrange / equations_1_2]]
- [[../library/polynomials/erdos_1967_problems_results_convergence_divergence_properties_lagrange/equations_6_7|erdos_1967_problems_results_convergence_divergence_properties_lagrange / equations_6_7]]
- [[../library/polynomials/plasma_ai_2026_nested_interpolation_nodes/_index|plasma_ai_2026_nested_interpolation_nodes]]
- [[../library/polynomials/plasma_ai_2026_nested_interpolation_nodes/nested_sharp_limsup|plasma_ai_2026_nested_interpolation_nodes / nested_sharp_limsup]]
- [[../library/polynomials/plasma_ai_2026_nested_interpolation_nodes/nested_unbounded_excess|plasma_ai_2026_nested_interpolation_nodes / nested_unbounded_excess]]
- [[../library/polynomials/tao_2026_local_bernstein_theory_lower_bounds_lebesgue/_index|tao_2026_local_bernstein_theory_lower_bounds_lebesgue]]
- [[../library/polynomials/tao_2026_local_bernstein_theory_lower_bounds_lebesgue/corollary_1_11|tao_2026_local_bernstein_theory_lower_bounds_lebesgue / corollary_1_11]]
- [[../library/polynomials/tao_2026_local_bernstein_theory_lower_bounds_lebesgue/theorem_1_10_i_transfer|tao_2026_local_bernstein_theory_lower_bounds_lebesgue / theorem_1_10_i_transfer]]

<!-- END problem library links -->
