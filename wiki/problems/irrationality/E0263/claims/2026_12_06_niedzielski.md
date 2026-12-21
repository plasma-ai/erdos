---
name: problems/irrationality/E0263/claims/2026_12_06_niedzielski
title: Niedzielski's dyadic blocks for the growth question
desc: |
  Skyler Niedzielski claims a strictly increasing irrationality sequence with
  $a_n^{1/n}\le2$ at arbitrarily large indices.
authors:
- Skyler Niedzielski
status: claimed
claim: disproved
scope: partial
settles: [growth_necessary]
published: 2026-12-06
submitted: 2026-12-15
links:
- url: https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/c203eb710f17df365d06abd18bb4b283a86a24c9/FormalConjecturesProofs/Erdos263IrrationalitySeqFC.lean
  kind: formalization
  date: 2026-12-06
- url: https://github.com/ChironTheCentaur/formal-conjectures-proofs/blob/7d4eaab86231d7713825c2097e1280beb2075930/FormalConjecturesProofs/Erdos263IrrationalitySeqFC.lean
  kind: formalization
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000015&version=1
  kind: record
  date: 2026-12-15
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-15-000015-v1.json
  kind: record
  date: 2026-12-15
- url: https://github.com/google-deepmind/formal-conjectures/blob/2a02c2641361c2cc0bd5e6c60f6c7606ddde261b/FormalConjectures/ErdosProblems/263.lean
  kind: record
  date: 2026-12-15
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Skyler Niedzielski's Lean theorem `Erdos263.erdos_263.parts.ii`
claims a strictly increasing positive integer sequence $a_n$ with
$a_n^{1/n}\le2$ infinitely often, yet with $\sum 1/b_n$ irrational for every
positive integer sequence $b_n$ satisfying $b_n/a_n\to1$. The definition
takes the reciprocal ratio, equivalent here, and the proof treats convergence.

**Submission note.** Palomar entry PALOMAR-2026-12-15-000015, version 1,
registered 15 December 2026, names Niedzielski as author and identifies the
submitter as maintainer of `ChironTheCentaur/formal-conjectures-proofs`.
The abstract covers the whole bundle. Its last item concerns this question.

