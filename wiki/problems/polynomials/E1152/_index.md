---
name: problems/polynomials/E1152
title: Problem 1152
desc: |
  Asks whether, for any array of distinct nodes in $[-1,1]$ and any
  $\epsilon(n)\to 0$, some continuous $f$ makes every sequence of interpolants
  $p_n$ of $f$ with $\deg p_n<(1+\epsilon(n))n$ fail to converge to $f(x)$ for
  almost all $x$.
tags:
- Analysis
- Polynomials
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T02:37:01Z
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

**Status.** A write-up claimed by Qiyuan Gu on the erdosproblems.com
proof-claims tab on 4 September 2026, drafted, as its notes state, with GPT 6
Astra running on GPT 5.6 Sol and Claude Fable 5.1, claims the answer yes in a
stronger form: for every array and every integer excess $r_n=o(n)$, some
continuous $f$ makes every sequence of interpolants of degree at most $n+r_n$
satisfy $\limsup_n\lvert p_n(x)\rvert=\infty$ at almost every $x$. It is neither
refereed nor checked here; it is recorded on
[[problems/polynomials/E1152/claims/2026_09_04_gu|its claim page]]. Published
results cover the two ends of the range. When the degree bound allows only
degree below $n$, the interpolant is the Lagrange polynomial, and Erdős and
Vértesi [ErVe80] proved that every array has a continuous $f$ whose Lagrange
interpolants satisfy $\limsup_n\lvert L_n(f,x)\rvert=\infty$ almost everywhere.
For a fixed $\epsilon>0$, Erdős, Kroó and Szabados [EKS89] characterized the
arrays, the Chebyshev nodes among them, for which every continuous $f$ has
interpolants of degree at most $[n(1+\epsilon)]$ within a constant multiple of
the best approximation error, and so converging uniformly to $f$. No result for
a positive excess that is $o(n)$ was found.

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
- [Gu26] Almost everywhere divergence of polynomial interpolation with
  sublinear excess degree, the write-up of the claim by Qiyuan Gu. Zenodo,
  version 7 of 6 September 2026, DOI 10.5281/zenodo.22549777 (concept DOI
  10.5281/zenodo.22312935); Theorem 1. Not read here; its statement is
  recorded on
  [[problems/polynomials/E1152/claims/2026_09_04_gu|the claim page]].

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
read 2026-12-05) records the problem open with a formalized statement. The
claimant's Zenodo record carries a partial Lean 4 formalization that takes
Remez's inequality and the remaining analytic estimates as hypotheses. It is
linked from the claim page and is not built or audited in this repository.

## Current assessment

**The question.** Fix any array with $n$ distinct nodes in $[-1,1]$ in its
$n$th row, and any $\epsilon(n)\to0$. The question asks for one continuous $f$
that defeats every sequence of interpolants of degree below
$(1+\epsilon(n))n$: no such sequence may converge to $f$ on a set of positive
measure. Interpolation at $n$ nodes by degree below $n$ is unique, and the
interpolants of degree at most $n-1+r$ are the polynomials
$L_n(f,x)+\omega_n(x)q(x)$, where $L_n(f,x)$ is the Lagrange interpolant,
$\omega_n(x)=\prod_k(x-x_{kn})$ and $\deg q<r$. The excess $r$, about
$\epsilon(n)n$, is the problem's parameter: the question is whether some $f$
defeats every choice of the corrections $q$ when $r=o(n)$. The question is
item 2.42 of the 1999 booklet [Va99], which, like the erdosproblems.com
commentary, sets it against the fixed-$\varepsilon$ theorem of [EKS89].

**What is known.** At zero excess the answer is yes. Erdős and Vértesi
[ErVe80, Theorem, p. 73] gave the full proof of a statement Erdős had made
earlier without proof: for every array there is a continuous $F$ with
$\limsup_n\lvert L_n(F,x)\rvert=\infty$ for almost all $x\in[-1,1]$. So the
answer is yes whenever $(1+\epsilon(n))n\le n$ for all large $n$, for instance
for $\epsilon\equiv0$, since then every admissible $p_n$ is $L_n(f)$.

