---
name: problems/arithmetic_functions/E1144
title: Problem 1144
desc: |
  Høystad proved that the partial sums of a random completely
  multiplicative function with independent fair signs at the primes
  almost surely exceed every fixed multiple of $\sqrt N$ at arbitrarily
  large cutoffs $N$.
tags:
- Number theory
- Probability
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T05:19:04Z
---

# Problem 1144

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E1144/claims/_index|claims/]]: The 1 claim page of Problem 1144, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f$ be a random completely multiplicative function, where for
each prime $p$ we independently choose $f(p)\in \{-1,1\}$ uniformly at random.
Is it true that

$$
\limsup_{N\to \infty}\frac{\sum_{m\leq N}f(m)}{\sqrt{N}}=\infty
$$

with probability $1$?

**Formulation.** The erdosproblems.com wording, accessed 5 December 2026.
For $n\ge1$ we have $f(n)=\prod_{p^a\,\|\,n}f(p)^a$, so $f(n)=\pm1$
and $f(m^2)=1$. Gou and Xu [GX26] call this the extended Rademacher
random multiplicative function. The model in
[[problems/arithmetic_functions/E0520/_index|Problem 520]]
vanishes off the squarefree integers.

Write $S(N)=\sum_{m\le N}f(m)$. The one-sided question appears as
(V.1.4) of [Er61] and conjecture (7) of [Er85]. The booklet [Va99]
cited by erdosproblems.com asks in item 1.11 whether
$\limsup |S(N)|/\sqrt N=\infty$ almost surely. The positive limsup
implies that weaker conclusion. Real cutoffs give the same
question. For $t\ge1$ and $m=\lfloor t\rfloor$, $S(t)=S(m)$, so any
positive value of $S(t)/\sqrt t$ is at most $S(m)/\sqrt m$.

**Status.** Yes.
[[problems/arithmetic_functions/E1144/claims/2026_09_06_hoystad|Sigurd Høystad]]
proved that almost surely every tail of $S(N)/\sqrt N$ is unbounded
above. Gou and Xu [GX26] state quantitative bounds for large values
of both signs. Atherfold [At26] states an upper bound at the same
exponent of $\log\log N$, up to an arbitrary $\varepsilon>0$.

**Source.** [erdosproblems.com/1144](https://www.erdosproblems.com/1144),
accessed 2026-12-05: the problem page (last edited 26 January 2026; header key
[Va99, 1.11]; tags number theory and probability; commentary on the name
Rademacher, a pointer to Problem 520, a comparison with the Steinhaus model and
Atherfold's bound $S(N)\ll N^{1/2}(\log N)^{1+o(1)}$; thanks to Adam Harper; no
formalized statement), its discussion thread (one comment, of 5 September 2026)
and its proof-claims tab (one claim, of 6 September 2026). Bloom's catalog
labeled the problem OPEN, as the saved copy of 5 September 2026 shows. Cite as:
T. F. Bloom, Erdős Problem #1144, https://www.erdosproblems.com/1144, accessed
2026-12-05.

**References.**

- [Er61] Erdős, P., Some unsolved problems. Magyar Tud. Akad. Mat. Kutató
  Int. Közl. 6 (1961), 221--254; Part V, problem 1, displays (V.1.2) to
  (V.1.4), printed pp. 251--252. Library home:
  [[../library/number_theory/erdos_1961_unsolved_problems/_index|erdos_1961_unsolved_problems]].
- [Er85] Erdős, P., Some applications of probability methods to number
  theory. Mathematical Statistics and Applications, Vol. B (Proc. 4th
  Pannonian Symp. Math. Stat., Bad Tatzmannsdorf, 1983), Reidel (1985),
  1--18; displays (6) to (8), printed p. 6. Library home:
  [[../library/number_theory/erdos_1985_applications_probability_methods_number_theory/_index|erdos_1985_applications_probability_methods_number_theory]];
  result page
  [[../library/number_theory/erdos_1985_applications_probability_methods_number_theory/conjecture_7|conjecture (7)]].
- [Va99] Various, Some of Paul's favorite problems. Booklet produced for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999 (1999);
  item 1.11, PDF p. 3, left leaf (printed p. 2). Library home:
  [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]].
