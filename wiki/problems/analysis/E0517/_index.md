---
name: problems/analysis/E0517
title: Problem 517
desc: |
  Jordan proved that every entire function with Fabry gaps takes every
  complex value infinitely often.
tags:
- Analysis
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:53:37Z
---

# Problem 517

[[problems/analysis/_index|..]]

[[problems/analysis/E0517/claims/_index|claims/]]: The 4 claim pages of Problem 517, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $f(z)=\sum_{k=1}^\infty a_kz^{n_k}$ be an entire function
(with $a_k\neq 0$ for all $k\geq 1$). Is it true that if $n_k/k\to \infty$ then
$f(z)$ assumes every value infinitely often?

**Convention.** The $n_k$ list the degrees of the nonzero Taylor
coefficients in strictly increasing order. The condition
$n_k/k\to\infty$ on these degrees is the Fabry gap condition.
[[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/construction_p52|Murai's definition]]
in Section 1 lists only positive degrees. Including degree zero for a
nonzero constant term changes neither the limit nor the conclusion.
Reciprocal sums below run over the positive degrees.

**Status.** Yes. [[problems/analysis/E0517/claims/2026_12_07_jordan|Jordan]]
proved that every complex value has infinitely many distinct preimages,
even for functions of infinite order with $\sum 1/n_k=\infty$.

**Source.** [erdosproblems.com/517](https://www.erdosproblems.com/517), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #517,
https://www.erdosproblems.com/517.

**References.**

- [Bi28] Biernacki, Miécislas, Sur les équations algébriques contenant des
  paramétres arbitraires. (1928), 145.
- [Er61] Erdős, Paul, Some unsolved problems. Magyar Tud. Akad. Mat. Kutató Int.
  Közl. (1961), 221-254.
- [Fe08] Fejér, Leopold, Über die Wurzel vom kleinsten absoluten Betrage einer
  algebraischen Gleichung. Math. Ann. (1908), 413-423.
- [Po29] Pólya, G., Untersuchungen über Lücken und Singularitäten von
  Potenzreihen. Math. Z. (1929), 549-640.

**Formalization.** In
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/517.lean)
(read 2026-12-20), `erdos_517` states the question and
`erdos_517.variants.fejer` states the special case with $\sum1/n_k<\infty$.
Both have proof placeholders. Jordan's separate
[[../library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target|Lean proof]]
answers the first question affirmatively. Its
[Fabry gap predicate](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjecturesForMathlib/Analysis/HasGaps.lean)
requires strict increase and $n_k/k\to\infty$.

## Current assessment

erdosproblems.com attributes the conjecture to Fejér and Pólya and
cites Erdős [Er61, p. 250].
[[../library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target|Jordan's proof]]
starts by supposing that $f-w$ has only finitely many zeros. Then
$f-w=P e^g$ for a nonzero polynomial $P$ and an entire function $g$.
If $g$ were a polynomial, differentiating this identity would give
a recurrence for the Taylor coefficients of $f-w$ incompatible with
arbitrarily long gaps followed by nonzero terms. Thus $g$ has nonzero
coefficients at arbitrarily high degrees. The number of nonzero
coefficients of $f-w$ below degree $x$ is $o(x)$. Jordan uses this
sparsity to pass to successive subseries of $g$ while preserving a
fixed nonzero Taylor coefficient. At each step a nonnegative integer
measuring growth strictly decreases, a contradiction.

The earlier theorems cover finite order or convergent reciprocal sum.
Murai's
[[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/construction_p52|example with Fabry gaps]]
has deficiency $1$ at $0$. This measures how rarely zeros occur relative
to growth. By Jordan's theorem the example still has infinitely many zeros.

**Repeated powers.** Allowing arbitrary lists of monomials changes the
answer. In the
[[../library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/statement_fidelity/report|cancellation example]],
start with $z$ and put $z^{d_j}/d_j!$ and $-z^{d_j}/d_j!$ at indices
$2j$ and $2j+1$ for $j\ge1$, where $d_j=(j+1)^2$. Every coefficient is
nonzero and $n_k/k\to\infty$. The series converges absolutely everywhere
by comparison with the exponential series. Its sum is $z$, so each
value occurs only once.

## Known Results

- Under $\sum1/n_k<\infty$, erdosproblems.com credits Fejér [Fe08] with
  proving that each complex value occurs at least once and
  [[problems/analysis/E0517/claims/1927_01_01_biernacki|Biernacki]]
  [Bi28] with proving that each occurs infinitely often. The hypothesis
  implies $k/n_k\to0$ since
  $\sum_{k/2<j\le k}1/n_j\ge k/(2n_k)$ tends to zero.
- [[problems/analysis/E0517/claims/1929_12_01_polya|Pólya]] [Po29]
  proved the conclusion for finite order and
  $\limsup(n_{k+1}-n_k)=\infty$. This covers all finite-order cases
  here since bounded gaps would keep $n_k/k$ bounded.
- [[problems/analysis/E0517/claims/1983_01_01_murai|Murai]] proved in
  [[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/theorem_p39|his 1983 theorem]]
  that $\sum1/n_k<\infty$ rules out any finite deficient value,
  strengthening Biernacki's conclusion.
- [[problems/analysis/E0517/claims/2026_12_07_jordan|Jordan]] proved that
  $n_k/k\to\infty$ alone suffices under the stated coefficient and
  convergence hypotheses.

**A deduction and its scope.**
[[research/erdos_517/fabry_nonfejer_boundary|An infinite-order Fabry series outside the Fejér class]]
gives explicit exponents and coefficients for an entire function of infinite
order with Fabry gaps and divergent reciprocal sum. Jordan's theorem
applies to this example.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/_index|conjectures_io_2026_erdos_517_lean_fabry_gaps]]
- [[../library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target|conjectures_io_2026_erdos_517_lean_fabry_gaps / target]]
- [[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/_index|murai_1983_deficiency_entire_functions_fejer_gaps]]
- [[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/assertion_p56|murai_1983_deficiency_entire_functions_fejer_gaps / assertion_p56]]
- [[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/construction_p52|murai_1983_deficiency_entire_functions_fejer_gaps / construction_p52]]
- [[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/proposition_p46|murai_1983_deficiency_entire_functions_fejer_gaps / proposition_p46]]
- [[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/theorem_p39|murai_1983_deficiency_entire_functions_fejer_gaps / theorem_p39]]

<!-- END problem library links -->
