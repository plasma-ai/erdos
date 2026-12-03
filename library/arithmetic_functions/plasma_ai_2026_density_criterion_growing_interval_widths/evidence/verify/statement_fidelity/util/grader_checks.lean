import Solution
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Data.Nat.PrimeFin
import Mathlib.Data.Nat.Totient
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Order.Interval.Finset.Nat

/-!
Grader's checks for the statement-fidelity review of the Problem 122 targets.

* The imports: `Solution` together with the five Mathlib modules that
  `Challenge.lean` imports. The file compiles only if no module in the closure
  of `Solution` declares, under a name that the closure of those five modules
  also declares, a different constant. So every Mathlib or core name in the
  targets denotes the same declaration in the environment of `Solution` as in
  that of `Challenge.lean`; the reviewer's `pp.all` comparison shows that the
  two files use the same names.
* The `#eval` lists every constant outside `Erdos122` that the six definitions
  (types and bodies) and the eight targets (types) use, as `Solution` states
  them, with the module that declares it.
* `densityZero_of_subset`: a set contained, up to an initial segment, in a set
  of density zero has density zero.
* `not_admissible_of_small_on_dense`, `clustering_of_small_on_dense`,
  `criterion_of_small_on_dense`: if `f` is at most `M` on a set that does not
  have density zero, then no width is admissible for `f`, so `f` clusters
  vacuously, and `f` also satisfies `Criterion`, through starts at which no
  integer width lies in the range. This extends the bounded case to every `f`
  that is bounded on a set of positive upper density.
-/

open Erdos122

namespace Erdos122Grader

open Lean in
#eval show CoreM Unit from do
  let roots : List Name := [`Erdos122.DensityZero, `Erdos122.hits, `Erdos122.Admissible,
    `Erdos122.Clustering, `Erdos122.obstructions, `Erdos122.Criterion,
    `Erdos122.width_classification, `Erdos122.omega_not_clustering,
    `Erdos122.big_omega_not_clustering, `Erdos122.totient_not_clustering,
    `Erdos122.sigma_not_clustering, `Erdos122.tau_not_clustering,
    `Erdos122.exists_clustering_below, `Erdos122.monotone_not_clustering]
  let mut used : Array Name := #[]
  for r in roots do
    let info ← getConstInfo r
    let es : List Expr := match info with
      | .defnInfo d => [d.type, d.value]
      | _ => [info.type]
    for e in es do
      for c in e.getUsedConstants do
        unless used.contains c do
          used := used.push c
  let mut lines : Array String := #[]
  for c in used do
    unless (`Erdos122).isPrefixOf c do
      let m ← findModuleOf? c
      lines := lines.push s!"{c} {m.getD `none}"
  let sorted := lines.qsort (fun a b => decide (a < b))
  logInfo m!"{sorted.size} constants\n{String.intercalate "\n" sorted.toList}"

/-- A set contained, up to the initial segment `[0, K)`, in a set of density
zero has density zero. -/
theorem densityZero_of_subset {S T : Set ℕ} (hS : DensityZero S) (K : ℕ)
    (hsub : ∀ u : ℕ, u ∈ T → u ∈ S ∨ u < K) : DensityZero T := by
  classical
  intro k
  obtain ⟨N, hN⟩ := hS (2 * k)
  refine ⟨max N (2 * k * K), fun n hn => ?_⟩
  have h1 := hN n (le_trans (le_max_left _ _) hn)
  have h2 : 2 * k * K ≤ n := le_trans (le_max_right _ _) hn
  have hcard : ((Finset.range n).filter (fun u => u ∈ T)).card ≤
      ((Finset.range n).filter (fun u => u ∈ S)).card + K := by
    calc ((Finset.range n).filter (fun u => u ∈ T)).card
        ≤ ((Finset.range n).filter (fun u => u ∈ S) ∪ Finset.range K).card := by
          apply Finset.card_le_card
          intro u hu
          rw [Finset.mem_filter, Finset.mem_range] at hu
          rw [Finset.mem_union, Finset.mem_filter, Finset.mem_range, Finset.mem_range]
          rcases hsub u hu.2 with h' | h'
          · exact Or.inl ⟨hu.1, h'⟩
          · exact Or.inr h'
      _ ≤ ((Finset.range n).filter (fun u => u ∈ S)).card + (Finset.range K).card :=
          Finset.card_union_le _ _
      _ = ((Finset.range n).filter (fun u => u ∈ S)).card + K := by rw [Finset.card_range]
  have h3 := Nat.mul_le_mul_left k hcard
  refine le_trans h3 ?_
  generalize ((Finset.range n).filter (fun u => u ∈ S)).card = c at h1 ⊢
  nlinarith

/-- If `f` is at most `M` on a set that does not have density zero, no width is
admissible for `f`. -/
theorem not_admissible_of_small_on_dense {f : ℕ → ℝ} {M : ℝ}
    (hT : ¬ DensityZero {u | f u ≤ M}) (F : ℝ → ℝ) : ¬ Admissible f F := by
  rintro ⟨_, hgrow, S, hS, hratio⟩
  obtain ⟨N1, hN1⟩ := hgrow (⌈M⌉₊ + 1)
  obtain ⟨N2, hN2⟩ := hratio 1
  apply hT
  refine densityZero_of_subset hS (max N1 N2) ?_
  intro u hu
  by_cases hlt : u < max N1 N2
  · exact Or.inr hlt
  · left
    by_contra hnot
    have hu1 : N1 ≤ u := le_trans (le_max_left _ _) (not_lt.mp hlt)
    have hu2 : N2 ≤ u := le_trans (le_max_right _ _) (not_lt.mp hlt)
    have h1 := hN2 u hu2 hnot
    have h2 := hN1 u (by exact_mod_cast hu1)
    have h3 : f u ≤ M := hu
    have h4 := Nat.le_ceil M
    push_cast at h1 h2
    linarith

/-- Such an `f` clusters vacuously. -/
theorem clustering_of_small_on_dense {f : ℕ → ℝ} {M : ℝ}
    (hT : ¬ DensityZero {u | f u ≤ M}) : Clustering f :=
  fun F hF => absurd hF (not_admissible_of_small_on_dense hT F)

/-- Such an `f` also satisfies the criterion: with `L > M` and `m = 1`, every
start at which `f` is at most `M` has no integer width in the range, so it is
an obstruction. -/
theorem criterion_of_small_on_dense {f : ℕ → ℝ} {M : ℝ}
    (hT : ¬ DensityZero {u | f u ≤ M}) : Criterion f := by
  intro C _
  refine ⟨⌈M⌉₊ + 1, 1, by omega, le_rfl, ?_⟩
  intro hdz
  apply hT
  refine densityZero_of_subset hdz 0 ?_
  intro u hu
  left
  simp only [obstructions, Set.mem_ofPred]
  intro w hw hmw
  have h1 : f u ≤ M := hu
  have h2 := Nat.le_ceil M
  have h3 : ((⌈M⌉₊ + 1 : ℕ) : ℝ) ≤ (w : ℝ) := by exact_mod_cast hw
  push_cast at h3 hmw
  exfalso
  linarith

end Erdos122Grader
