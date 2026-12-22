---
name: problems/polynomials/E1151
title: Problem 1151
desc: |
  At each fixed $x_0=\cos(\pi p/q)$ with $p,q$ odd, every closed subset
  of $[-1,1]$ occurs as the set of finite limits along subsequences of
  Lagrange interpolants at Chebyshev roots for some continuous function.
tags:
- Analysis
- Polynomials
status: claimed
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:17:39Z
---

# Problem 1151

[[problems/polynomials/_index|..]]

[[problems/polynomials/E1151/claims/_index|claims/]]: The 1 claim page of Problem 1151, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Given $a_1,\ldots,a_n\in [-1,1]$ let

$$
\mathcal{L}^nf(x) = \sum_{1\leq i\leq n}f(a_i)\ell_i(x)
$$

be the unique polynomial of degree $n-1$ which agrees with $f$ on $a_i$ for
$1\leq i\leq n$ (that is, the Lagrange interpolation polynomial).

Let $a_i$ be the set of Chebyshev nodes. Prove that, for any closed $A\subseteq
[-1,1]$, there exists a continuous function $f$ such that $A$ is the set of
limit points of $\mathcal{L}^nf(x)$.

**Formulation.** The erdosproblems.com commentary is unsure whether the
Statement is meant at a fixed point. Both the Statement and the booklet
[Va99, 2.41] that erdosproblems.com follows leave $x$ unquantified.
The booklet's bracketed comment recalls Erdős's divergence theorem at
$x_0=\cos(\pi p/q)$ with $p\equiv q\equiv1\pmod 2$. His survey [Er67, p. 68]
says that his 1943 corrections state, without proof, that at such a point every
closed set is the set of limit points of $\mathcal{L}^nf(x_0)$ for some
continuous $f$. This page reads the Statement so: at a fixed $x_0=\cos(\pi p/q)$
with $p,q$ odd, for every closed $A\subseteq[-1,1]$ as erdosproblems.com states,
the empty set meaning $\lvert\mathcal{L}^nf(x_0)\rvert\to\infty$.

**Status.** Every closed $A\subseteq[-1,1]$ occurs at each fixed point
in the Formulation. The
[[problems/polynomials/E1151/claims/2026_04_30_chojecki|unsigned note posted by Przemek Chojecki]]
realizes every nonempty closed set at every fixed $x_0\in[-1,1]$.
The empty set occurs exactly at $x_0=\cos(\pi\alpha)$ with $\alpha$
rational of odd reduced denominator. The function can depend on $x_0$
and $A$. No single function realizes $A=\{-1,1\}$ at every point of
$[-1,1]$. Bloom's catalog labeled the problem OPEN.

**Source.** [erdosproblems.com/1151](https://www.erdosproblems.com/1151),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1151,
https://www.erdosproblems.com/1151.

**References.**

- [Er41] Erdős, P., On divergence properties of the Lagrange interpolation
  parabolas. Ann. of Math. (2) 42 (1941), 309-315.
- [Er43] Erdős, P., A note on Farey series. Quart. J. Math. Oxford Ser. (1943),
  82-85. The erdosproblems.com commentary cites under this key Erdős's
  statement, made without proof, that every closed set is the set of limit
  points at such a point. The erdosproblems.com reference record resolves the
  key to this note on Farey series, which contains nothing on interpolation. The
  statement is in [Er43c, p. 648], the paper that [Er67, p. 68] cites for it.
- [Er43c] Erdős, P.,
  [[../library/polynomials/erdos_1943_corrections_two_papers/_index|Corrections to two of my papers]].
  Ann. of Math. (2) 44 (1943), 647-651.
- [Er67] Erdős, P., Problems and results on the convergence and divergence
  properties of the Lagrange interpolation polynomials and some extremal
  problems. Mathematica (Cluj) 10 (33) (1968), 65-73.
- [Va99] Various, Some of Paul's favorite problems. Booklet produced for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999 (1999).

**Formalization.** The search of 7 October 2026 found no formal-conjectures
statement file. The erdosproblems.com page reported no formalized statement.
The Lean development linked on the claim page concerns Theorem 1.1(a)
only. Plasma AI has neither built nor audited it.

## Current assessment

The interpolant has degree at most $n-1$ and uses the roots of $T_n$.
Limit points are finite real subsequential limits at the chosen $x_0$.
In the addition on p. 648 of [Er43c], Erdős states the prescribed-set
result without proof and even allows the singleton $\{+\infty\}$. The
Formulation asks only for subsets of $[-1,1]$. An empty set of finite
limits requires escape in absolute value, with either sign allowed.
The survey [Er67, p. 68] prints $\cos(p/q)$ there. The factor $\pi$
in the Formulation follows [Er43c, p. 647]. The erdosproblems.com
commentary (page last edited 23 January 2026) leaves the intended
range of $x$ uncertain.

**Nonempty sets.** The same node can recur in many rows of the
interpolation scheme. The proof of
[[../library/polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_1_1|Theorem 1.1]]
in the note dated 29 April 2026 groups nodes by the first row in which
they appear and uses Möbius inversion to cancel repetitions. The resulting
continuous function gives prescribed values on selected rows, with
cluster set $A$, and convergence to a single member of $A$ on all
remaining rows.

**The empty set.** For $x_0=\cos(\pi p/q)$ with $p,q$ odd, this is the
fixed-point consequence of
[[../library/polynomials/erdos_1943_corrections_two_papers/theorem|Erdős's corrected divergence theorem]].
Reflection gives the even numerators for odd $q$. At an irrational angle
ratio $\alpha=\arccos(x_0)/\pi$, or a rational one with even reduced
denominator, every continuous $f$ has $f(x_0)$ as a subsequential limit.
For instance, $0$ is a node of every odd row.

**Other readings.** The points admitting any finite cluster value
[[../library/polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_7_1|form a dense set]],
so they cannot form a proper closed subset. A single continuous function
[[../library/polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/proposition_7_2|cannot realize]]
$\{-1,1\}$ at every point. Limits in a function space would require
a separate interpretation of the scalar set $A$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1943_note_farey_series/_index|erdos_1943_note_farey_series]]
- [[../library/polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/_index|anon_2026_chebyshev_lagrange_limit_sets_variants_erdos]]
- [[../library/polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/proposition_7_2|anon_2026_chebyshev_lagrange_limit_sets_variants_erdos / proposition_7_2]]
- [[../library/polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_1_1|anon_2026_chebyshev_lagrange_limit_sets_variants_erdos / theorem_1_1]]
- [[../library/polynomials/anon_2026_chebyshev_lagrange_limit_sets_variants_erdos/theorem_7_1|anon_2026_chebyshev_lagrange_limit_sets_variants_erdos / theorem_7_1]]
- [[../library/polynomials/erdos_1941_divergence_properties_lagrange_interpolation_parabolas/_index|erdos_1941_divergence_properties_lagrange_interpolation_parabolas]]
- [[../library/polynomials/erdos_1941_divergence_properties_lagrange_interpolation_parabolas/theorem_1|erdos_1941_divergence_properties_lagrange_interpolation_parabolas / theorem_1]]
- [[../library/polynomials/erdos_1941_divergence_properties_lagrange_interpolation_parabolas/theorem_2|erdos_1941_divergence_properties_lagrange_interpolation_parabolas / theorem_2]]
- [[../library/polynomials/erdos_1943_corrections_two_papers/_index|erdos_1943_corrections_two_papers]]
- [[../library/polynomials/erdos_1943_corrections_two_papers/theorem|erdos_1943_corrections_two_papers / theorem]]

<!-- END problem library links -->