- [Ha23] Harper, A. J., Almost sure large fluctuations of random
  multiplicative functions. Int. Math. Res. Not. IMRN 2023, no. 3,
  2095--2138, DOI 10.1093/imrn/rnab299; read as arXiv:2012.15809v1 (31
  December 2020), Theorem 1 and the introduction, pp. 1--3. No library card.
- [At25] Atherfold, C., Almost sure bounds for weighted sums of Rademacher
  random multiplicative functions. arXiv:2501.11076v4 (3 February 2026);
  identities (1.7) and (1.8) and Corollary 1, p. 5, and the unweighted bound
  after it, p. 6. Library home:
  [[../library/arithmetic_functions/atherfold_2025_almost_sure_bounds_weighted_sums_rademacher/_index|atherfold_2025_almost_sure_bounds_weighted_sums_rademacher]].
- [Hø26] Høystad, S., Erdős Problem #1144: A Lean 4 proof of almost-sure
  positive unboundedness,
  [[../library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/_index|release 1.0.0]]
  (6 September 2026). The
  [[../library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/erdos1144|limsup theorem]]
  is in `Erdos/Problem1144/Final.lean`, lines 266–271. The proof guide
  is `notes/1144/complete_proof.md`.
- [GX26] Gou, H. and Xu, M. W., Large fluctuations of extended Rademacher
  random multiplicative functions. arXiv:2609.12940v2 (14 September 2026;
  v1 11 September 2026); Theorem 1.1 and Remark 1.2, p. 3, with footnote 1;
  Theorem 1.5, p. 4; Corollary 1.6, p. 5; the outline, Section 1.3, pp.
  6--9. Library home:
  [[../library/arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/_index|gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative]];
  result page
  [[../library/arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/theorem_1_1|Theorem 1.1]].
- [At26] Atherfold, C., Two almost sure upper bounds for sums of random
  multiplicative functions. arXiv:2611.24847v1 (18 November 2026), which
  states that it supersedes arXiv:2501.11076v4; Theorem 1, p. 2;
  Corollary 1, p. 3. Library home:
  [[../library/arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/_index|atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative]];
  result pages
  [[../library/arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/theorem_1|Theorem 1]]
  and
  [[../library/arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/corollary_1|Corollary 1]].

