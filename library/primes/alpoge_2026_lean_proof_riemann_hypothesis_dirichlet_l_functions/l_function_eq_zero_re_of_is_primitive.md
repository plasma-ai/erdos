---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re_of_is_primitive
title: "LFunction_eq_zero_re_of_isPrimitive: the Riemann hypothesis for primitive Dirichlet L-functions"
desc: |
  For every modulus N >= 1 and every primitive Dirichlet character chi mod N,
  every zero of L(s, chi) with 0 < Re s < 1 has real part 1/2: the primitive
  case of LFunction_eq_zero_re.
created: 2026-11-25T05:15:46Z
updated: 2026-11-26T20:25:07Z
---

***

**Source.** `theorem LFunction_eq_zero_re_of_isPrimitive` in `src/Main.lean`
of the development on the
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
with its type `PrimitiveDirichletLZerosOnLine` defined in
`src/Statements.lean`; the theorem's name and type and the definition are
the same at both of the card's commits.

**Read status.** Claims checked: the statement was read against the
definition in `src/Statements.lean` and Mathlib's definitions of
`DirichletCharacter.LFunction` and `DirichletCharacter.IsPrimitive`; the
proof was not read, and nothing was built here.

## Statement

For every integer $N\ge1$, every primitive Dirichlet character $\chi$ modulo
$N$ with complex values and every complex $s$ with $0<\operatorname{Re}s<1$
and $L(s,\chi)=0$, $\operatorname{Re}s=1/2$. A character is primitive in
Mathlib's sense, `DirichletCharacter.IsPrimitive`, when its conductor equals
its modulus. This is the case of primitive $\chi$ of
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|LFunction_eq_zero_re]],
with $L(s,\chi)$ as there.

The declaration's header, quoted from `src/Main.lean`, and the header of the
definition its type names, quoted from `src/Statements.lean`, read as follows;
the statement above gives the definition's body in mathematical words.

```lean
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine

def PrimitiveDirichletLZerosOnLine : Prop
```

## Standing

Accepted on the public verification records named on the source card,
without a rebuild or kernel replay here. For this theorem the record is the
kernel checks, the axiom report and the independent rebuild on Sutherland's
page; the joint certification of the Lean FRO and the Mathlib Initiative
does not discuss it.

## Bears on

No problem page cites this form;
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|LFunction_eq_zero_re]]
carries the bearings.
