---
name: problems/analysis/E0996
title: Problem 996
desc: |
  Asks whether, for some absolute $C>0$ and every lacunary $n_k$, each
  $f\in L^2([0,1])$ whose Fourier partial sums satisfy
  $\|f-f_n\|_2\ll(\log\log\log n)^{-C}$ has averages of $f(\{\alpha n_k\})$
  tending to $\int_0^1f$ for almost all $\alpha$.
tags:
- Analysis
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T22:39:15Z
---

# Problem 996

[[problems/analysis/_index|..]]

[[problems/analysis/E0996/claims/_index|claims/]]: The 4 claim pages of Problem 996, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $n_1<n_2<\cdots$ be a lacunary sequence of integers, and let
$f\in L^2([0,1])$. Let $f_n$ be the $n$th partial sum of the Fourier series of
$f(x)$. Is there an absolute constant $C>0$ such that, if

$$
\| f-f_n\|_2 \ll \frac{1}{(\log\log\log n)^{C}}
$$

then

$$
\lim_{N\to\infty}\frac{1}{N}\sum_{k\leq N}f(\{\alpha n_k\})=\int_0^1 f(x)\mathrm{d}x
$$

for almost every $\alpha$?

**Status.** No absolute exponent works.
[[problems/analysis/E0996/claims/2026_12_01_leung|Mira Leung]]
proves in Lean that for each $C>0$ the averages can fail to tend to the
integral on a set of positive measure despite the stated bound.
[[problems/analysis/E0996/claims/2026_04_20_ho|Boon Suan Ho]] and
[[problems/analysis/E0996/claims/2026_09_26_yang|Ethan Yang]]
earlier claimed examples that work for all $C>0$ and fail almost everywhere.
Yang's example is an indicator function.

**Source.** [erdosproblems.com/996](https://www.erdosproblems.com/996), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #996,
https://www.erdosproblems.com/996.

**References.**

- [Er49d] Erdős, P., On the strong law of large numbers. Trans. Amer. Math. Soc.
  (1949), 51-56.
- [Er64b] Erdős, P., Problems and results on diophantine approximations.
  Compositio Math. (1964), 52-65.
- [KSZ48] Kac, M. and Salem, R. and Zygmund, A., A gap theorem. Trans. Amer.
  Math. Soc. (1948), 235-243.
- [Ma66] Matsuyama, Noboru, On the strong law of large numbers. Tohoku Math. J.
  (2) (1966), 259-269.

**Formalization.** The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/996.lean)
(read 2026-12-20) states the question and Matsuyama's theorem for
double-logarithmic exponents above $1/2$. The Lean developments by
[[../library/ramsey_theory/he_2026_erdos_lean/erdos_996|HongJin HE]],
[[problems/analysis/E0996/claims/2026_09_26_yang|Yang]] and
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_996|Leung]]
target the negative answer.

## Current assessment

