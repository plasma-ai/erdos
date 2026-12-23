import FormalConjectures.ErdosProblems.«579»

-- SPDX-License-Identifier: Apache-2.0
/-
# A Ramsey–Turán lower bound for the octahedron

Tanmay Patil with OpenAI Codex, 20 December 2026.

The first disproof is due to Jordan with OpenAI Codex. Their result gives
an unordered edge coefficient of 3/2048. See the certified record at
https://conjectures.io/results/e4934265-aa96-4bf5-a3c0-d01153dfcfaa
and the account at
https://erdosproblems.ai/wiki/problems/extremal_graph_theory/E0579 .

This file proves the bound for every fixed coefficient below 1/16.
It draws on the ideas of cube labels, masked compatibility and the
two-part obstruction reported for Jordan's construction. The Lean
development here is new and uses no code from that proof.

The probability argument chooses a bias and an increasing family by
minimizing a penalized measure. A uniform form of Friedgut's junta
estimate is proved from a two-point hypercontractive inequality.
A deterministic greedy potential produces both finite graph lifts.
The proof ends with the precise bound and a direct disproof of
Erdos579.erdos_579. No optimality assertion is made.
-/

open Finset Function
open scoped Classical
noncomputable section

/- Resampling and variance on the biased cube. -/

namespace Octa

abbrev Point (I : Type) := I → Bool
abbrev FieldOn (I : Type) := Point I → ℝ

def mix (p a b : ℝ) : ℝ := (1-p)*a + p*b

theorem mix_same (p a : ℝ) : mix p a a = a := by unfold mix; ring

