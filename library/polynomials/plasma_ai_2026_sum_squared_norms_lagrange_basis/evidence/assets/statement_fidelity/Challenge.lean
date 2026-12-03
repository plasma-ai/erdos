module

public import Mathlib.Analysis.SpecialFunctions.Gamma.Basic
public import Mathlib.LinearAlgebra.Lagrange
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic

/-!
# Erdős Problem 1131: the sum of squared L² norms of the Lagrange basis on [-1, 1]

For distinct nodes `x₁, …, xₙ` in `[-1, 1]`, let `l₁, …, lₙ` be their Lagrange
basis polynomials, `l_k(t) = ∏_{i ≠ k} (t - xᵢ) / (x_k - xᵢ)`, and let
`I(x) = ∫_{-1}^{1} ∑_k l_k(t)² dt`. Erdős asked for the least value of `I` over
all choices of `n` nodes, and in particular whether `min I = 2 - (1 + o(1))/n`.
Erdős, Szabados, Varma and Vértesi proved `2 - O((log n)²/n) ≤ min I`.
Integrating their equation (5) at Fejér's nodes gives `min I ≤ 2 - 2/(2n - 1)`.

**Claim.** `n (2 - min I) → Γ(1/4)⁴ / (16π²) ≈ 1.0942`. The upper bound on
`min I` comes from the nodes `±1` together with the zeros of the Jacobi
polynomial `P_{n-2}^{(5/4, 5/4)}`; the lower bound holds for every node set.
Since the limit is not `1`, this answers the second question of Erdős Problem 1131
in the negative. As a supporting estimate, `I ≥ 2 - 807/n` for every node set
with `n ≥ 1`.

In April 2026 [Liam Price](https://www.erdosproblems.com/forum/thread/1131#post-5917)
posted a claim by GPT-5.5 Pro of a negative answer to the second question. In July
2026 [seanm27lol](https://github.com/seanm27lol/erdos-1131-lean/tree/31574acf09ae50430c08da92288800fe7d26c7fd)
proved it in Lean. Two October manuscripts give paper proofs of the limit above. The
[unsigned manuscript attributed to Liam Price](https://github.com/Leeham06972452/1131-sharp-asymptotic/tree/36c0067b522ef5cc7b923d06b393509c7f3f8722)
was committed on 23 October 2026 and uses the same nodes as above.
[Kaiwen Jin's manuscript](https://github.com/TheJustinSunPrize/awards/pull/5133)
was posted on 24 October 2026. Thomas F. Bloom catalogs the question as
[Erdős Problem 1131](https://www.erdosproblems.com/1131).

A node set is an injective map `x : Fin n → ℝ` with values in `[-1, 1]`, so the
nodes are distinct and may include the endpoints. Their order is irrelevant: `I`
is symmetric in the nodes. `l_k` is Mathlib's `Lagrange.basis Finset.univ x k`,
which is the product `∏_{i ≠ k} (X - xᵢ) / (x_k - xᵢ)` of the problem. The
problem's integrand is `∑_k |l_k(t)|²`; for real polynomials this is
`∑_k l_k(t)²`. `I` is the interval integral of a polynomial, a continuous
function, so it is finite and nonnegative and equals the Riemann integral of the
problem.

`minI n` is the infimum of `I` over node sets. The set of values is nonempty and
bounded below by `0`, so this is the true infimum. The blueprint argues that it
is attained for each `n`, so it is also the minimum the problem asks for, but the
statements do not depend on attainment. For `n = 0` the sum is empty and
`minI 0 = 0`; for `n = 1`, `l₁ = 1` and `minI 1 = 2`. These cases do not affect
the asymptotic statements. The explicit lower bound assumes `1 ≤ n`.

`min I = 2 - (1 + o(1))/n` is equivalent to `n (2 - min I) → 1`, which
`not_tendsto_one` refutes. `minI_upper_bound` and `minI_lower_bound` bound `minI`
from above and below. Together they are equivalent to `erdos_1131`.

The five theorems below have deliberate proof holes. `Solution.lean` supplies
their proofs, and Comparator checks them against these statements.
-/

@[expose] public section

open Filter Topology

namespace Erdos1131

/-- The node sets of size `n`: injective maps `Fin n → ℝ` with values in `[-1, 1]`. -/
def nodeSets (n : ℕ) : Set (Fin n → ℝ) :=
  {x | Function.Injective x ∧ ∀ k, x k ∈ Set.Icc (-1 : ℝ) 1}

/-- The integral `I(x) = ∫_{-1}^{1} ∑_k l_k(t)² dt` of the squared Lagrange basis
polynomials `l_k` of the nodes `x`. -/
noncomputable def lagrangeIntegral {n : ℕ} (x : Fin n → ℝ) : ℝ :=
  ∫ t in (-1 : ℝ)..1, ∑ k : Fin n, (Lagrange.basis Finset.univ x k).eval t ^ 2

/-- The least value `min I` of `lagrangeIntegral` over node sets of size `n`, as an
infimum. -/
noncomputable def minI (n : ℕ) : ℝ :=
  sInf (lagrangeIntegral '' nodeSets n)

/-- Erdős Problem 1131: `n (2 - min I) → Γ(1/4)⁴ / (16π²)`. -/
theorem erdos_1131 :
    Tendsto (fun n : ℕ => (n : ℝ) * (2 - minI n)) atTop
      (𝓝 (Real.Gamma (1 / 4) ^ 4 / (16 * Real.pi ^ 2))) := by
  sorry

/-- The upper bound on the minimum: for every `ε > 0`, eventually
`min I ≤ 2 - (Γ(1/4)⁴ / (16π²) - ε) / n`. -/
theorem minI_upper_bound :
    ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      minI n ≤ 2 - (Real.Gamma (1 / 4) ^ 4 / (16 * Real.pi ^ 2) - ε) / n := by
  sorry

/-- The lower bound on the minimum: for every `ε > 0`, eventually
`2 - (Γ(1/4)⁴ / (16π²) + ε) / n ≤ min I`. -/
theorem minI_lower_bound :
    ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n →
      2 - (Real.Gamma (1 / 4) ^ 4 / (16 * Real.pi ^ 2) + ε) / n ≤ minI n := by
  sorry

/-- Erdős Problem 1131, second question: `min I = 2 - (1 + o(1))/n` is false. -/
theorem not_tendsto_one :
    ¬ Tendsto (fun n : ℕ => (n : ℝ) * (2 - minI n)) atTop (𝓝 1) := by
  sorry

/-- The explicit lower bound `I ≥ 2 - 807/n` for every node set of size `n ≥ 1`. -/
theorem lagrangeIntegral_explicit_lower_bound {n : ℕ} (hn : 1 ≤ n)
    {x : Fin n → ℝ} (hx : x ∈ nodeSets n) :
    2 - 807 / (n : ℝ) ≤ lagrangeIntegral x := by
  sorry

end Erdos1131
