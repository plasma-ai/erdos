---
name: problems/analysis/E0671
title: Problem 671
desc: |
  Asks whether some nodes in $[-1,1]$ make the Lagrange interpolants of every
  continuous $f$ converge to $f$ at some $x$ where the Lebesgue function is
  unbounded, and whether this can happen when it is unbounded at every $x$.
tags:
- Analysis
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:43:40Z
---

# Problem 671

[[problems/analysis/_index|..]]

[[problems/analysis/E0671/claims/_index|claims/]]: The 3 claim pages of Problem 671, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Given $a_{i}^n\in [-1,1]$ for all $1\leq i\leq n<\infty$ we
define $p_{i}^n$ as the unique polynomial of degree $n-1$ such that
$p_{i}^n(a_{i}^n)=1$ and $p_{i}^n(a_{i'}^n)=0$ if $1\leq i'\leq n$ with $i\neq
i'$. We similarly define

$$
\mathcal{L}^nf(x) = \sum_{1\leq i\leq n}f(a_i^n)p_i^n(x),
$$

the unique polynomial of degree $n-1$ which agrees with $f$ on $a_i^n$ for
$1\leq i\leq n$ (that is, the sequence of Lagrange interpolation polynomials).

Is there such a sequence of $a_i^n$ such that for every continuous $f:[-1,1]\to
\mathbb{R}$ there exists some $x\in [-1,1]$ where

$$
\limsup_{n\to \infty} \sum_{1\leq i\leq n}\lvert p_{i}^n(x)\rvert=\infty
$$

and yet

$$
\mathcal{L}^nf(x) \to f(x)?
$$

Is there such a sequence such that

$$
\limsup_{n\to \infty} \sum_{1\leq i\leq n}\lvert p_{i}^n(x)\rvert=\infty
$$

for every $x\in [-1,1]$ and yet for every continuous $f:[-1,1]\to \mathbb{R}$
there exists $x\in [-1,1]$ with

$$
\mathcal{L}^nf(x) \to f(x)?
$$

**Status.** Yes to both questions.
[[problems/analysis/E0671/claims/2026_07_24_quietmethod|QuietMethod's construction]]
fixes one triangular array with unbounded Lebesgue functions at
every point. For each real continuous function there is a point
where the full sequence of interpolants converges to that function.
The nodes in each row are distinct and the interpolation degree
is at most $n-1$.

**Source.** [erdosproblems.com/671](https://www.erdosproblems.com/671), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #671,
https://www.erdosproblems.com/671.

**References.**

- [Be31] S. Bernstein, Sur la limitation des valeurs d'un polynome $P_n(x)$ de
  degré n sur tout un segment par ses valeurs en $(n+1)$ points du segment. Izv.
  Akad. Nauk. SSSR (1931), 1025-1050.
- [ErVe80] Erdős, P. and Vértesi, P., On the almost everywhere divergence of
  Lagrange interpolatory polynomials for arbitrary system of nodes. Acta Math.
  Acad. Sci. Hungar. (1980), 71-89.
- [Er58] P. Erdős, Problems and results on the theory of interpolation. I.
  Acta Math. Acad. Sci. Hungar. 9 (1958), no. 3-4, 381-388,
  [doi:10.1007/BF02020269](https://doi.org/10.1007/BF02020269). Not in the
  erdosproblems.com list; cited for the withdrawn assertion recorded under Known
  results.

**Formalization.** The
[[../library/analysis/price_2026_everywhere_unbounded_lagrange_arrays/erdos_671|copy of Price's Lean theorem]]
in `umaia1234/agentic-conjectures` states both conclusions. QuietMethod's
[Lean file](https://quietmethod-erdos671.gintsuta-kobo.chatgpt.site/Erdos671_square_samples.lean)
is an adaptation. A
[formal-conjectures proposal](https://github.com/google-deepmind/formal-conjectures/pull/7997)
for both statements was open on 2026-12-20. The 12 August 2026 repository
notes report a successful build of Price's proof on Lean 4.30.0.
The 29 November audit reports two failures for Price's file on Mathlib
4.33.1 and a successful build for QuietMethod's file on that version.

## Current assessment

**The questions (erdosproblems.com formulation accessed 2026-09-04; page last
edited 23 January 2026).** The statement above, two questions about a triangular
array of interpolation nodes in $[-1,1]$, with
$\lambda_n(x)=\sum_{i\le n}\lvert p_i^n(x)\rvert$ the Lebesgue function of
the $n$th row. The first asks for a node system such that every continuous
$f$ has a point $x$ where
$\limsup_n\lambda_n(x)=\infty$ and yet $\mathcal{L}^nf(x)\to f(x)$; the second
asks for a node system with $\limsup_n\lambda_n(x)=\infty$ at every point of
$[-1,1]$ such that every continuous $f$ still has a point of convergence. A
system answering the second question answers the first, since each of its
points has an unbounded Lebesgue function. The erdosproblems.com label was
OPEN through 6 October 2026.

**Known results.** As the erdosproblems.com commentary records them: Bernstein
[Be31] proved that for every node system some $x_0\in[-1,1]$ has
$\limsup_n\lambda_n(x_0)=\infty$, so an unbounded Lebesgue function at some
point is unavoidable; Erdős and Vértesi [ErVe80] proved that for every node
system some continuous $f$ has $\limsup_n\lvert\mathcal{L}^nf(x)\rvert=\infty$
for almost every $x\in[-1,1]$, so divergence almost everywhere for some $f$
is unavoidable too. The questions ask whether, against this, a node system
can keep one point of convergence for every $f$ while its Lebesgue functions
blow up at that point, or at every point. The 1981 correction of misprints
to [ErVe80] is carded below. Erdős [Er58, p. 384] stated, without giving
the construction, that some node system has, for every continuous $f$,
continuum many points of unbounded Lebesgue function at which the
interpolants converge, a yes to the first question in a stronger form;
Erdős and Vértesi [ErVe80, section 1] later wrote that they could not prove
it and that the original proof was probably incomplete. The assertion and
its withdrawal are recorded on
[[problems/analysis/E0671/claims/1958_09_01_erdos|Erdős's withdrawn claim page]].

**Construction.** [[problems/analysis/E0671/claims/2026_06_22_price|Price]]
posted a construction on 22 June 2026 using $k^3+1$ samples at
stage $k$. The
[[../library/analysis/quietmethod_2026_square_sample_lagrange_interpolation/theorem|square-sample theorem]]
uses $k^2+1$. Among the ordered function values two differ by at most
$2\|f\|_\infty/k^2$. Their pair selects a nested interval on which
the large coefficients nearly cancel in the interpolant. The other
rows have Lebesgue function at most two there. The
[[problems/analysis/E0671/claims/evidence/verify/whole_claim/report|written proof review]]
checks convergence along every row and the exterior estimate for
points lost from the intervals. Price's separate claim remains pending.

**Search scope.** The erdosproblems.com problem page, its discussion thread
(five comments, among them the post of 22 June 2026) and its proof-claims tab,
accessed 2026-10-06, including the comments on the first claim. On
2026-12-20 the copy of Price's file, its repository notes, the audit
iis:2611.00469 and the descriptions of the formal-conjectures and
[community database proposals](https://github.com/teorth/erdosproblems/pull/699)
were consulted. Neither Lean development was replayed here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/erdos_1981_correction_misprints_our_paper_almost_everywhere/_index|erdos_1981_correction_misprints_our_paper_almost_everywhere]]
- [[../library/analysis/erdos_1981_correction_misprints_our_paper_almost_everywhere/conjecture_p71|erdos_1981_correction_misprints_our_paper_almost_everywhere / conjecture_p71]]
- [[../library/analysis/erdos_1981_correction_misprints_our_paper_almost_everywhere/theorem|erdos_1981_correction_misprints_our_paper_almost_everywhere / theorem]]
- [[../library/analysis/price_2026_everywhere_unbounded_lagrange_arrays/_index|price_2026_everywhere_unbounded_lagrange_arrays]]
- [[../library/analysis/price_2026_everywhere_unbounded_lagrange_arrays/erdos_671|price_2026_everywhere_unbounded_lagrange_arrays / erdos_671]]
- [[../library/analysis/quietmethod_2026_square_sample_lagrange_interpolation/_index|quietmethod_2026_square_sample_lagrange_interpolation]]
- [[../library/analysis/quietmethod_2026_square_sample_lagrange_interpolation/theorem|quietmethod_2026_square_sample_lagrange_interpolation / theorem]]

<!-- END problem library links -->