> Sorry-free Lean 4.35.0 / Mathlib formalization consolidating 28 checked
> statements from `google-deepmind/formal-conjectures` across 3 thematic
> sub-bundles (SidonSubsetsSmallBasesTotientsAndPowerResidues,
> MinimallyToughGraphsCameronErdosAndChungGraham,
> NumberTheoryZeroSumsAndGroups). The umbrella module
> `Palomar.ZeroSumsSidonBasesAndGraphToughnessI.Challenge` imports Mathlib and
> states all 28 compared theorems directly, while
> `Palomar.ZeroSumsSidonBasesAndGraphToughnessI.Solution` re-exports the 3
> sub-bundle Solution modules. All compared theorems are proved using only
> Mathlib and standard axioms (`propext`, `Classical.choice`, `Quot.sound`),
> with their exact hypotheses (including the largest-prime-factor assumptions in
> `Erdos373`) fixed in `Challenge.lean` and summarized in the README and
> alignment entries. Per-sub-bundle plain-language summaries:
> [SidonSubsetsSmallBasesTotientsAndPowerResidues — Sidon Subsets, Small
> Additive Bases, Euler Totient Inequalities, and Consecutive Power Residues (11
> theorems)] Standalone Lean 4 / Mathlib clean-room formalizations of eleven
> solved theorems across additive combinatorics, arithmetic functions, and
> algebraic number theory, matching `google-deepmind/formal-conjectures` at
> commit `3c015386985e74819d9e30929dda3ed181f2d08e` verbatim: (1) Erdős #772
> (`Erdos772.erdos_772.variants.alon_erdos`, `upper_bound`): bounds on `H_k(n)`,
> the largest Sidon-subset size guaranteed in every `n`-element set `A ⊆ ℕ`
> whose every sum has at most `k` ordered representations `(a, b) ∈ A × A`
> (capped at `n`) — Alon–Erdős's (1985) `H_k(n) ≫_k n^(2/3)` for all `k ≥ 1`
> (via the 3-uniform hypergraph / independent-set method) and Erdős's (1984)
> `H_k(n) ≪ n^(2/3)` for all `k ≥ 4`; (2) Erdős #806
> (`Erdos806.erdos_806.variants.alon_bukh_sudakov`, `erdos_newman`): for
> sufficiently large `n` and subsets `A ⊆ {1, …, n}` with `|A| ≤ √n`,
> Alon–Bukh–Sudakov's (2009) upper bound showing every such `A` admits a finite
> integer basis `B ⊆ ℤ` with `A ⊆ B + B` and `|B| ≤ C (log log n / log n) √n`,
> matched by Erdős–Newman's (1977) worst-case lower bound supplying some
> `A ⊆ {1, …, n}` (`c √n ≤ |A| ≤ √n`) for which every finite integer set `B ⊆ ℤ`
> with `A ⊆ B + B` satisfies `|B| ≥ c (log log n / log n) √n`; (3) Erdős #1064
> (`Erdos1064.erdos_1064`, `erdos_1064.variants.general_function`):
> Luca–Pomerance's (2002) density-1 proof that `φ(n) > φ(n - φ(n)) + f(n)` for
> every `f(n) = o(n)`; and (4) Erdős #436 (`Erdos436.erdos_436.parts.i`,
> `two_two`, `three_two`, `even_three`, `ge_four`): bounds on `Λ(k, m)`, defined
> as the `limsup` over primes `p` of the least positive start `r ≥ 1` of a run
> of `m` consecutive nonzero `k`-th power residues modulo `p` (with `∞` assigned
> when a prime has no such run) — Hildebrand's (1991) finiteness `Λ(k, 2) < ∞`
> for all `k ≥ 2`, Lehmer–Lehmer's (1962) `Λ(2, 2) = 9` and `Λ(k, 3) = ∞` for
> even `k ≥ 2`, Dunton's (1965) `Λ(3, 2) = 77`, and Graham's (1964)
> `Λ(k, l) = ∞` for `k ≥ 2, l ≥ 4`, proved via Bauer's theorem (Dedekind zeta
> residue) and Kummer–Bauer power residue characters.
> [MinimallyToughGraphsCameronErdosAndChungGraham — Minimally Tough Graphs, the
> Cameron-Erdős Conjecture, and Chung-Graham Sequence Irregularities (6
> theorems)] Standalone Lean 4 / Mathlib clean-room formalizations of six solved
> theorems across graph toughness, additive combinatorics, and irregularities of
> distribution of real sequences, matching `google-deepmind/formal-conjectures`
> at commit `3c015386985e74819d9e30929dda3ed181f2d08e` verbatim: (1)
> MathOverflow #210811
> (`Mathoverflow210811.kriesell_conjecture.variants.katona_soltesz_varga`,
> `generalized_kriesell_conjecture_false`): Katona–Soltész–Varga (2018, Thm.
> 1.7) showing every finite minimally 1-tough graph has a vertex of degree
> `≤ n/3 + 1` (including a clean-room proof of Ore's Hamiltonian-connectedness
> theorem), and Zheng–Sun's (2024) refutation of the generalized Kriesell
> conjecture (which asserts every finite minimally `t`-tough graph for `t > 0`
> has a vertex of degree `⌈2t⌉`) via the 10-vertex 4-regular minimally
> `4/3`-tough blow-up `C_5[bar K_2]`, for which `⌈2 · 4/3⌉ = 3` would require a
> vertex of degree 3; (2) Erdős #748
> (`Erdos748.erdos_748.variants.green_sapozhenko`, `asymptotic`): complete
> elementary proof of the Cameron–Erdős conjecture `f(n) ≪ 2^(n/2)` and the
> stronger parity asymptotics `f(2m)/2^m → c_0 > 0`,
> `f(2m+1)/2^((2m+1)/2) → c_1 > 0` via Freiman difference-set diameter bounds,
> Schur arithmetic removal (from Mathlib's triangle removal lemma), 1-round
> hypergraph containers, geometric near-half tail decay, and exact profile
> bijections; and (3) Erdős #480 (`Erdos480.erdos_480.variants.chung_graham`,
> `chung_graham_best_possible`): Chung–Graham's (1981/1984) sharp constant
> `1 / (1 + ∑_(k ≥ 1) 1 / F_(2k))` for `inf_n liminf_m n |x_(m+n) - x_m|` over
> sequences `x : ℕ → ℝ` taking values in `[0, 1]` (both the universal upper
> bound for all `[0, 1]`-valued sequences and its optimality), proved via
> Cassini-identity Fibonacci-block span induction and the even-Fibonacci digit
> expansion with Galois norm / Pell descent in `ℤ[φ]`.
> [NumberTheoryZeroSumsAndGroups — Quasirandom SL2(Fp), Convex Primes,
> Squarefree Gaps, Graham Zero-Sums, Unique Sums, Factorial Products, and
> Irrationality Sequences (11 theorems)] Standalone Lean 4 / Mathlib
> formalizations of eleven solved theorems across quasirandom finite groups,
> elementary and additive number theory, zero-sum combinatorics, and
> irrationality sequences, matching `google-deepmind/formal-conjectures` at
> commit `3c015386985e74819d9e30929dda3ed181f2d08e` verbatim: (1) Green #5:
> Gowers's (2008) product-free subset upper bound `|S| ≤ C · |SL₂(𝔽_p)|^(8/9)`
> with explicit uniform constant `C = 2` across all primes `p`
> (`Green5.green_5.variants.gowers_sl_two`), proved via the Frobenius
> quasirandomness inequality on Cayley bipartite graphs and Schur-lemma
> character bounds on `SL₂(𝔽_p)`; (2) Erdős #455: Richter's (1976)
> convex-prime-sequence bound `liminf q_n / n² > 0.352`
> (`Erdos455.erdos_455.variants.liminf`), proved via explicit 2/3/5/7-residue
> block counting yielding `liminf q_n / n² ≥ 43/100`; (3) Erdős #489 & #145:
> Erdős's (1951) existence of the `α`-th moment limit
> `lim (1/x) ∑_{s_n ≤ x} (s_{n+1} - s_n)^α` for all `α ∈ [0, 2]`
> (`Erdos145.erdos_145.variants.le_two`) and the squared-gap limit for
> squarefree numbers (`Erdos489.erdos_489.variants.squarefree`), proved via CRT
> pattern densities, tail-prime sieve bounds, and dominated convergence; (4)
> Erdős #541 (Graham's zero-sum conjecture): if all nonempty zero-sum
> subsequences of a length-`p` sequence in `ℤ/pℤ` have the same length, then the
> sequence takes at most two distinct values — proved unconditionally for all
> moduli `p : ℕ` (including all positive moduli; Gao–Hamidoune–Wang 2010,
> `Erdos541.erdos_541.variants.general_moduli`) and for all sufficiently large
> prime moduli `p` (Erdős–Szemerédi 1976,
> `Erdos541.erdos_541.variants.large_primes`); (5) Green #27: Straus's (1976)
> Hadamard-determinant lower bound `log p ≪ m(p)`
> (`Green27.green_27.variants.previous_lower`, with explicit constant `log 3`)
> and Bedert's (2023) 3-representation grid upper bound `m(p) ≪ √p`
> (`Green27.green_27.variants.previous_upper`, with explicit constant 6); (6)
> Erdős #373: Erdős's (1976) conditional finiteness of nontrivial
> factorial-product solutions `n! = a₁! ⋯ a_k!` with
> `n - 1 > a₁ ≥ a₂ ≥ ⋯ ≥ a_k ≥ 2` assuming `P(n(n-1)) > 4 log n` eventually
> (`Erdos373.erdos_373.variants.of_lower_bound`) or `P(n(n+1))/log n → ∞`
> (`Erdos373.erdos_373.variants.of_limit`), proved via Legendre's formula,
> Stirling/factorial bounds, and Bertrand's postulate; and (7) Erdős #263 (part
> ii): refutation of the conjecture of Erdős–Graham (1980) that every strictly
> increasing irrationality sequence satisfies `a_n^(1/n) → ∞`
> (`Erdos263.erdos_263.parts.ii`); Liam Price gave a counterexample with
> `liminf a_n^(1/n) = 1`, while the submitted Lean proof
> (`Erdos263IrrationalitySeqFC`) constructs a simpler blockwise dyadic sequence
> `a_n = 2^{E_k} + (n - N_k)` (whose `n`-th roots remain eventually bounded away
> from `1` yet satisfy `a_n^(1/n) ≤ 2` at the ends of arbitrarily late blocks,
> directly refuting divergence to `∞`).

**Covers.** The second question of
[[problems/irrationality/E0263/_index|Problem 263]], leaving the sequence
$2^{2^n}$ unresolved. The source credits
[[problems/irrationality/E0263/claims/2026_05_09_price|Price's earlier counterexample]],
which claims the stronger conclusion $\liminf a_n^{1/n}=1$.

**Depends on.** The
[[../library/number_theory/niedzielski_2026_formal_conjectures_proofs/erdos_263_parts_ii|dyadic block construction]]
in a standalone file importing Mathlib.

**Dating.** GitHub's
[public events](https://api.github.com/repos/ChironTheCentaur/formal-conjectures-proofs/events)
record the push of the first linked revision at 01:11 UTC on 6 December
2026. Its file agrees with the one in the registered version.

**Standing.** Claimed. Palomar reports a check with con-ron and nanoda on
12 December 2026 at 19:51 UTC. The statement was read here without building
or replaying the proof.
