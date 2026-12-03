---
name: primes/mccorvie_2026_lean_formalization_masullo_music_primes/tendsto_split_prime_ideal_zeta_sum_div
title: "tendsto_split_primeIdealZetaSum_div: completely split rational primes have Dirichlet density 1/[L:Q]"
desc: |
  For every number field F with normal closure L over Q, the rational primes
  that split completely in F have Dirichlet density 1/[L:Q], and by the
  companion theorem there are infinitely many. The development contains a
  Lean proof of both, independent of its main claim; it was read as text
  with its import closure and not built here.
tags: []
sources: []
created: 2026-11-25T15:10:31Z
updated: 2026-11-25T23:56:47Z
---

# tendsto_split_primeIdealZetaSum_div: completely split rational primes have Dirichlet density 1/[L:Q]

[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|Source digest]]

***

**Source.** `theorem RiemannMasullo.tendsto_split_primeIdealZetaSum_div` and
its companion
`theorem RiemannMasullo.infinite_rational_primes_splitting_completely` in
`RiemannMasullo/ForMathlib/NumberTheory/NumberField/SplitPrimeDensity.lean`
of the development on the
[[primes/mccorvie_2026_lean_formalization_masullo_music_primes/_index|source card]],
read at the card's commit.

**Read status.** Claims checked: both statements were read against Mathlib's
`NumberField.Set.primeIdealZetaSum` and `NumberField.Set.HasDirichletDensity`
at the Mathlib revision the development pins (tag `v4.36.0`). The development
contains a proof of each, read as text and not built here; no step of it was
checked.

## Statement

Let $F$ be a number field and $L$ the normal closure of $F$ over $\mathbb Q$,
taken inside an algebraic closure of $F$. Let $P_F$ be the set of rational
primes $p$ such that every prime of the ring of integers of $F$ above $p$ has
ramification index 1 and inertia degree 1 over $p$: the primes that split
completely in $F$. Then

$$
\lim_{s\to1^+}\frac{\sum_{p\in P_F}p^{-s}}{\sum_p p^{-s}}
=\frac1{[L:\mathbb Q]},
$$

with $s$ real and both sums over rational primes; that is, $P_F$ has
Dirichlet density $1/[L:\mathbb Q]$. The companion theorem says that $P_F$ is
infinite.

In Lean the rational primes are the nonzero prime ideals of the ring of
integers of $\mathbb Q$, whose absolute norms are the primes themselves, and
the ratio is the one in Mathlib's `NumberField.Set.HasDirichletDensity` for
the field $\mathbb Q$, written out rather than named. The two declarations,
quoted from `SplitPrimeDensity.lean` without their proofs (Apache License
2.0, the development's own text; `Primes(K)` is notation the file defines for
`HeightOneSpectrum (𝓞 K)`, the nonzero prime ideals of the ring of integers
of `K`):

```lean
theorem tendsto_split_primeIdealZetaSum_div (F : Type*) [Field F] [NumberField F] :
    Tendsto (fun s ↦ Set.primeIdealZetaSum {p : Primes(ℚ) |
      ∀ v : Primes(F), v.under (𝓞 ℚ) = p →
        v.asIdeal.ramificationIdx (𝓞 ℚ) = 1 ∧ v.asIdeal.inertiaDeg (𝓞 ℚ) = 1} s /
      Set.primeIdealZetaSum (univ : Set (Primes(ℚ))) s) (𝓝[>] 1)
        (𝓝 (1 / (Module.finrank ℚ (normalClosure ℚ F (AlgebraicClosure F)) : ℝ)))

theorem infinite_rational_primes_splitting_completely (F : Type*) [Field F] [NumberField F] :
    {p : Primes(ℚ) | ∀ v : Primes(F), v.under (𝓞 ℚ) = p →
      v.asIdeal.ramificationIdx (𝓞 ℚ) = 1 ∧ v.asIdeal.inertiaDeg (𝓞 ℚ) = 1}.Infinite
```