At a fixed linear excess the divergence fails for suitable arrays. Erdős, Kroó
and Szabados [EKS89, Theorem, pp. 232--233] proved that for every continuous
$f$ and every $\epsilon>0$ there are interpolants $p_n$ of degree at most
$[n(1+\epsilon)]$ with $\lVert f-p_n\rVert=O(E_{[n(1+\epsilon)]}(f))$, the
constant depending only on $\epsilon$, if and only if the node angles
$t_{kn}=\arccos x_{kn}$ are, on intervals long compared with $1/n$,
asymptotically no denser than the Chebyshev angles, and keep consecutive gaps
of order $1/n$. The Chebyshev
nodes, whose angles are equally spaced, satisfy both conditions, so for them
every continuous $f$ has uniformly convergent interpolants with any fixed
linear excess. The paper records (p. 233) that Erdős had stated the
uniform-convergence form in 1943 without proof, and Vértesi's survey [Ve13,
Section 4] reports these theorems as the answer to Erdős's
fixed-$\varepsilon$ question. Because $\epsilon(n)$ is fixed before $f$ and
tends to $0$, the fixed-$\epsilon$ theorem does not decide the problem.

**The claimed answer.** Theorem 1 of the write-up [Gu26], as its claim page
records it and as the erdosproblems.com summary states it, claims the
following. For each $n$ let $X_n\subset[-1,1]$ have $n$ distinct points, and
let $r_n\ge0$ be integers with $r_n/n\to0$. Then some continuous $f$ is such
that every sequence of real polynomials $p_n$ of degree at most $n+r_n$ with
$p_n=f$ on $X_n$ satisfies $\limsup_n\lvert p_n(x)\rvert=\infty$ for almost
every $x$, the null set depending on the sequence. With
$r_n=\max\{0,\lceil\epsilon(n)n\rceil-1\}$, every sequence admissible in the
problem is admissible in the theorem, so the claim answers the question yes,
in the booklet's sense of divergence too. The write-up presents the theorem as
extending the Erdős–Vértesi theorem from Lagrange interpolation to excess
$o(n)$; its summary names logarithmic potential theory, localized
Bernstein-space functions, weighted Christoffel–Darboux kernel asymptotics, a
sign-change argument and the Baire category theorem as its tools. Its notes
state that it was drafted with GPT 6 Astra running on GPT 5.6 Sol and Claude
Fable 5.1, the author taking sole responsibility for the mathematics. No
refereed or arXiv version of it and no outside review is known, and its entry
on the proof-claims tab had no comments on 2026-12-05, when posting in the
problem's thread was suspended.

**What remains open.** If the claim fails, the question is open for every
positive excess that is $o(n)$: the search found no result even for degree at
most $n$, where the interpolants are $L_n(f)+c\,\omega_n$ with one free
constant $c$. Nor did it find a negative answer, an array and a sequence
$\epsilon(n)\to0$ for which every continuous $f$ has interpolants converging to
it on a set of positive measure.

**Search and coverage.** The status search of 2026-12-05 covered the
erdosproblems.com pages saved that day and on 4 September, 5 September and 13
October 2026, the erdosproblems.ai discussion record, the formal-conjectures
file, the community database, the zbMATH Open record of [EKS89], the library's
cards on Erdős's interpolation problems, and web searches, arXiv included, for
the problem, the write-up's title and later work on almost everywhere
divergence of interpolation; MathSciNet, Google Scholar and X were not
searched, and Zenodo refused access that day, so the write-up itself was not
read. The statements of [Va99] item 2.42, the [EKS89] Theorem and the [ErVe80]
Theorem were read clause by clause; their proofs were not checked, and nothing
here is independently reviewed.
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
