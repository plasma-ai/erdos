---
name: divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/repaired_wave_2
title: Repaired Wave 2
desc: |
  For either starter, the December report claims a game length eventually
  above $n/(\log n)^{0.601696}$ and at most a constant times
  $n/(\log n)^{20553/34250}$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/buddhdev_2026_erdos_problem_872_quantitative_bounds_both_move_orders/_index|Buddhdev]],
Zenodo 25266061, `erdos-872/order-run/VERIFIED_RESULTS.md`, “Repaired
Wave 2”. The first report is `FINAL_REPORT.md`, Section 1.

**Statement.** In [[../wiki/problems/divisors/E0872/_index|Problem 872]],
let $L_P(n)$ and $L_S(n)$ denote the optimal lengths with Prolonger
and Shortener starting, respectively. Write

$$
\alpha_i(n)=\frac{\log(n/L_i(n))}{\log\log n},\qquad i\in\{P,S\}.
$$

The report claims that the two sequences have the same lower limit
and the same upper limit, and that for either starter, eventually

$$
\frac{n}{(\log n)^{0.601696}}<L_i(n)
\ll\frac{n}{(\log n)^{20553/34250}}.
$$

It does not claim that the lower and upper limits coincide.

**Proof pointer.** The report refers to `audit-63/UPPER_AUDIT.md` and
Section 4 of `audit-63/WAVE2_REPAIR.md` for the comparison between
finite and extended sequences of prime factors. The upper estimate
uses Hölder interpolation after this comparison. The other direction
uses the numerical estimate in `audit-63/LOWER_AUDIT.md` and the
transfer to integer boards. The comparison of starting players is in
`audit-63/STARTERS.md`. These estimates rely on numerical certificates
outside the Lean theorems.

**Read status.** Claims checked on 2026-12-20 in the archive's summary
and the first report. Selected passages of the supporting reports were
read. Neither the arguments nor the certificates were verified here.
