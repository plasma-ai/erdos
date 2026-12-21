---
name: polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction/erdos_1133
title: Erdos1133.erdos_1133
desc: |
  The Lean theorem states that for every norm bound, some bounded labels
  force every polynomial matching almost all indices to exceed the bound
  if its degree is below $(1+\epsilon)n$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.**
[[polynomials/peilinliu66_dev_2026_robust_polynomial_interpolation_obstruction/_index|peilinliu66-dev]],
[Erdos1133/Main.lean](https://github.com/peilinliu66-dev/jsp940-erdos1133-formalization/blob/83ab7d38a4abbdfc1c9509cfbb7b49514cca217e/Erdos1133/Main.lean),
lines 17–26. The proposition `RobustInterpolation` in
`Erdos1133/Statement.lean` gives the same statement.

**Statement.** For every $C>0$ there are $\epsilon>0$ and $n_0$ such
that whenever $n\ge n_0$ and $x_1,\ldots,x_n\in[-1,1]$, there exist
$y_1,\ldots,y_n\in[-1,1]$ with the following property. If a real polynomial
$P$ has degree below $(1+\epsilon)n$ and $P(x_i)=y_i$ at least
$(1-\epsilon)n$ times, then $|P(z)|>C$ for some $z\in[-1,1]$. Matches are
counted by index, including repetitions.

**Proof pointer.** The proof applies
`robustInterpolation_of_finiteObstructions` to a finite obstruction in
Bernstein space. Section 3 of `PROOF_GUIDE.md` puts $D=(1+\epsilon)n$
and sends $x_i$ to $(D/\pi)\arccos x_i$. More than $\epsilon n$ disjoint
groups are short enough for the obstruction. A bounded interpolant pulled
back by $z\mapsto\cos(\pi z/D)$ would have to miss a label in each group.

**Read status.** Claims checked. The statement, the deduction in `Main.lean`
and the guide were read. The analytic estimates were not verified.

## Bears on

- [[../wiki/problems/polynomials/E1133/_index|Problem 1133]] asks for
  exactly this obstruction. A complex polynomial matching real labels would
  have a real part matching at least those labels, of no higher degree or
  norm. The development therefore covers the qualitative question. The
  theorem does not state Yang's estimates for nonzero tolerance.
