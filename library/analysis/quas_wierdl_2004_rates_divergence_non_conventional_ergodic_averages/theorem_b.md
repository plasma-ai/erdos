---
name: analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/theorem_b
title: "Theorem B: the limiting scale for ergodic sums"
desc: |
  Quas and Wierdl state convergence to zero after division by
  $N(\log N)^{1/p}$ for $L^p$ sums and unbounded positive limsup
  at each smaller scale on an aperiodic system.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Statement.** Let $1<p<\infty$ and $T$ preserve measure. Write
$S_N(x)=\sum_{j=1}^N f(T^{a_j}x)$.

1. For any sequence of times $(a_j)$ and any $f\in L^p$,
   $S_N=o(N(\log N)^{1/p})$ almost everywhere.
2. If $T$ is aperiodic and $M_N>0$ with $M_N=o(N(\log N)^{1/p})$, for some
   $f\in L^p$ and some sequence of times,
   $\limsup_{N\to\infty}S_N(x)/M_N=+\infty$ almost everywhere. The times
   can be fixed as $a_j=2^j$.

**Source.**
[[analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/_index|Quas and Wierdl]],
arXiv:math/0409001v1, Theorem B, p. 2.

**Proof.** For the upper bound use dyadic sums and
[[analysis/quas_wierdl_2004_rates_divergence_non_conventional_ergodic_averages/theorem_2_3|Theorem 2.3]].
For divergence see Fact 2.1, the maximal-inequality criterion of Section 4
and the exponential sequences of Theorem 6.2, pp. 23--24. The last step
there invokes a transfer by Rokhlin towers.

**Read status.** Claims checked. Both parts and the choice of times were
read on the print on 2026-12-20, with the criterion and parts of the
argument for exponential times. The proof was not verified.

**Bears on.** With $p=2$ and $T(x)=\{2x\}$, part (2) gives a
counterexample to [[../wiki/problems/discrepancy/E0995/_index|Problem 995]]
at dilates $2^{2^j}$ by taking $M_N=N\sqrt{\log\log N}$ for large $N$.