theorem mix_mono {p a b c d : ℝ} (hp : 0 ≤ p) (hp' : p ≤ 1) (h : a ≤ c) (k : b ≤ d) :
    mix p a b ≤ mix p c d := add_le_add (mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hp'))
      (mul_le_mul_of_nonneg_left k hp)

theorem mix_sq (p a b : ℝ) :
    mix p (a^2) (b^2) - (mix p a b)^2 = p*(1-p)*(b-a)^2 := by unfold mix; ring

variable {I : Type}

def pin (i : I) (b : Bool) (f : FieldOn I) : FieldOn I := fun x => f (update x i b)

def diff (i : I) (f : FieldOn I) : FieldOn I := fun x => f (update x i true) - f (update x i false)

/-- Single-coordinate lazy resampling. The parameter r is the retention probability. -/
def step (p r : ℝ) (i : I) : Function.End (FieldOn I) := fun f x =>
  mix r (mix p (f (update x i false)) (f (update x i true))) (f x)

theorem step_comm {i j : I} (h : i ≠ j) (p r t s : ℝ) :
    Commute (step p r i) (step t s j) := by
  show step p r i * step t s j = step t s j * step p r i
  funext f x
  change step p r i (step t s j f) x = step t s j (step p r i f) x
  simp only [step,update_comm h,mix]
  ring

theorem step_twice (i : I) (p r s : ℝ) (f : FieldOn I) :
    step p r i (step p s i f) = step p (r*s) i f := by
  funext x
  simp only [step,update_idem,mix]
  ring

def noise (p r : ℝ) (S : Finset I) : Function.End (FieldOn I) :=
  S.noncommProd (step p r) fun _ _ _ _ h => step_comm h _ _ _ _

def avg (p : ℝ) (S : Finset I) (f : FieldOn I) : FieldOn I := noise p 0 S f

variable {i : I} {S : Finset I} {p r s : ℝ}

@[simp] theorem noise_nil (p r : ℝ) (f : FieldOn I) : noise p r ∅ f = f := by
  exact congrFun (Finset.noncommProd_empty (step p r) (fun _ _ _ _ h => step_comm h _ _ _ _)) f

theorem noise_cons (hi : i ∉ S) (p r : ℝ) (f : FieldOn I) :
    noise p r (insert i S) f = step p r i (noise p r S f) := by
  exact congrFun (noncommProd_insert_of_notMem S i (step p r)
    (fun _ _ _ _ h => step_comm h _ _ _ _) hi) f

theorem noise_last (hi : i ∉ S) (p r : ℝ) (f : FieldOn I) :
    noise p r (insert i S) f = noise p r S (step p r i f) := by
  exact congrFun (noncommProd_insert_of_notMem' S i (step p r)
    (fun _ _ _ _ h => step_comm h _ _ _ _) hi) f

@[simp] theorem avg_nil (p : ℝ) (f : FieldOn I) : avg p ∅ f = f := noise_nil ..

theorem avg_cons (hi : i ∉ S) (p : ℝ) (f : FieldOn I) (x : Point I) :
    avg p (insert i S) f x =
      mix p (avg p S f (update x i false)) (avg p S f (update x i true)) := by
  simp only [avg,noise_cons hi, step, mix,sub_zero,zero_mul,one_mul,add_zero]

theorem step_noise (hi : i ∉ S) (p r s : ℝ) (f : FieldOn I) :
    step p r i (noise p s S f) = noise p s S (step p r i f) := by
  induction S using Finset.induction_on with
  | empty => simp
  | @insert j S hj ih =>
    simp only [mem_insert,not_or] at hi
    rw [noise_cons hj,noise_cons hj,← ih hi.2]
    exact congrFun (step_comm hi.1 p r p s).eq _

theorem noise_twice (p r s : ℝ) (S : Finset I) (f : FieldOn I) :
    noise p r S (noise p s S f) = noise p (r*s) S f := by
  induction S using Finset.induction_on generalizing f with
  | empty => simp
  | @insert i S hi ih =>
    rw [noise_last hi,noise_last hi,step_noise hi,ih,step_twice,noise_last hi]

theorem avg_noise (p r : ℝ) (S : Finset I) (f : FieldOn I) :
    avg p S (noise p r S f) = avg p S f := by rw [avg,noise_twice,zero_mul,avg]

theorem noise_pin (hi : i ∉ S) (b : Bool) (p r : ℝ) (f : FieldOn I) :
    noise p r S (pin i b f) = pin i b (noise p r S f) := by
  induction S using Finset.induction_on with
  | empty => simp
  | @insert j S hj ih =>
    simp only [mem_insert,not_or] at hi
    rw [noise_cons hj,noise_cons hj,ih hi.2]
    funext x
    simp only [step,pin, update_comm hi.1]

theorem avg_pin (hi : i ∉ S) (b : Bool) (p : ℝ) (f : FieldOn I) (x : Point I) :
    avg p S (pin i b f) x = avg p S f (update x i b) := congrFun (noise_pin hi b p 0 f) x

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

def Prob (p : ℝ) := 0 ≤ p ∧ p ≤ 1

theorem prob_zero : Prob 0 := ⟨le_rfl,zero_le_one⟩

theorem prob_half : Prob (1/2) := by constructor <;> norm_num

theorem noise_mono (hp : Prob p) (hr : Prob r) (S : Finset I) (h : ∀ y, f y ≤ g y)
    (x : Point I) : noise p r S f x ≤ noise p r S g x := by
  induction S using Finset.induction_on generalizing x with
  | empty => simpa using h x
  | insert i S hi ih =>
    rw [noise_cons hi,noise_cons hi]
    exact mix_mono hr.1 hr.2 (mix_mono hp.1 hp.2 (ih _) (ih _)) (ih _)

theorem avg_mono (hp : Prob p) (S : Finset I) (h : ∀ y, f y ≤ g y)
    (x : Point I) : avg p S f x ≤ avg p S g x := noise_mono hp prob_zero S h x

theorem noise_const (p r : ℝ) (S : Finset I) (a : ℝ) (x : Point I) :
    noise p r S (fun _ => a) x = a := by
  induction S using Finset.induction_on generalizing x with
  | empty => simp
  | insert i S hi ih => simp only [noise_cons hi, step, ih, mix_same]

theorem avg_const (p : ℝ) (S : Finset I) (a : ℝ) (x : Point I) :
    avg p S (fun _ => a) x = a := noise_const ..

theorem avg_pos (hp : Prob p) (S : Finset I) (h : ∀ y, 0 ≤ f y) (x : Point I) :
    0 ≤ avg p S f x := (avg_const p S 0 x).symm.trans_le (avg_mono hp S h x)

theorem avg_sq_pos (hp : Prob p) (S : Finset I) (f : FieldOn I) (x : Point I) :
    0 ≤ avg p S (fun y => f y ^ 2) x := avg_pos hp S (fun y => sq_nonneg (f y)) x

theorem noise_add (p r : ℝ) (S : Finset I) (f g : FieldOn I) (x : Point I) :
    noise p r S (fun y => f y + g y) x =
      noise p r S f x + noise p r S g x := by
  induction S using Finset.induction_on generalizing x with
  | empty => simp
  | insert i S hi ih =>
    simp only [noise_cons hi,step,ih,mix]
    ring

theorem avg_add (p : ℝ) (S : Finset I) (f g : FieldOn I) (x : Point I) :
    avg p S (fun y => f y + g y) x =
      avg p S f x + avg p S g x := noise_add p 0 S f g x

theorem noise_sub (p r : ℝ) (S : Finset I) (f g : FieldOn I) (x : Point I) :
    noise p r S (fun y => f y - g y) x =
      noise p r S f x - noise p r S g x := by
  induction S using Finset.induction_on generalizing x with
  | empty => simp
  | insert i S hi ih =>
    simp only [noise_cons hi,step,ih,mix]
    ring

theorem avg_sub (p : ℝ) (S : Finset I) (f g : FieldOn I) (x : Point I) :
    avg p S (fun y => f y - g y) x =
      avg p S f x - avg p S g x := noise_sub p 0 S f g x

theorem noise_mul (p r : ℝ) (S : Finset I) (a : ℝ) (f : FieldOn I) (x : Point I) :
    noise p r S (fun y => a * f y) x =
      a * noise p r S f x := by
  induction S using Finset.induction_on generalizing x with
  | empty => simp
  | insert i S hi ih =>
    simp only [noise_cons hi,step,ih,mix]
    ring

theorem avg_mul (p : ℝ) (S : Finset I) (a : ℝ) (f : FieldOn I) (x : Point I) :
    avg p S (fun y => a * f y) x =
      a * avg p S f x := noise_mul p 0 S a f x

theorem avg_sum {J : Type} (p : ℝ) (S : Finset I) (R : Finset J)
    (a : J → FieldOn I) (x : Point I) :
    avg p S (fun y => ∑ i ∈ R, a i y) x = ∑ i ∈ R, avg p S (a i) x := by
  induction R using Finset.induction_on with
  | empty => simp only [sum_empty,avg_const]
  | insert i R hi ih => simp only [sum_insert hi,avg_add,ih]

theorem real_cs {a b c : ℝ} (hc : 0 ≤ c) (h : ∀ u v : ℝ, 0 ≤ u^2*a - 2*u*v*b + v^2*c) :
    b^2 ≤ a*c := by
  rcases eq_or_lt_of_le hc with hc|hc
  · have hh := h b (a+1)
    rw [← hc] at hh ⊢
    have hv := h b 0
    nlinarith only [hh,hv]
  · have hh := h c b
    apply le_of_mul_le_mul_right _ hc
    linarith only [hh]

theorem avg_cs (hp : Prob p) (S : Finset I) (f g : FieldOn I) (x : Point I) :
    (avg p S (fun y => f y * g y) x)^2 ≤
      avg p S (fun y => f y^2) x * avg p S (fun y => g y^2) x := by
  apply real_cs (avg_sq_pos hp S g x)
  intro u v
  have h (y : Point I) : 0 ≤ u^2*f y^2 - 2*u*v*(f y*g y) + v^2*g y^2 := by
    linarith only [sq_nonneg (u*f y - v*g y)]
  simpa only [avg_add,avg_sub,avg_mul] using avg_pos hp S h x

theorem avg_sq_le (hp : Prob p) (S : Finset I) (f : FieldOn I) (x : Point I) :
    (avg p S f x)^2 ≤ avg p S (fun y => f y^2) x := by
  simpa only [mul_one,one_pow,avg_const] using avg_cs hp S f (fun _ => 1) x

theorem noise_sq_le (hp : Prob p) (hr : Prob r) (S : Finset I) (f : FieldOn I) (x : Point I) :
    (noise p r S f x)^2 ≤ noise p r S (fun y => f y^2) x := by
  let a := noise p r S f x
  have h := noise_mono hp hr S (fun y => show 2*a*f y - a^2 ≤ f y ^ 2 by
    linarith only [sq_nonneg (f y - a)]) x
  rw [noise_sub,noise_mul,noise_const] at h
  dsimp [a] at h
  linarith only [h]

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

theorem step_zero (i : I) (f : FieldOn I) (p : ℝ) (x : Point I) :
    step p 0 i f x = mix p (f (update x i false)) (f (update x i true)) := by
  simp [step,mix]

theorem step_step (i : I) (p r s : ℝ) (f : FieldOn I) :
    step p r i (step p s i f) = step p s i (step p r i f) := by
  rw [step_twice,step_twice,mul_comm r s]

theorem step_swap (i : I) (S : Finset I) (p r s : ℝ) (f : FieldOn I) :
    step p r i (noise p s S f) = noise p s S (step p r i f) := by
  by_cases h : i ∈ S
  · rw [← insert_erase h,noise_cons (notMem_erase _ _),noise_cons (notMem_erase _ _),
      step_step,step_noise (notMem_erase _ _)]
  · exact step_noise h _ _ _ _

theorem avg_last (hi : i ∉ S) (p : ℝ) (f : FieldOn I) :
    avg p (insert i S) f = avg p S (step p 0 i f) := noise_last hi _ _ _

theorem avg_fixed (hi : i ∈ S) (p : ℝ) (f : FieldOn I) (a : Bool) (x : Point I) :
    avg p S f (update x i a) = avg p S f x := by
  rw [← insert_erase hi]
  simp only [avg_cons (notMem_erase _ _),update_idem]

theorem avg_keep (hi : i ∈ S) (p r : ℝ) (f : FieldOn I) :
    avg p S (step p r i f) = avg p S f := by
  rw [← insert_erase hi,avg_last (notMem_erase _ _),step_twice,zero_mul,avg_last (notMem_erase _ _)]

theorem avg_inside (h : V ⊆ S) (p r : ℝ) (f : FieldOn I) :
    avg p S (noise p r V f) = avg p S f := by
  induction V using Finset.induction_on with
  | empty => simp
  | insert i V hi ih =>
    rw [noise_cons hi,avg_keep (h (mem_insert_self _ _))]
    exact ih (fun _ hj => h (mem_insert_of_mem hj))

theorem avg_avg (h : V ⊆ S) (p : ℝ) (f : FieldOn I) :
    avg p S (avg p V f) = avg p S f := avg_inside h p 0 f

theorem step_symmetric (hi : i ∈ S) (p r : ℝ) (f g : FieldOn I) :
    avg p S (fun y => f y * step p r i g y) =
      avg p S (fun y => step p r i f y * g y) := by
  rw [← insert_erase hi,avg_last (notMem_erase _ _),avg_last (notMem_erase _ _)]
  congr 1
  funext x
  simp only [step,update_idem,mix]
  ring

theorem noise_symmetric (h : V ⊆ S) (p r : ℝ) (f g : FieldOn I) :
    avg p S (fun y => f y * noise p r V g y) =
      avg p S (fun y => noise p r V f y * g y) := by
  induction V using Finset.induction_on generalizing f g with
  | empty => simp
  | insert i V hi ih =>
    simp only [noise_cons hi]
    rw [step_symmetric (h (mem_insert_self _ _)),
      ih (fun _ hj => h (mem_insert_of_mem hj)),step_noise hi]

theorem noise_diff_other (hi : i ∉ S) (p r : ℝ) (f : FieldOn I) :
    diff i (noise p r S f) = noise p r S (diff i f) := by
  funext x
  have h (f : FieldOn I) : diff i f = fun y => pin i true f y - pin i false f y := rfl
  simp only [h, noise_sub,noise_pin hi]

theorem step_diff (i : I) (p r : ℝ) (f : FieldOn I) :
    diff i (step p r i f) = fun x => r * diff i f x := by
  funext x
  simp only [step,diff,mix,update_idem]
  ring

theorem step_diff_fixed (i : I) (p r : ℝ) (f : FieldOn I) :
    step p r i (diff i f) = diff i f := by
  funext x
  simp only [step,diff,update_idem,mix_same]

theorem noise_diff (hi : i ∈ S) (p r : ℝ) (f : FieldOn I) :
    diff i (noise p r S f) = fun y => r * noise p r S (diff i f) y := by
  rw [← insert_erase hi,noise_cons (notMem_erase _ _),noise_last (notMem_erase _ _),
      step_diff_fixed,step_diff,noise_diff_other (notMem_erase _ _)]

theorem diff_avg_bound (hi : i ∉ V) (h : V ⊆ S) (hp : Prob p) (hr : Prob r)
    (f : FieldOn I) (x : Point I) :
    avg p S (fun y => (diff i (noise p r V f) y)^2) x ≤
      avg p S (fun y => (diff i f y)^2) x := by
  simp only [noise_diff_other hi]
  have hi' := avg_mono hp S (noise_sq_le hp hr V (diff i f)) x
  rwa [avg_inside h] at hi'

theorem noise_energy (hp : Prob p) (hr : Prob r) (S : Finset I) (f : FieldOn I) (x : Point I) :
    avg p S (fun y => (noise p r S f y)^2) x ≤ avg p S (fun y => f y^2) x := by
  have h := avg_mono hp S (noise_sq_le hp hr S f) x
  rwa [avg_noise] at h

theorem noise_inner (p r : ℝ) (S : Finset I) (f : FieldOn I) (x : Point I) :
    avg p S (fun y => f y * noise p (r*r) S f y) x =
      avg p S (fun y => (noise p r S f y)^2) x := by
  simp only [← noise_twice, noise_symmetric (V := S) (S := S) (Subset.refl S) p r f
    (noise p r S f), sq]

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

/-- The loss in squared norm from updating one coordinate. -/
theorem one_loss (hp : Prob p) (hr : Prob r) (i : I) (f : FieldOn I) (x : Point I) :
    step p 0 i (fun y => f y^2) x - step p 0 i (fun y => (step p r i f y)^2) x ≤
      (1-r^2)*step p 0 i (fun y => (diff i f y)^2) x := by
  have hq : p*(1-p) ≤ 1 := (mul_le_of_le_one_right hp.1 (sub_le_self _ hp.1)).trans hp.2
  have hq' : 0 ≤ 1-r^2 := sub_nonneg.mpr (pow_le_one₀ hr.1 hr.2)
  have h := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hq hq')
    (sq_nonneg (diff i f x))
  simp only [step,mix,diff,update_idem] at h ⊢
  linarith only [h]

theorem coord_loss (hp : Prob p) (hr : Prob r) (hi : i ∈ S) (f : FieldOn I) (x : Point I) :
    avg p S (fun y => f y^2) x - avg p S (fun y => (step p r i f y)^2) x ≤
      (1-r^2)*avg p S (fun y => (diff i f y)^2) x := by
  have h := avg_mono hp (S.erase i) (one_loss hp hr i f) x
  rw [← insert_erase hi]
  simpa only [avg_last (notMem_erase i S),avg_sub,avg_mul] using h

/-- A simultaneous estimate for full averaging and lazy resampling. -/
theorem budget (hp : Prob p) (hr : Prob r) (h : V ⊆ S) (f : FieldOn I) (x : Point I) :
    avg p S (fun y => f y^2) x - avg p S (fun y => (noise p r V f y)^2) x ≤
      (1-r^2) * ∑ i ∈ V, avg p S (fun y => (diff i f y)^2) x := by
  induction V using Finset.induction_on with
  | empty => simp
  | insert i V hi ih =>
    have sub : V ⊆ S := fun _ hj => h (mem_insert_of_mem hj)
    have hv : i ∈ S := h (mem_insert_self _ _)
    have hn := sub_nonneg.mpr (pow_le_one₀ (n := 2) hr.1 hr.2)
    have hh := mul_le_mul_of_nonneg_left (diff_avg_bound hi sub hp hr f x) hn
    rw [sum_insert hi,noise_cons hi,mul_add]
    linarith only [ih sub,hh,coord_loss hp hr hv (noise p r V f) x]

theorem poincare (hp : Prob p) (h : V ⊆ S) (f : FieldOn I) (x : Point I) :
    avg p S (fun y => f y^2) x - avg p S (fun y => (avg p V f y)^2) x ≤
      ∑ i ∈ V, avg p S (fun y => (diff i f y)^2) x := by
  simpa only [avg,zero_pow (by decide : 2 ≠ 0),sub_zero,one_mul] using budget hp prob_zero h f x

theorem expand_sq (p : ℝ) (S : Finset I) (f g : FieldOn I) (x : Point I) :
    avg p S (fun y => (f y-g y)^2) x = avg p S (fun y => f y^2) x -
      2*avg p S (fun y => f y*g y) x + avg p S (fun y => g y^2) x := by
  simp only [sub_sq,avg_add,avg_sub,mul_assoc,avg_mul]

theorem average_inner (h : V ⊆ S) (p : ℝ) (f : FieldOn I) :
    avg p S (fun y => f y * avg p V f y) = avg p S (fun y => (avg p V f y)^2) := by
  have hw := noise_symmetric h p 0 f (avg p V f)
  simpa only [avg,noise_twice,zero_mul,sq] using hw

theorem projected_loss (h : V ⊆ S) (p : ℝ) (f : FieldOn I) (x : Point I) :
    avg p S (fun y => (f y-avg p V f y)^2) x =
      avg p S (fun y => f y^2) x - avg p S (fun y => (avg p V f y)^2) x := by
  rw [expand_sq,average_inner h]
  ring

theorem smooth_loss (hp : Prob p) (ht : Prob t) (S : Finset I) (f : FieldOn I) (x : Point I) :
    avg p S (fun y => (f y-noise p (t*t) S f y)^2) x ≤
    (1-t^2)* ∑ i ∈ S, avg p S (fun y => (diff i f y)^2) x := by
  have hd := noise_energy hp ht S (noise p t S f) x
  rw [noise_twice] at hd
  rw [expand_sq,noise_inner]
  linarith only [hd,budget hp ht (Subset.refl S) f x]

theorem approximate (hp : Prob p) (h : V ⊆ S) (f g : FieldOn I) (x : Point I) :
    avg p S (fun y => f y^2) x - avg p S (fun y => (avg p V f y)^2) x ≤
      6 * avg p S (fun y => (f y-g y)^2) x +
      3 * ∑ i ∈ V, avg p S (fun y => (diff i g y)^2) x := by
  let d := fun y => f y - g y
  have ha (y : Point I) : (f y-avg p V f y)^2 ≤ 3*(d y)^2 +
      3*(g y-avg p V g y)^2 + 3*avg p V (fun z => (d z)^2) y := by
    have hb := avg_sq_le hp V d y
    have ht (a b c : ℝ) : (a+b-c)^2 ≤ 3*a^2+3*b^2+3*c^2 := by
      linarith only [sq_nonneg (a-b),sq_nonneg (a+c),sq_nonneg (b+c)]
    refine le_trans ?_ (add_le_add_right (mul_le_mul_of_nonneg_left hb (by norm_num : (0:ℝ) ≤ 3)) _)
    have hh : f y-avg p V f y = d y+(g y-avg p V g y)-avg p V d y := by
      simp only [d,avg_sub]
      ring
    rw [hh]
    exact ht _ _ _
  have hc := avg_mono hp S ha x
  simp only [avg_add,avg_mul,avg_avg h,projected_loss h] at hc
  unfold d at hc
  linarith only [hc,poincare hp h g x]

end Octa

/- A uniform approximation theorem for Boolean functions. -/

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

/-- Interval of biases used below. -/
def Bias (p : ℝ) := (1:ℝ)/4 ≤ p ∧ p ≤ 1/2

theorem Bias.prob (hp : Bias p) : Prob p :=
  ⟨le_trans (by norm_num) hp.1,le_trans hp.2 (by norm_num)⟩

theorem fourth_rem {e B : ℝ} (m : ℝ) (h : e^2 ≤ B) :
    (m+e)^4 ≤ m^4 + 4*m^3*e + (8*m^2*B + 3*B^2) := by
  have ha := mul_le_mul_of_nonneg_left h (sq_nonneg m)
  have hb := mul_self_le_mul_self (sq_nonneg e) h
  linarith only [ha,hb,sq_nonneg (m*e-e^2)]

/-- Two-point estimate, uniform in the chosen interval. -/
theorem mix_four (hp : Bias p) (hr : 0 ≤ r) (hr' : r ≤ 1/10) (a b : ℝ) :
    mix p ((mix r (mix p a b) a)^4) ((mix r (mix p a b) b)^4) ≤
      (mix p (a^2) (b^2))^2 := by
  let m := mix p a b
  let u := mix r m a - m
  let v := mix r m b - m
  let B := (b-a)^2/100
  have hn : 0 ≤ B := by unfold B; positivity
  have hh (z : ℝ) (hz : Prob z) : (r*z)^2*(b-a)^2 ≤ B := by
    have hi := (mul_le_of_le_one_right hr hz.2).trans hr'
    have hw := pow_le_pow_left₀ (mul_nonneg hr hz.1) hi 2
    unfold B
    linarith only [mul_le_mul_of_nonneg_right hw (sq_nonneg (b-a))]
  have hu : u^2 ≤ B := by
    apply le_trans (le_of_eq _) (hh p hp.prob)
    unfold u m mix
    ring
  have hv : v^2 ≤ B := by
    apply le_trans (le_of_eq _) (hh (1-p) ⟨sub_nonneg.mpr hp.prob.2,sub_le_self _ hp.prob.1⟩)
    unfold v m mix
    ring
  have hl := mix_mono hp.prob.1 hp.prob.2 (fourth_rem m hu) (fourth_rem m hv)
  have eq : mix p u v = 0 := by unfold u v m mix; ring
  have hd : m^2 + 4*B ≤ mix p (a^2) (b^2) := by
    have ht := mul_le_mul hp.1 (show (1:ℝ)/2 ≤ 1-p by linarith only [hp.2])
      (by norm_num) hp.prob.1
    unfold m B
    linarith only [mix_sq p a b,mul_le_mul_of_nonneg_right ht (sq_nonneg (b-a)),sq_nonneg (b-a)]
  have ha : m+u = mix r m a := by unfold u; ring
  have hb : m+v = mix r m b := by unfold v; ring
  rw [ha,hb] at hl
  apply hl.trans
  apply le_trans _ (pow_le_pow_left₀ (by positivity) hd 2)
  unfold mix at eq ⊢
  linarith only [congrArg (fun x => 4*m^3*x) eq,sq_nonneg B]

theorem step_four (hp : Bias p) (hr : 0 ≤ r) (hr' : r ≤ 1/10)
    (i : I) (f : FieldOn I) (x : Point I) :
    step p 0 i (fun y => (step p r i f y)^4) x ≤
      (step p 0 i (fun y => f y^2) x)^2 := by
  rw [step_zero,step_zero]
  simp only [step,update_idem]
  exact mix_four hp hr hr' _ _

theorem sq_mix (hp : Prob p) (S : Finset I) (f g : FieldOn I)
    (x : Point I) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hf : avg p S (fun y => f y^2) x ≤ a^2) (hg : avg p S (fun y => g y^2) x ≤ b^2) :
    avg p S (fun y => (mix p (f y) (g y))^2) x ≤ (mix p a b)^2 := by
  have hc : avg p S (fun y => f y * g y) x ≤ a*b := by
    have hd := (avg_cs hp S f g x).trans (mul_le_mul hf hg (avg_sq_pos hp S g x) (sq_nonneg _))
    rw [← mul_pow] at hd
    exact le_of_sq_le_sq hd (mul_nonneg ha hb)
  have eq (y : Point I) : (mix p (f y) (g y))^2 =
      (1-p)^2*f y^2 + (2*(1-p)*p)*(f y*g y) + p^2*g y^2 := by unfold mix; ring
  simp only [eq,avg_add,avg_mul]
  have hz := mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 2) (sub_nonneg.mpr hp.2)) hp.1
  unfold mix
  linarith only [mul_le_mul_of_nonneg_left hc hz,mul_le_mul_of_nonneg_left hf (sq_nonneg (1-p)),
    mul_le_mul_of_nonneg_left hg (sq_nonneg p)]

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

/-- An elementary tensorized 2-to-4 estimate for the biased cube. -/
theorem bonami (hp : Bias p) (hr : 0 ≤ r) (hr' : r ≤ 1/10) (S : Finset I)
    (f : FieldOn I) (x : Point I) :
    avg p S (fun y => (noise p r S f y)^4) x ≤ (avg p S (fun y => f y^2) x)^2 := by
  induction S using Finset.induction_on generalizing f x with
  | empty => simp; exact le_of_eq (by ring)
  | insert i S hi ih =>
    let g := noise p r S f
    let U (b : Bool) := fun y => (pin i b g y)^2
    let w (b : Bool) := avg p S (fun y => (pin i b f y)^2) x
    have hw (b : Bool) : 0 ≤ w b := avg_sq_pos hp.prob S _ x
    have hu (b : Bool) : avg p S (fun y => (U b y)^2) x ≤ (w b)^2 := by
      have hh := ih (pin i b f) x
      rw [noise_pin hi] at hh
      simpa only [g,w,U,← pow_mul,show 2*2 = 4 from rfl] using hh
    rw [noise_cons hi, avg_last hi, avg_cons hi]
    apply (avg_mono hp.prob S (step_four hp hr hr' i g) x).trans
    have eq (b : Bool) : w b = avg p S (fun y => f y^2) (update x i b) :=
      avg_pin hi b p (fun y => f y^2) x
    simp only [step_zero,← eq]
    exact sq_mix hp.prob S _ _ x (hw false) (hw true) (hu false) (hu true)

def energy (p r : ℝ) (S : Finset I) (f : FieldOn I) (x : Point I) :=
  avg p S (fun y => (noise p r S f y)^2) x

def IsBit (f : FieldOn I) := ∀ x, f x = 0 ∨ f x = 1

theorem IsBit.nn (hf : IsBit f) (y : Point I) : 0 ≤ f y := by
  rcases hf y with h|h <;> norm_num [h]

theorem IsBit.le (hf : IsBit f) (y : Point I) : f y ≤ 1 := by
  rcases hf y with h|h <;> norm_num [h]

theorem IsBit.sq_eq (hf : IsBit f) : (fun y => f y^2) = f := by
  funext y
  rcases hf y with h|h <;> simp [h]

theorem energy_nn (hp : Prob p) (r : ℝ) (S : Finset I) (f : FieldOn I) (x : Point I) :
    0 ≤ energy p r S f x := avg_sq_pos hp S _ x

theorem dual_four (hp : Bias p) (hr : 0 ≤ r) (hr' : r ≤ 1/10)
    (hf : IsBit f) (S : Finset I) (x : Point I) :
    (energy p r S f x)^2 ≤ (avg p S f x)^3 := by
  let m := avg p S f x
  let v := energy p r S f x
  let g := noise p (r*r) S f
  have hm : 0 ≤ m := avg_pos hp.prob S hf.nn x
  have hn : 0 ≤ v := energy_nn hp.prob r S f x
  have h4 : avg p S (fun y => g y^4) x ≤ v^2 := by
    have h := bonami hp hr hr' S (noise p r S f) x
    rw [noise_twice] at h
    exact h
  let w := avg p S (fun y => f y * g y^2) x
  have h1 : v^2 ≤ m*w := by
    have h := avg_cs hp.prob S f (fun y => f y * g y) x
    have hmul : (fun y => f y * (f y * g y)) = fun y => f y * g y := by
      funext y
      simp only [← mul_assoc,← sq,congrFun hf.sq_eq y]
    have he : (fun y => (f y * g y)^2) = fun y => f y * g y^2 := by
      funext y
      simp only [mul_pow, congrFun hf.sq_eq y]
    rw [hmul,he,hf.sq_eq] at h
    rw [show v = avg p S (fun y => f y * g y) x from (noise_inner p r S f x).symm]
    exact h
  have h2 : w^2 ≤ m*v^2 := by
    have h := avg_cs hp.prob S f (fun y => g y^2) x
    rw [hf.sq_eq] at h
    simp only [← pow_mul,show 2*2 = 4 from rfl] at h
    exact h.trans (mul_le_mul_of_nonneg_left h4 hm)
  change v^2 ≤ m^3
  rcases eq_or_lt_of_le hn with hz|hz
  · rw [← hz]
    simpa using pow_nonneg hm 3
  · have h3 := pow_le_pow_left₀ (sq_nonneg v) h1 2
    have h4' := mul_le_mul_of_nonneg_left h2 (sq_nonneg m)
    apply le_of_mul_le_mul_right _ (sq_pos_of_pos hz)
    linarith only [h3,h4']

theorem square_link (hp : Prob p) (hf : IsBit f) (r : ℝ) (S : Finset I) (x : Point I) :
    (energy p r S f x)^2 ≤ avg p S f x * energy p (r^2) S f x := by
  have h := avg_cs hp S f (noise p (r*r) S f) x
  rw [noise_inner,hf.sq_eq] at h
  rw [sq r]
  exact h

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

theorem Prob.squared (hr : Prob r) : Prob (r^2) := ⟨sq_nonneg _,pow_le_one₀ hr.1 hr.2⟩

theorem Prob.times (hr : Prob r) : Prob (r*r) := by simpa only [sq] using hr.squared

theorem interpolate_aux (n : ℕ) (hr : Prob r) (hr' : r^(2^n) ≤ 1/10)
    {b : ℝ} (hb : 0 < b) :
    ∃ u : ℝ, 0 < u ∧ ∀ {I : Type} {p : ℝ} (f : FieldOn I) (S : Finset I) (x : Point I),
      Bias p → IsBit f → avg p S f x ≤ u → energy p r S f x ≤ b * avg p S f x := by
  induction n generalizing r b with
  | zero =>
    simp only [pow_zero,pow_one] at hr'
    refine ⟨b^2,sq_pos_of_pos hb,?_⟩
    intro I p f S x hp hf hm
    apply le_of_sq_le_sq _ (mul_nonneg hb.le (avg_pos hp.prob S hf.nn x))
    apply (dual_four hp hr.1 hr' hf S x).trans
    rw [mul_pow]
    linarith only [mul_le_mul_of_nonneg_right hm (sq_nonneg (avg p S f x))]
  | succ n ih =>
    rw [pow_succ',pow_mul] at hr'
    obtain ⟨u,hu,h⟩ := ih hr.squared hr' (sq_pos_of_pos hb)
    refine ⟨u,hu,?_⟩
    intro I p f S x hp hf hm
    have hn := avg_pos hp.prob S hf.nn x
    apply le_of_sq_le_sq _ (mul_nonneg hb.le hn)
    apply (square_link hp.prob hf r S x).trans
    linarith only [mul_le_mul_of_nonneg_left (h f S x hp hf hm) hn]

theorem small_energy (hr : 0 ≤ r) (hr' : r < 1) {b : ℝ} (hb : 0 < b) :
    ∃ u : ℝ, 0 < u ∧ ∀ {I : Type} {p : ℝ} (f : FieldOn I) (S : Finset I) (x : Point I),
      Bias p → IsBit f → avg p S f x ≤ u → energy p r S f x ≤ b * avg p S f x := by
  obtain ⟨n,hn⟩ := exists_pow_lt_of_lt_one (by norm_num : (0 : ℝ) < 1/10) hr'
  exact interpolate_aux n ⟨hr,hr'.le⟩
    ((pow_le_pow_of_le_one hr hr'.le (show n < 2^n from Nat.lt_two_pow_self).le).trans hn.le) hb

theorem diff_smooth (hp : Prob p) (hr : Prob r) (hi : i ∈ S)
    (f : FieldOn I) (x : Point I) :
    avg p S (fun y => (diff i (noise p r S f) y)^2) x ≤ energy p r S (diff i f) x := by
  simp only [noise_diff hi,mul_pow,avg_mul]
  exact mul_le_of_le_one_left (energy_nn hp r S _ x) hr.squared.2

theorem parameters {C a : ℝ} (hc : 0 < C) (ha : 0 < a) :
    ∃ t b : ℝ, Prob t ∧ t < 1 ∧ 0 < b ∧ 6*(1-t^2)*C+3*b*C ≤ a := by
  let b := min (a/(16*C)) (1/2)
  have hb : 0 < b := by unfold b; positivity
  have hl : b ≤ 1/2 := min_le_right _ _
  have he : b*(16*C) ≤ a := (le_div_iff₀ (by positivity)).mp (min_le_left _ _)
  refine ⟨1-b,b,⟨by linarith only [hl],by linarith only [hb]⟩,by linarith only [hb],hb,?_⟩
  linarith only [he,mul_nonneg (sq_nonneg b) hc.le,mul_nonneg hb.le hc.le]

theorem truncate_sum (hp : Bias p) (hbit : ∀ i, IsBit (diff i f))
    (S : Finset I) (x : Point I) {C b u : ℝ} (hb : 0 < b)
    (hC : (∑ i ∈ S, avg p S (diff i f) x) ≤ C)
    (hr : Prob r)
    (he : ∀ i, avg p S (diff i f) x ≤ u →
      energy p r S (diff i f) x ≤ b * avg p S (diff i f) x)
    (h : V ⊆ S) (hs : ∀ i ∈ V, avg p S (diff i f) x ≤ u) :
    (∑ i ∈ V, avg p S (fun y => (diff i (noise p r S f) y)^2) x) ≤ b*C := by
  have hn (i : I) (_ : i ∈ S) : 0 ≤ avg p S (diff i f) x :=
    avg_pos hp.prob S (hbit i).nn x
  apply (sum_le_sum (s := V) (fun i hi =>
    (diff_smooth hp.prob hr (h hi) f x).trans (he i (hs i hi)))).trans
  rw [← mul_sum]
  exact mul_le_mul_of_nonneg_left ((sum_le_sum_of_subset_of_nonneg h
    (fun i hi _ => hn i hi)).trans hC) hb.le

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

/-- A uniform finite-dimensional approximation for increasing indicator functions.
The number of retained coordinates is independent of the size of the input cube. -/
theorem bounded_masks {C a : ℝ} (hc : 0 < C) (ha : 0 < a) :
    ∃ R : ℕ, ∀ {I : Type} (p : ℝ) (S : Finset I) (f : FieldOn I) (x : Point I),
      Bias p → (∀ i, IsBit (diff i f)) → (∑ i ∈ S, avg p S (diff i f) x) ≤ C →
      ∃ J ⊆ S, #J ≤ R ∧ avg p S (fun y => f y^2) x -
        avg p S (fun y => (avg p (S \ J) f y)^2) x ≤ a := by
  obtain ⟨t,b,ht,ht',hb,he⟩ := parameters hc ha
  have ht2 : t*t < 1 := by linarith only [mul_lt_mul_of_pos_left ht' (by
    linarith only [ht.1] : 0 < 1+t)]
  obtain ⟨u,hu,hs⟩ := small_energy ht.times.1 ht2 hb
  obtain ⟨R,hR⟩ := exists_nat_ge (C/u)
  refine ⟨R,?_⟩
  intro I p S f x hp hf hC
  let J := S.filter fun i => u < avg p S (diff i f) x
  have hj : J ⊆ S := filter_subset _ _
  refine ⟨J,hj,?_,?_⟩
  · have low : (∑ _i ∈ J, u) ≤ C :=
      (sum_le_sum fun i hi => (mem_filter.mp hi).2.le).trans
        ((sum_le_sum_of_subset_of_nonneg hj (fun i _ _ =>
          avg_pos hp.prob S (hf i).nn x)).trans hC)
    rw [sum_const,nsmul_eq_mul] at low
    exact_mod_cast ((le_div_iff₀ hu).mpr low).trans hR
  · have hv : S \ J ⊆ S := sdiff_subset
    have htiny (i : I) (h : i ∈ S \ J) : avg p S (diff i f) x ≤ u :=
      le_of_not_gt fun hd => (mem_sdiff.mp h).2 (mem_filter.mpr ⟨(mem_sdiff.mp h).1,hd⟩)
    have hsmall := truncate_sum hp hf S x hb hC ht.times
      (fun i hm => hs (diff i f) S x hp (hf i) hm) hv htiny
    have hsm := smooth_loss hp.prob ht S f x
    have eq (i : I) := (hf i).sq_eq
    simp only [eq] at hsm
    have hsm' := hsm.trans (mul_le_mul_of_nonneg_left hC (sub_nonneg.mpr ht.squared.2))
    apply (approximate hp.prob hv f (noise p (t*t) S f) x).trans
    linarith only [hsm',hsmall,he]

end Octa

/- Product measure, intersection and the choice of bias. -/

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

/-- The indicator of a proposition. -/
def mark (P : Prop) : ℝ := if P then 1 else 0

theorem mark_yes {P : Prop} (h : P) : mark P = 1 := if_pos h
theorem mark_no {P : Prop} (h : ¬P) : mark P = 0 := if_neg h
theorem mark_bit (P : Prop) : mark P = 0 ∨ mark P = 1 := by unfold mark; split <;> simp
theorem mark_nn (P : Prop) : 0 ≤ mark P := by unfold mark; split <;> norm_num
theorem mark_le (P : Prop) : mark P ≤ 1 := by unfold mark; split <;> norm_num
theorem mark_mono {P Q : Prop} (h : P → Q) : mark P ≤ mark Q := by
  by_cases hp : P
  · rw [mark_yes hp,mark_yes (h hp)]
  · rw [mark_no hp]
    exact mark_nn _

abbrev Family (I : Type) := Set (Point I)
def flag (H : Family I) : FieldOn I := fun y => mark (y ∈ H)
def Upper (H : Family I) := ∀ ⦃x y⦄, x ∈ H → x ≤ y → y ∈ H

variable {H F : Family I}

theorem flag_bit (H : Family I) : IsBit (flag H) := fun _ => mark_bit _

theorem flag_mono (h : F ⊆ H) (x : Point I) : flag F x ≤ flag H x :=
  mark_mono (fun h' => h h')

theorem update_le {x y : Point I} (h : x ≤ y) (i : I) {a b : Bool} (hab : a ≤ b) :
    update x i a ≤ update y i b := by
  intro j
  by_cases hj : j = i
  · simpa [hj]
  · simpa only [update_of_ne hj] using h j

theorem Upper.mono (h : Upper H) : Monotone (flag H) :=
  fun _ _ hxy => mark_mono (fun h' => h h' hxy)

theorem Upper.diff_bit (h : Upper H) (i : I) : IsBit (diff i (flag H)) := by
  intro x
  have hle := h.mono (update_le (le_refl x) i (by decide : false ≤ true))
  unfold diff
  rcases flag_bit H (update x i true) with ha|ha <;>
    rcases flag_bit H (update x i false) with hb|hb <;>
      rw [ha,hb] <;> norm_num
  linarith only [hle,ha,hb]

theorem avg_same_outside (p : ℝ) (S : Finset I) (f : FieldOn I) {x y : Point I}
    (h : ∀ i ∉ S, x i = y i) : avg p S f x = avg p S f y := by
  induction S using Finset.induction_on generalizing x y with
  | empty =>
    rw [show x = y by exact funext fun i => h i (notMem_empty _)]
  | insert i S hi ih =>
    have aux (b : Bool) : avg p S f (update x i b) = avg p S f (update y i b) := by
      apply ih
      intro j hj
      by_cases hij : j = i
      · simp [hij]
      · simpa only [update_of_ne hij] using h j (by simp [hj,hij])
    rw [avg_cons hi,avg_cons hi,aux,aux]

theorem avg_mono_bias (hp : Prob p) (ht : Prob t) (hpt : p ≤ t)
    (hf : Monotone f) (S : Finset I) {x y : Point I} (hxy : x ≤ y) :
    avg p S f x ≤ avg t S f y := by
  induction S using Finset.induction_on generalizing p x y with
  | empty => simpa using hf hxy
  | insert i S hi ih =>
    rw [avg_cons hi,avg_cons hi]
    refine le_trans (mix_mono hp.1 hp.2
      (ih hp hpt (update_le hxy i le_rfl)) (ih hp hpt (update_le hxy i le_rfl))) ?_
    have hb := ih ht le_rfl (update_le (le_refl y) i (by decide : false ≤ true))
    unfold mix
    linarith only [mul_nonneg (sub_nonneg.mpr hpt) (sub_nonneg.mpr hb)]

def mass [Fintype I] (p : ℝ) (f : FieldOn I) := avg p univ f (fun _ => false)

theorem avg_all [Fintype I] (p : ℝ) (f : FieldOn I) (x : Point I) :
    avg p univ f x = mass p f := avg_same_outside p univ f fun i hi => (hi (mem_univ i)).elim

theorem IsBit.unit (hf : IsBit f) (hp : Prob p) (S : Finset I) (x : Point I) :
    Prob (avg p S f x) :=
  ⟨avg_pos hp S hf.nn x,(avg_mono (g := fun _ => 1) hp S hf.le x).trans_eq (avg_const p S 1 x)⟩

theorem mass_unit [Fintype I] (H : Family I) (hp : Prob p) :
    Prob (mass p (flag H)) := (flag_bit H).unit hp _ _

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

theorem avg_diff_new (hi : i ∉ S) (p : ℝ) (f : FieldOn I) (x : Point I) :
    avg p (insert i S) (diff i f) x =
    avg p S f (update x i true) - avg p S f (update x i false) := by
  rw [avg_last hi, step_diff_fixed, avg, ← noise_diff_other hi]
  rfl

/-- Russo's formula. The signed difference works for arbitrary real functions. -/
theorem avg_deriv (p : ℝ) (S : Finset I) (f : FieldOn I) (x : Point I) :
    HasDerivAt (fun t => avg t S f x) (∑ i ∈ S, avg p S (diff i f) x) p := by
  induction S using Finset.induction_on generalizing x with
  | empty => simpa using hasDerivAt_const p (f x)
  | insert i S hi ih =>
    have hp := hasDerivAt_id' p
    have hd := ((hp.const_sub 1).fun_mul (ih (update x i false))).fun_add
      (hp.fun_mul (ih (update x i true)))
    rw [sum_insert hi,avg_diff_new hi]
    simp only [avg_cons hi,mix,sum_add_distrib,← mul_sum]
    convert hd using 1 <;> first | rfl | ring

open Filter Topology

/-- A minimum from the left, including at the right endpoint. -/
theorem min_slope {d a : ℝ} {h : ℝ → ℝ} (hh : HasDerivAt h d t) (hl : a < t)
    (hmin : ∀ s ∈ Set.Ioo a t, h t ≤ h s) : d ≤ 0 := by
  apply le_of_tendsto (hasDerivAt_iff_tendsto_slope_left_right.mp hh).1
  filter_upwards [Ioo_mem_nhdsLT hl] with s hs
  rw [slope_def_field]
  exact div_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr (hmin s hs)) (sub_nonpos.mpr hs.2.le)

theorem global_min {A : Type} [Fintype A] [Nonempty A] {a b : ℝ} (hab : a ≤ b)
    (L : A → ℝ → ℝ) (hL : ∀ h, Continuous (L h)) :
    ∃ (u : A) (t : ℝ), t ∈ Set.Icc a b ∧ ∀ (v : A) (s : ℝ), s ∈ Set.Icc a b →
      L u t ≤ L v s := by
  have h (v : A) := isCompact_Icc.exists_isMinOn (Set.nonempty_Icc.mpr hab)
    (hL v).continuousOn
  choose x hx hx' using h
  obtain ⟨u,_,hu⟩ := univ.exists_min_image (fun v => L v (x v)) univ_nonempty
  exact ⟨u,x u,hx u,fun v _ hs => (hu v (mem_univ _)).trans (hx' v hs)⟩

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

def Meets (S : Finset I) (H : Family I) : Prop :=
  ∀ x ∈ H, ∀ y ∈ H, ∃ i ∈ S, x i = true ∧ y i = true

variable {H F : Family I}

/-- Couple two product samples so that they have disjoint supports on V. -/
theorem Meets.coupling (h : Meets V H) (hp : Bias p) (S : Finset I) (x y : Point I)
    (hd : ∀ i ∈ V, i ∉ S → ¬(x i = true ∧ y i = true)) :
    avg p S (flag H) x + avg p S (flag H) y ≤ 1 := by
  induction S using Finset.induction_on generalizing x y with
  | empty =>
    simp only [avg_nil]
    by_cases hx : x ∈ H
    · have hy : y ∉ H := by
        intro h'
        obtain ⟨i,hi,hi'⟩ := h x hx y h'
        exact hd i hi (notMem_empty _) hi'
      simp [flag,mark_yes hx,mark_no hy]
    · simpa only [flag,mark_no hx,zero_add] using (mark_le (y ∈ H))
  | insert i S hi ih =>
    have hh (b c : Bool) (hbc : ¬(b = true ∧ c = true)) :
        avg p S (flag H) (update x i b) + avg p S (flag H) (update y i c) ≤ 1 := by
      apply ih
      intro j hj hs
      by_cases hij : j = i
      · simpa only [hij, update_self] using hbc
      · simpa only [update_of_ne hij] using hd j hj (by simp [hs,hij])
    have hn := hp.prob.1
    have hn' : 0 ≤ 1-2*p := by linarith only [hp.2]
    rw [avg_cons hi,avg_cons hi]
    unfold mix
    linarith only [mul_le_mul_of_nonneg_left (hh false false (by decide)) hn',
      mul_le_mul_of_nonneg_left (hh true false (by decide)) hn,
      mul_le_mul_of_nonneg_left (hh false true (by decide)) hn]

theorem Meets.half (h : Meets V H) (hp : Bias p) (x : Point I) :
    avg p V (flag H) x ≤ 1/2 := by
  linarith only [h.coupling hp V x x fun _ hi hn => (hn hi).elim]

theorem below_half {a b : ℝ} (hb : Prob b) (ha : a ≤ 1/2) (hab : a ≤ b) :
    a ≤ 1/2*b + (b-b^2) := by
  rcases le_total b (1/2) with h | h
  · linarith only [hab,mul_nonneg hb.1 (sub_nonneg.mpr h)]
  · linarith only [ha,mul_nonneg (sub_nonneg.mpr hb.2) (sub_nonneg.mpr h)]

theorem Meets.mass [Fintype I] (h : Meets V F) (hsub : F ⊆ H) (hp : Bias p) {a : ℝ}
    (ha : Octa.mass p (flag H) - Octa.mass p (fun y => (avg p V (flag H) y)^2) ≤ a) :
    Octa.mass p (flag F) ≤ 1/2*Octa.mass p (flag H) + a := by
  have hl (x : Point I) := below_half ((flag_bit H).unit hp.prob V x)
    (h.half hp x) (avg_mono hp.prob V (flag_mono hsub) x)
  have hv : V ⊆ univ := subset_univ _
  have hs := avg_mono hp.prob univ hl (fun _ => false)
  simp only [avg_add,avg_mul,avg_sub,avg_avg hv] at hs
  exact hs.trans (add_le_add le_rfl ha)

end Octa

namespace Octa

variable {I : Type} {i j : I} {S V : Finset I} {p t r : ℝ} {f g : FieldOn I}

theorem upper_all : Upper (Set.univ : Family I) := fun _ _ _ _ => Set.mem_univ _

variable [Fintype I]

/-- Moving the bias in a fixed interval controls the total influence of a minimizing
increasing family. The cost can be arbitrary, as long as it is independent of bias. -/
theorem choose_mask (hp : Bias p) {C : ℝ} (hc : 1 < C * (1/2-p))
    (cost : Family I → ℝ) :
    ∃ (t : ℝ) (H : Family I), Bias t ∧ p ≤ t ∧ Upper H ∧
      (∑ i, mass t (diff i (flag H))) ≤ C ∧
      ∀ G : Family I, Upper G → mass t (flag H) + cost H ≤ mass t (flag G) + cost G := by
  let A := {H : Family I // Upper H}
  let : Nonempty A := ⟨⟨Set.univ, upper_all⟩⟩
  let L := fun (H : A) (t : ℝ) => mass t (flag H.val) + cost H.val - C*t
  have hd (H : A) (t : ℝ) :
      HasDerivAt (L H) ((∑ i, mass t (diff i (flag H.val))) - C*1) t :=
    ((avg_deriv t univ (flag H.val) (fun _ => false)).add_const (cost H.val)).fun_sub
      ((hasDerivAt_id' t).const_mul C)
  have hL (H : A) : Continuous (L H) := continuous_iff_continuousAt.mpr
    fun t => (hd H t).continuousAt
  obtain ⟨H,t,ht,hmin⟩ := global_min hp.2 L hL
  have ht' : Bias t := ⟨hp.1.trans ht.1,ht.2⟩
  have hl : p < t := by
    apply lt_of_le_of_ne ht.1
    intro he
    have hm := hmin H (1/2) ⟨hp.2,le_rfl⟩
    unfold L at hm
    rw [← he] at hm
    linarith only [hm,hc,(mass_unit H.val hp.prob).1,(mass_unit H.val prob_half).2]
  refine ⟨t,H.val,ht',ht.1,H.property,?_,?_⟩
  · have hs := min_slope (hd H t) hl fun s h => hmin H s ⟨h.1.le,h.2.le.trans ht.2⟩
    simpa only [mul_one,sub_nonpos] using hs
  · intro G hg
    exact (sub_le_sub_iff_right (C*t)).mp (hmin ⟨G,hg⟩ t ht)

end Octa

namespace Octa

variable {A B : Type} [Fintype A] [Fintype B] {f g : A → ℝ}

def size (A : Type) [Fintype A] : ℝ := Fintype.card A
def uni (f : A → ℝ) : ℝ := (∑ a, f a) / size A

theorem size_nn (A : Type) [Fintype A] : 0 ≤ size A := by unfold size; positivity
theorem size_pos (A : Type) [Fintype A] [Nonempty A] : 0 < size A := by
  unfold size; positivity

theorem size_prod (A B : Type) [Fintype A] [Fintype B] : size (A × B) = size A * size B := by
  simp [size,Fintype.card_prod]

theorem uni_const [Nonempty A] (a : ℝ) : uni (fun _ : A => a) = a := by
  have h := (size_pos A).ne'
  rw [uni,sum_const,card_univ,nsmul_eq_mul]
  exact mul_div_cancel_left₀ a h

theorem uni_mono (h : ∀ a, f a ≤ g a) : uni f ≤ uni g :=
  div_le_div_of_nonneg_right (sum_le_sum (fun a _ => h a)) (size_nn A)

theorem uni_le [Nonempty A] {b : ℝ} (h : ∀ a, f a ≤ b) : uni f ≤ b :=
  (uni_mono (g := fun _ => b) h).trans_eq (uni_const _)

theorem uni_add (f g : A → ℝ) : uni (fun a => f a + g a) = uni f + uni g := by
  rw [uni,sum_add_distrib,add_div]; rfl

theorem uni_sub (f g : A → ℝ) : uni (fun a => f a - g a) = uni f - uni g := by
  rw [uni,sum_sub_distrib,sub_div]; rfl

theorem uni_mul (b : ℝ) (f : A → ℝ) : uni (fun a => b * f a) = b * uni f := by
  rw [uni,← mul_sum,mul_div_assoc]; rfl

theorem uni_sum {J : Type} (S : Finset J) (f : J → A → ℝ) :
    uni (fun a => ∑ i ∈ S, f i a) = ∑ i ∈ S, uni (f i) := by
  simp only [uni,sum_div]
  rw [sum_comm]

theorem uni_prod (f : A × B → ℝ) : uni f = uni (fun a => uni fun b => f (a,b)) := by
  rw [uni,size_prod,Fintype.sum_prod_type,uni]
  simp only [uni,← sum_div,div_div,mul_comm (size B)]

theorem uni_prod_rev (f : A × B → ℝ) : uni f = uni (fun b => uni fun a => f (a,b)) := by
  rw [uni,size_prod,Fintype.sum_prod_type_right,uni]
  simp only [uni,← sum_div,div_div]

theorem uni_swap (f : A → B → ℝ) :
    uni (fun a => uni (f a)) = uni (fun b => uni fun a => f a b) :=
  (uni_prod (fun e : A × B => f e.1 e.2)).symm.trans (uni_prod_rev _)

theorem uni_perm (e : A ≃ A) (f : A → ℝ) : uni (fun a => f (e a)) = uni f := by
  rw [uni,e.sum_comp f]; rfl

theorem uni_nn (h : ∀ a, 0 ≤ f a) : 0 ≤ uni f :=
  div_nonneg (sum_nonneg fun a _ => h a) (size_nn _)

omit [Fintype A] in
theorem sum_mark (S : Finset A) (P : A → Prop) [DecidablePred P] :
    (∑ i ∈ S, mark (P i)) = (#(S.filter P) : ℝ) := by
  simp only [mark,show (fun a => @ite ℝ (P a) (Classical.propDecidable _) 1 0) =
    (fun a => if P a then (1:ℝ) else 0) by funext a; split <;> simp_all]
  rw [← sum_filter,sum_const,nsmul_eq_mul,mul_one]

theorem uni_mark (P : A → Prop) [DecidablePred P] :
    uni (fun a => mark (P a)) = (#(univ.filter P) : ℝ) / size A := by
  rw [uni,sum_mark]

def fraction (S : Finset A) : ℝ := (#S : ℝ)/size A

theorem uni_mem (S : Finset A) : uni (fun a => mark (a ∈ S)) = fraction S := by
  rw [uni_mark,show univ.filter (fun a => a ∈ S) = S by ext; simp]; rfl

end Octa

namespace Octa

variable {I L : Type} [Fintype I] [Fintype L] [Nonempty L] {p t : ℝ}
    {U : L → Point I} {H : Family I} {S : Finset L}

def missed (U : L → Point I) (S : Finset L) (H : Family I) :=
  uni fun l => mark (l ∈ S ∧ U l ∉ H)

def Dominated (p : ℝ) (U : L → Point I) := ∀ H : Family I, Upper H →
  (uni fun l => flag H (U l)) ≤ mass p (flag H)

omit [Fintype I] in
theorem missed_all (U : L → Point I) (S : Finset L) :
    missed U S Set.univ = 0 := by
  simp only [missed,Set.mem_univ,not_true_eq_false,and_false,mark_no (show ¬ False from id),
    uni_const]

theorem mass_all (p : ℝ) : mass p (flag (Set.univ : Family I)) = 1 := by
  have he : flag (Set.univ : Family I) = fun _ => 1 := funext fun y => mark_yes (Set.mem_univ y)
  rw [mass,he,avg_const]

omit [Nonempty L] in
theorem total_mass (hd : Dominated p U) (hh : Upper H)
    (hp : Prob p) (ht : Prob t) (hpt : p ≤ t) :
    fraction S ≤ missed U S H + mass t (flag H) := by
  have h (l : L) : mark (l ∈ S) ≤ mark (l ∈ S ∧ U l ∉ H) + flag H (U l) := by
    by_cases hl : U l ∈ H
    · exact (mark_le _).trans ((show 1 = flag H (U l) from (mark_yes hl).symm).le.trans
        (le_add_of_nonneg_left (mark_nn _)))
    · exact (mark_mono fun ha => And.intro ha hl).trans (le_add_of_nonneg_right (mark_nn _))
  have h' := uni_mono h
  rw [uni_mem,uni_add] at h'
  exact h'.trans (add_le_add le_rfl ((hd H hh).trans
    (avg_mono_bias hp ht hpt hh.mono univ le_rfl)))

/-- Increasing closure after removing a set of exceptional labels. -/
def crop (U : L → Point I) (S : Finset L) (H : Family I) (bad : L → Prop) : Family I :=
  {x | ∃ l ∈ S, U l ∈ H ∧ ¬bad l ∧ U l ≤ x}

omit [Fintype L] [Nonempty L] [Fintype I] in
theorem crop_upper (U : L → Point I) (S : Finset L) (H : Family I) (bad : L → Prop) :
    Upper (crop U S H bad) := by
  rintro x y ⟨l,hl,hu,hb,hx⟩ h
  exact ⟨l,hl,hu,hb,hx.trans h⟩

omit [Fintype L] [Nonempty L] [Fintype I] in
theorem crop_sub (U : L → Point I) (S : Finset L) (hh : Upper H) (bad : L → Prop) :
    crop U S H bad ⊆ H := by
  rintro x ⟨_,_,hu,_,hx⟩
  exact hh hu hx

omit [Nonempty L] [Fintype I] in
theorem crop_miss (U : L → Point I) (S : Finset L) (H : Family I) (bad : L → Prop) :
    missed U S (crop U S H bad) ≤ missed U S H + uni (fun l => mark (bad l)) := by
  unfold missed
  rw [← uni_add]
  apply uni_mono
  intro l
  by_cases hb : bad l
  · exact (mark_mono fun _ => hb).trans (le_add_of_nonneg_left (mark_nn _))
  · refine (mark_mono fun h => And.intro h.1 ?_).trans (le_add_of_nonneg_right (mark_nn _))
    intro hu
    exact h.2 ⟨l,h.1,hu,hb,le_rfl⟩

end Octa

namespace Octa

variable {I L : Type} [Fintype I] [Fintype L] [Nonempty L] {p t : ℝ}
    {U : L → Point I} {H : Family I} {S : Finset L}

def Off (U : L → Point I) (S : Finset L) (J : Finset I) (bad : L → Prop) :=
  ∀ l ∈ S, ∀ m ∈ S, ¬bad l → ¬bad m →
    ∃ i ∉ J, U l i = true ∧ U m i = true

omit [Fintype L] [Nonempty L] in
theorem Off.meets {J : Finset I} {bad : L → Prop} (h : Off U S J bad) (H : Family I) :
    Meets (univ \ J) (crop U S H bad) := by
  rintro x ⟨l,hl,_,hl',hx⟩ y ⟨m,hm,_,hm',hy⟩
  obtain ⟨i,hJ,ha,hb⟩ := h l hl m hm hl' hm'
  exact ⟨i,mem_sdiff.mpr ⟨mem_univ _,hJ⟩,
    Bool.le_iff_imp.mp (hx i) ha,Bool.le_iff_imp.mp (hy i) hb⟩

theorem penalty_bound {K δ : ℝ} (hk : 0 < K) (hk' : 2 ≤ K*δ)
    (hp : Prob p) (ht : Prob t) (hpt : p ≤ t) (hd : Dominated p U)
    (hs : δ ≤ fraction S) (hh : Upper H)
    (hmin : ∀ G : Family I, Upper G → mass t (flag H) + K * missed U S H ≤
      mass t (flag G) + K * missed U S G) :
    δ/2 ≤ mass t (flag H) := by
  have hm := hmin _ upper_all
  rw [mass_all,missed_all,mul_zero,add_zero] at hm
  have hl : missed U S H ≤ δ/2 := by
    apply le_of_mul_le_mul_left _ hk
    linarith only [hm,hk',(mass_unit H ht).1]
  linarith only [hs,hl,total_mass (S := S) hd hh hp ht hpt]

omit [Nonempty L] in
theorem crop_contradiction {K δ ε : ℝ} (hk : 0 < K) (hε : K*ε < δ/8)
    (ht : Bias t) (hh : Upper H) (hδ : δ/2 ≤ mass t (flag H))
    (hmin : ∀ G : Family I, Upper G → mass t (flag H) + K * missed U S H ≤
      mass t (flag G) + K * missed U S G) (J : Finset I)
    (ha : mass t (flag H) - mass t (fun y => (avg t (univ \ J) (flag H) y)^2) ≤ δ/8)
    {bad : L → Prop} (hb : uni (fun l => mark (bad l)) ≤ ε) (ho : Off U S J bad) :
    False := by
  have hm := hmin _ (crop_upper U S H bad)
  have hw := (ho.meets H).mass (crop_sub U S hh bad) ht ha
  have he := (crop_miss U S H bad).trans (add_le_add le_rfl hb)
  linarith only [hw,hm,mul_le_mul_of_nonneg_left he hk.le,hδ,hε]

/-- If every small set of coordinates can be discarded while preserving intersection
after a sufficiently small exceptional loss, the original family must have small measure. -/
theorem mask_lemma (hp : Bias p) (hp' : p < 1/2) {δ : ℝ} (hδ : 0 < δ) :
    ∃ (R : ℕ) (ε : ℝ), 0 < ε ∧
      ∀ {I L : Type} [Fintype I] [Fintype L] [Nonempty L] (U : L → Point I) (S : Finset L),
        Dominated p U → (∀ J : Finset I, #J ≤ R →
          ∃ bad : L → Prop, uni (fun l => mark (bad l)) ≤ ε ∧ Off U S J bad) →
        fraction S < δ := by
  let C := 2 / (1/2-p)
  let K := 2 / δ
  let ε := δ/16 / K
  have hg := sub_pos.mpr hp'
  have hc : 0 < C := by unfold C; positivity
  have hc' : 1 < C * (1/2-p) := by
    unfold C
    rw [div_mul_cancel₀ _ hg.ne']
    norm_num
  have hk : 0 < K := by unfold K; positivity
  have hk' : 2 ≤ K*δ := (div_mul_cancel₀ _ hδ.ne').symm.le
  have he : 0 < ε := by unfold ε; positivity
  have he' : K*ε < δ/8 := by
    unfold ε
    rw [mul_div_cancel₀ _ hk.ne']
    linarith only [hδ]
  obtain ⟨R,hR⟩ := bounded_masks hc (by positivity : 0 < δ/8)
  refine ⟨R,ε,he,?_⟩
  intro I L _ _ _ U S hd off
  by_contra! hs
  obtain ⟨t,H,ht,hpt,hh,hi,hmin⟩ := choose_mask hp hc' (fun G => K * missed U S G)
  have hl := penalty_bound hk hk' hp.prob ht.prob hpt hd hs hh hmin
  obtain ⟨J,_,hj,ha⟩ := hR t univ (flag H) (fun _ => false) ht hh.diff_bit hi
  rw [(flag_bit H).sq_eq] at ha
  obtain ⟨bad,hb,ho⟩ := off J hj
  exact crop_contradiction hk he' ht hh hl hmin J ha hb ho

end Octa

/- Compatible labels, exact finite sampling and cube concentration. -/

namespace Octa

abbrev RelOn (A : Type) := A → A → Prop

variable {I L : Type} {G : RelOn I} {p γ : ℝ}

/-- Every sufficiently large set contains a related pair. Loops count if present. -/
def Hits [Fintype I] (G : RelOn I) (δ : ℝ) := ∀ S : Finset I,
  δ * size I ≤ (#S : ℝ) → ∃ x ∈ S, ∃ y ∈ S, G x y

def Star (G : RelOn I) (x y b : I) := x ≠ y ∧ G b x ∧ G b y

def Thin (G : RelOn I) := ∀ ⦃x y b c⦄, Star G x y b → Star G x y c → b = c

structure Sparse (G : RelOn I) : Prop where
  symm : ∀ ⦃x y⦄, G x y → G y x
  loop : ∀ x, ¬G x x
  tri : ∀ ⦃x y z⦄, G x y → G y z → ¬G x z
  thin : Thin G

end Octa

namespace Octa

variable {I L : Type} {G : RelOn I} {p γ : ℝ}

def Double (G : RelOn I) (u v : Point I) :=
  ∃ x y b, Star G x y b ∧ u x = true ∧ u y = true ∧
    v x = true ∧ v y = true ∧ (u b = true ∨ v b = true)

def Fails (G : RelOn I) (u : Point I) (x y : I) :=
  ∃ b, Star G x y b ∧ u x = true ∧ u y = true ∧ u b = true

def Exceptional (G : RelOn I) (J : Finset I) (u : Point I) :=
  ∃ x ∈ J, ∃ y ∈ J, Fails G u x y

def OK (G : RelOn I) (U : L → Point I) : RelOn L := fun l m => ¬Double G (U l) (U m)

theorem OK.symm {U : L → Point I} {l m : L} (h : OK G U l m) : OK G U m l := by
  rintro ⟨x,y,b,hs,hx,hy,hx',hy',hb⟩
  exact h ⟨x,y,b,hs,hx',hy',hx,hy,hb.symm⟩

theorem double_off {U : L → Point I} {S : Finset L}
    (h : ∀ l ∈ S, ∀ m ∈ S, Double G (U l) (U m)) (J : Finset I) :
    Off U S J (fun l => Exceptional G J (U l)) := by
  intro l hl m hm ha hb
  obtain ⟨x,y,b,hs,hx,hy,hx',hy',hc⟩ := h l hl m hm
  by_cases hj : x ∈ J
  · by_cases hj' : y ∈ J
    · rcases hc with hc | hc
      · exact (ha ⟨x,hj,y,hj',b,hs,hx,hy,hc⟩).elim
      · exact (hb ⟨x,hj,y,hj',b,hs,hx',hy',hc⟩).elim
    · exact ⟨y,hj',hy,hy'⟩
  · exact ⟨x,hj,hx,hx'⟩

theorem mark_exists {A : Type} (J : Finset A) (P : A → Prop) :
    mark (∃ x ∈ J, P x) ≤ ∑ x ∈ J, mark (P x) := by
  by_cases h : ∃ x ∈ J, P x
  · rw [mark_yes h]
    obtain ⟨x,hx,hx'⟩ := h
    exact (mark_yes hx').symm.le.trans
      (single_le_sum (f := fun y => mark (P y)) (fun _ _ => mark_nn _) hx)
  · rw [mark_no h]
    exact sum_nonneg fun _ _ => mark_nn _

theorem union_bound {A : Type} [Fintype L] (J : Finset A) (P : A → L → Prop) :
    uni (fun l => mark (∃ x ∈ J, P x l)) ≤ ∑ x ∈ J, uni (fun l => mark (P x l)) :=
  (uni_mono (fun l => mark_exists J (fun i => P i l))).trans_eq
    (uni_sum J fun i l => mark (P i l))

variable [Fintype L] [Nonempty L] {U : L → Point I}

def Rare (G : RelOn I) (U : L → Point I) (γ : ℝ) := ∀ ⦃x y⦄, G x y →
  uni (fun l => mark (U l x = true ∧ U l y = true)) ≤ γ

theorem Thin.fails (ht : Thin G) (he : Rare G U γ) (hg : 0 ≤ γ) (x y : I) :
    uni (fun l => mark (Fails G (U l) x y)) ≤ γ := by
  by_cases h : ∃ b, Star G x y b
  · obtain ⟨b,hb⟩ := h
    refine (uni_mono ?_).trans (he hb.2.1)
    intro l
    apply mark_mono
    rintro ⟨c,hc,hx,_,hk⟩
    exact ⟨(ht hb hc).symm ▸ hk,hx⟩
  · refine uni_le fun l => ?_
    rw [mark_no (show ¬Fails G (U l) x y from fun ⟨b,hb,_⟩ => h ⟨b,hb⟩)]
    exact hg

theorem Thin.exceptional (ht : Thin G) (he : Rare G U γ) (hg : 0 ≤ γ) (J : Finset I) :
    uni (fun l => mark (Exceptional G J (U l))) ≤ (#J : ℝ)^2 * γ := by
  refine (union_bound J (fun x l => ∃ y ∈ J, Fails G (U l) x y)).trans ?_
  have h := sum_le_sum (s := J) fun x _ =>
    (union_bound J fun y l => Fails G (U l) x y).trans
      (sum_le_sum (s := J) fun y _ => ht.fails he hg x y)
  apply h.trans
  simp only [sum_const,nsmul_eq_mul]
  exact le_of_eq (by ring)

end Octa

namespace Octa

variable {I Q : Type}

/-- Swap a fresh uniform symbol with one coordinate. -/
def switch (i : I) (e : (I → Q) × Q) := (update e.1 i e.2, e.1 i)

def exchange (i : I) : Equiv.Perm ((I → Q) × Q) where
  toFun := switch i
  invFun := switch i
  left_inv := by rintro ⟨x,b⟩; simp [switch]
  right_inv := by rintro ⟨x,b⟩; simp [switch]

variable [Fintype I] [Fintype Q] [Nonempty Q]

theorem uni_refresh (i : I) (f : (I → Q) → ℝ) :
    uni (fun x : I → Q => uni fun b => f (update x i b)) = uni f := by
  have h := uni_perm (exchange i) (fun e : (I → Q) × Q => f e.1)
  rw [uni_prod,uni_prod] at h
  simpa only [exchange,switch,Equiv.coe_fn_mk,uni_const] using h

def rate (b : Q → Bool) : ℝ := uni fun q => mark (b q = true)

theorem rate_bool : rate (id : Bool → Bool) = 1/2 := by
  simp [rate,uni,size,mark]

omit [Nonempty Q] in
theorem rate_nn (b : Q → Bool) : 0 ≤ rate b := uni_nn fun _ => mark_nn _

theorem rate_form (b : Q → Bool) (f : Bool → ℝ) :
    uni (fun q => f (b q)) = mix (rate b) (f false) (f true) := by
  have h (q : Q) : f (b q) = f false + (f true - f false) * mark (b q = true) := by
    cases b q <;> simp [mark]
  simp only [h,uni_add,uni_mul,uni_const,mix,rate]
  ring

omit [Fintype I] [Fintype Q] [Nonempty Q] in
theorem comp_update (b : Q → Bool) (x : I → Q) (i : I) (q : Q) :
    b ∘ update x i q = update (b ∘ x) i (b q) := by
  funext j
  by_cases hj : j = i
  · simp [hj]
  · simp [update_of_ne hj]

theorem uni_step (b : Q → Bool) (i : I) (f : FieldOn I) :
    uni (fun x : I → Q => step (rate b) 0 i f (b ∘ x)) = uni (fun x => f (b ∘ x)) := by
  have he (x : I → Q) :
      step (rate b) 0 i f (b ∘ x) = uni fun q => f (b ∘ update x i q) := by
    simp only [comp_update,step_zero]
    exact (rate_form b (fun v => f (update (b ∘ x) i v))).symm
  simp only [he]
  exact uni_refresh i (fun x => f (b ∘ x))

theorem uni_avg (b : Q → Bool) (S : Finset I) (f : FieldOn I) :
    uni (fun x : I → Q => avg (rate b) S f (b ∘ x)) = uni (fun x => f (b ∘ x)) := by
  induction S using Finset.induction_on with
  | empty => simp
  | insert i S hi ih =>
    simp only [avg,noise_cons hi,uni_step]
    exact ih

theorem uni_iid (b : Q → Bool) (f : FieldOn I) :
    uni (fun x => f (b ∘ x)) = mass (rate b) f := by
  rw [← uni_avg b univ f]
  simp only [avg_all,uni_const]

theorem uni_coord (b : Q → Bool) (i : I) :
    uni (fun x : I → Q => mark (b (x i) = true)) = rate b := by
  rw [← uni_refresh i]
  simp only [update_self]
  exact uni_const (rate b)

theorem mass_half (f : FieldOn I) : mass (1/2) f = uni f := by
  simpa only [rate_bool,id_comp] using (uni_iid id f).symm

end Octa

namespace Octa

def takeBit (k : ℕ) : Option (Bool × Fin k) → Bool
  | none => false
  | some x => x.1

theorem takeBit_rate (k : ℕ) : rate (takeBit k) = (k : ℝ) / (2*k+1) := by
  simp [rate,uni,size,Fintype.card_option,Fintype.card_prod,Fintype.sum_option,
    Fintype.sum_prod_type,takeBit,mark]

theorem rate_near {d : ℝ} (hd : d < 1/16) :
    ∃ (Q : Type) (_inst : Fintype Q) (_inst2 : Nonempty Q) (b : Q → Bool),
      Bias (@rate Q _inst b) ∧ @rate Q _inst b < 1/2 ∧ 8*d ≤ @rate Q _inst b := by
  obtain ⟨k,hk⟩ := exists_nat_gt (1/(1-16*d))
  have hh : 0 < 1-16*d := by linarith only [hd]
  have hm := (div_lt_iff₀ hh).mp hk
  have hn : 0 < (k : ℝ) := (one_div_pos.mpr hh).trans hk
  have hk' : 1 ≤ (k : ℝ) := by exact_mod_cast (show 1 ≤ k by exact_mod_cast hn)
  refine ⟨Option (Bool × Fin k),inferInstance,inferInstance,takeBit k,?_⟩
  rw [takeBit_rate]
  have hb : 0 < 2*(k : ℝ)+1 := by positivity
  refine ⟨⟨(le_div_iff₀ hb).mpr ?_,(div_le_iff₀ hb).mpr ?_⟩,
    (div_lt_iff₀ hb).mpr ?_,(le_div_iff₀ hb).mpr ?_⟩ <;> linarith only [hk',hm,hd]

end Octa

namespace Octa

variable {p δ γ : ℝ}

/-- Uniform control of the independence ratio of the compatibility relation. -/
theorem profile_bound (hp : Bias p) (hp' : p < 1/2) (hδ : 0 < δ) :
    ∃ γ : ℝ, 0 < γ ∧
    ∀ {I L : Type} [Fintype I] [Fintype L] [Nonempty L] (G : RelOn I) (U : L → Point I),
      Thin G → Dominated p U → Rare G U γ → Hits (OK G U) δ := by
  obtain ⟨R,ε,he,h⟩ := mask_lemma hp hp' hδ
  let γ := ε / ((R : ℝ)^2+1)
  have hg : 0 < γ := by unfold γ; positivity
  have he' : ((R : ℝ)^2+1)*γ = ε := mul_div_cancel₀ _ (by positivity)
  refine ⟨γ,hg,?_⟩
  intro I L _ _ _ G U ht hd hr S hs
  by_contra! hn
  have hn' : ∀ l ∈ S, ∀ m ∈ S, Double G (U l) (U m) :=
    fun l hl m hm => not_not.mp (hn l hl m hm)
  apply not_lt.mpr ((le_div_iff₀ (size_pos L)).mpr hs) (h U S hd ?_)
  intro J hj
  refine ⟨fun l => Exceptional G J (U l), (ht.exceptional hr hg.le J).trans ?_,
    double_off hn' J⟩
  have hJ : (#J : ℝ) ≤ R := by exact_mod_cast hj
  have hh : (#J : ℝ)^2 ≤ (R : ℝ)^2+1 := by
    linarith only [pow_le_pow_left₀ (by positivity) hJ 2]
  exact (mul_le_mul_of_nonneg_right hh hg.le).trans_eq he'

variable {I D Q : Type}

abbrev Label (D I Q : Type) := D × (I → Q)

def screen (v : I → Point D) (b : Q → Bool) (l : Label D I Q) : Point I :=
  fun i => v i l.1 && b (l.2 i)

variable [Fintype I] [Fintype D] [Nonempty D] [Fintype Q] [Nonempty Q]

theorem screen_dom (v : I → Point D) (b : Q → Bool) :
    Dominated (rate b) (screen v b) := by
  intro H hh
  rw [uni_prod]
  refine uni_le fun d => ?_
  rw [← uni_iid b]
  refine uni_mono fun x => hh.mono ?_
  intro i
  exact Bool.le_iff_imp.mpr fun h => (Bool.and_eq_true _ _ |>.mp h).2

def Apart (γ : ℝ) (x y : Point D) :=
  uni (fun d => mark (x d = true ∧ y d = true)) ≤ γ

omit [Nonempty D] in
theorem screen_rare {G : RelOn I} (v : I → Point D) (b : Q → Bool)
    (h : ∀ ⦃i j⦄, G i j → Apart γ (v i) (v j)) :
    Rare G (screen v b) γ := by
  intro i j hij
  rw [uni_prod]
  refine (uni_mono ?_).trans (h hij)
  intro d
  refine uni_le fun x => mark_mono ?_
  simp only [screen,Bool.and_eq_true]
  exact fun h => ⟨h.1.1,h.2.1⟩

def Balanced (v : I → Point D) :=
  ∀ d, uni (fun i => mark (v i d = true)) = 1/2

theorem screen_density (v : I → Point D) (b : Q → Bool) (h : Balanced v) :
    uni (fun l => uni (fun i => mark (screen v b l i = true))) = rate b / 2 := by
  rw [uni_prod]
  have hd (d : D) :
      uni (fun x => uni fun i => mark (screen v b (d,x) i = true)) = rate b / 2 := by
    rw [uni_swap]
    have he (i : I) :
        uni (fun x => mark (screen v b (d,x) i = true)) = rate b * mark (v i d = true) := by
      cases hi : v i d
      · simp [screen,hi,mark,uni_const]
      · simp only [screen,hi,Bool.true_and,uni_coord,mark_yes True.intro,mul_one]
    simp only [he,uni_mul,h d]
    ring
  simp only [hd,uni_const]

end Octa

namespace Octa

variable {D : Type}

def flipAll : Equiv.Perm (Point D) where
  toFun x i := !(x i)
  invFun x i := !(x i)
  left_inv x := by funext i; simp
  right_inv x := by funext i; simp

variable [Fintype D]

def overlap (x y : Point D) : ℝ := ∑ i, mark (x i = true ∧ y i = true)

theorem overlap_flip (x : Point D) : overlap x (flipAll x) = 0 := by
  refine sum_eq_zero fun i _ => mark_no ?_
  intro h
  have ha : (!(x i)) = true := h.2
  simp [h.1] at ha

theorem overlap_inc (x y : Point D) (i : D) :
    overlap x (update y i true) = overlap x (update y i false) + mark (x i = true) := by
  unfold overlap
  rw [← add_sum_erase _ _ (mem_univ i),← add_sum_erase univ
    (fun j => mark (x j = true ∧ update y i false j = true)) (mem_univ i)]
  have hs : ∀ j ∈ univ.erase i,
      mark (x j = true ∧ update y i true j = true) =
      mark (x j = true ∧ update y i false j = true) := by
    intro j hj
    simp only [update_of_ne (mem_erase.mp hj).1]
  rw [sum_congr rfl hs]
  simp [mark,add_comm]

theorem variance_bound (f : FieldOn D) (h : ∀ i y, (diff i f y)^2 ≤ 1) :
    uni (fun x => (f x - uni f)^2) ≤ size D := by
  let z : Point D := fun _ => false
  have hw := poincare prob_half (Subset.refl (univ : Finset D)) f z
  rw [← projected_loss (Subset.refl univ)] at hw
  simp only [avg_all,mass_half] at hw
  apply hw.trans
  have hc : (∑ _ : D, (1:ℝ)) = size D := by simp [size]
  exact (sum_le_sum fun i _ => uni_le (h i)).trans_eq hc

theorem overlap_field (S : Finset (Point D)) (hs : S.Nonempty) :
    ∃ f : FieldOn D, (∀ i y, (diff i f y)^2 ≤ 1) ∧
      (∀ y ∈ S, f (flipAll y) = 0) ∧
      (∀ y, ∃ x ∈ S, f y = overlap x y) := by
  choose w hw hm using fun y => S.exists_min_image (fun x => overlap x y) hs
  let f := fun y => overlap (w y) y
  refine ⟨f,?_,?_,fun y => ⟨w y,hw y,rfl⟩⟩
  · intro i y
    let y₀ := update y i false
    let y₁ := update y i true
    have ha : f y₀ ≤ f y₁ := by
      have ht := hm y₀ _ (hw y₁)
      apply ht.trans
      exact le_of_eq_of_le (by rfl : overlap (w y₁) y₀ = overlap (w y₁) y₀)
        (by unfold f; rw [show y₁ = update y i true from rfl,overlap_inc]; exact le_add_of_nonneg_right (mark_nn _))
    have hb : f y₁ ≤ f y₀+1 := by
      apply (hm y₁ _ (hw y₀)).trans
      rw [show y₁ = update y i true from rfl,overlap_inc]
      exact add_le_add le_rfl (mark_le _)
    exact pow_le_one₀ (sub_nonneg.mpr ha) (sub_le_iff_le_add'.mpr hb)
  · intro y hy
    have he := hm (flipAll y) y hy
    rw [overlap_flip] at he
    exact le_antisymm he (sum_nonneg fun _ _ => mark_nn _)

theorem variance_lower (S : Finset (Point D)) {b : ℝ} (hb : 0 ≤ b)
    (f : FieldOn D) (hl : ∀ x ∈ S, b ≤ f x) (hz : ∀ x ∈ S, f (flipAll x) = 0)
    (hf : ∀ i y, (diff i f y)^2 ≤ 1) :
    b^2 * fraction S ≤ 4 * size D := by
  let g := fun x => (f x - uni f)^2
  have hh (x : Point D) : b^2 * mark (x ∈ S) ≤ 2 * (g x + g (flipAll x)) := by
    by_cases hx : x ∈ S
    · rw [mark_yes hx,mul_one]
      unfold g
      rw [hz x hx]
      linarith only [sq_nonneg (f x - 2*uni f),pow_le_pow_left₀ hb (hl x hx) 2]
    · rw [mark_no hx,mul_zero]
      unfold g
      positivity
  have he := uni_mono hh
  rw [uni_mul,uni_mem,uni_mul,uni_add,uni_perm flipAll g] at he
  have hw : uni g ≤ size D := variance_bound f hf
  linarith only [he,hw]

end Octa

namespace Octa

variable {D : Type} [Fintype D] [Nonempty D] {γ δ : ℝ}

omit [Nonempty D] in
theorem apart_symm {x y : Point D} (h : Apart γ x y) : Apart γ y x := by
  unfold Apart at *
  simpa only [and_comm] using h

theorem apart_iff (x y : Point D) : Apart γ x y ↔ overlap x y ≤ γ * size D :=
  div_le_iff₀ (size_pos D)

omit [Nonempty D] in
theorem cube_balanced : Balanced (fun x : Point D => x) := by
  intro d
  simpa only [rate_bool,id_eq] using uni_coord id d

theorem cube_hits (hg : 0 < γ) (hd : 0 < δ)
    (hw : 4 < γ^2 * δ * size D) :
    Hits (Apart γ : RelOn (Point D)) δ := by
  intro S hs
  by_contra! hno
  have hS : S.Nonempty := card_pos.mp (by
    have hh := (mul_pos hd (size_pos (Point D))).trans_le hs
    exact_mod_cast hh)
  obtain ⟨f,hf,hz,hwit⟩ := overlap_field S hS
  have hb := mul_pos hg (size_pos D)
  have hl (y : Point D) (hy : y ∈ S) : γ * size D ≤ f y := by
    obtain ⟨x,hx,he⟩ := hwit y
    rw [he]
    exact (lt_of_not_ge (fun h => hno x hx y hy ((apart_iff _ _).mpr h))).le
  have hs' : δ ≤ fraction S := (le_div_iff₀ (size_pos _)).mpr hs
  have hv := variance_lower S hb.le f hl hz hf
  linarith only [mul_le_mul_of_nonneg_left hs' (sq_nonneg (γ * size D)),
    mul_lt_mul_of_pos_right hw (size_pos D),hv]

theorem many_bits (hg : 0 < γ) (hd : 0 < δ) :
    ∃ (D : Type) (i : Fintype D), Nonempty D ∧ 4 < γ^2 * δ * @size D i := by
  obtain ⟨d,hd'⟩ := exists_nat_gt (4/(γ^2 * δ))
  have hm : 0 < γ^2 * δ := by positivity
  have hn : (0:ℝ) < d := lt_trans (by positivity) hd'
  have hdn : 0 < d := by exact_mod_cast hn
  refine ⟨Fin d,inferInstance,Fin.pos_iff_nonempty.mp hdn,?_⟩
  simpa only [size,Fintype.card_fin] using (div_lt_iff₀' hm).mp hd'

end Octa

/- Greedy insertion of many edges in every large set. -/

namespace Octa

abbrev Arcs (A : Type) := Finset (A × A)

variable {A : Type} {E W : Arcs A} {F : Finset (Finset A)} {q : ℝ}

def Inside (S : Finset A) (e : A × A) : Prop := e.1 ∈ S ∧ e.2 ∈ S
def withinCount (E : Arcs A) (S : Finset A) : ℕ := #(E.filter (Inside S))
def wt (E : Arcs A) (S : Finset A) : ℝ := (1/2 : ℝ)^withinCount E S
def pot (F : Finset (Finset A)) (E : Arcs A) : ℝ := ∑ S ∈ F, wt E S

theorem wt_nn (E : Arcs A) (S : Finset A) : 0 ≤ wt E S := by unfold wt; positivity

theorem wt_ins {e : A × A} (he : e ∉ E) (S : Finset A) :
    wt (insert e E) S = wt E S - (wt E S/2)*mark (Inside S e) := by
  unfold wt withinCount
  rw [filter_insert]
  by_cases h : Inside S e
  · rw [if_pos h,card_insert_of_notMem (show e ∉ E.filter (Inside S) from
      fun h => he (mem_filter.mp h).1),pow_succ,mark_yes h]
    ring
  · rw [if_neg h,mark_no h,mul_zero,sub_zero]

theorem wt_sum (S : Finset A) (hf : ∀ e ∈ W, e ∉ E)
    (h : q * (#W : ℝ) ≤ withinCount W S) :
    (∑ e ∈ W, wt (insert e E) S) ≤ (#W : ℝ)*((1-q/2)*wt E S) := by
  rw [sum_congr rfl (fun e he => wt_ins (hf e he) S),sum_sub_distrib,
    sum_const,nsmul_eq_mul,← mul_sum,sum_mark]
  unfold withinCount at h
  linarith only [mul_le_mul_of_nonneg_left h (wt_nn E S)]

theorem pot_step (hw : W.Nonempty) (hf : ∀ e ∈ W, e ∉ E)
    (h : ∀ S ∈ F, q * (#W : ℝ) ≤ withinCount W S) :
    ∃ e ∈ W, pot F (insert e E) ≤ (1-q/2)*pot F E := by
  by_contra! no
  have ht := sum_lt_sum_of_nonempty hw no
  unfold pot at ht
  rw [sum_const,nsmul_eq_mul,sum_comm] at ht
  have hh := sum_le_sum fun S hS => wt_sum S hf (h S hS)
  rw [← mul_sum,← mul_sum] at hh
  exact not_lt.mpr hh ht

theorem pot_greedy (T : ℕ) (hq : q ≤ 1) (P : Arcs A → Prop) (h0 : P ∅)
    (h : ∀ E : Arcs A, P E → #E < T →
      ∃ W : Arcs A, W.Nonempty ∧ (∀ e ∈ W, e ∉ E) ∧ (∀ e ∈ W, P (insert e E)) ∧
      (∀ S ∈ F, q * (#W : ℝ) ≤ withinCount W S)) :
    ∃ E : Arcs A, P E ∧ #E = T ∧ pot F E ≤ (1-q/2)^T * (#F : ℝ) := by
  have step (t : ℕ) (ht : t ≤ T) :
      ∃ E : Arcs A, P E ∧ #E = t ∧ pot F E ≤ (1-q/2)^t * (#F : ℝ) := by
    induction t with
    | zero =>
      refine ⟨∅,h0,card_empty,?_⟩
      simp [pot,wt,withinCount]
    | succ t ih =>
      obtain ⟨E,hE,he,hw⟩ := ih (by omega)
      obtain ⟨W,hW,hf,hp,hq'⟩ := h E hE (by omega)
      obtain ⟨e,he',hl⟩ := pot_step hW hf hq'
      refine ⟨insert e E,hp e he',by rw [card_insert_of_notMem (hf e he'),he],?_⟩
      rw [pow_succ',mul_assoc]
      exact hl.trans (mul_le_mul_of_nonneg_left hw (by linarith only [hq]))
  exact step T le_rfl

end Octa

namespace Octa

variable {q : ℝ} {k : ℕ} {A : Type} [Fintype A] [Nonempty A]

def Budget (q : ℝ) (k : ℕ) := 0 < k ∧ (1-q/2)^k < 1/2

theorem exists_budget (hq : 0 < q) : ∃ k, Budget q k := by
  obtain ⟨k,hk⟩ := exists_pow_lt_of_lt_one (by norm_num : (0:ℝ) < 1/2)
    (by linarith only [hq] : 1-q/2 < 1)
  refine ⟨k,Nat.pos_of_ne_zero ?_,hk⟩
  rintro rfl
  norm_num at hk

theorem Budget.small (hk : Budget q k) (hq : q ≤ 1) (r n a : ℕ) (hn : 0 < n)
    (ha : (a : ℝ) ≤ 2^n) :
    (1-q/2)^(k*(r+1)*n) * a < (1/2 : ℝ)^(r*n) := by
  have hp : 0 ≤ 1-q/2 := by linarith only [hq]
  apply lt_of_le_of_lt (mul_le_mul_of_nonneg_left ha (pow_nonneg hp _))
  rw [mul_assoc k, pow_mul]
  have ht : ((1-q/2)^k)^((r+1)*n) < (1/2)^((r+1)*n) :=
    pow_lt_pow_left₀ hk.2 (pow_nonneg hp k) (by positivity)
  apply lt_of_lt_of_eq (mul_lt_mul_of_pos_right ht (by positivity : (0:ℝ) < 2^n))
  rw [add_mul,one_mul,pow_add,mul_assoc,← mul_pow]
  norm_num

def big (A : Type) [Fintype A] (δ : ℝ) : Finset (Finset A) :=
  univ.filter (fun S => δ * size A ≤ (#S : ℝ))

omit [Nonempty A] in
theorem mem_big {S : Finset A} {δ : ℝ} : S ∈ big A δ ↔ δ * size A ≤ (#S : ℝ) := by
  simp [big]

omit [Nonempty A] in
theorem univ_big {δ : ℝ} (hd : δ ≤ 1) : (univ : Finset A) ∈ big A δ := by
  rw [mem_big,card_univ]
  exact mul_le_of_le_one_left (size_nn A) hd

def Many (E : Arcs A) (δ : ℝ) (r : ℕ) := ∀ S ∈ big A δ, r * Fintype.card A < withinCount E S

theorem Budget.select (hk : Budget q k) (hq : q ≤ 1) (r : ℕ) (δ : ℝ)
    (P : Arcs A → Prop) (h0 : P ∅)
    (h : ∀ E : Arcs A, P E → #E < k*(r+1)*Fintype.card A →
      ∃ W : Arcs A, W.Nonempty ∧ (∀ e ∈ W, e ∉ E) ∧ (∀ e ∈ W, P (insert e E)) ∧
      (∀ S ∈ big A δ, q * (#W : ℝ) ≤ withinCount W S)) :
    ∃ E : Arcs A, P E ∧ #E = k*(r+1)*Fintype.card A ∧ Many E δ r := by
  obtain ⟨E,hE,he,ht⟩ := pot_greedy _ hq P h0 h
  refine ⟨E,hE,he,?_⟩
  intro S hs
  have hb : (#(big A δ) : ℝ) ≤ 2^Fintype.card A := by
    exact_mod_cast ((card_le_univ (big A δ)).trans_eq (Fintype.card_finset (α := A)))
  have hm := ht.trans_lt (hk.small hq r _ _ Fintype.card_pos hb)
  have hl := single_le_sum (f := wt E) (fun _ _ => wt_nn _ _) hs
  by_contra! ha
  exact not_le.mpr (hl.trans_lt hm)
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) ha)

def undir (E : Arcs A) : RelOn A := fun x y => (x,y) ∈ E ∨ (y,x) ∈ E

omit [Fintype A] [Nonempty A] in
theorem undir_symm {E : Arcs A} {x y : A} (h : undir E x y) : undir E y x := h.symm

omit [Nonempty A] in
theorem Many.hits {E : Arcs A} {δ : ℝ} {r : ℕ} (h : Many E δ r) : Hits (undir E) δ := by
  intro S hs
  have hh : 0 < #(E.filter (Inside S)) := (Nat.zero_le _).trans_lt (h S (mem_big.mpr hs))
  obtain ⟨⟨x,y⟩,he⟩ := card_pos.mp hh
  obtain ⟨hw,hx,hy⟩ := mem_filter.mp he
  exact ⟨x,hx,y,hy,Or.inl hw⟩

end Octa

namespace Octa

/-- Count satisfying inputs, with real values to keep density inequalities direct. -/
def cnt {A : Type} [Fintype A] (P : A → Prop) : ℝ := ∑ a, mark (P a)

variable {A B : Type} [Fintype A] [Fintype B] {P Q : A → Prop}

theorem cnt_filter (P : A → Prop) [DecidablePred P] : cnt P = (#(univ.filter P) : ℝ) :=
  sum_mark _ _

theorem cnt_mem (S : Finset A) : cnt (fun x => x ∈ S) = (#S : ℝ) := by
  rw [cnt_filter,show univ.filter (fun x => x ∈ S) = S by ext; simp]

theorem cnt_nn (P : A → Prop) : 0 ≤ cnt P := sum_nonneg fun _ _ => mark_nn _

theorem cnt_le (P : A → Prop) : cnt P ≤ size A := by
  rw [cnt_filter,size]
  exact_mod_cast (card_le_univ (univ.filter P))

theorem cnt_mono (h : ∀ a, P a → Q a) : cnt P ≤ cnt Q :=
  sum_le_sum fun a _ => mark_mono (h a)

theorem cnt_eq (h : ∀ a, P a ↔ Q a) : cnt P = cnt Q := by
  rw [show P = Q from funext fun a => propext (h a)]

theorem mark_or (P Q : Prop) : mark (P ∨ Q) ≤ mark P + mark Q := by
  by_cases hp : P
  · exact (mark_mono fun _ => hp).trans (le_add_of_nonneg_right (mark_nn _))
  · exact (mark_mono fun h => h.resolve_left hp).trans (le_add_of_nonneg_left (mark_nn _))

theorem mark_and (P Q : Prop) : mark (P ∧ Q) = mark P * mark Q := by
  by_cases hp : P
  · simp [hp,mark]
  · simp [hp,mark]

theorem cnt_or (P Q : A → Prop) :
    cnt (fun a => P a ∨ Q a) ≤ cnt P + cnt Q := by
  unfold cnt
  rw [← sum_add_distrib]
  exact sum_le_sum fun _ _ => mark_or _ _

theorem cnt_loss (P Q : A → Prop) :
    cnt P - cnt Q ≤ cnt (fun x => P x ∧ ¬Q x) := by
  rw [sub_le_iff_le_add]
  exact (cnt_mono fun x hx => show (P x ∧ ¬Q x) ∨ Q x from
    or_iff_not_imp_right.mpr fun h => ⟨hx,h⟩).trans (cnt_or _ _)

theorem cnt_and (p : Prop) (P : A → Prop) : cnt (fun a => p ∧ P a) = mark p * cnt P := by
  simp only [cnt,mark_and,← mul_sum]

theorem cnt_exists (P : A → B → Prop) :
    cnt (fun b => ∃ a, P a b) ≤ ∑ a, cnt (P a) := by
  have h (b : B) : mark (∃ a, P a b) ≤ ∑ a, mark (P a b) := by
    by_cases hp : ∃ a, P a b
    · rw [mark_yes hp]
      obtain ⟨a,ha⟩ := hp
      exact (mark_yes ha).symm.le.trans (single_le_sum (f := fun a => mark (P a b))
        (fun _ _ => mark_nn _) (mem_univ a))
    · rw [mark_no hp]
      exact sum_nonneg fun _ _ => mark_nn _
  unfold cnt
  rw [sum_comm (s := (univ : Finset A))]
  exact sum_le_sum fun b _ => h b

theorem cnt_prod (P : A × B → Prop) : cnt P = ∑ a, cnt fun b => P (a,b) :=
  Fintype.sum_prod_type _

theorem cnt_rev (P : A × B → Prop) : cnt P = ∑ b, cnt fun a => P (a,b) :=
  Fintype.sum_prod_type_right _

theorem cnt_swap (P : A × B → Prop) : cnt (fun e : B × A => P e.swap) = cnt P := by
  rw [cnt_prod,cnt_rev P]
  rfl

theorem cnt_fst (P : A → Prop) : cnt (fun e : A × B => P e.1) = cnt P * size B := by
  rw [cnt_prod]
  simp only [cnt,sum_const,card_univ,nsmul_eq_mul,← mul_sum,size]
  ring

theorem cnt_snd (P : B → Prop) : cnt (fun e : A × B => P e.2) = cnt P * size A := by
  rw [cnt_rev]
  simp only [cnt,sum_const,card_univ,nsmul_eq_mul,← mul_sum,size]
  ring

theorem cnt_eq_one (a : A) : cnt (fun x => x = a) = 1 := by simp [cnt,mark]

theorem cnt_inside (P : A × A → Prop) [DecidablePred P] (S : Finset A) :
    cnt (fun e => P e ∧ Inside S e) = withinCount (univ.filter P) S := by
  rw [cnt_filter,withinCount,filter_filter]

end Octa

namespace Octa

variable {A : Type} [Fintype A] {δ q N : ℝ} {E : Arcs A} {P : Arcs A → Prop}

def Supply (P : Arcs A → Prop) (E : Arcs A) (q δ : ℝ) := ∃ W : Arcs A,
  W.Nonempty ∧ (∀ e ∈ W, e ∉ E) ∧ (∀ e ∈ W, P (insert e E)) ∧
    ∀ S ∈ big A δ, q * (#W : ℝ) ≤ withinCount W S

theorem supply_of (hd : δ ≤ 1) (hq : 0 < q) (hn : 0 < N)
    (C B : A × A → Prop) (hc : cnt C ≤ N) (hb : cnt B ≤ q*N)
    (hS : ∀ S ∈ big A δ, 2*q*N ≤ cnt (fun e => C e ∧ Inside S e))
    (hp : ∀ e, C e → ¬B e → e ∉ E ∧ P (insert e E)) : Supply P E q δ := by
  let W := univ.filter fun e => C e ∧ ¬B e
  have hw (S : Finset A) (hs : S ∈ big A δ) : q*N ≤ (withinCount W S : ℝ) := by
    have h := cnt_loss (fun e => C e ∧ Inside S e) B
    have hh := cnt_eq (P := fun e => (C e ∧ Inside S e) ∧ ¬B e)
      (Q := fun e => (C e ∧ ¬B e) ∧ Inside S e) fun _ => and_right_comm
    rw [hh,cnt_inside (fun e => C e ∧ ¬B e)] at h
    change q*N ≤ (withinCount (univ.filter fun e => C e ∧ ¬B e) S : ℝ)
    refine le_trans ?_ h
    linarith only [hS S hs,hb]
  have hw' : (#W : ℝ) ≤ N := by
    unfold W
    rw [← cnt_filter]
    exact (cnt_mono fun _ h => h.1).trans hc
  have ins (e) (he : e ∈ W) := hp e (mem_filter.mp he).2.1 (mem_filter.mp he).2.2
  refine ⟨W,?_,fun e he => (ins e he).1,fun e he => (ins e he).2,
    fun S hs => (mul_le_mul_of_nonneg_left hw' hq.le).trans (hw S hs)⟩
  have hn' := (mul_pos hq hn).trans_le (hw univ (univ_big hd))
  have hpos : 0 < withinCount W univ := by exact_mod_cast hn'
  exact card_pos.mp (hpos.trans_le (card_filter_le _ _))

end Octa

namespace Octa

variable {I M : Type} [Fintype I] [Fintype M] {δ t : ℝ}

def thick (S : Finset (I × M)) (i : I) := cnt (fun u => (i,u) ∈ S)
def rich (S : Finset (I × M)) (δ : ℝ) := univ.filter fun i => δ * size M ≤ thick S i

theorem rich_card [Nonempty M] (hd : 0 ≤ δ) (S : Finset (I × M))
    (hs : (δ+t)*size (I × M) ≤ (#S : ℝ)) : t * size I ≤ (#(rich S δ) : ℝ) := by
  have h (i : I) (_ : i ∈ univ) :
      thick S i ≤ δ*size M + mark (i ∈ rich S δ) * size M := by
    by_cases hi : i ∈ rich S δ
    · rw [mark_yes hi,one_mul]
      exact (cnt_le _).trans (le_add_of_nonneg_left (mul_nonneg hd (size_nn M)))
    · have hl : thick S i < δ * size M :=
        lt_of_not_ge fun he => hi (mem_filter.mpr ⟨mem_univ _,he⟩)
      rw [mark_no hi,zero_mul,add_zero]
      exact hl.le
  have he : (∑ i, thick S i) = (#S : ℝ) :=
    (cnt_prod (fun x => x ∈ S)).symm.trans (cnt_mem _)
  have hh := sum_le_sum h
  rw [he,sum_add_distrib,sum_const,card_univ,nsmul_eq_mul,← sum_mul,
    ← cnt,cnt_mem] at hh
  rw [size_prod] at hs
  apply le_of_mul_le_mul_right _ (size_pos M)
  unfold size at *
  linarith only [hs,hh]

def raised (P : I × I → Prop) (e : (I × M) × I × M) := P (e.1.1,e.2.1)

theorem cnt_raised (P : I × I → Prop) (S : Finset (I × M)) :
    cnt (fun e => raised P e ∧ Inside S e) =
      ∑ e : I × I, mark (P e) * (thick S e.1 * thick S e.2) := by
  simp only [cnt,Fintype.sum_prod_type,raised,Inside,mark_and,thick]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  simp only [← mul_sum,← sum_mul]

theorem cnt_raised_all (M : Type) [Fintype M] (P : I × I → Prop) :
    cnt (raised (M := M) P) = cnt P * (size M)^2 := by
  have ht (i : I) : thick (univ : Finset (I × M)) i = size M := by
    simp [thick,cnt,mark,size]
  have h := cnt_raised P (univ : Finset (I × M))
  simpa only [Inside,mem_univ,and_self,and_true,ht,← sum_mul,sq,cnt] using h

theorem raised_lower (P : I × I → Prop) (S : Finset (I × M)) (hd : 0 ≤ δ) :
    cnt (fun e => P e ∧ Inside (rich S δ) e) * (δ * size M)^2 ≤
      cnt (fun e => raised P e ∧ Inside S e) := by
  rw [cnt_raised,cnt,sum_mul]
  refine sum_le_sum fun e _ => ?_
  by_cases h : P e ∧ Inside (rich S δ) e
  · rw [mark_yes h,mark_yes h.1,one_mul,one_mul,sq]
    have hm := mul_nonneg hd (size_nn M)
    exact mul_le_mul (mem_filter.mp h.2.1).2 (mem_filter.mp h.2.2).2 hm (cnt_nn _)
  · rw [mark_no h,zero_mul]
    exact mul_nonneg (mark_nn _) (mul_nonneg (cnt_nn _) (cnt_nn _))

end Octa

/- The first lift avoids cycles of length at most four. -/

namespace Octa

variable {A : Type} {E : Arcs A} {x y u v w z : A}

def Short (E : Arcs A) (x y : A) :=
  x = y ∨ undir E x y ∨ (∃ w, undir E x w ∧ undir E w y) ∨
    ∃ w z, undir E x w ∧ undir E w z ∧ undir E z y

def Fresh (x y u v : A) := (u = x ∧ v = y) ∨ (u = y ∧ v = x)

theorem Short.symm (h : Short E x y) : Short E y x := by
  rcases h with h | h | ⟨w,h,h'⟩ | ⟨w,z,h,h',h''⟩
  · exact .inl h.symm
  · exact .inr (.inl (undir_symm h))
  · exact .inr (.inr (.inl ⟨w,undir_symm h',undir_symm h⟩))
  · exact .inr (.inr (.inr ⟨z,w,undir_symm h'',undir_symm h',undir_symm h⟩))

theorem edge_ins (h : undir (insert (x,y) E) u v) : undir E u v ∨ Fresh x y u v := by
  simp only [undir,mem_insert,Prod.mk.injEq] at h
  unfold undir Fresh
  rcases h with (h|h)|(h|h)
  · exact .inr (.inl h)
  · exact .inl (.inl h)
  · exact .inr (.inr h.symm)
  · exact .inl (.inr h)

theorem Fresh.outside (h : Fresh x y u v) (hs : ¬Short E x y) : ¬Short E u v := by
  rcases h with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact hs
  · exact fun hw => hs hw.symm

theorem Fresh.restore (h : Fresh x y u v) (hw : w ≠ u) (hw' : w ≠ v)
    (he : undir (insert (x,y) E) w z) : undir E w z := by
  rcases edge_ins he with hg | ⟨h',_⟩ | ⟨h',_⟩
  · exact hg
  · rcases h with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> contradiction
  · rcases h with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> contradiction

theorem ins_loop (h : Sparse (undir E)) (hs : ¬Short E x y) (u : A) :
    ¬undir (insert (x,y) E) u u := by
  intro hu
  rcases edge_ins hu with hg|hf
  · exact h.loop u hg
  · exact hf.outside hs (.inl rfl)

theorem ins_ne (h : Sparse (undir E)) (hs : ¬Short E x y)
    (he : undir (insert (x,y) E) u v) : u ≠ v := fun hv =>
  ins_loop h hs v (hv ▸ he)

theorem ins_triangle (h : Sparse (undir E)) (hs : ¬Short E x y)
    (h₁ : undir (insert (x,y) E) u v) (h₂ : undir (insert (x,y) E) v w)
    (h₃ : undir (insert (x,y) E) w u) : undir E u v := by
  rcases edge_ins h₁ with hg|hf
  · exact hg
  · have ho {a : A} (ha : undir (insert (x,y) E) w a) :=
      hf.restore (ins_ne h hs h₃) (ins_ne h hs h₂).symm ha
    exact (hf.outside hs (.inr (.inr (.inl
      ⟨w,undir_symm (ho h₃),ho (undir_symm h₂)⟩)))).elim

theorem ins_square (h : Sparse (undir E)) (hs : ¬Short E x y)
    (h₁ : undir (insert (x,y) E) u v) (h₂ : undir (insert (x,y) E) v w)
    (h₃ : undir (insert (x,y) E) w z) (h₄ : undir (insert (x,y) E) z u)
    (hu : u ≠ w) (hv : v ≠ z) : undir E u v := by
  rcases edge_ins h₁ with hg|hf
  · exact hg
  · have ho {a : A} (ha : undir (insert (x,y) E) w a) :=
      hf.restore hu.symm (ins_ne h hs h₂).symm ha
    have ho' {a : A} (ha : undir (insert (x,y) E) z a) :=
      hf.restore (ins_ne h hs h₄) hv.symm ha
    exact (hf.outside hs (.inr (.inr (.inr
      ⟨z,w,undir_symm (ho' h₄),undir_symm (ho h₃),ho (undir_symm h₂)⟩)))).elim

theorem Sparse.insert (h : Sparse (undir E)) (hs : ¬Short E x y) :
    Sparse (undir (insert (x,y) E)) := by
  refine ⟨fun _ _ he => undir_symm he,ins_loop h hs,?_,?_⟩
  · intro u v w h₁ h₂ h₃
    have h₄ := undir_symm h₃
    exact h.tri (ins_triangle h hs h₁ h₂ h₄) (ins_triangle h hs h₂ h₄ h₁)
      (undir_symm (ins_triangle h hs h₄ h₁ h₂))
  · rintro u v w z ⟨hu,h₁,h₂⟩ ⟨_,h₃,h₄⟩
    by_contra hw
    change w ≠ z at hw
    have he := undir_symm h₃
    have he' := undir_symm h₂
    exact hw (h.thin
      ⟨hu,ins_square h hs h₁ he h₄ he' hw hu,
        undir_symm (ins_square h hs he' h₁ he h₄ hu.symm hw)⟩
      ⟨hu,undir_symm (ins_square h hs he h₄ he' h₁ hu hw.symm),
        ins_square h hs h₄ he' h₁ he hw.symm hu.symm⟩)

theorem sparse_empty : Sparse (undir (∅ : Arcs A)) := by
  have he (x y : A) : ¬undir (∅ : Arcs A) x y := by simp [undir]
  exact ⟨fun x y h => (he x y h).elim,fun x => he x x,
    fun x y _ h => (he x y h).elim,fun _ _ _ _ h => (he _ _ h.2.1).elim⟩

end Octa

namespace Octa

variable {A : Type} [Fintype A] {E : Arcs A} {d m : ℝ}

def deg (E : Arcs A) (x : A) := cnt (undir E x)
def Capped (E : Arcs A) (d : ℝ) := ∀ x, deg E x ≤ d

theorem sum_deg (E : Arcs A) : (∑ x, deg E x) ≤ 2 * (#E : ℝ) := by
  have hh := cnt_or (fun e => e ∈ E) (fun e : A × A => e.swap ∈ E)
  rw [cnt_swap (fun e => e ∈ E),cnt_mem,cnt_prod] at hh
  rw [two_mul]
  exact hh

theorem deg_ins (E : Arcs A) (x y z : A) :
    deg (insert (x,y) E) z ≤ deg E z + (mark (z = x) + mark (z = y)) := by
  have ht (w : A) (hw : undir (insert (x,y) E) z w) :
      undir E z w ∨ ((z = x ∧ w = y) ∨ (z = y ∧ w = x)) := edge_ins hw
  apply (cnt_mono ht).trans
  apply (cnt_or _ _).trans
  refine add_le_add le_rfl ?_
  apply (cnt_or _ _).trans
  rw [cnt_and,cnt_and,cnt_eq_one,cnt_eq_one,mul_one,mul_one]

theorem Capped.insert (h : Capped E d) {x y : A}
    (hx : deg E x < d-1) (hy : deg E y < d-1) (hne : x ≠ y) :
    Capped (insert (x,y) E) d := by
  intro z
  apply (deg_ins E x y z).trans
  by_cases h1 : z = x
  · subst z
    rw [mark_yes rfl,mark_no hne]
    linarith only [hx]
  by_cases h2 : z = y
  · subst z
    rw [mark_no h1,mark_yes rfl]
    linarith only [hy]
  rw [mark_no h1,mark_no h2,zero_add,add_zero]
  exact h z

theorem near_cap (E : Arcs A) (d : ℝ) :
    (d-1) * cnt (fun x => d-1 ≤ deg E x) ≤ 2 * (#E : ℝ) := by
  unfold cnt
  rw [mul_sum]
  apply le_trans _ (sum_deg E)
  apply sum_le_sum
  intro x _
  by_cases hx : d-1 ≤ deg E x
  · rwa [mark_yes hx,mul_one]
  · rw [mark_no hx,mul_zero]
    exact cnt_nn _

theorem cnt_link (x : A) (R : RelOn A) (h : ∀ y, cnt (R y) ≤ m) :
    cnt (fun z => ∃ y, undir E x y ∧ R y z) ≤ deg E x * m := by
  refine (cnt_exists (fun y z => undir E x y ∧ R y z)).trans ?_
  rw [deg,cnt,sum_mul]
  exact sum_le_sum fun y _ =>
    (cnt_and _ _).le.trans (mul_le_mul_of_nonneg_left (h y) (mark_nn _))

theorem Capped.short (hc : Capped E d) (hd : 0 ≤ d) (x : A) :
    cnt (Short E x) ≤ 1+d+d^2+d^3 := by
  have hl (y : A) :
      cnt (fun z => ∃ w, undir E y w ∧ undir E w z) ≤ d^2 := by
    rw [sq]
    exact (cnt_link y (undir E) hc).trans (mul_le_mul_of_nonneg_right (hc y) hd)
  have hh := cnt_link (E := E) x (fun y z => ∃ w, undir E y w ∧ undir E w z) hl
  have h3 : cnt (fun y => ∃ w z, undir E x w ∧ undir E w z ∧ undir E z y) ≤ d^3 := by
    refine le_trans ?_ (hh.trans ?_)
    · exact cnt_mono fun y ⟨w,z,ha,hb,hc⟩ => ⟨w,ha,z,hb,hc⟩
    · rw [pow_succ' d 2]
      exact mul_le_mul_of_nonneg_right (hc x) (sq_nonneg d)
  have he : cnt (fun y => x = y) = 1 :=
    (cnt_eq (Q := fun y => y = x) fun _ => eq_comm).trans (cnt_eq_one _)
  rw [show 1+d+d^2+d^3 = 1+(d+(d^2+d^3)) by ring]
  unfold Short
  refine (cnt_or _ _).trans (add_le_add he.le ?_)
  refine (cnt_or _ _).trans (add_le_add (hc x) ?_)
  exact (cnt_or _ _).trans (add_le_add (hl x) h3)

end Octa

namespace Octa

variable {A : Type} [Fintype A] {E : Arcs A} {q d : ℝ} {k r : ℕ}

def Unsafe (E : Arcs A) (d : ℝ) (e : A × A) :=
  (d-1 ≤ deg E e.1) ∨ (d-1 ≤ deg E e.2) ∨ Short E e.1 e.2

theorem many_sat (hd : 1 < d) (hd' : 8*k*(r+1:ℝ) ≤ (d-1)*q)
    (he : #E < k*(r+1)*Fintype.card A) :
    cnt (fun x => d-1 ≤ deg E x) ≤ q*size A/4 := by
  have ht : (#E : ℝ) < k*(r+1:ℝ)*size A := by
    unfold size
    exact_mod_cast he
  apply le_of_mul_le_mul_left _ (sub_pos.mpr hd)
  linarith only [near_cap E d,ht,mul_le_mul_of_nonneg_right hd' (size_nn A)]

theorem unsafe_bound (hd : 1 < d) (hd' : 8*k*(r+1:ℝ) ≤ (d-1)*q)
    (hn : 1+d+d^2+d^3 ≤ q * size A / 2) (hc : Capped E d)
    (he : #E < k*(r+1)*Fintype.card A) :
    cnt (Unsafe E d) ≤ q * (size A)^2 := by
  have hs : cnt (fun e : A × A => Short E e.1 e.2) ≤ size A*(1+d+d^2+d^3) := by
    rw [cnt_prod]
    apply (sum_le_sum (fun x _ => hc.short (by linarith only [hd]) x)).trans
    rw [sum_const,card_univ,nsmul_eq_mul]; exact le_rfl
  unfold Unsafe
  apply (cnt_or _ _).trans
  apply (add_le_add le_rfl (cnt_or _ _)).trans
  rw [cnt_fst (fun x => d-1 ≤ deg E x),cnt_snd (fun x => d-1 ≤ deg E x)]
  linarith only [hs,mul_le_mul_of_nonneg_right (many_sat hd hd' he) (size_nn A),
    mul_le_mul_of_nonneg_left hn (size_nn A)]

def Safe (C : A × A → Prop) (d : ℝ) (E : Arcs A) :=
  Sparse (undir E) ∧ Capped E d ∧ ∀ e ∈ E, C e

theorem safe_empty (C : A × A → Prop) (hd : 1 < d) : Safe C d ∅ := by
  refine ⟨sparse_empty,?_,fun _ h => (notMem_empty _ h).elim⟩
  intro x
  simp [deg,cnt,undir,mark]
  linarith only [hd]

theorem Safe.insert {C : A × A → Prop} (h : Safe C d E) (e : A × A) (hc : C e)
    (hb : ¬Unsafe E d e) : e ∉ E ∧ Safe C d (insert e E) := by
  rcases e with ⟨x,y⟩
  simp only [Unsafe,not_or,not_le] at hb
  have hs := hb.2.2
  refine ⟨fun he => hs (.inr (.inl (.inl he))),h.1.insert hs,
    h.2.1.insert hb.1 hb.2.1 (fun he => hs (.inl he)),?_⟩
  intro e he
  rcases mem_insert.mp he with rfl|he
  · exact hc
  · exact h.2.2 e he

theorem Safe.supply [Nonempty A] {δ : ℝ} {C : A × A → Prop} (h : Safe C d E)
    (hq : 0 < q) (hd : 1 < d) (hd' : 8*k*(r+1:ℝ) ≤ (d-1)*q)
    (hn : 1+d+d^2+d^3 ≤ q * size A / 2) (he : #E < k*(r+1)*Fintype.card A)
    (hδ : δ ≤ 1) (hc : ∀ S ∈ big A δ, 2*q*(size A)^2 ≤ cnt (fun e => C e ∧ Inside S e)) :
    Supply (Safe C d) E q δ := by
  have hN : cnt C ≤ (size A)^2 := (cnt_le C).trans_eq (by rw [size_prod,sq])
  exact supply_of hδ hq (sq_pos_of_pos (size_pos A)) C (Unsafe E d) hN
    (unsafe_bound hd hd' hn h.2.1 he) hc h.insert

end Octa

namespace Octa

variable {I M : Type} {δ q : ℝ} {G : RelOn I} {E : Arcs (I × M)}

def Both (G : RelOn I) := ∀ ⦃x y⦄, G x y → G y x

def Above (H : RelOn (I × M)) (G : RelOn I) := ∀ ⦃x y⦄, H x y → G x.1 y.1

def along (G : RelOn I) (e : I × I) := G e.1 e.2

theorem above_of (hg : Both G) (he : ∀ e ∈ E, raised (along G) e) : Above (undir E) G := by
  rintro x y (h|h)
  · exact he (x,y) h
  · exact hg (he (y,x) h)

variable [Fintype I] [Fintype M] [Nonempty I] [Nonempty M]

theorem size_one (A : Type) [Fintype A] [Nonempty A] : 1 ≤ size A := by
  unfold size
  exact_mod_cast (show 1 ≤ Fintype.card A from Fintype.card_pos)

theorem size_right (I M : Type) [Fintype I] [Fintype M] [Nonempty I] :
    size M ≤ size (I × M) := by
  rw [size_prod]
  exact le_mul_of_one_le_left (size_nn _) (size_one _)

theorem cnt_present {A : Type} [Fintype A] (P : A → Prop) {a : A} (h : P a) :
    1 ≤ cnt P :=
  (mark_yes h).symm.le.trans
    (single_le_sum (f := fun x => mark (P x)) (fun _ _ => mark_nn _) (mem_univ a))

omit [Nonempty I] in
theorem raised_dense (h : Hits G δ) (hd : 0 ≤ δ) (hq : 2*q*(size I)^2 ≤ δ^2)
    (S : Finset (I × M)) (hs : S ∈ big _ (2*δ)) :
    2*q*(size (I × M))^2 ≤ cnt (fun e => raised (along G) e ∧ Inside S e) := by
  rw [two_mul,mem_big] at hs
  obtain ⟨x,hx,y,hy,hxy⟩ := h (rich S δ) (rich_card hd S hs)
  have hp := cnt_present (fun e => along G e ∧ Inside (rich S δ) e) (a := (x,y))
    ⟨hxy,hx,hy⟩
  apply le_trans _ (raised_lower (along G) S hd)
  rw [size_prod]
  linarith only [mul_le_mul_of_nonneg_right hq (sq_nonneg (size M)),
    mul_le_mul_of_nonneg_right hp (sq_nonneg (δ * size M))]

theorem choose_q (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    ∃ q : ℝ, 0 < q ∧ q ≤ 1 ∧ a*q ≤ b := by
  refine ⟨min (b/a) 1,by positivity,min_le_right _ _,?_⟩
  exact (le_div_iff₀' ha).mp (min_le_left _ _)

theorem choose_cap (k r : ℕ) (hq : 0 < q) :
    ∃ d : ℝ, 1 < d ∧ 8*k*(r+1:ℝ) ≤ (d-1)*q := by
  let a := 8*k*(r+1:ℝ)
  have ha : 0 ≤ a/q := by unfold a; positivity
  refine ⟨2+a/q,by linarith only [ha],?_⟩
  change a ≤ _
  linarith only [div_mul_cancel₀ a hq.ne',hq]

/-- The first lift works for any sufficiently large fiber size. The edge budget
coefficient k depends only on the base relation and density threshold. -/
theorem first_lift (h : Hits G δ) (hg : Both G) (hd : 0 < δ) (hd' : 2*δ ≤ 1) :
    ∃ k : ℕ, 0 < k ∧ ∀ r : ℕ, ∃ N : ℝ,
    ∀ {M : Type} [Fintype M] [Nonempty M], N ≤ size M →
      ∃ E : Arcs (I × M), Sparse (undir E) ∧ Above (undir E) G ∧
        #E = k*(r+1)*Fintype.card (I × M) ∧ Many E (2*δ) r := by
  obtain ⟨q,hq,hq',hQ⟩ := choose_q (2*(size I)^2) (δ^2)
    (mul_pos (by norm_num) (sq_pos_of_pos (size_pos _))) (sq_pos_of_pos hd)
  obtain ⟨k,hk⟩ := exists_budget hq
  refine ⟨k,hk.1,?_⟩
  intro r
  obtain ⟨d,hc,hc'⟩ := choose_cap k r hq
  refine ⟨2*(1+d+d^2+d^3)/q,?_⟩
  intro M _ _ hn
  have hn' := (div_le_iff₀' hq).mp (hn.trans (size_right I M))
  have hn'' : 1+d+d^2+d^3 ≤ q * size (I × M) / 2 := by linarith only [hn']
  let C := raised (M := M) (along G)
  have hC := raised_dense (M := M) h hd.le (q := q) (by linarith only [hQ])
  obtain ⟨E,he,he',hm⟩ := hk.select hq' r (2*δ) (Safe C d) (safe_empty _ hc)
    fun _ he hs => Safe.supply he hq hc hc' hn'' hs hd' hC
  exact ⟨E,he.1,above_of hg he.2.2,he',hm⟩

end Octa

/- The second lift separates neighbors under the projection. -/

namespace Octa

abbrev put {A : Type} (e : A × A) (E : Arcs A) := insert e E

theorem mem_put {A : Type} {e f : A × A} {E : Arcs A} (h : f ∈ put e E) :
    f = e ∨ f ∈ E := mem_insert.mp h

variable {I M : Type} {E : Arcs (I × M)} {x y u v w : I × M}

def Spread (H : RelOn (I × M)) :=
  ∀ ⦃x y z⦄, H x y → H x z → y.1 = z.1 → y = z

def Used (E : Arcs (I × M)) (x y : I × M) :=
  ∃ z, undir E x z ∧ y.1 = z.1

def Clash (E : Arcs (I × M)) (e : (I × M) × I × M) :=
  Used E e.1 e.2 ∨ Used E e.2 e.1

def Distinct (P : I × I → Prop) (E : Arcs (I × M)) :=
  Spread (undir E) ∧ ∀ e ∈ E, raised P e

theorem distinct_empty (P : I × I → Prop) : Distinct P (∅ : Arcs (I × M)) := by
  constructor
  · intro x y _ h
    simp [undir] at h
  · simp

theorem fresh_eq (h : Fresh x y u v) (h' : Fresh x y u w) : v = w := by
  unfold Fresh at *
  grind

theorem fresh_used (h : Fresh x y u v) (h' : undir E u w) (he : v.1 = w.1) :
    Clash E (x,y) := by
  rcases h with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact .inl ⟨w,h',he⟩
  · exact .inr ⟨w,h',he⟩

theorem Spread.insert (h : Spread (undir E)) (hb : ¬Clash E (x,y)) :
    Spread (undir (put (x,y) E)) := by
  intro u v w hv hw he
  rcases edge_ins hv with hv|hv <;> rcases edge_ins hw with hw|hw
  · exact h hv hw he
  · exact (hb (fresh_used hw hv he.symm)).elim
  · exact (hb (fresh_used hv hw he)).elim
  · exact fresh_eq hv hw

theorem Distinct.insert {P : I × I → Prop} (h : Distinct P E) (e : (I × M) × I × M)
    (hc : raised P e) (hb : ¬Clash E e) : e ∉ E ∧ Distinct P (put e E) := by
  rcases e with ⟨x,y⟩
  refine ⟨fun he => hb (.inl ⟨y,.inl he,rfl⟩),h.1.insert hb,?_⟩
  intro e he
  rcases mem_put he with rfl|he
  · exact hc
  · exact h.2 e he

variable [Fintype I] [Fintype M]

theorem used_bound (E : Arcs (I × M)) (x : I × M) :
    cnt (Used E x) ≤ deg E x * size M := by
  refine cnt_link (E := E) x (fun z y => y.1 = z.1) ?_
  intro z
  rw [cnt_fst (fun i => i = z.1),cnt_eq_one,one_mul]

theorem clash_bound (E : Arcs (I × M)) :
    cnt (Clash E) ≤ 4 * (#E : ℝ) * size M := by
  let P := fun e : (I × M) × I × M => Used E e.1 e.2
  have hh : cnt P ≤ 2 * (#E : ℝ) * size M := by
    rw [cnt_prod]
    apply (sum_le_sum (fun x _ => used_bound E x)).trans
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (sum_deg E) (size_nn M)
  have ht := cnt_or P (fun e : (I × M) × I × M => P e.swap)
  rw [cnt_swap] at ht
  apply ht.trans
  linarith only [hh]

end Octa

namespace Octa

variable {I M : Type} {δ q : ℝ} {k r t : ℕ}

theorem Spread.sparse {H : RelOn (I × M)} {G : RelOn I} (hs : Spread H)
    (ha : Above H G) (hb : Both H) (hg : Sparse G) : Sparse H := by
  refine ⟨hb,fun x hx => hg.loop _ (ha hx),fun _ _ _ h1 h2 h3 => hg.tri (ha h1) (ha h2) (ha h3),?_⟩
  rintro x y z w ⟨hne,hx,hy⟩ ⟨_,hx',hy'⟩
  have hn : x.1 ≠ y.1 := fun he => hne (hs hx hy he)
  have he := hg.thin ⟨hn,ha hx,ha hy⟩ ⟨hn,ha hx',ha hy'⟩
  exact hs (hb hx) (hb hx') he

variable [Fintype I] [Fintype M] [Nonempty I] [Nonempty M] {E : Arcs I}

omit [Nonempty I] in
theorem many_raised (h : Many E (2*δ) r) (hd : 0 ≤ δ) (hq : 4*k*q ≤ δ^2)
    (S : Finset (I × M)) (hs : S ∈ big _ (3*δ)) :
    2*q * (2*k*r*size I*(size M)^2) ≤
      cnt (fun e => raised (· ∈ E) e ∧ Inside S e) := by
  rw [mem_big,show 3*δ = δ+2*δ by ring] at hs
  have hh := h (rich S δ) (mem_big.mpr (rich_card hd S hs))
  have hl : (r : ℝ)*size I ≤ cnt (fun e => e ∈ E ∧ Inside (rich S δ) e) := by
    have hf : univ.filter (fun e => e ∈ E) = E := by ext; simp
    rw [cnt_inside (fun e => e ∈ E),hf,size]
    exact_mod_cast hh.le
  apply le_trans _ (raised_lower (· ∈ E) S hd)
  have hz := size_nn I
  linarith only [mul_le_mul_of_nonneg_right hl (sq_nonneg (δ*size M)),
    mul_le_mul_of_nonneg_right hq (by positivity : (0:ℝ) ≤ r*size I*(size M)^2)]

omit [Nonempty I] [Nonempty M] in
theorem raised_upper (he : #E = k*(r+1)*Fintype.card I) (hr : 0 < r) :
    cnt (raised (M := M) (· ∈ E)) ≤ 2*k*r*size I*(size M)^2 := by
  rw [cnt_raised_all,cnt_mem]
  apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
  unfold size
  have hn : #E ≤ 2*k*r*Fintype.card I := by
    rw [he,show 2*k*r = k*(r+r) by ring]
    exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (by omega))
  exact_mod_cast hn

omit [Nonempty I] [Nonempty M] in
theorem little_clash {F : Arcs (I × M)} (h : #F < t*(0+1)*Fintype.card (I × M))
    (ht : 2*t ≤ q*k*r) :
    cnt (Clash F) ≤ q * (2*k*r*size I*(size M)^2) := by
  refine (clash_bound F).trans ?_
  have hx : (#F : ℝ) ≤ t*size (I × M) := by
    simp only [zero_add,mul_one] at h
    unfold size
    exact_mod_cast h.le
  rw [size_prod] at hx
  have hu := size_nn I
  linarith only [mul_le_mul_of_nonneg_right hx (size_nn M),
    mul_le_mul_of_nonneg_right ht (mul_nonneg hu (sq_nonneg (size M)))]

theorem second_lift (hd : 0 < δ) (hd' : 3*δ ≤ 1) (hk : 0 < k) (hr : 0 < r)
    (hq : 0 < q) (hq' : q ≤ 1) (hq'' : 4*k*q ≤ δ^2) (ht : Budget q t)
    (hr' : 2*t ≤ q*k*r) (h : Many E (2*δ) r) (he : #E = k*(r+1)*Fintype.card I)
    (hg : Sparse (undir E)) :
    ∃ H : RelOn (I × M), Sparse H ∧ Above H (undir E) ∧ Spread H ∧ Hits H (3*δ) := by
  let P := fun e => e ∈ E
  let N := 2*k*r*size I*(size M)^2
  have hp := size_pos I
  have hp' := size_pos M
  have hn : 0 < N := by unfold N; positivity
  have hs (F : Arcs (I × M)) (hf : Distinct P F)
      (hh : #F < t*(0+1)*Fintype.card (I × M)) : Supply (Distinct P) F q (3*δ) :=
    supply_of hd' hq hn (raised P) (Clash F) (raised_upper he hr) (little_clash hh hr')
      (many_raised h hd.le hq'') hf.insert
  obtain ⟨F,hf,_,hm⟩ := ht.select hq' 0 (3*δ) _ (distinct_empty P) hs
  have ha : Above (undir F) (undir E) :=
    above_of hg.symm fun e he => Or.inl (hf.2 e he)
  exact ⟨undir F,hf.1.sparse ha (fun _ _ h => undir_symm h) hg,ha,hf.1,hm.hits⟩

end Octa

namespace Octa

variable {I : Type} [Fintype I] {G : RelOn I} {δ : ℝ}

structure Robust (G : RelOn I) (δ : ℝ) : Prop where
  sparse : Sparse G
  lift : ∀ {M : Type} [Fintype M] [Nonempty M],
    ∃ H : RelOn (I × M), Sparse H ∧ Above H G ∧ Spread H ∧ Hits H (3*δ)

theorem large_fin (N : ℝ) : ∃ m : ℕ, 0 < m ∧ N ≤ size (Fin m) := by
  obtain ⟨m,hm⟩ := exists_nat_gt (max 0 N)
  have hx := (le_max_left 0 N).trans_lt hm
  refine ⟨m,by exact_mod_cast hx,?_⟩
  simpa only [size,Fintype.card_fin] using (le_max_right 0 N).trans hm.le

theorem second_parameters (k : ℕ) (hk : 0 < k) (hd : 0 < δ) :
    ∃ (q : ℝ) (t r : ℕ), 0 < q ∧ q ≤ 1 ∧ 4*k*q ≤ δ^2 ∧ Budget q t ∧
      0 < r ∧ 2*t ≤ q*k*r := by
  obtain ⟨q,hq,hq',hq''⟩ := choose_q (4*k) (δ^2) (by positivity) (sq_pos_of_pos hd)
  obtain ⟨t,ht⟩ := exists_budget hq
  obtain ⟨r,hr,hr'⟩ := large_fin (2*t/(q*k))
  simp only [size,Fintype.card_fin] at hr'
  exact ⟨q,t,r,hq,hq',hq'',ht,hr,(div_le_iff₀' (by positivity)).mp hr'⟩

theorem robust_lift [Nonempty I] (hg : Hits G δ) (hb : Both G)
    (hd : 0 < δ) (hd' : 3*δ ≤ 1) :
    ∃ m : ℕ, 0 < m ∧ ∃ H : RelOn (I × Fin m), Above H G ∧ Robust H δ := by
  obtain ⟨k,hk,h⟩ := first_lift hg hb hd (by linarith only [hd,hd'])
  obtain ⟨q,t,r,hq,hq',hq'',ht,hr,hr'⟩ := second_parameters k hk hd
  obtain ⟨N,hn⟩ := h r
  obtain ⟨m,hm,hm'⟩ := large_fin N
  have : Nonempty (Fin m) := Fin.pos_iff_nonempty.mp hm
  obtain ⟨E,he,he',hc,hs⟩ := hn hm'
  exact ⟨m,hm,undir E,he',he,fun {_} _ _ => second_lift hd hd' hk hr hq hq' hq'' ht hr' hs hc he⟩

end Octa

/- Excluding the octahedron and counting unordered edges. -/

namespace Octa

variable {X A B : Type} {R : RelOn X} {f : Fin 3 → Fin 2 → X}

/-- The input needed from a putative copy of the octahedron. -/
structure Pattern (R : RelOn X) (f : Fin 3 → Fin 2 → X) : Prop where
  sep : ∀ i, f i 0 ≠ f i 1
  cross : ∀ ⦃i j⦄, i ≠ j → ∀ s t, R (f i s) (f j t)

theorem Pattern.missing (h : Pattern R f) (e : A → X) {G : RelOn A} (hg : Sparse G)
    (hr : ∀ ⦃x y⦄, R (e x) (e y) → G x y) : ∃ i, ∀ s x, f i s ≠ e x := by
  by_contra! he
  choose s x hx using he
  have edge (i j : Fin 3) (hne : i ≠ j) : G (x i) (x j) :=
    hr (by rw [← hx i,← hx j]; exact h.cross hne _ _)
  exact hg.tri (edge 0 1 (by decide)) (edge 1 2 (by decide)) (edge 0 2 (by decide))

theorem Pattern.split (h : Pattern R f) (e : A → X) {G : RelOn A} (hg : Sparse G)
    (hr : ∀ ⦃x y⦄, R (e x) (e y) → G x y) {i k : Fin 3} (hik : i ≠ k)
    (hi : ∀ s, ∃ x, f i s = e x) : ∃ s, ∀ x, f k s ≠ e x := by
  by_contra! hk
  choose a ha using hi
  choose b hb using hk
  have edge (s t) : G (b s) (a t) :=
    hr (by rw [← hb,← ha]; exact h.cross hik.symm _ _)
  have hne : a 0 ≠ a 1 := by
    intro he
    exact h.sep i (by rw [ha,ha,he])
  have he := hg.thin ⟨hne,edge 0 0,edge 0 1⟩ ⟨hne,edge 1 0,edge 1 1⟩
  exact h.sep k (by rw [hb,hb,he])

theorem other_part (i j : Fin 3) : ∃ k : Fin 3, i ≠ k ∧ j ≠ k := by
  by_cases h : i ≠ 0 ∧ j ≠ 0
  · exact ⟨0,h⟩
  by_cases h' : i ≠ 1 ∧ j ≠ 1
  · exact ⟨1,h'⟩
  exact ⟨2, by omega⟩

def attach (G : RelOn A) (H : RelOn B) (C : A → B → Prop) : RelOn (A ⊕ B)
  | .inl x, .inl y => G x y
  | .inr x, .inr y => H x y
  | .inl x, .inr y => C x y
  | .inr x, .inl y => C y x

def StarFree (G : RelOn A) (H : RelOn B) (C : A → B → Prop) :=
  ∀ ⦃a a' x y b⦄, G a a' → Star H x y b → C a x → C a y → C a' x → C a' y → ¬C a b

theorem left_of {x : A ⊕ B} (h : ∀ b, x ≠ .inr b) : ∃ a, x = .inl a := by
  cases x with
  | inl a => exact ⟨_,rfl⟩
  | inr b => exact (h b rfl).elim

theorem right_of {x : A ⊕ B} (h : ∀ a, x ≠ .inl a) : ∃ b, x = .inr b := by
  cases x with
  | inr b => exact ⟨_,rfl⟩
  | inl a => exact (h a rfl).elim

theorem no_pattern {G : RelOn A} {H : RelOn B} {C : A → B → Prop}
    (hg : Sparse G) (hh : Sparse H) (hs : StarFree G H C)
    (f : Fin 3 → Fin 2 → A ⊕ B) (h : Pattern (attach G H C) f) : False := by
  obtain ⟨i,hi⟩ := h.missing Sum.inr hh (fun _ _ hx => hx)
  obtain ⟨j,hj⟩ := h.missing Sum.inl hg (fun _ _ hx => hx)
  have hA (s) := left_of (hi s)
  have hB (s) := right_of (hj s)
  obtain ⟨a,ha⟩ := hA 0
  have hij : i ≠ j := fun e => hj 0 a (e ▸ ha)
  obtain ⟨k,hik,hjk⟩ := other_part i j
  obtain ⟨s,hs'⟩ := h.split Sum.inr hh (fun _ _ hx => hx) hjk hB
  obtain ⟨t,ht⟩ := h.split Sum.inl hg (fun _ _ hx => hx) hik hA
  obtain ⟨a',ha'⟩ := left_of hs'
  obtain ⟨b,hb⟩ := right_of ht
  obtain ⟨x,hx⟩ := hB 0
  obtain ⟨y,hy⟩ := hB 1
  have he (i j : Fin 3) (u v) (w z) (hn : i ≠ j) (hw : f i u = w) (hz : f j v = z) :
      attach G H C w z := by rw [← hw,← hz]; exact h.cross hn _ _
  have hn : x ≠ y := fun he => h.sep j (by rw [hx,hy,he])
  exact hs (he _ _ _ _ _ _ hik ha ha')
    ⟨hn,he _ _ _ _ _ _ hjk.symm hb hx,he _ _ _ _ _ _ hjk.symm hb hy⟩
    (he _ _ _ _ _ _ hij ha hx) (he _ _ _ _ _ _ hij ha hy)
    (he _ _ _ _ _ _ hjk.symm ha' hx) (he _ _ _ _ _ _ hjk.symm ha' hy)
    (he _ _ _ _ _ _ hik ha hb)

end Octa

namespace Octa

open SimpleGraph

abbrev K222 := completeMultipartiteGraph (fun _ : Fin 3 => Fin 2)

variable {A B : Type} {G : RelOn A} {H : RelOn B} {C : A → B → Prop} {n : ℕ}
    {F : SimpleGraph (Fin n)} {e : Fin n ≃ (A ⊕ B)}

def Matched (F : SimpleGraph (Fin n)) (e : Fin n ≃ (A ⊕ B)) (G : RelOn A) (H : RelOn B)
    (C : A → B → Prop) := ∀ x y, F.Adj x y ↔ Octa.attach G H C (e x) (e y)

theorem realize (hg : Sparse G) (hh : Sparse H) (C : A → B → Prop)
    (e : Fin n ≃ (A ⊕ B)) : ∃ F : SimpleGraph (Fin n), Matched F e G H C := by
  have hs (u v) (h : Octa.attach G H C u v) : Octa.attach G H C v u := by
    cases u <;> cases v
    · exact hg.symm h
    · exact h
    · exact h
    · exact hh.symm h
  have hi (u) : ¬Octa.attach G H C u u := by
    cases u
    · exact hg.loop _
    · exact hh.loop _
  exact ⟨⟨fun x y => Octa.attach G H C (e x) (e y),⟨fun _ _ => hs _ _⟩,
    ⟨fun _ => hi _⟩⟩,fun _ _ => Iff.rfl⟩

theorem Matched.free (h : Matched F e G H C) (hg : Sparse G) (hh : Sparse H)
    (hs : StarFree G H C) : K222.Free F := by
  rintro ⟨u⟩
  let f := fun i s => e (u.toHom ⟨i,s⟩)
  apply no_pattern hg hh hs f
  constructor
  · intro i he
    have hn := u.injective (e.injective he)
    simp at hn
  · intro i j hij s t
    exact (h _ _).mp (u.toHom.map_rel' (show K222.Adj ⟨i,s⟩ ⟨j,t⟩ from hij))

theorem Matched.back (h : Matched F e G H C) {x y : A ⊕ B} (he : Octa.attach G H C x y) :
    F.Adj (e.symm x) (e.symm y) := by
  rw [h,Equiv.apply_symm_apply,Equiv.apply_symm_apply]
  exact he

variable [Fintype A] [Fintype B]

theorem Matched.edges (h : Matched F e G H C) :
    cnt (fun z : A × B => C z.1 z.2) ≤ (#F.edgeFinset : ℝ) := by
  let f (z : A × B) := s(e.symm (.inl z.1), e.symm (.inr z.2))
  have hf : Injective f := by
    rintro ⟨x,y⟩ ⟨u,v⟩ he
    simpa only [f,Sym2.eq_iff,Equiv.apply_eq_iff_eq,Sum.inl.injEq,Sum.inr.injEq,
      reduceCtorEq,and_false,or_false,Prod.mk.injEq] using he
  rw [cnt_filter]
  apply Nat.cast_le.mpr (card_le_card_of_injOn f ?_ hf.injOn)
  intro z hz
  exact mem_edgeFinset.mpr ((F.mem_edgeSet).mpr
    (h.back (x := .inl z.1) (y := .inr z.2) (mem_filter.mp hz).2))

theorem Matched.indep (h : Matched F e G H C) {a b : ℝ} (ha : Hits G a) (hb : Hits H b) :
    (F.indepNum : ℝ) < a * size A + b * size B := by
  obtain ⟨S,hs⟩ := exists_isNIndepSet_indepNum (G := F)
  let T := S.map e.toEmbedding
  have hn (x y : A ⊕ B) (hx : x ∈ T) (hy : y ∈ T) (he : Octa.attach G H C x y) : False :=
    hs.isIndepSet (mem_map_equiv.mp hx) (mem_map_equiv.mp hy) (h.back he).ne (h.back he)
  have hx : (#T.toLeft : ℝ) < a * size A := by
    by_contra! hz
    obtain ⟨x,hx,y,hy,he⟩ := ha T.toLeft hz
    exact hn _ _ (mem_toLeft.mp hx) (mem_toLeft.mp hy) he
  have hy : (#T.toRight : ℝ) < b * size B := by
    by_contra! hz
    obtain ⟨x,hx,y,hy,he⟩ := hb T.toRight hz
    exact hn _ _ (mem_toRight.mp hx) (mem_toRight.mp hy) he
  have ht : #T.toLeft + #T.toRight = F.indepNum :=
    card_toLeft_add_card_toRight.trans ((card_map _).trans hs.card_eq)
  rw [← ht,Nat.cast_add]
  exact add_lt_add hx hy

end Octa

namespace Octa

variable {I L M K : Type} {G : RelOn I} {U : L → Point I}
    {A : RelOn (L × M)} {B : RelOn (I × K)} {p : ℝ}

def link (U : L → Point I) (a : L × M) (b : I × K) := U a.1 b.1 = true

theorem link_free (ha : Above A (OK G U)) (hb : Above B G) (hs : Spread B) :
    StarFree A B (link U) := by
  rintro a a' x y b he ⟨hne,hx,hy⟩ h₁ h₂ h₃ h₄ h₅
  have hn : x.1 ≠ y.1 := fun hh => hne (hs hx hy hh)
  exact ha he ⟨x.1,y.1,b.1,⟨hn,hb hx,hb hy⟩,h₁,h₂,h₃,h₄,Or.inl h₅⟩

variable [Fintype I] [Fintype L] [Fintype M] [Fintype K]
    [Nonempty I] [Nonempty L] [Nonempty M] [Nonempty K]

omit [Nonempty I] [Nonempty L] in
theorem link_density (U : L → Point I) :
    uni (fun e : (L × M) × I × K => mark (link U e.1 e.2)) =
      uni (fun l => uni (fun i => mark (U l i = true))) := by
  rw [uni_prod]
  simp_rw [uni_prod (A := I) (B := K),link,uni_const]
  rw [uni_prod]
  simp only [uni_const]

theorem count_link (U : L → Point I)
    (h : uni (fun l => uni (fun i => mark (U l i = true))) = p/2) :
    cnt (fun e : (L × M) × I × K => link U e.1 e.2) =
      p/2 * (size (L × M) * size (I × K)) := by
  have he := (link_density (M := M) (K := K) U).trans h
  rw [uni,div_eq_iff (size_pos _).ne',size_prod] at he
  exact he

theorem linked_graph (ha : Above A (OK G U)) (hb : Above B G) (hs : Spread B)
    (h : uni (fun l => uni (fun i => mark (U l i = true))) = p/2)
    (hA : Sparse A) (hB : Sparse B)
    {δ d c : ℝ} {N : ℕ} (ha' : Hits A (2*δ)) (hb' : Hits B (3*δ))
    (hd : 8*d ≤ p) (hc : 3*δ ≤ c) (hδ : 0 < δ)
    (he : size (L × M) = size (I × K)) (hn : (N : ℝ) ≤ size (L × M)) :
    ∃ n : ℕ, N ≤ n ∧ ∃ F : SimpleGraph (Fin n), K222.Free F ∧
      d * (n : ℝ)^2 ≤ (#F.edgeFinset : ℝ) ∧ (F.indepNum : ℝ) < c * n := by
  let n := Fintype.card ((L × M) ⊕ (I × K))
  have hn' : (n : ℝ) = 2 * size (L × M) := by
    unfold n
    rw [Fintype.card_sum,Nat.cast_add,two_mul]
    exact congrArg (fun u => size (L × M) + u) he.symm
  let e : Fin n ≃ ((L × M) ⊕ (I × K)) := (Fintype.equivFin _).symm
  obtain ⟨F,hF⟩ := realize hA hB (link U) e
  have hw := size_pos (L × M)
  refine ⟨n,?_,F,hF.free hA hB (link_free ha hb hs),?_,?_⟩
  · have hN : (N : ℝ) ≤ (n : ℝ) := by linarith only [hn,hw,hn']
    exact_mod_cast hN
  · apply le_trans _ hF.edges
    rw [count_link U h,← he,hn']
    linarith only [mul_le_mul_of_nonneg_right hd (sq_nonneg (size (L × M)))]
  · apply (hF.indep ha' hb').trans_le
    rw [← he,hn']
    linarith only [mul_le_mul_of_nonneg_right hc hw.le,mul_pos hδ hw]

end Octa

namespace Octa

variable {I L : Type} [Fintype I] [Fintype L] [Nonempty I] [Nonempty L]
    {δ c p d : ℝ} {G : RelOn I} {U : L → Point I}

def Witness (d c : ℝ) (N : ℕ) := ∃ n : ℕ, N ≤ n ∧ ∃ F : SimpleGraph (Fin n), K222.Free F ∧
  d * (n : ℝ)^2 ≤ (#F.edgeFinset : ℝ) ∧ (F.indepNum : ℝ) < c * n

theorem balanced_lift (h : Robust G δ) (hu : Hits (OK G U) δ)
    (he : uni (fun l => uni (fun i => mark (U l i = true))) = p/2)
    (hd : 8*d ≤ p) (hc : 3*δ ≤ c) (hδ : 0 < δ) (hδ' : 3*δ ≤ 1)
    (N : ℕ) : Witness d c N := by
  have hs : Both (OK G U) := fun _ _ h => OK.symm h
  obtain ⟨_,_,hl⟩ := first_lift hu hs hδ (by linarith only [hδ,hδ'])
  obtain ⟨a,ha⟩ := hl 0
  obtain ⟨m,hm,hm'⟩ := large_fin (max a (N : ℝ))
  have : Nonempty (Fin m) := Fin.pos_iff_nonempty.mp hm
  have hx := hm'.trans (size_right I (Fin m))
  obtain ⟨E,hA,hA',_,hA''⟩ := ha ((le_max_left _ _).trans hx)
  obtain ⟨B,hB,hB',hB'',hh⟩ := h.lift (M := L × Fin m)
  refine linked_graph hA' hB' hB'' he hA hB hA''.hits hh hd hc hδ ?_ ?_
  · simp only [size_prod]
    ring
  · exact ((le_max_right _ _).trans hx).trans (size_right _ _)

end Octa

namespace Octa

variable {D I Q : Type} [Fintype D] [Nonempty D] [Fintype I] [Nonempty I]
    [Fintype Q] [Nonempty Q] {γ δ d c : ℝ} {G : RelOn I}

def Bound (p γ δ : ℝ) :=
  ∀ {I L : Type} [Fintype I] [Fintype L] [Nonempty L] (G : RelOn I) (U : L → Point I),
    Thin G → Dominated p U → Rare G U γ → Hits (OK G U) δ

theorem masked (b : Q → Bool) (v : I → Point D)
    (hr : Robust G δ) (hv : Balanced v)
    (h : ∀ ⦃i j⦄, G i j → Apart γ (v i) (v j)) (hw : Bound (rate b) γ δ)
    (hd : 8*d ≤ rate b) (hc : 3*δ ≤ c) (hδ : 0 < δ) (hδ' : 3*δ ≤ 1)
    (N : ℕ) : Witness d c N := by
  have hu := hw G (screen v b) hr.sparse.thin (screen_dom v b) (screen_rare v b h)
  exact balanced_lift hr hu (screen_density v b hv) hd hc hδ hδ' N

theorem from_bits (b : Q → Bool) (ha : Hits (Apart γ : RelOn (Point D)) δ)
    (hw : Bound (rate b) γ δ) (hd : 8*d ≤ rate b)
    (hc : 3*δ ≤ c) (hδ : 0 < δ) (hδ' : 3*δ ≤ 1) (N : ℕ) : Witness d c N := by
  obtain ⟨m,hm,G,hg,hr⟩ := robust_lift ha (fun _ _ => apart_symm) hδ hδ'
  have : Nonempty (Fin m) := Fin.pos_iff_nonempty.mp hm
  have hv : Balanced (Prod.fst : Point D × Fin m → Point D) := by
    intro d
    rw [uni_prod]
    simp only [uni_const]
    exact cube_balanced d
  exact masked b Prod.fst hr hv hg hw hd hc hδ hδ' N

theorem from_rate (b : Q → Bool) (hb : Bias (rate b)) (hb' : rate b < 1/2)
    (hd : 8*d ≤ rate b) (hc : 3*δ ≤ c) (hδ : 0 < δ) (hδ' : 3*δ ≤ 1)
    (N : ℕ) : Witness d c N := by
  obtain ⟨γ,hg,hw⟩ := profile_bound hb hb' hδ
  obtain ⟨D,inst,hne,hs⟩ := many_bits hg hδ
  exact from_bits b (cube_hits hg hδ hs) (@hw) hd hc hδ hδ' N

/-- For every edge coefficient below 1/16 and every positive bound on the
independence ratio, there are arbitrarily large octahedron-free witnesses. -/
theorem density (hd : d < 1/16) (hc : 0 < c) (N : ℕ) : Witness d c N := by
  obtain ⟨Q,inst,hne,b,hb,hb',hp⟩ := rate_near hd
  have hδ : 0 < min (c/3) (1/3) := by positivity
  exact from_rate b hb hb' hp (by linarith only [min_le_left (c/3) (1/3)])
    hδ (by linarith only [min_le_right (c/3) (1/3)]) N

end Octa

/- The exact catalogue statement. -/

/-- The coefficient is for unordered edges divided by the square of the order. -/
theorem Octa.octahedron_density (d : ℝ) (hd : d < 1 / 16) (c : ℝ) (hc : 0 < c) (N : ℕ) :
    ∃ n : ℕ, N ≤ n ∧ ∃ G : SimpleGraph (Fin n), Erdos579.octahedron.Free G ∧
      d * (n : ℝ) ^ 2 ≤ G.edgeFinset.card ∧ (G.indepNum : ℝ) < c * n :=
  Octa.density hd hc N

theorem OMA.disproof : ¬ (type_of% @Erdos579.erdos_579) := by
  intro h
  obtain ⟨c,hc,he⟩ := h (1/32) (by norm_num)
  obtain ⟨N,hN⟩ := Filter.eventually_atTop.1 he
  obtain ⟨n,hn,G,hg,hd,hi⟩ := Octa.octahedron_density (1/32) (by norm_num) c hc N
  exact hi.not_ge (hN n hn G hg hd)
