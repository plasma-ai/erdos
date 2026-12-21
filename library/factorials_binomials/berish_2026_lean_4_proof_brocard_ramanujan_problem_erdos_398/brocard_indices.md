---
name: factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/brocard_indices
title: "Brocard.indices: n! + 1 is a square exactly for n = 4, 5 and 7"
desc: |
  The set of natural numbers n for which n! + 1 is a square is {4, 5, 7},
  and with the companion Brocard.pairs the solutions (n, m) are (4, 5), (5,
  11) and (7, 71). The development contains a Lean proof of both from
  OpenAI's Lean development for Beal's conjecture; read as text and not
  built here.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

The set of natural numbers $n$ such that $n!+1=m^2$ for some natural number
$m$ is $\{4,5,7\}$. The companion theorem `Brocard.pairs` says that for
natural numbers $n$ and $m$, $n!+1=m^2$ holds exactly when $(n,m)$ is
$(4,5)$, $(5,11)$ or $(7,71)$. Natural numbers include $0$, and $0!+1$ and
$1!+1$ are not squares.

This is
[[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]], which
asks whether $n=4,5,7$ are the only solutions of $n!=x^2-1$, with the answer
yes: an integer $x$ gives the natural number $m=|x|$. It is also the Formal
Conjectures statement of the problem: `Erdos398.erdos_398` in
`FormalConjectures/ErdosProblems/398.lean`, at commit
`91804c04e56b45f7b1a8c398737b9df77a3118d8` of
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures),
states `{n | ∃ m, n ! + 1 = m ^ 2} = {4, 5, 7}` with $n$ and $m$ natural
numbers, the same proposition in other notation, and the development's
`external/Verify398.lean` assigns `Brocard.indices` to that type. The two
theorems, quoted from `Solution.lean` (Apache License 2.0):

```lean
theorem indices :
    {n : ℕ | ∃ m : ℕ, n.factorial + 1 = m ^ 2} = {4, 5, 7} :=
  Kernel.of_spectral Spectral.inequality

theorem pairs (n m : ℕ) : n.factorial + 1 = m ^ 2 ↔
    (n = 4 ∧ m = 5) ∨ (n = 5 ∧ m = 11) ∨ (n = 7 ∧ m = 71) :=
  Kernel.fiber_classification_of_comparison
    (FiberCalc.signed_of_global
      (Cyclic.global_of_spectral Spectral.inequality Cyclic.localBridge)) n m
```

Both are in the namespace `Brocard`; `Spectral.inequality`,
`Cyclic.global_of_spectral` and `Cyclic.localBridge` are OpenAI's, in the
namespace `OAI.NumberTheory.Beal`, which the file opens.

**Source.** `theorem Brocard.indices` and `theorem Brocard.pairs` in
`Solution.lean` of the archive of Berish's Zenodo record, version 1.0.0, on
the
[[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|source card]].

**Read status.** Claims checked: both statements were read against the
problem's statement and the Formal Conjectures statement at the commit
above. The development contains a proof of each, read as text and not built
here; no step of it was checked.

## Proof pointer

*The chain.* `Brocard.Kernel.of_spectral` (`Brocard/FromSpectral.lean`)
applies `exact_of_signed` (`Brocard/End.lean`) to
`FiberCalc.signed_of_global (global_of_spectral s localBridge)`, so the
inputs from OpenAI that supply the height inequality `Global Shape.Local` are
its theorems `Spectral.inequality` and `Cyclic.localBridge`, joined by
`Cyclic.global_of_spectral`. `Brocard/FiberLocal.lean` and
`Brocard/FiberGlobal.lean` also use other definitions and lemmas of OpenAI's
development, such as `HasPrimeSum` (`Cyclic/PrimeSum.lean`) and the file
`Cyclic/FiberNumbers.lean`. `signed_of_global`
(`Brocard/FiberGlobal.lean`) turns the inequality into `SignedBound`
(`Brocard/Sharp.lean`), Proposition 2 of Berish's note for $X$ with $|X|$
and $|X-1|$ dividing $n!$
([[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/proposition_2|proposition_2]]).

*The cutoff.* `fiber_cutoff` (`Brocard/End.lean`) splits a solution with
$n\ge49{,}152$ into $U=V+1$ with $4UV=n!$, applies `SignedBound` to $U$ and
$-V$ through `finish` (`Brocard/Sharp.lean`), and bounds the weighted loss
by `cost_upper` (`Brocard/Weight.lean`), $1.23n+6(1+\log n)$, which gives a
contradiction.

*The finite range.* `Brocard.Cert.small` (`Brocard/Windows.lean`) states
that $n<49{,}152$ and $n!+1=m^2$ force $n\in\{4,5,7\}$. It joins 64 windows
of 768 indices, each closed by `decide +kernel` with one modulus, the
product of the 18 moduli the note prints, by `Brocard.Cert.join`
(`Brocard/Check.lean`). `pairs` adds the uniqueness of the natural square
root.

## Record of the static reading

**Import closure.** `Solution.lean` imports `Brocard.FromSpectral` and
OpenAI's `SpectralBound.Inequality`; the eight files under `Brocard/` and
806 OpenAI files under `OAI/` make up the rest of the development, and the
author's replay record reports 785 OpenAI modules and the 8 Brocard modules
among the dependencies of the two theorems. The 806 OpenAI files are
identical to those at commit `d8a83e95f2784780115951f4e26343f0de305676` of
[openai/math](https://github.com/openai/math), as the source card records.

**Token scan.** In all 818 Lean files of the archive there is no `sorry`,
`native_decide`, `implemented_by`, `@[extern]`, `@[csimp]` or
`ofReduceBool`, no `axiom` declaration and no `unsafe` declaration; the
source card lists the incidental matches and two `opaque` definitions in
OpenAI's files.

**Reported checks.** `Verification.md`, the author's record of 15 December
2026 on Lean 4.34.1, reports that both theorems depend on `propext`,
`Classical.choice` and `Quot.sound` only and pass a kernel replay from an
empty environment, and that the type check against `Erdos398.erdos_398`
passed. These are the author's reports.

**What was not done.** Nothing was built here: no compilation, no kernel
check and no axiom report were made, and the certificate residues were not
recomputed. The scan shows only that the listed escape hatches do not
appear in the text.

## Dependencies

OpenAI's Lean development for Beal's conjecture at the commit above,
through `Spectral.inequality`, `Cyclic.localBridge`,
`Cyclic.global_of_spectral` and the definition `Cyclic.Global`
([[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|cyclic_global]]),
which is unrefereed. Mathlib at the revision the archive pins, and Lean
`v4.34.1`. The paper form of the argument is
[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/theorem_1|Theorem 1]]
of version 2 of Berish's note.

## Bears on

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  theorem is the problem's Formal Conjectures statement with the answer yes.
  The development contains a Lean proof of it from OpenAI's development,
  read as text and not built here.
