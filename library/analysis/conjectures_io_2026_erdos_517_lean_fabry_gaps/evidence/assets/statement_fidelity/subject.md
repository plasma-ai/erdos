# Mathematical subject for Problem 517

Frozen 2026-12-22T03:30:50Z. The guide is `docs/verification.md`.

Conjectures.io record `aadf8628-bd7f-4665-b75b-91f841128c5c`.
The formalized task `fc-v2-erdos517-erdos-517-5b7e704464aa1fe19e91041d-formalized` is in
`versions/` of conjectures-io/conjectures-tasks at
`f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8`.
The formal-conjectures base is `7d1a8c9912747679d0093f6d1216420c33ee5ffa`.
The task header opens `Bounty` around the submitted `Main.lean` in
`Solution.lean`. The following declaration lines count from the start
of the unwrapped submission.

- `Bounty.target` at line 9040

The task uses the following source type for `Erdos517.erdos_517`
in `source-metadata.json`, field `type_pretty`.

    True ↔
      ∀ {f : ℂ → ℂ} {n : ℕ → ℕ},
        HasFabryGaps n →
          ∀ {a : ℕ → ℂ},
            (∀ (k : ℕ), a k ≠ 0) → (∀ (z : ℂ), HasSum (fun k => a k * z ^ n k) (f z)) → ∀ (z : ℂ), {x | f x = z}.Infinite

The challenge imports only Mathlib. The comparison files relative to the
source card are `evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`. The review home is
`library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/statement_fidelity/`.

Source wiki/problems/analysis/E0517/_index.md lines 24–26

**Statement.** Let $f(z)=\sum_{k=1}^\infty a_kz^{n_k}$ be an entire function
(with $a_k\neq 0$ for all $k\geq 1$). Is it true that if $n_k/k\to \infty$ then
$f(z)$ assumes every value infinitely often?

Source wiki/problems/analysis/E0517/claims/2026_12_07_jordan.md lines 33–40

**Claim.** Conjectures.io credits Jordan with an affirmative answer to
[[problems/analysis/E0517/_index|Problem 517]]. For every strictly increasing
sequence of nonnegative integer exponents with $n_k/k\to\infty$ and every
sequence of nonzero complex coefficients, if the series
$\sum_k a_kz^{n_k}$ converges to $f(z)$ throughout $\mathbb C$, each
equation $f(z)=w$, $w\in\mathbb C$, has infinitely many distinct solutions.
The target sets the answer to `True`. Its indexing starts at zero, which
changes neither the gap condition nor the series after reindexing.

Source library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target.md lines 20–24

**Statement.** Let $n:\mathbb N\to\mathbb N$ be strictly increasing with
$n_k/k\to\infty$, and let $a_k\in\mathbb C\setminus\{0\}$ for every
$k\ge0$. Suppose that for every $z\in\mathbb C$ the series
$\sum_{k\ge0}a_k z^{n_k}$ sums to $f(z)$. For every $w\in\mathbb C$, the
set $\{z:f(z)=w\}$ is infinite.
