import Erdos1132.SecondQuestion

/-!
# The development's theorem proves the corpus statement, copied verbatim

Support file of a statement-fidelity review. The namespace `E1132Q2Copy` holds the definition
and the target statement of the corpus file `Erdos1132/SecondQuestionChallenge.lean`, copied
character for character (only the namespace name and the proof differ). The proof is the
development's theorem `Erdos1132.nested_sharp_limsup`, applied with no other step, so the file
compiles only if that theorem's type is the copied statement up to unfolding of the copied
definition. A second theorem checks that the copied definition and the development's
`Erdos1132.lebesgue` are the same function by `rfl`.
-/

open Filter MeasureTheory

namespace E1132Q2Copy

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
          ((lebesgue (fun i : Fin n => nodes i.val) x / Real.log (n : ℝ) : ℝ) : EReal)) atTop :=
  Erdos1132.nested_sharp_limsup nodes hdistinct hbounds

theorem lebesgue_agrees : @lebesgue = @Erdos1132.lebesgue := rfl

end E1132Q2Copy

set_option pp.fullNames true in
#check @E1132Q2Copy.nested_sharp_limsup
