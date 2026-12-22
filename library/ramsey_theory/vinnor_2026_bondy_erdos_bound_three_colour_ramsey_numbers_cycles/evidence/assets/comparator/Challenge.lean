/-
Copyright (c) 2026 vinnor. MIT license, see LICENSE.

Plasma AI adapted Erdos556/Spec.lean and Erdos556/Main.lean in
erdos/erdos-556/lean from vinnor/proof-ledger at
76eb2acc6d9888f388fe8d6e65523c21ba123f00. This file keeps the definitions and
the theorem statement and replaces the proof with a placeholder.
-/

set_option autoImplicit false

namespace Erdos556

abbrev Vertex (m : Nat) := Fin m
abbrev Color := Fin 3

/-- The two orientations name the same colour. Diagonal values are immaterial. -/
structure Coloring (m : Nat) where
  color : Vertex m → Vertex m → Color
  symm : ∀ x y, color x y = color y x

/-- Advance by one position, returning to the first position after the last. -/
def next {n : Nat} (i : Fin n) : Fin n :=
  ⟨(i.val + 1) % n, Nat.mod_lt _ (Nat.zero_lt_of_lt i.isLt)⟩

/-- A cyclic list of distinct vertices with one common edge colour.
Only successive pairs are tested; chords are allowed. -/
def HasMonoCycle {m : Nat} (c : Coloring m) (n : Nat) : Prop :=
  ∃ (f : Fin n → Vertex m) (k : Color),
    (∀ i j, f i = f j → i = j) ∧
    ∀ i, c.color (f i) (f (next i)) = k

def RamseyCycle (n m : Nat) : Prop :=
  ∀ c : Coloring m, HasMonoCycle c n

/-- The three-colour cycle bound for every length at least four. -/
def Statement : Prop :=
  ∀ n : Nat, 4 ≤ n → RamseyCycle n (4 * n - 3)

theorem erdos_556 : Statement := by
  sorry

end Erdos556
