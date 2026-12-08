module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
public import Mathlib.Data.EReal.Basic
public import Mathlib.LinearAlgebra.Lagrange
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.Order.LiminfLimsup

/-!
# Erdős Problem 1132: the second question for sequence prefixes

For distinct nodes `x₁, …, xₙ` in `[-1, 1]`, the Lebesgue function `L_n(x)` is the sum of
the absolute values of the Lagrange basis polynomials at `x`. The second question asks
whether, for the first `n` terms of one infinite sequence of nodes,
`limsup_{n → ∞} L_n(x) / log n ≥ 2/π` for almost every `x ∈ (-1, 1)`.

This statement file belongs to the library card that holds the `plasma-ai/erdos-1132` tree,
not to the tree. The tree's own `Challenge.lean` states only its first-question theorem, so
Comparator and the kernel replay check `Erdos1132.nested_sharp_limsup`, which the tree proves
in `Erdos1132/SecondQuestion.lean`, against this file. The definition of `lebesgue` is the
one the tree's `Challenge.lean` and `Erdos1132/Statement.lean` give.

Row `n` consists of `nodes 0, …, nodes (n - 1)`. Rows `0` and `1` divide by
`Real.log 0 = Real.log 1 = 0`, which Lean's real division sends to `0`; on the tail `n ≥ 2`
the quotient is ordinary division, and the limsup depends only on that tail. The quotient is
formed in `ℝ` and the limsup taken in `EReal`, so an unbounded sequence has limsup `⊤`. The
measure is Lebesgue measure restricted to `(-1, 1)`.

The theorem below has a deliberate proof hole.
-/

@[expose] public section

open Filter MeasureTheory

namespace Erdos1132

/-- The sum of the absolute values of the cardinal Lagrange polynomials at `t`. -/
noncomputable def lebesgue {n : ℕ} (nodes : Fin n → ℝ) (t : ℝ) : ℝ :=
  ∑ i : Fin n, |(Lagrange.basis Finset.univ nodes i).eval t|

/-- For the prefixes of every injective sequence of nodes in `[-1, 1]`, the limsup of
`L_n(x) / log n` is at least `2/π` for almost every `x ∈ (-1, 1)`. -/
theorem nested_sharp_limsup (nodes : ℕ → ℝ) (hdistinct : Function.Injective nodes)
    (hbounds : ∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) :
    ∀ᵐ x ∂volume.restrict (Set.Ioo (-1 : ℝ) 1),
      ((2 / Real.pi : ℝ) : EReal) ≤
        limsup (fun n : ℕ =>
          ((lebesgue (fun i : Fin n => nodes i.val) x / Real.log (n : ℝ) : ℝ) : EReal)) atTop := by
  sorry

end Erdos1132
