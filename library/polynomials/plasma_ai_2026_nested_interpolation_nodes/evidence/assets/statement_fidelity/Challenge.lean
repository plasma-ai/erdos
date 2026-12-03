module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
public import Mathlib.LinearAlgebra.Lagrange
public import Mathlib.Topology.Baire.Lemmas

/-!
# Erdős Problem 1132: nested interpolation nodes

For distinct nodes `x₁, …, xₙ` in `[-1, 1]`, the Lebesgue function `L_n(x)` is the sum of
the absolute values of the Lagrange basis polynomials at `x`. The first question asks
whether, for the first `n` terms of one infinite sequence of nodes, some
`x ∈ (-1, 1)` satisfies `L_n(x) > (2/π) log n - O(1)` for infinitely many `n`.
[Erdős Problems AI](https://erdosproblems.ai/wiki/problems/polynomials/E1132), a wiki
maintained by Plasma AI, asks for one absolute constant that works for every such sequence.

**Claim.** For the prefixes of every injective sequence of nodes in `[-1, 1]`, the excess
`L_n(x) - (2/π) log n` is unbounded on every tail at every point of a comeager subset of
`(-1, 1)`. In particular, the strict bound holds infinitely often with the same
constant `0` for every sequence.

The definition of the Lebesgue function follows `formal-conjectures`
(`FormalConjectures/ErdosProblems/1132.lean`, commit `1c24583ea0`, Copyright 2026 The Formal
Conjectures Authors, under the Apache License 2.0).
`scripts/StatementCheck.lean` verifies that Mathlib's `Lagrange.basis` gives the same
function as the explicit product formula there and derives the first benchmark proposition.
Row `n` consists of `nodes 0, …, nodes (n - 1)`. For `n = 0` the value is `0`, and Lean's
`Real.log 0 = 0`. These values affect no tail. The comeager set is taken in the subtype
`(-1, 1)` with its subspace topology. Thomas F. Bloom catalogs the questions as
[Erdős Problem 1132](https://www.erdosproblems.com/1132).

The theorem below has a deliberate proof hole. `Solution.lean` supplies the proof,
and Comparator checks that it proves this exact statement.
-/

@[expose] public section

open Filter

namespace Erdos1132

/-- The sum of the absolute values of the cardinal Lagrange polynomials at `t`. -/
noncomputable def lebesgue {n : ℕ} (nodes : Fin n → ℝ) (t : ℝ) : ℝ :=
  ∑ i : Fin n, |(Lagrange.basis Finset.univ nodes i).eval t|

/-- On a comeager subset of the open interval, the excess over `(2/π) log n`
is unbounded along every tail of the nested rows. -/
theorem nested_unbounded_excess (nodes : ℕ → ℝ) (hdistinct : Function.Injective nodes)
    (hbounds : ∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) :
    ∀ᶠ x in residual (Set.Ioo (-1 : ℝ) 1), ∀ M : ℝ, ∀ N : ℕ, ∃ n ≥ N,
      M < lebesgue (fun i : Fin n => nodes i.val) x.val - 2 / Real.pi * Real.log n := by
  sorry

end Erdos1132
