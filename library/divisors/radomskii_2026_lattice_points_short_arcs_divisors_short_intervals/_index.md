---
name: divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals
desc: |
  Radomskii claims bounds for lattice points on short arcs and divisors
  in short intervals. The latter would give Ruzsa's bound and an absolute
  bound for every fixed fourth-root window.
license: reserved
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals

[[divisors/_index|..]]

[[divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/corollary_1_3|corollary_1_3]]: Radomskii claims the closed-interval form of Ruzsa's bound for every
positive integer and every positive exponent.

[[divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/theorem_1_2|theorem_1_2]]: Radomskii claims a bound depending only on $\epsilon>0$ on the number
of divisors of $m$ in $[x,x+xm^{-\epsilon}]$ for every $x\ge1$.

***

Artyom Radomskii, *Lattice points on short arcs and divisors in short
intervals*, [arXiv:2612.26799v1](https://arxiv.org/abs/2612.26799v1),
16 December 2026.

**Digest.** The divisor argument applies the joint radical inequality from
OpenAI's unrefereed Lean development to ratios of divisors. The bound in
[[divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/theorem_1_2|Theorem 1.2]]
is uniform in the left endpoint, including the square root in
[[divisors/radomskii_2026_lattice_points_short_arcs_divisors_short_intervals/corollary_1_3|Corollary 1.3]].

**License.** The [arXiv record](https://arxiv.org/abs/2612.26799), read
2026-12-20, gives the arXiv non-exclusive distribution license. No file
of this source is held.

**Read status.** Claims checked for the divisor bound and its square-root
specialization. The statements and divisor proof in the
[preprint](https://arxiv.org/pdf/2612.26799v1) were read on 2026-12-20.
The proof and its arithmetic input were not verified.

**Bears on.**

- [[../wiki/problems/divisors/E0886/_index|Problem 886]] follows by
  restricting Corollary 1.3 to the open interval.
- [[../wiki/problems/divisors/E0887/_index|Problem 887]] follows by fixing
  $\epsilon=1/8$ in the same corollary.
