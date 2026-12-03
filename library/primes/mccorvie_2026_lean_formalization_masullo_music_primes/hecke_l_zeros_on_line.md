---
name: primes/mccorvie_2026_lean_formalization_masullo_music_primes/hecke_l_zeros_on_line
title: "HeckeLZerosOnLine: the Riemann hypothesis for every unitary Hecke L-function, stated"
desc: |
  A Lean definition, stated and not proved: for every number field K and
  every unitary Hecke character chi of K, every zero with 0 < Re s < 1 of any
  meromorphic continuation of L(s, chi) has real part 1/2. The development
  derives it only from a statement it leaves unproved; the library cites
  only the definition, as a reference form of a hypothesis.
tags: []
sources: []
created: 2026-11-25T15:10:31Z
updated: 2026-11-25T23:56:47Z
---

# HeckeLZerosOnLine: the Riemann hypothesis for every unitary Hecke L-function, stated

[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|Source digest]]

***

**Source.** `def HeckeLZerosOnLine` in `Statements.lean`, at the root of the
development on the
[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]],
read at the card's commit. The file imports only Mathlib, and its docstring
says that this definition and `DedekindZetaZerosOnLine` are "the generality
claimed by Masullo: all number fields, all unitary Hecke characters."

**Read status.** Claims checked: the definition was read against Mathlib's
definitions of `NumberField.HeckeCharacter`, `HeckeCharacter.LFunction`,
`HeckeCharacter.LSeries` and `meromorphicOrderAt` at the Mathlib revision the
development pins (tag `v4.36.0`). It is a statement, and there is no proof of
it to read.

## Statement

For every number field $K$, every Hecke character $\chi$ of $K$ with
$|\chi(x)|=1$ for every $x$, and every function $f:\mathbb C\to\mathbb C$
that is meromorphic on all of $\mathbb C$ and equals $L(s,\chi)$ at every $s$
with $\operatorname{Re}s>1$: every $s$ with $0<\operatorname{Re}s<1$ at which
$f$ has positive order has $\operatorname{Re}s=1/2$.

Here a Hecke character is Mathlib's `NumberField.HeckeCharacter (𝓞 K) K`, a
continuous homomorphism from the idele class group of $K$ to $\mathbb C$, and
$L(s,\chi)$ is `χ.LSeries s`, the $L$-series of Mathlib's
`HeckeCharacter.LFunction χ`: the Euler product, over the finite places $v$
of $K$ at which $\chi$ is unramified (trivial on the local units), of
$(1-\chi_v(\varpi_v)\,\mathrm Nv^{-s})^{-1}$ with $\varpi_v$ a uniformizer at
$v$. The places at which $\chi$ is ramified contribute no factor, and there
are no archimedean factors. Mathlib defines it only as that series, so the
definition speaks of every meromorphic continuation, as the file's docstring
explains.

The definition, quoted from `Statements.lean` (Apache License 2.0, the
development's own text; `HeckeCharacter` and the notation `𝓞 K` for the ring
of integers come from the namespace `NumberField`, opened in the file):

```lean
def HeckeLZerosOnLine : Prop :=
  ∀ (K : Type) [Field K] [NumberField K] (χ : HeckeCharacter (𝓞 K) K), (∀ x, ‖χ x‖ = 1) →
    ∀ f : ℂ → ℂ, MeromorphicOn f Set.univ → (∀ s : ℂ, 1 < s.re → f s = χ.LSeries s) →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → 0 < meromorphicOrderAt f s → s.re = 1 / 2
```

## What it constrains

- **Characters.** Every unitary Hecke character of every number field, in the
  idelic sense, of finite order or not. The trivial character is unramified
  at every place with local values 1, so its $L$-series is that of the
  Dedekind zeta function, and the definition contains the content of
  [[primes/mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line|DedekindZetaZerosOnLine]]
  (this library's reading of Mathlib's definitions, not a Lean theorem read
  here). Characters that are not unitary, Artin $L$-functions of irreducible
  representations of dimension at least 2, and other automorphic
  $L$-functions are outside it.