**What it does not say.** The density is a Dirichlet density; the theorem
does not state a natural density. The degree $[L:\mathbb Q]$ appears as
Mathlib's `Module.finrank` of the normal closure, and the theorem computes it
for no field. Only complete splitting is covered, not the primes of another
Frobenius class, so this is the identity-class case of the Chebotarev
density theorem, not the theorem in general. The density is taken over all
rational primes, and the theorem says nothing about the split primes among
the prime divisors of a given integer or sequence. It gives no error term
and no uniformity in $F$.

## Record of the static reading

**Proof pointer.** The file's own outline, restated: for a Galois extension
$E/K$ of number fields, the sum of $\mathrm N\mathfrak P^{-s}$ over the
primes of $E$ differs by a bounded amount from $[E:K]$ times the sum over the
primes of $K$ that split completely, since the ramified primes and the
unramified primes of residue degree at least 2 contribute a bounded amount;
both full sums are $-\log(s-1)+O(1)$ as $s\to1^+$, from the simple pole of
the Dedekind zeta function, whose residue Mathlib supplies; and a prime
splits completely in $F$ exactly when it splits completely in the normal
closure $L$, to which this is applied with $K=\mathbb Q$. The companion
follows because a finite set of primes has bounded sum and hence density 0,
not $1/[L:\mathbb Q]$.

**Import closure inside the repository.** `SplitPrimeDensity.lean` imports one
module of the repository,
`RiemannMasullo.ForMathlib.NumberTheory.NumberField.DedekindZeta`, which
imports one more, `RiemannMasullo.ForMathlib.NumberTheory.EulerProduct.Basic`
(an Euler product for absolutely summable multiplicative weights), which
imports only Mathlib. Every other import of the three modules is a Mathlib
module. The closure is these three modules, and it does not reach
`traceFormula_exteriorZeros` or any other part of the route to the
development's main claim.

**Token scan.** None of `sorry`, `admit`, `axiom`, `native_decide`, `extern`,
`opaque`, `unsafe` and `implemented_by` occurs in the three files, in code
or in comments.

**What was not done.** Nothing was built here: no kernel check, no axiom
report and no check of Mathlib or of the toolchain was made, and no build or
continuous-integration record of the commit was consulted. The scan cannot
show that the files compile at the commit or that Lean accepts the proof; it
shows only that none of those escape hatches appears in the text of the
closure inside the repository. The development contains a proof of both
theorems; it is not built here, and the library records it as an outside
Lean proof read statically.

## Bears on

The development contains a Lean proof of this theorem, read as text and not
built here. The development is unrefereed, and its main claim rests on a
statement it leaves unproved, which the theorem's import closure does not
reach.

- [[../wiki/research/erdos_940/cubic_split_prime_counts|The research page on split prime factors of typical cubic outputs]],
  under [[../wiki/problems/diophantine_problems/E0940/_index|Problem 940]]:
  its prime set $\mathcal P$ is the set of completely split primes of the
  splitting field $L$ of $T^3-2$, of degree six, and its first-moment step
  uses
  $\sum_{p\le Z,\,p\in\mathcal P}1/p=\frac16\log\log Z+O(1)$, from Chebotarev.
  Applied to $L$, its own normal closure, the theorem gives $\mathcal P$
  Dirichlet density $1/[L:\mathbb Q]=1/6$, the degree supplied separately. A
  Dirichlet density gives the sum as $(\frac16+o(1))\log\log Z$, not with the
  error $O(1)$, which needs Chebotarev's theorem with an error term. That is
  less than the page states, but its conclusion (1) needs only the weaker
  form: with $o(\log\log N)$ in place of $O(1)$ in its (3), the page's
  Chebyshev step still gives (1) (this library's reading, not independently
  reviewed). The theorem gives none of the page's other inputs, the Hasse
  bound and the residue-box counts, and the page does not cite it.
