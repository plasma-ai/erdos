---
name: irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary
desc: |
  Han Wang proves positive dyadic density for infinite supports of
  rational weighted binary expansions, answering Problem 260. The
  first posting was joint with José María Grau Ribas.
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-12-22T15:45:14Z
---

# irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary

[[irrationality/_index|..]]

[[irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/corollary_1_2|corollary_1_2]]: Han Wang deduces that the sum of a_n over two to the power a_n is
irrational for strictly increasing positive integers with a_n/n
tending to infinity.

[[irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/theorem_1_1|theorem_1_1]]: Han Wang proves that if a weighted binary expansion on an infinite
support is rational, the support occupies a fixed positive fraction
of every sufficiently large dyadic block. The fraction depends only
on the reduced denominator.

***

Han Wang, *Positive dyadic density for rational weighted binary
expansions*, [arXiv:2606.24972v3](https://arxiv.org/pdf/2606.24972v3),
17 July 2026, 32 pages. Wang is the sole author of this edition.
The reviewed results are
[[irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/theorem_1_1|Theorem 1.1]]
and
[[irrationality/wang_2026_positive_dyadic_density_rational_weighted_binary/corollary_1_2|Corollary 1.2]].
The v3 print is linked here. The PDF and transcription held in this
folder are [v1](https://arxiv.org/abs/2606.24972v1), posted by Han Wang
and José María Grau Ribas on 23 June 2026. Wang's v2 (15 July) has
the same title. His v4 (24 August), *Sparse Polynomial-Weighted
Expansions*, is outside the review.

For an infinite set $S$ of positive integers with
$\sum_{a\in S}a2^{-a}=P/Q$ in lowest terms, Wang proves that
$(X,2X]$ contains at least $c_QX$ elements of $S$ for every
sufficiently large $X=2^L$, $L$ a positive integer. The constant
$c_Q>0$ depends only on $Q$. A sparse block would force a large
integral of excess gap lengths. Rationality gives integer carries,
and a lattice argument puts the states for each frequent gap prefix
on a line. Counting their continuations bounds the integral from
above. The contradiction rules out every sufficiently late sparse
block.

**Read status.** Proof verified for both v3 results. The
[[../wiki/problems/irrationality/E0260/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/irrationality/E0260/claims/evidence/verify/whole_claim/grade|grade]]
cover §§1–9 and Appendices A–E. The
[[../wiki/problems/irrationality/E0260/claims/evidence/verify/whole_claim/_index|reading record]]
identifies the p. 24 image, which omits the declaration on AI use.
The readers checked the whole mathematical argument, including the
dependence on the denominator and the application to sparse sequences.
The historical comparisons and formalizations are outside that scope.

**First version.** The following labels refer only to v1.

Theorem 2.1 claims that if sum n d_n 2^{-n} = P/Q, in lowest terms with Q >= 1,
with digits d_n in {0,1} and infinite support S, then A_S(2X) - A_S(X) >= c_Q X
for all sufficiently large dyadic X, with c_Q depending only on Q. Corollary 2.2
deduces that every strictly increasing sequence of positive integers
with a_n/n -> infinity gives an irrational series sum a_n 2^{-a_n},
which is Erdős Problem 260, since
a_n/n -> infinity forces A_S(X) = o(X) and contradicts the density lower bound.
The method is a contradiction on a single dyadic block whose only arithmetic
input is the integer carry recurrence that a rational value imposes: a sparse
block gives a pressure lower bound on an integrated area of high excess (Section
5), set against a weighted stopping-time upper bound, Theorem 6.4, whose local
carry input reduces to four estimates (complete-lap mass balance, total-support
summation, fixed-pin confinement, class-one realization) in Section 7 and
Appendix C.

The v1 reading confirmed the statements and citations only. A forum
audit by Tomodovodoo on 8 July 2026 questioned whether the bin ranges
of Lemma B.6 support Theorems 6.1 and 6.4. Wang acknowledged errors
in v1 on 16 July 2026. The
[[../wiki/problems/irrationality/E0260/claims/2026_06_23_wang_grau_ribas|claim page]]
records the objection and response. The verified v3 argument uses
Proposition 8.2 for the upper bound. No part of the verdict certifies
the v1 proof.

Source: <https://arxiv.org/abs/2606.24972v1>. The arXiv record
(https://arxiv.org/abs/2606.24972, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

**Bears on.** For [[../wiki/problems/irrationality/E0260/_index|#260]],
Corollary 1.2 of v3 gives irrationality for strictly increasing
positive integers $a_n$ with $a_n/n\to\infty$.

**Results in v1.**

- Theorem 2.1: If sum n d_n 2^{-n} is rational with infinite support S, then
  A_S(2X) - A_S(X) >= c_Q X for all large dyadic X, with c_Q depending only on
  the denominator Q.
- Corollary 2.2: For positive integers a_1 < a_2 < ... with a_n/n -> infinity,
  the series sum a_n 2^{-a_n} is irrational, the statement of Erdos Problem 260.
- Theorem 6.4: Stopping-time upper bound: assuming the density deficit A_S(2X) -
  A_S(X) <= c_* X, for every xi > 0, after the constant hierarchy is chosen and
  then c_* is taken small enough, A_{r,0}(eps L) <= C_* xi r X |I_0| + C_Q c_*
  r X |I_0| + o(r X |I_0|).
- Lemma B.6: Dyadic excess-bin domination: with Y_nu = 2^nu Y_0 and the bins
  B_{k,nu} of thresholds T where the excess lies in [Y_nu, 2Y_nu), the area
  A_{s,j}(Y_0) is at most 2 sum_k sum_{nu >= 0} Y_nu |B_{k,nu}| + o(s X |I_j|),
  and the same sum over nu >= 1 is at most 2 A_{s,j}(Y_0) + o(s X |I_j|);
  cited as an input to the upper bound and the subject of the bin-range
  objection above.
