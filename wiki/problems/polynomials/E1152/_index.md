---
name: problems/polynomials/E1152
title: Problem 1152
desc: |
  For any array of distinct nodes in $[-1,1]$ and any nonnegative
  integer excess $r_n=o(n)$, some continuous $f$ makes every sequence
  of interpolants of degree at most $n+r_n$ unbounded almost everywhere.
tags:
- Analysis
- Polynomials
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:32:36Z
---

# Problem 1152

[[problems/polynomials/_index|..]]

[[problems/polynomials/E1152/claims/_index|claims/]]: The 1 claim page of Problem 1152, one per claimant's result; the problem's standing derives from them.

***

**Statement.** For $n\geq 1$ fix some sequence of $n$ distinct numbers
$x_{1n},\ldots,x_{nn}\in [-1,1]$. Let $\epsilon=\epsilon(n)\to 0$.

Does there always exist a continuous function $f:[-1,1]\to \mathbb{R}$ such that
if $p_n$ is a sequence of polynomials, with degrees $\deg p_n<(1+\epsilon(n))n$,
such that $p_n(x_{kn})=f(x_{kn})$ for all $1\leq k\leq n$, then $p_n(x)\not\to
f(x)$ for almost all $x\in [-1,1]$?

**Formulation.** The erdosproblems.com wording, accessed 2026-12-05 (page last
edited 23 January 2026), of item 2.42 of the 1999 booklet [Va99]. The array and
the sequence $\epsilon(n)$ are fixed first, and $f$ may depend on both; the
conclusion must hold for every sequence of interpolants within the degree bound,
the exceptional null set depending on the sequence. A smaller $\epsilon(n)$ only
shrinks the class of admissible sequences, so nothing is lost by taking
$\epsilon(n)>0$; when $(1+\epsilon(n))n\le n$, every admissible $p_n$ is the
Lagrange interpolant of degree below $n$. The booklet lets $\varepsilon_n\to0$
"as slowly as we please" and asks whether "then $p_n$ will diverge almost
everywhere" (PDF p. 5); erdosproblems.com asks instead that
$p_n(x)\not\to f(x)$ almost everywhere, which also allows convergence to a
wrong value. A yes in the booklet's sense gives a yes in erdosproblems.com's,
and the divergence results below answer both.

**Status.** The
[[problems/polynomials/E1152/claims/2026_09_04_gu|result submitted by Qiyuan Gu]]
answers yes. For every array and every nonnegative integer sequence
$r_n=o(n)$, there is one continuous $f$ for which every sequence of
interpolants of degree at most $n+r_n$ satisfies
$\limsup_n\lvert p_n(x)\rvert=\infty$ almost everywhere. The exceptional
null set may depend on the sequence.

**Source.** [erdosproblems.com/1152](https://www.erdosproblems.com/1152),
accessed 2026-12-05: the problem page (last edited 23 January 2026; source key
[Va99, 2.42]; tags analysis and polynomials; commentary citing [EKS89]; a
formalized statement shown), its discussion thread (no comments) and its
proof-claims tab (the one claim above, with no comments). Bloom's catalog
labeled the problem OPEN, the label as it stood up to 6 October 2026. Cite as:
T. F. Bloom, Erdős Problem #1152, https://www.erdosproblems.com/1152, accessed
2026-12-05.

**References.**

- [Va99] Various, Some of Paul's favorite problems. Booklet produced for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999; item
  2.42, PDF p. 5, left leaf. Library home:
  [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]].
- [EKS89] Erdős, P. and Kroó, A. and Szabados, J., On convergent interpolatory
  polynomials. J. Approx. Theory 58(2) (1989), 232--241, DOI
  10.1016/0021-9045(89)90022-1; the Theorem, pp. 232--233; the remark on
  Erdős's 1943 statement, p. 233. Library home:
  [[../library/polynomials/erdos_1989_convergent_interpolatory_polynomials/_index|erdos_1989_convergent_interpolatory_polynomials]];
  result page
  [[../library/polynomials/erdos_1989_convergent_interpolatory_polynomials/theorem|Theorem]].
- [ErVe80] Erdős, P. and Vértesi, P., On the almost everywhere divergence of
  Lagrange interpolatory polynomials for arbitrary system of nodes. Acta
  Math. Acad. Sci. Hungar. 36 (1980), 71--89; correction of misprints, ibid.
  38 (1981), 263; the Theorem, p. 73. Library home:
  [[../library/analysis/erdos_1981_correction_misprints_our_paper_almost_everywhere/_index|erdos_1981_correction_misprints_our_paper_almost_everywhere]];
  result page
  [[../library/analysis/erdos_1981_correction_misprints_our_paper_almost_everywhere/theorem|Theorem]].
- [Ve13] Vértesi, P., Paul Erdős and interpolation: problems, results, new
  developments. Erdős Centennial, Bolyai Soc. Math. Stud. 25, Springer
  (2013), 711--730, DOI 10.1007/978-3-642-39286-3_25; Section 4,
  pp. 724--725. Library home:
  [[../library/polynomials/vertesi_2013_paul_erdos_interpolation_problems_results_new/_index|vertesi_2013_paul_erdos_interpolation_problems_results_new]].