- **Strip.** Only the zeros with $0<\operatorname{Re}s<1$ of the finite
  $L$-function. The archimedean factors of a unitary character have neither
  zeros nor poles there, so these are also the zeros of the completed
  $L$-function in that strip (this library's reading). The definition says
  nothing about $\operatorname{Re}s\le0$ or $\operatorname{Re}s\ge1$.
- **Counting zeros.** A zero is a point where $f$ has positive order, which
  Mathlib's `meromorphicOrderAt` computes from the values of $f$ near the
  point and not at it; values at poles do not matter, and two continuations
  have the same zeros. Multiplicities are not constrained.
- **Existence.** The definition does not assert that a meromorphic
  continuation exists; it constrains every continuation there is. That
  $L(s,\chi)$ has one is Hecke's classical theorem, not part of the
  definition.

## Standing

Stated, not proved. `Main.lean` states the theorem `heckeLFunction_zeros_re`
with this definition as its type and obtains it from the development's
library; the README says that it rests on `traceFormula_exteriorZeros`, which
the development leaves unproved, so this library takes nothing from that
theorem (see the
[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]]).
The Riemann hypothesis for Dirichlet $L$-functions, a theorem of
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]],
gives this statement for a character only where its $L$-function is, up to
finitely many Euler factors and a shift of $s$ by a real multiple of $i$, a
product of Dirichlet $L$-functions; for every other character it remains a
hypothesis.

## Bears on

This definition is cited below as a reference Lean form of a hypothesis, a
statement and not a proved result. The development is unrefereed and was not
built here, and its main claim rests on a statement it leaves unproved.

- [[../wiki/problems/diophantine_problems/E0940/_index|Problem 940]]:
  [[diophantine_problems/wang_2021_sums_cubes_ratios_conjectures/theorem_1_3|Wang's Theorem 1.3]],
  recorded there as a conditional claim, assumes his Conjecture 1.2 for each
  $L$-function of his list (1.7): automorphy and, in clause (2), no zeros in
  $\operatorname{Re}s>1/2$. It assumes his Conjectures 1.4 and 1.5 as well.
  Of the list, $\zeta(s)$ and $L(s,V)$ fall under this definition. For
  $\zeta(s)$, clause (2) is the Riemann hypothesis, a theorem of
  [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]].
  For the diagonal $F$ of the theorem, $V$ is the Fermat cubic fourfold, and
  by Weil's theorem on Jacobi sums $L(s,V)$ is, up to finitely many Euler
  factors, a product of $L$-functions of unitary Hecke characters of
  $\mathbb Q(\zeta_3)$, among them one of infinite order. The instances of
  this definition at those characters, with the classical nonvanishing on
  $\operatorname{Re}s\ge1$, give clause (2) for $L(s,V)$; the Riemann
  hypothesis for Dirichlet $L$-functions does not reach the factor of
  infinite order, which is not a product of Dirichlet $L$-functions (this
  library's reading, not on Wang's page and not independently reviewed). The
  definition says nothing of $L(s,V_{\mathbf c})$, its tensor, symmetric and
  exterior squares, or automorphy, and Conjectures 1.4 and 1.5 are not
  statements about zeros, so the theorem stays conditional.
- [[../wiki/problems/integer_sequences/E0980/_index|Problem 980]]: the page
  records, as background with no claim page,
  [[number_theory/openai_2026_deterministic_polynomial_factorization_over_prime_fields/proposition_11_3|Proposition 11.3 of the release manuscript on polynomial factorization]],
  conditional on the companion manuscript's zero-free strip for Hecke
  $L$-functions, which the manuscript cites as its Theorem 11.1: for every
  cyclotomic field $K$ containing the twelfth roots of unity and every Hecke
  character $\chi$ of $K$ of finite order, $L_K(s,\chi)$ has no zero in
  $\operatorname{Re}s>1-10^{-6}$, the pole of the trivial character allowed.
  A character of finite order is unitary, so the instances of this definition
  at those characters, with the classical nonvanishing of Hecke $L$-functions
  on $\operatorname{Re}s\ge1$, give that strip: the definition is a stronger
  hypothesis than Theorem 11.1 (this library's reading, not independently
  reviewed). The Riemann hypothesis for Dirichlet $L$-functions gives the
  strip only for the characters named under Standing above. The problem is
  solved by Elliott's accepted full claim, and the proposition concerns
  individual primes, not the average the problem asks for, so nothing about
  the problem changes.
