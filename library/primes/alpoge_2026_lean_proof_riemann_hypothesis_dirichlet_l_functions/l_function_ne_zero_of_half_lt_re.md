---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re
title: "LFunction_ne_zero_of_half_lt_re: no Dirichlet L-function vanishes in Re s > 1/2"
desc: |
  For every modulus N >= 1, every Dirichlet character chi mod N and every s
  with Re s > 1/2, L(s, chi) is nonzero, except for the trivial character at
  its pole s = 1; in particular no Dirichlet L-function has a real zero in
  (1/2, 1).
created: 2026-11-25T05:15:46Z
updated: 2026-12-05T03:47:43Z
---

***

**Source.** `theorem LFunction_ne_zero_of_half_lt_re` in `src/Main.lean` of
the development on the
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
with its type `DirichletLNonvanishingRightOfHalf` defined in
`src/Statements.lean`; the theorem's name and type and the definition are
the same at both of the card's commits.

**Read status.** Claims checked: the statement was read against the
definition in `src/Statements.lean` and Mathlib's definitions of
`DirichletCharacter.LFunction` and `riemannZeta`; the proof was not read,
and nothing was built here.

## Statement

For every integer $N\ge1$, every Dirichlet character $\chi$ modulo $N$ with
complex values and every complex $s$ with $\operatorname{Re}s>1/2$,
$L(s,\chi)\ne0$ unless $\chi$ is the trivial character and $s=1$. Here
$L(s,\chi)$ is Mathlib's `DirichletCharacter.LFunction χ s`, the function on
$\mathbb C$ that equals $\sum_{n\ge1}\chi(n)n^{-s}$ for
$\operatorname{Re}s>1$ and continues it elsewhere: for an imprimitive $\chi$
it is the $L$-function of $\chi$ itself, and for $N=1$ it is the Riemann
zeta function. In particular no Dirichlet $L$-function has a real zero in
$(1/2,1)$.

The declaration's header, quoted from `src/Main.lean`, and the header of the
definition its type names, quoted from `src/Statements.lean`, read as follows;
the statement above gives the definition's body in mathematical words.

```lean
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf

def DirichletLNonvanishingRightOfHalf : Prop
```

## Standing

Accepted on the public verification records named on the source card,
without a rebuild or kernel replay here. For this theorem the record is the
kernel checks, the axiom report and the independent rebuild on Sutherland's
page; the joint certification of the Lean FRO and the Mathlib Initiative
does not discuss it.

## Bears on

- [[../wiki/problems/integer_sequences/E0770/_index|Problem 770]]: Plasma
  AI's text of 12 October 2026
  ([[../wiki/problems/integer_sequences/E0770/claims/2026_10_12_plasma_ai|its claim page]])
  and a Zenodo note of 24 October 2026 under the name Dr Vengy
  ([[../wiki/problems/integer_sequences/E0770/claims/2026_10_24_dr_vengy|its claim page]])
  state $h(n)\le\max\{P(n),\lceil C(\log n)^8\rceil\}$ for large $n$, and so
  the answer yes to the third question for every fixed $\epsilon>0$,
  assuming that no Dirichlet $L$-function vanishes in
  $\operatorname{Re}s>7/8$; this theorem contains that hypothesis, so both
  are pending partial claims without it, and neither argument was checked
  here. Steven Enamakel's repository erdos-770
  ([[../wiki/problems/integer_sequences/E0770/claims/2026_11_24_enamakel|its claim page]])
  states $h(n)\le\max\{P(n),\lceil420(\log n)^2\rceil\}$ for every $n\ge2$
  and the third question, with a Lean proof, not built here, that in one
  form applies this theorem. The problem stays open.
- [[../wiki/problems/integer_sequences/E1204/_index|Problem 1204]]:
  Granville's accepted conditional claim assumes infinitely many Siegel
  zeros. That hypothesis is false: the Lean proof of this theorem is accepted
  in this record and gives the generalized Riemann hypothesis for Dirichlet
  $L$-functions, under which no Dirichlet $L$-function has a real zero above
  $1/2$, so there are no Siegel zeros. Granville's result is therefore true
  and decides nothing about
  [[../wiki/problems/integer_sequences/E1204/_index|Problem 1204]].
- [[../wiki/problems/primes/E0855/_index|Problem 855]]: Granville's
  Siegel-zero interval constructions rest on the same hypothesis, which is
  false (see the Problem 1204 row), and decide nothing about the problem.
