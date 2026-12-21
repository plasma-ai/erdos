---
name: problems/analysis/E0517
title: Problem 517
desc: |
  Asks whether an entire power series $\sum a_kz^{n_k}$ with $n_k/k\to\infty$
  must take every complex value infinitely often.
tags:
- Analysis
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 517

[[problems/analysis/_index|..]]

[[problems/analysis/E0517/claims/_index|claims/]]: The 4 claim pages of Problem 517, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $f(z)=\sum_{k=1}^\infty a_kz^{n_k}$ be an entire function
(with $a_k\neq 0$ for all $k\geq 1$). Is it true that if $n_k/k\to \infty$ then
$f(z)$ assumes every value infinitely often?

**Status.** [[problems/analysis/E0517/claims/2026_12_07_jordan|Jordan]]
claims an affirmative answer without a growth restriction.
[[problems/analysis/E0517/claims/1929_12_01_polya|Pólya]] proved it for
functions of finite order.
[[problems/analysis/E0517/claims/1927_01_01_biernacki|Biernacki]] and
[[problems/analysis/E0517/claims/1983_01_01_murai|Murai]] treated the case
$\sum1/n_k<\infty$ for arbitrary order.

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
Both have proof placeholders. Jordan's
[[../library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target|Conjectures.io file]]
targets the first statement with answer `True`.

## Current assessment

The question, which erdosproblems.com records as a conjecture of Fejér and
Pólya, asks whether an entire gap series $\sum a_kz^{n_k}$ with $a_k\ne0$ and
$n_k/k\to\infty$ takes every complex value infinitely often. It is settled
on two overlapping subclasses. For $f$ of finite
order the answer is yes by Pólya's theorem [Po29]: the question's
hypothesis forces $\limsup(n_{k+1}-n_k)=\infty$, since bounded gaps would
keep $n_k/k$ bounded, and under that gap condition Pólya proves that a
function of finite order takes every value infinitely often
([[problems/analysis/E0517/claims/1929_12_01_polya|Pólya 1929]], accepted
on its refereed publication). For $f$ with $\sum1/n_k<\infty$, of any
order, the answer is yes by Biernacki's theorem [Bi28], which the
formal-conjectures file states as `erdos_517.variants.fejer`
([[problems/analysis/E0517/claims/1927_01_01_biernacki|Biernacki 1927]],
pending because no refereeing of its venues is recorded), and by Murai's
refereed strengthening of it, that such a function has no finite deficient
value
([[problems/analysis/E0517/claims/1983_01_01_murai|Murai 1983]], accepted);
these exponents satisfy $n_k/k\to\infty$. Fejér's theorem [Fe08], that
under $\sum1/n_k<\infty$ every value is taken at least once, settles no
instance of the question and has no claim page. Murai's example of an
entire function with Fabry gaps, $k/n_k\to0$, whose deficiency at $0$ is
$1$ shows that the 1983 theorem's gap hypothesis is sharp, but a deficient value
may still be taken infinitely often, so the example answers nothing here.

The case outside both subclasses has infinite order and divergent
$\sum1/n_k$. Jordan's proof claims to cover it by factoring $f-w$ under
the assumption of finitely many zeros and using the sparse coefficients
to force a contradiction by descent.

The earlier results follow the erdosproblems.com commentary and Murai's paper
([[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/_index|library card]]);
the papers of Fejér, Biernacki and Pólya are not held and their proofs are
not reconstructed here. Search scope: the erdosproblems.com problem page, its
discussion thread (on 2026-10-07 one comment, of 2026-03-26, citing Murai) and
its empty proof-claims tab, the community database entry and the
formal-conjectures file, Murai's bibliography and the Conjectures.io record
and proof file (read 2026-12-20). The Lean statement and selected steps
were read without rebuilding or independently checking the proof.

## Known Results

- Fejér [Fe08]: if $\sum1/n_k<\infty$, then $f$ takes every complex value
  at least once.
- Biernacki [Bi28]: if $\sum1/n_k<\infty$, then $f$ takes every complex
  value infinitely often
  ([[problems/analysis/E0517/claims/1927_01_01_biernacki|Biernacki 1927]]).
- Pólya [Po29]: if $f$ has finite order and $\limsup(n_{k+1}-n_k)=\infty$,
  then $f$ takes every complex value infinitely often; the question's
  hypothesis implies the gap condition
  ([[problems/analysis/E0517/claims/1929_12_01_polya|Pólya 1929]]).
- Murai 1983
  ([[../library/analysis/murai_1983_deficiency_entire_functions_fejer_gaps/_index|library card]]):
  if $\sum1/n_k<\infty$, then $f$ has no finite deficient value, which
  implies Biernacki's theorem; and there is an entire function with
  $k/n_k\to0$ whose deficiency at $0$ is $1$
  ([[problems/analysis/E0517/claims/1983_01_01_murai|Murai 1983]]).
- [[problems/analysis/E0517/claims/2026_12_07_jordan|Jordan]] claims that
  $n_k/k\to\infty$ alone suffices under the stated coefficient and
  convergence hypotheses.

**A deduction and its scope.**
[[research/erdos_517/fabry_nonfejer_boundary|An infinite-order Fabry series outside the Fejér class]]
gives explicit exponents and coefficients for an entire function of infinite
order with Fabry gaps and divergent reciprocal sum. Jordan's claimed theorem
would cover this example.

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
