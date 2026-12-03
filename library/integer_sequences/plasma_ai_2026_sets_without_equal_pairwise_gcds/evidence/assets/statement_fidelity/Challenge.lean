module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.NumberTheory.ArithmeticFunction.Misc
public import Mathlib.Order.Interval.Finset.Nat

/-!
# Erdős Problem 535: sets without r equal pairwise gcds

Fix `r ≥ 3`. Let `f r N` be the largest size of a set `A ⊆ {1, …, N}` with no `r`
elements whose pairwise greatest common divisors are all equal. The catalog asks to
estimate `f r N`. The first two theorems give an eventual upper bound of the order
Erdős conjectured and identify the limit of the normalized logarithm.

The last three results concern Erdős's separate auxiliary conjecture (1973, §4, (4.3)).
Each member of `A` has exactly `k` prime factors counted with multiplicity. The forbidden
configuration consists of `r` members with a common pairwise gcd `d`, where every quotient
by `d` is coprime to `d`. Counting distinct primes, as in an earlier catalog description
of the variant, would give a false bound. The sets `{2, 4, …, 2^m}` have one distinct
prime factor per member and no three members with all pairwise gcds equal.
[Erdős (1973)](https://users.renyi.hu/~p_erdos/1973-21.pdf)

Let `optimalBase r` be the least `b` such that every family of `m`-element sets with no `r`
members whose pairwise intersections are all equal (an `r`-sunflower) has at most `b ^ m`
members, for every `m ≥ 1`. Let `strongExtremal r k` be the largest size of a set as in the
stronger question.

**Claim.** For every `r ≥ 3`:

* `f r N ≤ N ^ (c / log (log N))` for some `c > 0` and all large `N` (`erdos_535`);
* `log (f r N) · log (log N) / log N → log (optimalBase r)` (`erdos_535_sharp`);
* every set as in the stronger question has at most `c ^ k` members, for some `c > 0`
  (`erdos_535.variants.sunflower_strong`);
* `(strongExtremal r k) ^ (1 / k) → 1 + optimalBase r` (`erdos_535_strong_sharp`);
* `strongExtremal r k ≤ (1 + optimalBase r) ^ k` for every `k`
  (`erdos_535_strong_explicit`).

Erdős (1964, pp. 644–646) proved a lower bound of the conjectured order and proposed
the existence of the normalized logarithmic limit in display (8). Abbott and Hanson
(1970) improved Erdős's upper exponent to `1/2 + o(1)`.
[Erdős (1964)](https://users.renyi.hu/~p_erdos/1964-10.pdf)
[Abbott and Hanson (1970)](https://doi.org/10.1112/blms/2.3.324)

The lower bound for the first limit follows from Abbott's 1966 bound (7), which uses
disjoint blocks and distinct-prime labels. The upper bound uses Erdős's split into
small and large primes for his 1964 bound (7). Sunder, Kumrawat and Cheri's April 2026
note also uses the prime-power-layer encoding. The numerical value of `optimalBase r`
remains open.
[Abbott (1966)](https://doi.org/10.4153/CMB-1966-019-1)

The assembly uses OpenAI's vendored Lean proof that `r`-sunflower-free families of
`m`-element sets have at most `C ^ m` members for some `C` depending only on `r`.
The theorem accompanies OpenAI's preprint *An exponential bound for sunflowers* (2026).

Thomas F. Bloom catalogs the question as
[Erdős Problem 535](https://www.erdosproblems.com/535).

`NoConstantPairwiseGcdCoprimeSubsets`, `AllBigOmega` and `f`, and the statements of
`erdos_535` and `erdos_535.variants.sunflower_strong`, are copied verbatim from
`formal-conjectures` (`FormalConjectures/ErdosProblems/535.lean` at commit
`6fbb54f24ccc2e64dcfaffc28c58950e377110d2`), apart from the theorem category attributes.
Copyright 2026 The Formal Conjectures Authors, under the
[Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
This module replaces the upstream umbrella import with specific Mathlib imports.

`optimalBase r` is the real supremum of `F.card ^ (1 / m)` over `r`-sunflower-free families
`F` of `m`-element sets of naturals, with `m ≥ 1`. Relabeling the finitely many points used
by a family permits the choice of `ℕ` as the ground set. The sunflower bound makes this
a bounded, nonempty supremum. The natural-number suprema defining `f r N` and
`strongExtremal r k` are attained maxima: the first has cardinalities at most `N`,
and the second is bounded by the auxiliary theorem. Mathlib's values `log 0 = 0`,
`x / 0 = 0`, and `x ^ (1 / 0) = 1` only affect small arguments in the asymptotic
statements.

The five theorems below have deliberate proof holes. `Solution.lean` supplies their proofs,
and Comparator checks them against these statements.
-/

@[expose] public section

open ArithmeticFunction
open Filter Real
open scoped Omega Topology

namespace Erdos535

/-- No `r`-subset has constant pairwise GCD with coprime quotients. -/
def NoConstantPairwiseGcdCoprimeSubsets (r : ℕ) (A : Finset ℕ) : Prop :=
  ∀ S ⊆ A, S.card = r →
    ¬ (∃ d, 0 < d ∧ (S : Set ℕ).Pairwise (fun a b => Nat.gcd a b = d) ∧
      ∀ a ∈ S, ∃ b, a = d * b ∧ Nat.gcd b d = 1)

/--
All elements of `A` are positive and have exactly `k` prime factors,
counted with multiplicity.

Erdős [Er73] explains that Abbott pointed out the ordinary sunflower conjecture
does not seem to suffice for Problem 535; the corrected stronger auxiliary
statement uses $Ω$, not $ω$.
-/
def AllBigOmega (k : ℕ) (A : Finset ℕ) : Prop :=
  ∀ a ∈ A, 1 ≤ a ∧ Ω a = k

/-- `f r N` is the maximum size of a subset `A ⊆ {1,…,N}` such that no `r`-element
subset of `A` has constant pairwise GCD. -/
noncomputable def f (r N : ℕ) : ℕ :=
  sSup {k : ℕ | ∃ A : Finset ℕ, A ⊆ Finset.Icc 1 N ∧
    (∀ S ⊆ A, S.card = r →
      ¬ (∃ d, (S : Set ℕ).Pairwise fun a b => Nat.gcd a b = d)) ∧
    A.card = k}

/-- Every set in the family has the same cardinality. -/
def Uniform {α : Type*} (m : ℕ) (F : Finset (Finset α)) : Prop :=
  ∀ A ∈ F, A.card = m

/-- There is no subfamily of size `r` whose pairwise intersections are all equal. -/
def SunflowerFree (r : ℕ) {α : Type*} [DecidableEq α] (F : Finset (Finset α)) : Prop :=
  ∀ G ⊆ F, G.card = r → ¬ ∃ K : Finset α,
    ∀ A ∈ G, ∀ B ∈ G, A ≠ B → A ∩ B = K

/-- The base attained by a family is the root of its size of degree its uniformity. -/
def baseCandidates (r : ℕ) : Set ℝ :=
  {x | ∃ m : ℕ, 0 < m ∧ ∃ F : Finset (Finset ℕ),
    Uniform m F ∧ SunflowerFree r F ∧ x = (F.card : ℝ) ^ (1 / (m : ℝ))}

/-- The least exponential base valid in every positive uniformity. -/
noncomputable def optimalBase (r : ℕ) : ℝ := sSup (baseCandidates r)

/-- The normalized logarithm whose limit is sought in the equal-gcd problem. -/
noncomputable def normalizedLog (r N : ℕ) : ℝ :=
  Real.log (f r N : ℝ) * Real.log (Real.log (N : ℝ)) / Real.log (N : ℝ)

/-- The largest size of an admissible family with a fixed number of prime factors. -/
noncomputable def strongExtremal (r k : ℕ) : ℕ :=
  sSup {n : ℕ | ∃ A : Finset ℕ, AllBigOmega k A ∧
    NoConstantPairwiseGcdCoprimeSubsets r A ∧ A.card = n}

/--
Let $r \geq 3$, and let $f_r(N)$ denote the size of the largest subset of $\{1,\ldots,N\}$
such that no subset of size $r$ has the same pairwise greatest common divisor between all
elements. Erdős [Er64] proved that $f_3(N) > N^{c/\log\log N}$ for some constant $c > 0$, and
conjectured this should also be an upper bound; here we state the conjectural upper bound
for all $r \geq 3$.

See also [536].
-/
theorem erdos_535 : ∀ r ≥ 3, ∃ c > (0 : ℝ),
    ∀ᶠ (N : ℕ) in atTop,
      (f r N : ℝ) ≤ (N : ℝ) ^ (c / log (log (N : ℝ))) := by
  sorry

/-- The normalized logarithm has leading constant `log (optimalBase r)`. -/
theorem erdos_535_sharp {r : ℕ} (hr : 3 ≤ r) :
    Tendsto (normalizedLog r) atTop (𝓝 (Real.log (optimalBase r))) := by
  sorry

/--
Erdős [Er73] records that Abbott pointed out the ordinary sunflower conjecture
does not seem to suffice here. The stronger auxiliary conjecture uses $Ω(n)=k$,
i.e. prime factors counted with multiplicity; this stronger statement would imply
the conjectured upper bound for $f_r(N)$.
-/
theorem erdos_535.variants.sunflower_strong {r : ℕ} (hr : 3 ≤ r) :
    ∃ c_r > (0 : ℝ),
      ∀ k : ℕ, ∀ A : Finset ℕ,
        AllBigOmega k A →
        NoConstantPairwiseGcdCoprimeSubsets r A →
        (A.card : ℝ) ≤ c_r ^ k := by
  sorry

/-- The strong extremal function has exponential growth base `1 + optimalBase r`. -/
theorem erdos_535_strong_sharp {r : ℕ} (hr : 3 ≤ r) :
    Tendsto (fun k : ℕ => (strongExtremal r k : ℝ) ^ (1 / (k : ℝ)))
      atTop (𝓝 (1 + optimalBase r)) := by
  sorry

/-- The strong extremal function is bounded by `(1 + optimalBase r) ^ k` at every width. -/
theorem erdos_535_strong_explicit {r : ℕ} (hr : 3 ≤ r) (k : ℕ) :
    (strongExtremal r k : ℝ) ≤ (1 + optimalBase r) ^ k := by
  sorry

end Erdos535
