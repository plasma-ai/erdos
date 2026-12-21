---
name: divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders
desc: |
  Buddhdev claims sublinear upper bounds for both starting players in the
  primitive set game. The computer-assisted estimates are sharper than the
  bounds stated in Lean. Neither pair of bounds gives the order of growth.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders

[[divisors/_index|..]]

[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/both_log_bound|both_log_bound]]: The Lean development claims that a common constant times
$n/(1+\log n)^{1/5000}$ bounds both minimax lengths for every n.

[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/growing_rank_lower|growing_rank_lower]]: Buddhdev claims lower bounds for either starting player that exceed
every fixed multiple of $n(\log\log n)^k/\log n$ for every fixed
natural number $k$, eventually.

[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/repaired_wave_2|repaired_wave_2]]: For either starter, the December report claims a game length eventually
above $n/(\log n)^{0.601696}$ and at most a constant times
$n/(\log n)^{20553/34250}$.

***

Om Buddhdev, *Erdős Problem 872: Quantitative Bounds for Both Move Orders*,
[Lean 4.37.0 development](https://github.com/xa8zz/erdos-872-order-lean/tree/81a7c747c77d23c5fe6444d221736664a7d66bc7),
16 December 2026, as recorded in
[Palomar entry PALOMAR-2026-12-19-000072, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000072&version=1).
The companion [Zenodo archive](https://doi.org/10.5281/zenodo.25266061),
version `v2.0-order-audit`, 16 December 2026, contains the mathematical
reports and the Lean 4.33.1 sources under `erdos-872/order-run/`.
Its `VERIFIED_RESULTS.md` credits GPT-6.2 Astra, GPT-6.3 Astra and
GPT-6.2 Sol with assistance.

**Digest.** The
[report of 8 December](https://github.com/xa8zz/erdos-harness/blob/cf8a8df60a271d836cdeb2d5b27dd78871b9a529/erdos-872/order-run/FINAL_REPORT.md)
claims a narrow interval for the exponent of the logarithmic saving over
a linear bound. The archive gives the
[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/repaired_wave_2|revised computer-assisted estimates]].
The Lean statements give
[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/both_log_bound|a weaker upper bound]]
and
[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/growing_rank_lower|lower bounds depending on the first player]].
Either upper bound would rule out both proposed lengths in
[[../wiki/problems/divisors/E0872/_index|Problem 872]].

**License.** The Palomar source record lists Apache-2.0 for the Lean
package. Zenodo lists MIT for the archived code and CC BY 4.0 for
the research material. Both records were read on 2026-12-20. No file
of this source is held.

**Read status.** Claims checked on 2026-12-20 against the archive's
reports, selected Lean declarations and the registered `Challenge.lean`.
The registry's verification record was read. The Lean package was not
built and the proofs and numerical certificates were not checked here.