**Formalization.** Høystad's
[[../library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/erdos1144|Lean theorem]]
`Erdos.Problem1144.erdos1144` proves the full statement with no
additional hypothesis. The
[[problems/arithmetic_functions/E1144/claims/2026_09_06_hoystad|claim page]]
records the checks on this declaration. The erdosproblems.com page
as read on 5 December 2026 listed no formalization.
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/2e9a436c2d4d8eda08b3ff28dfe73a61ac7549fd/FormalConjectures/ErdosProblems)
had no `ErdosProblems/1144.lean` at the revision of 4 December 2026.
The [community database](https://github.com/teorth/erdosproblems/blob/c1515ff370fa57e80c2122d72eeb4489f3529917/data/problems.yaml)
at the revision of 3 December 2026 listed the problem as open and
unformalized in an entry last updated 23 January 2026.

## Current assessment

**The positive limsup.** Høystad's
[[../library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/erdos1144|theorem]]
puts every real threshold on a single event of probability one. For
each $A$ and each cutoff $L$, there is an $N\ge L$ with
$S(N)/\sqrt N\ge A$. Taking $A$ one unit above any proposed upper
bound rules out a bounded tail. The sign is essential. A large
absolute value could also come from a large negative sum.

Høystad uses a squarefree process inside the argument. His proof
guide [Hø26] describes how he transfers lower bounds for a Gaussian
process in that model to the completely multiplicative model by
comparing covariances. A Gaussian approximation for the contribution
of new primes then gives crossings above each threshold. The
conclusion concerns the unweighted sum over all positive integers.

**The question.** Erdős asked it in 1961 [Er61, pp. 251--252]: after the law of
the iterated logarithm for independent signs (V.1.1), he defined the completely
multiplicative random signs, reported Wintner's almost sure bound
$S(n)=o(n^{1/2+\varepsilon})$ (V.1.2) and his own unpublished
$S(n)=o(n^{1/2}(\log n)^c)$ (V.1.3), and wrote that he could "not even prove"
$\limsup S(n)/n^{1/2}=\infty$ (V.1.4). In 1985 [Er85, p. 6] he stated it as
conjecture (7), reported unpublished bounds of his own of orders
$(x/\log x)^{1/2}$ below and $x^{1/2}(\log x)^{c_2}$ above (the print does not
say for which $x$ the lower one holds), conjectured also that
$S(x)/(x^{1/2}(\log x)^\varepsilon)\to0$ (8), and wrote that Halász had proved
(8) "but only proved a slightly weaker result than (7)". The booklet [Va99]
repeats the question with $|S(N)|$. The erdosproblems.com commentary sets the
model beside the squarefree one of Problem 520 and the Steinhaus model and
quotes Atherfold's bound below.

**Why the model is harder.** Since $f=1$ on squares, $\mathbb E f(n)$ is $1$ on
squares and $0$ elsewhere, so $\mathbb E S(x)=\lfloor\sqrt x\rfloor$, and the
Dirichlet series of $f$ is $\zeta(2s)\prod_p(1+f(p)p^{-s})$, whose factor
$\zeta(2s)$ has a pole at $s=1/2$ [GX26, (1.1), p. 1]. For the model supported
on squarefree integers, Harper [Ha23, Theorem 1] proved that for every
$V(x)\to\infty$, almost surely $|S(x)|\ge\sqrt x(\log\log x)^{1/4}/V(x)$ for
arbitrarily large $x$; his introduction (p. 3) presents this as proving Erdős's
conjecture "in the Rademacher case", reading [Er85] in the squarefree model,
whereas Erdős's printed model is the completely multiplicative one. Gou and Xu
state that before their work no such result was available for the completely
multiplicative model and that Erdős's question remained open [GX26, p. 3]; the
single comment in the erdosproblems.com thread (5 September 2026) reports the
same finding from a literature search. The best upper bound before Atherfold's
2026 preprint was his own earlier one: from the identity
$\sum_{n\le x}f(n)/\sqrt n=\sum_{b\le\sqrt x}b^{-1}\sum_{a\le x/b^2}\mu^2(a)f(a)/\sqrt a$
and his bound for the squarefree weighted sums, almost surely
$\sum_{n\le x}f(n)/\sqrt n\ll\log x(\log\log x)^{3/4+\varepsilon}$
[At25, Corollary 1, p. 5], from which the paper states by partial summation
that $S(x)\ll\sqrt x(\log x)^{1+\varepsilon}$ (p. 6), the bound that
erdosproblems.com quotes.

**Quantitative estimates.** Gou and Xu's
[[../library/arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/theorem_1_1|Theorem 1.1]]
states that for every $V(x)\to\infty$, almost surely both $S(x)$
and $-S(x)$ reach at least $\sqrt x(\log\log x)^{1/4}/V(x)$ at
arbitrarily large $x$. This is the scale of Harper's squarefree
theorem. Taking $V(x)=(\log\log x)^{1/8}$ would
give the positive limsup as well. They follow Harper's strategy
(Section 1.3). They condition on the signs of the primes up to $X$ and for
$X^{8/7}\le x\le X^{4/3}$ split $S(x)$ into its $X$-smooth part and a linear
form in the signs of the larger primes. The squares destroy the orthogonality
that controls the smooth part in the squarefree model, so it is controlled on
average over a logarithmic grid with a common random shift. For the large-prime
part they use increments between $x$ and $4x$, whose Mellin transform carries
the factor $4^{s-1/2}-1$, which vanishes at $s=1/2$ and cancels the pole of the
finite analogue of $\zeta(2s)$. A conditional variance lower bound from
multiplicative chaos, a weighted form of Harper's high mixed moment estimate
(few large conditional covariances), Gaussian approximation and comparison, and
the symmetry $f(p)\mapsto-f(p)$ on the large primes then give a large value of
either sign with conditional probability at least $1/3$ (Theorem 1.5, p. 4),
and a conditional Borel–Cantelli argument along a sparse sequence of $X$ gives
Theorem 1.1 in their account (p. 4). The authors write that they learned of Høystad's
announcement after completing their paper, that their work is independent and
that the proof is different (footnote 1, p. 3); Remark 1.2 credits Hardy and
Klurman with the same result independently, and the reference given for it is a
personal communication, of which no public text was found. They also state
that the number of sign changes of $S(y)$ for $y\le x$ is almost surely
$\gg\log\log x$ (Corollary 1.6, p. 5).

**The upper bound.** Atherfold's
[[../library/arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/theorem_1|Theorem 1]]
states that for every $\varepsilon>0$, almost surely
$S(x)\ll\sqrt x(\log\log x)^{1/4+\varepsilon}$, which improves the earlier
bound by a factor of more than $\log x$; its
[[../library/arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/corollary_1|Corollary 1]]
combines this with Gou and Xu's Theorem 1.1 to state that almost surely
$\limsup_{x\to\infty}\log(1+|S(x)|/\sqrt x)/\log\log\log x=1/4$.

**Beyond the question.** Høystad's theorem gives no rate of growth.
Gou and Xu expect their lower bound to be sharp up to a factor
$(\log\log x)^{o(1)}$ [GX26, Remark 1.4, p. 4]. The estimates above
leave the precise size of the largest values undetermined. Erdős
wrote that he "could not even guess" the analogue of the law of the
iterated logarithm [Er85, p. 6].

**Scope.** The 5 December 2026 literature search covered the
erdosproblems.com and erdosproblems.ai discussions, Formal Conjectures,
the community database, arXiv, the claimant's repository and general
web searches. The readings of [GX26] and [At26] cover the cited
statements and selected arguments, including the deduction of [GX26,
Theorem 1.1] from Theorem 1.5 and the proof of [At26, Corollary 1].
Neither preprint's main proof was checked in full.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/atherfold_2025_almost_sure_bounds_weighted_sums_rademacher/_index|atherfold_2025_almost_sure_bounds_weighted_sums_rademacher]]
- [[../library/arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/_index|atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative]]
- [[../library/arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/corollary_1|atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative / corollary_1]]
- [[../library/arithmetic_functions/atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative/theorem_1|atherfold_2026_two_almost_sure_upper_bounds_sums_random_multiplicative / theorem_1]]
- [[../library/arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/_index|gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative]]
- [[../library/arithmetic_functions/gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative/theorem_1_1|gou_xu_2026_large_fluctuations_extended_rademacher_random_multiplicative / theorem_1_1]]
- [[../library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/_index|hoystad_2026_erdos_1144_almost_sure_positive_unboundedness]]
- [[../library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/erdos1144|hoystad_2026_erdos_1144_almost_sure_positive_unboundedness / erdos1144]]
- [[../library/number_theory/erdos_1985_applications_probability_methods_number_theory/_index|erdos_1985_applications_probability_methods_number_theory]]
- [[../library/number_theory/erdos_1985_applications_probability_methods_number_theory/conjecture_7|erdos_1985_applications_probability_methods_number_theory / conjecture_7]]

<!-- END problem library links -->