The erdosproblems.com formulation (accessed 2026-09-04) asks whether some
absolute exponent $C>0$ makes the Fourier-tail condition
$\|f-f_n\|_2\ll(\log\log\log n)^{-C}$ sufficient for the averages of
$f\in L^2([0,1])$ along $\alpha n_k$, for a lacunary sequence $n_k$, to converge
to the integral of $f$ for almost every $\alpha$. The positive results the
erdosproblems.com commentary cites are a power of $\log n$ [KSZ48], a power of
$\log\log n$ with exponent above $1$ [Er49d], and Matsuyama's extension of that
to exponents above $1/2$ [Ma66]; Raikov's theorem needs no condition on $f$ when
$n_k=a^k$ for an integer $a\ge2$, and is recorded as an accepted partial claim
on [[problems/analysis/E0996/claims/1936_01_01_raikov|Raikov's page]]. The
results of [KSZ48], [Er49d] and [Ma66] assume a stronger tail decay than the
question allows and settle no instance of it. Two preprints claim a
negative answer at the endpoint of Matsuyama's range. Ho (20 April 2026,
endpoint form on 21 April) claims a mean-zero $f$ in every finite $L^p$
and a dyadic lacunary sequence with $\|f-S_Nf\|_2\ll(\log\log N)^{-1/2}$
whose averages have limit superior $+\infty$ almost everywhere. This
decay beats every triple-logarithmic power. HE's formalization of the
negative answer uses a separate example for each $C$ and failure on a
set of positive measure. Yang (26 September 2026) credits Ho and claims a
$\{0,1\}$-valued $f$ with the same endpoint decay whose averages have
limit superior at least $3/4$ against an integral at most $1/16$.

Leung's theorem allows the counterexample to depend on $C$. It suffices
even for real functions. Symmetric Fourier sums commute with taking real
and imaginary parts, so both parts inherit the tail bound. If the
averages of each converged to its own mean almost everywhere, the complex
averages would converge to their mean almost everywhere too.

Leung also claims a single example for every $C>0$ using dyadic spikes
and a sequence of powers of two. The construction uses disjoint groups
of binary digits to obtain infinitely many large averages almost
everywhere. A lower bound on the remaining terms keeps them from
canceling the contribution of a successful stage.

The erdosproblems.com commentary records two further questions of Erdős from
[Er64b]. The first asks whether the conclusion holds for every bounded $f$ and
every lacunary $n_k$. Both preprints claim a negative answer. Ho's
Theorem 1.7 (p. 5) claims for each $0<\varepsilon<1$ a set $E$ with
$|E|<\varepsilon$ and a sequence with $n_{j+1}/n_j\ge2$ along which the averages
of $\mathbf 1_E$ have limit superior $1$ almost everywhere, so the averages of
the bounded mean-zero function $\mathbf 1_E-|E|$ have limit superior $1-|E|>0$
almost everywhere and do not converge to its integral $0$. Yang's
$\{0,1\}$-valued function above is a second bounded example. Ho presents that
theorem as a companion construction and remarks that stronger qualitative
small-set statements were already known from the lacunary sweeping-out
literature, citing Akcoglu, Bellow, Jones, Losert, Reinhold-Larsson and Wierdl
(Ergodic Theory Dynam. Systems 16 (1996), 207--253) and Mondal, Roy and Wierdl
(New York J. Math. 29 (2023), 1060--1074). Those papers are not held or read
here, so that earlier credit is Ho's remark, and the proofs of the two preprints
were not checked here. The second asks whether Raikov's conclusion, for every
$f\in L^2([0,1])$ with no condition on its Fourier tail, holds for
$n_k=\lfloor a^k\rfloor$ for some $a>1$; the status of that question has not
been checked here.

The sources consulted include the erdosproblems.com page, thread and
proof-claims tab, Ho's arXiv record and library card, Yang's repository
and the Math-Net.Ru record of Raikov's paper. On 2026-12-20 the
formal-conjectures file, HE's and Leung's Lean statements and selected
proof steps, and Leung's Palomar record were read.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/erdos_1949_strong_law_large_numbers/_index|erdos_1949_strong_law_large_numbers]]
- [[../library/analysis/erdos_1949_strong_law_large_numbers/theorem_1|erdos_1949_strong_law_large_numbers / theorem_1]]
- [[../library/analysis/erdos_1949_strong_law_large_numbers/theorem_2|erdos_1949_strong_law_large_numbers / theorem_2]]
- [[../library/analysis/ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike/_index|ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike]]
- [[../library/analysis/ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike/corollary_1_4|ho_2026_counterexamples_lacunary_dilates_via_dyadic_spike / corollary_1_4]]
- [[../library/discrepancy/erdos_1964_problems_results_diophantine_approximations/_index|erdos_1964_problems_results_diophantine_approximations]]
- [[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_996|leung_2026_formal_conjectures_proofs / erdos_996]]
- [[../library/ramsey_theory/he_2026_erdos_lean/_index|he_2026_erdos_lean]]
- [[../library/ramsey_theory/he_2026_erdos_lean/erdos_996|he_2026_erdos_lean / erdos_996]]

<!-- END problem library links -->
