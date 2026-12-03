---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_zeta_eq_zero_re
title: "riemannZeta_eq_zero_re: the Riemann hypothesis, written out"
desc: |
  Every zero s of the Riemann zeta function with s not equal to -2(n+1) for
  any integer n >= 0 and s not equal to 1 has real part 1/2: the Riemann
  hypothesis with Mathlib's definition unfolded.
created: 2026-11-25T05:15:46Z
updated: 2026-11-26T20:25:07Z
---

***

**Source.** `theorem riemannZeta_eq_zero_re` in `src/Main.lean` of the
development on the
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
with its type `RiemannZetaZerosOnLine` defined in `src/Statements.lean`; the
theorem's name and type and the definition are the same at both of the
card's commits.

**Read status.** Claims checked: the statement was read against the
definition in `src/Statements.lean` and Mathlib's definitions of
`riemannZeta` and `RiemannHypothesis`; the proof was not read, and nothing
was built here.

## Statement

For every complex $s$ with $\zeta(s)=0$, $s\ne-2(n+1)$ for every integer
$n\ge0$, and $s\ne1$: $\operatorname{Re}s=1/2$.

This is the same statement as
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|riemannHypothesis]]
with Mathlib's definition of `RiemannHypothesis` unfolded. The declaration's
header, quoted from `src/Main.lean`, and the header of the definition its
type names, quoted from `src/Statements.lean`, read as follows; the statement
above gives the definition's body in mathematical words.

```lean
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine

def RiemannZetaZerosOnLine : Prop
```

As in Mathlib's definition, the hypothesis $s\ne1$ only excludes the pole,
where Mathlib gives `riemannZeta` a finite value.

## Standing

Accepted on the public verification records named on the source card, without a
rebuild or kernel replay here. For this theorem the record is the kernel checks,
the axiom report and the independent rebuild on Sutherland's page; the joint
certification of the Lean FRO and the Mathlib Initiative covers
`riemannHypothesis`, whose type this theorem's type unfolds.

## Bears on

No problem page cites this form;
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|riemannHypothesis]]
carries the bearings.
