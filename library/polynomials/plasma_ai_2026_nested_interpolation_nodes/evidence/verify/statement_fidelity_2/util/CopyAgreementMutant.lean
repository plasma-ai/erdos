import Erdos1132.SecondQuestion

/-!
# A mutant of `CopyAgreement.lean` that must fail to compile

Support file of a statement-fidelity review. It is `CopyAgreement.lean` with one change: the
measure in the conclusion is Lebesgue measure restricted to the closed interval `[-1, 1]`
instead of the open interval `(-1, 1)`. The two restricted measures are equal as measures, but
the statements are not the same term, so applying the development's theorem with no other step
must fail. The file shows that the agreement check has an input on which it fails.
-/

open Filter MeasureTheory

namespace E1132Q2Mutant

/-- The sum of the absolute values of the cardinal Lagrange polynomials at `t`. -/
noncomputable def lebesgue {n : ℕ} (nodes : Fin n → ℝ) (t : ℝ) : ℝ :=
  ∑ i : Fin n, |(Lagrange.basis Finset.univ nodes i).eval t|

/-- The mutated statement: `Set.Icc` in place of `Set.Ioo` in the measure. -/
theorem nested_sharp_limsup (nodes : ℕ → ℝ) (hdistinct : Function.Injective nodes)
    (hbounds : ∀ i, nodes i ∈ Set.Icc (-1 : ℝ) 1) :
    ∀ᵐ x ∂volume.restrict (Set.Icc (-1 : ℝ) 1),
      ((2 / Real.pi : ℝ) : EReal) ≤
        limsup (fun n : ℕ =>
          ((lebesgue (fun i : Fin n => nodes i.val) x / Real.log (n : ℝ) : ℝ) : EReal)) atTop :=
  Erdos1132.nested_sharp_limsup nodes hdistinct hbounds

end E1132Q2Mutant
