/-
Copyright 2026 The Formal Conjectures Authors.
Licensed under the Apache License, Version 2.0.
The statement material comes from google-deepmind/formal-conjectures,
FormalConjectures/ErdosProblems/971.lean.

Plasma AI adapted Erdos971/Statement.lean and Erdos971/Main.lean from
Shisheng Li's daizisheng/erdos-971-lean at 5221258c2b44143832605ee77378224b9bbe8685.
This file keeps the two definitions and the theorem statement with a
placeholder for its proof. See LICENSE.
-/

import Mathlib

open Filter Finset Real

namespace Erdos971

/-- `leastCongruentPrime a d` is the least prime congruent to `a` modulo `d`. -/
noncomputable def leastCongruentPrime (a d : ℕ) : ℕ :=
  sInf {p : ℕ | p.Prime ∧ p ≡ a [MOD d]}

def Erdos971Statement : Prop :=
  ∃ c > (0 : ℝ), ∃ C > (0 : ℝ), ∀ᶠ d in atTop,
    C * (d.totient : ℝ) ≤
      #{a < d | a.Coprime d ∧ (leastCongruentPrime a d : ℝ) > (1 + c) * d.totient * log d}

open scoped Classical in
theorem erdos_971 : Erdos971Statement := by
  sorry

end Erdos971
