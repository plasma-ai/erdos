---
name: analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem
desc: |
  Correia claims a quarter-power lower bound for the least possible depth of
  an $n$-term cosine sum and a logarithmic saving over $\sqrt n$ in the
  opposite direction for all sufficiently large $n$.
license: CC-BY-4.0
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

# analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem

[[analysis/_index|..]]

[[analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem/theorem_1|theorem_1]]: Claims a depth of at least $(2n)^{1/4}/2048$ for every cosine sum with
$n$ distinct positive integer frequencies.

[[analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem/theorem_2|theorem_2]]: Claims an upper bound of $\sqrt n/(\log_2 n)^{2^{-35}}$ on the infimum
of the depths of all $n$-term cosine sums for all sufficiently large $n$.

***

Tomás Correia, *A Log-Free Quarter-Power Lower Bound and Quantitative
Logarithmic Upper Bound for Chowla's Cosine Problem*,
[Zenodo, version 1.0](https://doi.org/10.5281/zenodo.25299082),
16 December 2026. The disclosure on p. 1 reports AI assistance with the
proofs, checks and exposition and names no system.

**License.** CC-BY-4.0 in the
[Zenodo record](https://zenodo.org/records/25299082), read 2026-12-20.
No file of this source is held.

**Digest.** For a finite set $S$ of positive integers put
$D(S)=-\min_t\sum_{s\in S}\cos(st)$ and $\lambda(n)=\inf_{|S|=n}D(S)$.
[[analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem/theorem_1|Theorem 1]]
uses a reversible kernel on the circle to bound $\lambda(n)$ from below.
[[analysis/correia_2026_quarter_power_lower_logarithmic_upper_bound_chowla_cosine_problem/theorem_2|Theorem 2]]
adapts the
[[analysis/astra_6_2_zhang_2026_prime_square_counterexample_chowla_cosine_conjecture/theorem_1|prime-square construction]]
to give a rate for $\lambda(n)/\sqrt n\to0$, a negative answer to
[[../wiki/problems/analysis/E0510/_index|Problem 510]].

**Read status.** Claims checked against the printed statements on pp. 1–2.
Sections 2, 4, 5 and 8 were read in part for the proof steps. The proofs
and the supplementary computations were not checked.
