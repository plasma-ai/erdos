/-
This file is not part of the release. It is the challenge against which Comparator and the kernel
replay check two declarations of OpenAI's Lean formalization of the weak pinned planar distance
theorem, `OAI.WeakPinned.pins` and `OAI.WeakPinned.exists_pin_eventually`. The release's own
challenge, `ComparatorChallenges/PinnedDistances.lean`, states only `OAI.WeakPinned.main`.

It is made from three files of the `lean/` folder of https://github.com/openai/math at commit
adc7f1241b42e322a6451854ab7e4b4c146bf78a, under the release's Apache License 2.0:

- `ComparatorChallenges/PinnedDistances.lean`, lines 1 to 28, unchanged: the namespace, the `open`
  lines and the five definitions of the release's challenge, and its closing lines 32 to 36. Its
  theorem `OAI.WeakPinned.main`, lines 29 to 30, is left out: the release's challenge states it,
  and this file would otherwise declare it a second time.
- `OAI/Geometry/PinnedDistances/Model.lean`, lines 29 to 40: the four definitions that the two
  statements use and the release's challenge does not contain, word for word. That file is where
  the release's solution declares them and the five definitions above; it imports Mathlib alone
  and opens the same namespace and scopes as the release's challenge.
- `OAI/Geometry/PinnedDistances/Pins.lean`, line 166 and lines 199 to 201: the two statements, as
  that file writes them, each with the proof `sorry`.

The names and the namespace are the release's, since Comparator matches constants by name. The
card's evidence/util/pins_challenge_check.py compares each definition and each statement here with
the release's text at that commit.
-/
import Mathlib

namespace OAI

noncomputable section
open Filter
open scoped Topology

namespace WeakPinned
abbrev Plane := EuclideanSpace ℝ (Fin 2)

def distanceFiber (P : Finset Plane) (x y : Plane) : Finset Plane :=
  (P.erase x).filter (fun z => dist z x = dist y x)

def k (P : Finset Plane) (x y : Plane) : ℕ :=
  (distanceFiber P x y).card

def richPairs (P : Finset Plane) (s : ℝ) : Finset (Plane × Plane) :=
  (P ×ˢ P).filter (fun xy => xy.1 ≠ xy.2 ∧
    (P.card : ℝ) ^ s ≤ (k P xy.1 xy.2 : ℝ))

def pairFraction (P : Finset Plane) (s : ℝ) : ℝ :=
  (richPairs P s).card / ((P.card : ℝ) * ((P.card : ℝ) - 1))

def F (n : ℕ) (s : ℝ) : ℝ :=
  if 2 ≤ n then sSup {a : ℝ | ∃ P : Finset Plane, P.card = n ∧ a = pairFraction P s}
  else 0

-- `OAI/Geometry/PinnedDistances/Model.lean`, lines 29 to 30
def distances (P : Finset Plane) (x : Plane) : Finset ℝ :=
  (P.erase x).image (fun y => dist y x)

-- `OAI/Geometry/PinnedDistances/Model.lean`, lines 32 to 33
def badPins (P : Finset Plane) (ε : ℝ) : Finset Plane :=
  P.filter (fun x => ((distances P x).card : ℝ) < (P.card : ℝ) ^ (1 - ε))

-- `OAI/Geometry/PinnedDistances/Model.lean`, lines 35 to 36
def badPinFraction (P : Finset Plane) (ε : ℝ) : ℝ :=
  (badPins P ε).card / (P.card : ℝ)

-- `OAI/Geometry/PinnedDistances/Model.lean`, lines 38 to 40
def B (n : ℕ) (ε : ℝ) : ℝ :=
  if 0 < n then sSup {a : ℝ | ∃ P : Finset Plane, P.card = n ∧ a = badPinFraction P ε}
  else 0

-- `OAI/Geometry/PinnedDistances/Pins.lean`, line 166
theorem pins (ε : ℝ) (hε : 0<ε) : Tendsto (fun n : ℕ => B n ε) atTop (𝓝 0) := by
  sorry

-- `OAI/Geometry/PinnedDistances/Pins.lean`, lines 199 to 201
theorem exists_pin_eventually (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ n : ℕ in atTop, ∀ P : Finset Plane, P.card = n →
      ∃ x ∈ P, (P.card : ℝ) ^ (1-ε) ≤ ((distances P x).card : ℝ) := by
  sorry

end WeakPinned

end

end OAI