- [Gu26] Anonymous, *Almost everywhere divergence of polynomial
  interpolation with sublinear excess degree*,
  [Zenodo v7](https://doi.org/10.5281/zenodo.22549777),
  6 September 2026, Theorem 1, p. 1. The
  [[problems/polynomials/E1152/claims/2026_09_04_gu|forum submission]]
  names Qiyuan Gu.

**Formalization.** The formal-conjectures file
[ErdosProblems/1152.lean](https://github.com/google-deepmind/formal-conjectures/blob/64af9ade5af4cb96ce687c68e57dfc9d61f383c4/FormalConjectures/ErdosProblems/1152.lean),
added on 1 November 2026 and read 2026-12-05, states the question as
`erdos_1152`, tagged as an open research problem and left unproved. It takes
the $n$th row as a set of $n$ reals in $[-1,1]$ and $\epsilon(n)>0$, which its
docstring notes loses nothing, imposes the degree bound for $n\ge1$, and reads
the conclusion as: for almost every $x\in[-1,1]$, $p_n(x)$ does not tend to
$f(x)$. The erdosproblems.com page links this statement, and the community
database
([teorth/erdosproblems](https://github.com/teorth/erdosproblems/blob/a3a50107c64d70acc03ff720250062c25a785cd0/data/problems.yaml),
read 2026-12-05) recorded the problem open with a formalized statement.
The Zenodo record carries a partial Lean 4 formalization that takes
Remez's inequality and other analytic estimates as hypotheses. It is
linked from the claim page and has not been built or audited here.

## Current assessment

**Degree and quantifiers.** Given the array and $\epsilon(n)\to0$, put
$r_n=\max\{0,\lceil n\epsilon(n)\rceil-1\}$. Then $r_n/n\to0$ and
every allowed degree is at most $n+r_n$, including when $n\epsilon(n)$
is an integer. Theorem 1 of [Gu26] gives one continuous $f$ for which
every such sequence is unbounded in absolute value almost everywhere.
This proves divergence in the booklet's sense and excludes convergence
to $f$ in the online question. A single exceptional set for all
sequences would be too strong for Theorem 1. At any prescribed point,
one can impose one more interpolation condition in each row with
degree at most $n$.

**Proof.** Write $L_n(f)$ for the Lagrange interpolant and
$\omega_n(x)=\prod_k(x-x_{kn})$. Every interpolant of degree at most
$n+r_n$ has the form $L_n(f)+\omega_n q$ with $\deg q\le r_n$.
The paper constructs bounded node values that force large values on
a fixed fraction of a small interval, uniformly over the corrections
$q$. Alternating peaks force too many sign changes for a low-degree
correction to cancel them all. The construction works after excluding
any fixed finite set of nodes, so later rows can respect values already
assigned. Finitely many rows make the set where all interpolants stay
below a given height arbitrarily small. A Baire category argument
gives a single function that works for all heights and all tails.

**Comparison with earlier bounds.** Erdős and Vértesi [ErVe80, p. 73]
proved that every array admits a continuous function with infinite
absolute limsup for its unique Lagrange sequence of degree below $n$.
Theorem 1 allows every choice of $q$ within the given bound $r_n$.

At a fixed linear excess the divergence fails for suitable arrays. Erdős, Kroó
and Szabados [EKS89, Theorem, pp. 232--233] proved that for every continuous
$f$ and every $\epsilon>0$ there are interpolants $p_n$ of degree at most
$[n(1+\epsilon)]$ with $\lVert f-p_n\rVert=O(E_{[n(1+\epsilon)]}(f))$, the
constant depending only on $\epsilon$, if and only if the node angles
$t_{kn}=\arccos x_{kn}$ are, on intervals long compared with $1/n$,
asymptotically no denser than the Chebyshev angles, and have consecutive
gaps bounded below by a positive constant times $1/n$. The Chebyshev
nodes have equally spaced angles and meet both conditions. Applying
the printed floor bound with $\epsilon/2$ gives uniformly convergent
interpolants of degree strictly below $(1+\epsilon)n$ for each fixed
$\epsilon>0$. The paper records (p. 233) that Erdős had stated the
uniform-convergence form in 1943 without proof. Vértesi [Ve13, §4]
surveys the fixed-$\epsilon$ question.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/polynomials/erdos_1989_convergent_interpolatory_polynomials/_index|erdos_1989_convergent_interpolatory_polynomials]]
- [[../library/polynomials/erdos_1989_convergent_interpolatory_polynomials/theorem|erdos_1989_convergent_interpolatory_polynomials / theorem]]
- [[../library/polynomials/erdos_1989_convergent_interpolatory_polynomials/theorem_a|erdos_1989_convergent_interpolatory_polynomials / theorem_a]]
- [[../library/polynomials/vertesi_2013_paul_erdos_interpolation_problems_results_new/_index|vertesi_2013_paul_erdos_interpolation_problems_results_new]]
- [[../library/polynomials/vertesi_2013_paul_erdos_interpolation_problems_results_new/theorem_4_1|vertesi_2013_paul_erdos_interpolation_problems_results_new / theorem_4_1]]
- [[../library/polynomials/vertesi_2013_paul_erdos_interpolation_problems_results_new/theorem_4_2|vertesi_2013_paul_erdos_interpolation_problems_results_new / theorem_4_2]]

<!-- END problem library links -->
