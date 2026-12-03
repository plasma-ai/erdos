import OAI.Combinatorics.Sunflower.FixedBase

/-!
# The ported statement of `erdosRadoSunflower` against the challenge file's

Prints the ported theorem's elaborated type with every implicit argument,
instance and universe shown, for a textual comparison with the same print of
the challenge statement over Mathlib alone. Then elaborates the challenge
statement in the root namespace of this environment, with only
`open scoped Classical`, and compares the two types as expressions.
-/

set_option pp.all true in
#check @OAI.Combinatorics.Sunflower.erdosRadoSunflower

open scoped Classical

universe u

/-- The challenge file's statement, elaborated outside the ported file's
namespaces and `open` lines. -/
theorem challengeCopy (r : ℕ) (hr : 3 ≤ r) :
    ∃ C : ℕ, 1 ≤ C ∧ ∀ (k : ℕ) (α : Type u) (F : Finset (Finset α)),
      (∀ A ∈ F, A.card = k) → C ^ k < F.card →
      ∃ G ⊆ F, G.card = r ∧ ∃ K : Finset α,
        ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K :=
  OAI.Combinatorics.Sunflower.erdosRadoSunflower r hr

open Lean in
#eval show CoreM Unit from do
  let env ← getEnv
  let some c := env.find? `OAI.Combinatorics.Sunflower.erdosRadoSunflower
    | throwError "ported theorem missing"
  let some d := env.find? `challengeCopy
    | throwError "copy missing"
  IO.println s!"level params: {c.levelParams} {d.levelParams}"
  IO.println s!"types structurally equal: {c.type == d.type}"
