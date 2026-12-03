---
name: primes/mccorvie_2026_lean_formalization_masullo_music_primes/dedekind_zeta_zeros_on_line
title: "DedekindZetaZerosOnLine: the Riemann hypothesis for every Dedekind zeta function, stated"
desc: |
  A Lean definition, stated and not proved: for every number field K, every
  zero with 0 < Re s < 1 of any meromorphic continuation of the Dedekind zeta
  function of K has real part 1/2. The development derives it only from a
  statement it leaves unproved; the library cites only the definition, as a
  reference form of a hypothesis.
tags: []
sources: []
created: 2026-11-25T15:10:31Z
updated: 2026-11-26T00:14:25Z
---

# DedekindZetaZerosOnLine: the Riemann hypothesis for every Dedekind zeta function, stated

[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|Source digest]]

***

**Source.** `def DedekindZetaZerosOnLine` in `Statements.lean`, at the root of
the development on the
[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]],
read at the card's commit. The file imports only Mathlib, and its docstring
says that this definition and `HeckeLZerosOnLine` are "the generality claimed
by Masullo: all number fields, all unitary Hecke characters."

**Read status.** Claims checked: the definition was read against Mathlib's
definitions of `NumberField.dedekindZeta` and `meromorphicOrderAt` at the
Mathlib revision the development pins (tag `v4.36.0`). It is a statement, and
there is no proof of it to read.

## Statement

For every number field $K$ and every function $f:\mathbb C\to\mathbb C$ that
is meromorphic on all of $\mathbb C$ and equals $\zeta_K(s)$ at every $s$ with
$\operatorname{Re}s>1$: every $s$ with $0<\operatorname{Re}s<1$ at which $f$
has positive order has $\operatorname{Re}s=1/2$. Here $\zeta_K$ is Mathlib's
`NumberField.dedekindZeta K`, the $L$-series $\sum_{n\ge1}a_nn^{-s}$ whose
coefficient $a_n$ is the number of ideals of norm $n$ in the ring of integers
of $K$. Mathlib defines it only as that series, so the definition speaks of
every meromorphic continuation instead of a named function, as the file's
docstring explains.

The definition, quoted from `Statements.lean` (Apache License 2.0, the
development's own text; `dedekindZeta` is `NumberField.dedekindZeta`, opened
in the file):

```lean
def DedekindZetaZerosOnLine : Prop :=
  ∀ (K : Type) [Field K] [NumberField K] (f : ℂ → ℂ),
    MeromorphicOn f Set.univ → (∀ s : ℂ, 1 < s.re → f s = dedekindZeta K s) →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → 0 < meromorphicOrderAt f s → s.re = 1 / 2
```

## What it constrains

- **Fields.** Every number field, abelian over $\mathbb Q$ or not, and the
  Dedekind zeta function itself: no $L$-function of a character or of a
  representation enters.
- **Strip.** Only the zeros with $0<\operatorname{Re}s<1$. The definition says
  nothing about $\operatorname{Re}s\le0$, where $\zeta_K$ has its trivial
  zeros, or about $\operatorname{Re}s\ge1$. By classical theorems ($\zeta_K$
  has no zeros on $\operatorname{Re}s=1$, and its functional equation leaves
  only trivial zeros on $\operatorname{Re}s=0$) the zeros it covers are the
  nontrivial zeros of $\zeta_K$, so on this library's reading it is the
  Riemann hypothesis for every Dedekind zeta function in its classical form;
  those theorems are not part of the definition.
- **Counting zeros.** A zero is a point where $f$ has positive order.
  Mathlib's `meromorphicOrderAt` computes the order from the values of $f$
  near the point and not at it, so a value that a continuation takes at a pole
  or at any single point does not matter, and by the identity theorem two
  continuations have the same zeros. Multiplicities are not constrained.
- **Existence.** The definition does not assert that a meromorphic
  continuation exists; it constrains every continuation there is. That
  $\zeta_K$ has one is Hecke's classical theorem, not part of the definition.

## Standing

Stated, not proved. `Main.lean` states the theorem `dedekindZeta_zeros_re`
with this definition as its type and obtains it from the development's
library; the README says that it rests on `traceFormula_exteriorZeros`, which
the development leaves unproved, so this library takes nothing from that
theorem (see the
[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]]).
Its restriction to number fields abelian over $\mathbb Q$ follows from the
Riemann hypothesis for every Dirichlet $L$-function, a theorem of
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the Lean proof of the Riemann hypothesis for Dirichlet L-functions]],
through the classical factorization of their zeta functions; for every other
number field it remains a hypothesis. A result that assumes the Riemann
hypothesis for the Dedekind zeta functions of some family of number fields
assumes the restriction of this statement to that family.

## Bears on

This definition is cited below as a reference Lean form of a hypothesis, a
statement and not a proved result. The development is unrefereed and was not
built here, and its main claim rests on a statement it leaves unproved.

- [[../wiki/problems/factorials_binomials/E0478/_index|Problem 478]]:
  [[factorials_binomials/klurman_2017_distribution_factorials_modulo/theorem_3_2|Klurman and Munsch's Theorem 3.2]]
  assumes GRH, and its page records that the proof uses it for the error
  term of the prime ideal theorem in the fields $K_n=\mathbb Q(\alpha)$,
  $\alpha$ a root of $f_n(t)=t(t+1)\cdots(t+n-1)-1$, for every $n$ up to
  about $x^{1/4}/\log x$. That error term is the one the Riemann hypothesis
  for the Dedekind zeta function of $K_n$ gives, so the restriction of this
  definition to the fields $K_n$ is the hypothesis the proof uses.
  [[factorials_binomials/klurman_2017_distribution_factorials_modulo/corollary_3_3|Corollary 3.3]],
  which the paper says Theorem 3.2 implies, assumes the same. The paper's bound
  (2), recorded on the corollary's page, is a third conditional result: it
  applies the method of [BLSS05], which works in the splitting fields of the
  $f_n$ (Remark 3.4 on that page), with the GRH error term in Chebotarev's
  theorem, and the restriction of this definition to those fields gives that
  error term. Neither family is abelian over $\mathbb Q$ in general: the
  substitution $t=u-1$ turns $f_3$ into $u^3-u-1$, of discriminant $-23$, so
  $K_3$ is a cubic field that is not Galois and the splitting field of $f_3$
  has Galois group $S_3$. The Riemann hypothesis for Dirichlet $L$-functions
  does not supply the hypothesis, and the three results stay conditional
  (this library's reading, not independently reviewed). Their bounds, on
  average over $p\le x$ or for infinitely many $p$, are far below the roughly
  $p/e$ missed classes the problem's asymptotic predicts, and no claim page
  rests on them.
