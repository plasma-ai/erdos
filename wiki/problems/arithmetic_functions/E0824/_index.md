---
name: problems/arithmetic_functions/E0824
title: Problem 824
desc: |
  Asks whether the number $h(x)$ of coprime pairs $a<b<x$ with
  $\sigma(a)=\sigma(b)$ satisfies $h(x)>x^{2-o(1)}$. An AI-assisted write-up of
  August 2026 claims $h(x)>x^{\gamma}$ for every $\gamma<13/8$, and a draft of
  October 2026 claims the answer yes under a hypothesis on primes $p$ with
  $p+1$ free of large prime factors. A Lean development of October 2026 claims
  the answer yes unconditionally.
tags:
- Number theory
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T22:33:12Z
---

# Problem 824

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E0824/claims/_index|claims/]]: The 2 claim pages of Problem 824, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $h(x)$ count the number of integers $1\leq a<b<x$ such that
$(a,b)=1$ and $\sigma(a)=\sigma(b)$, where $\sigma$ is the sum of divisors
function.

Is it true that $h(x)>x^{2-o(1)}$?

**Status.** Open. Bloom's catalog labeled the problem OPEN (page last edited 28
September 2025). Yao Xu's pending Lean proof claims the answer yes
([[problems/arithmetic_functions/E0824/claims/2026_10_14_xu|Yao Xu 2026]]), so
the standing derived from the claim pages is claimed. Pollack and Pomerance
[PoPo16] proved $h(x)>x^{1.4}$ for all large $x$, which gives
$h(x)/x\to\infty$. Erdős [Er74b, p. 202] had sketched only
$\limsup h(x)/x=\infty$. He wrote that the proof of $h(x)/x\to\infty$ "can be
produced with a little more trouble".

A partial result is claimed on erdosproblems.com's [proof-claims
tab](https://www.erdosproblems.com/forum/thread/824/proof-claims#proof-claim-232).
The claim is by Cam, using GPT 5.6 high, and was submitted 2026-08-28. The
[write-up](https://github.com/LeanMeanBean/Erdos-824/blob/fbf066d640a1/erdos_824_partial_proof_13_8.pdf)
claims $h(x)>x^{\gamma}$ for every fixed $\gamma<13/8$ and all large $x$, with
squarefree pairs. It follows the scheme of [PoPo16], with Pascadi's level $5/8$
of distribution for primes in place of Baker and Harman's count of smooth
shifted primes. A bound below exponent $2$ settles no instance of the question,
so the claim has no claim page. The proof-claims thread had no comments when
erdosproblems.com froze it on 6 October 2026.

A conditional answer yes is claimed by Shisheng Li and Zhong Zhuang in a draft
first posted on 7 October 2026 and, in its version of 11 October, registered
with the Palomar registry and posted as arXiv:2610.15674, on
[[problems/arithmetic_functions/E0824/claims/2026_10_07_li_zhuang|Li and Zhuang 2026]].
Its Hypothesis $\mathrm{A}^+$ asks, for every fixed $0<\delta<1/4$, for
$y^{1-o(1)}$ primes $p\le5y$ with $P^+(p+1)\le y^\delta$, where $P^+$ is the
largest prime factor. Its Theorem 1.3, stated with a Lean proof not built here
for natural $x$, derives $h(x)>x^{2-\varepsilon}$ for every $\varepsilon>0$ and
all large $x$ from $\mathrm{A}^+$ by the argument of [PoPo16, §6] with the
smoothness exponent sent to zero. Its Theorem 1.4 says that the method of
OpenAI's manuscript
[[problems/arithmetic_functions/E0821/claims/2026_09_24_openai|claimed for Problem 821]],
which counts primes $p$ with $P^+(p-1)\le x^\delta$, proves $\mathrm{A}^+$ when
rerun for primes $2u-1$ in place of $2u+1$. That manuscript remains unrefereed,
and its theorem as stated concerns $p-1$, not $p+1$. The draft derives
$\mathrm{A}^+$ only by assuming that the manuscript's argument is correct, so
this claim is conditional and leaves the problem open on its own.

An unconditional answer yes is claimed in Lean by Yao Xu, in a repository posted
on 14 October 2026, on
[[problems/arithmetic_functions/E0824/claims/2026_10_14_xu|Yao Xu 2026]]. Its
theorem `Erdos824.erdos_824` states $h(x)>x^{2-\varepsilon}$ for every
$\varepsilon>0$ and all large natural $x$, with no hypothesis. It ports Li and
Zhuang's Lean proof of their Theorem 1.3 and claims a Lean proof of their
Theorem 1.4, the rerun of the OpenAI manuscript's argument for primes $2u-1$, so
it claims a Lean proof of $\mathrm{A}^+$ as well. The repository credits the
mathematics to Li and Zhuang and to that manuscript and claims only the
formalization. The claim is pending: this corpus has not rebuilt or replayed the
development, and the mathematics it formalizes is unrefereed. Pull request 7315
of the formal-conjectures catalog, merged on 20 October 2026, marked the problem
solved on this proof; that label is not a review.

**Source.** [erdosproblems.com/824](https://www.erdosproblems.com/824), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #824,
https://www.erdosproblems.com/824.

**References.**

- [Er74b] Erdős, P., Remarks on some problems in number theory. Math. Balkanica
  (1974), 197-202.
- [PoPo16] Pollack, Paul and Pomerance, Carl, Some problems of Erdős on the
  sum-of-divisors function. Trans. Amer. Math. Soc. Ser. B (2016), 1-26.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/824.lean),
whose file, read on 2026-11-25, marks the problem research solved and links
Yao Xu's Lean proof as its formal proof. The Lean developments of Li and
Zhuang and of Yao Xu are described on their claim pages.

## Current assessment

The construction in
[[../library/arithmetic_functions/pollack_2016_problems_erdos_sum_divisors_function/_index|Pollack–Pomerance,
Section 6]] uses primes $p$ with smooth $p+1$, forms squarefree products,
pigeonholes their divisor sums, and cancels common factors. Multiplicativity
permits cancellation because the uncancelled factors are coprime to the
cancelled part, so the resulting pair remains coprime.

The inspected input, for fixed $\theta>1$, supplies at least $y^\theta/(\log
y)^C$ primes $p\le y^\theta$ with $P^+(p+1)\le y$ for all large $y$. Its
resulting exponent is $(2-\epsilon)(1-1/\theta)+o(1)$. The stated
$\theta=3.377$ yields a fixed exponent above $1.4$; reaching $2-o(1)$ by this
route needs arbitrarily large fixed $\theta$, with all threshold dependence
retained. A smooth-$p-1$ theorem is not the needed smooth-$p+1$ input without a
proved adaptation. No unconditional stronger exponent follows from this
comparison.

The [[research/erdos_824/_index|research route for this problem]] links the
[[research/smooth_successor_primes/_index|complete conditional derivation]]
of the signed Type II estimate, prime extraction and Li–Zhuang counting
reduction. Under the manuscript's uniform shift-cancellation estimate (P)
and its named elementary estimates (E), it gives $\mathrm{A}^+$ for every
sufficiently large real input, then $h(x)>x^{2-\varepsilon}$ with squarefree
pairs in the strict range $1\le a<b<x$. The
[[research/smooth_successor_primes/evidence/verify/conditional_chain/_index|conditional-chain examination]]
and the
[[research/smooth_successor_estimates/evidence/verify/elementary_estimates/_index|E examination]]
have distinct **PASS** grades, examined on 2026-10-16 UTC, at their exact
split and conditional scopes. The [graded interface comparison](../../../research/smooth_successor_primes/evidence/verify/conditional_chain/interface_disposition.md)
uses the operative $z\ge1$ sieve and balanced dyads, preserving the two
**refuted-as-stated** wider assertions and all quoted classical premises. The
[[research/erdos_824_uniformity/evidence/verify/endpoint_cancellation/_index|P examination's grade remains VOID with zero accepted independent weight]],
despite a separate ruling resolving its exposure obstacle. The unrefereed
manuscript and stated classical-premise boundaries remain explicit; no
unconditional accepted solution follows.
The full consumed uniformity of (P), including a discrepancy exponent
chosen before the proxy precision, remains without accepted independent
weight. E's accepted local deductions retain their exact quoted classical
premises and unread-original boundaries. They do not establish
$\mathrm{A}^+$ unconditionally, and no accepted solution follows from them.
Yao Xu's pending Lean development, recorded under Status, states its own forms
of the manuscript's shift-cancellation estimate and of the other inputs of this
chain and claims Lean proofs of them; this corpus has not compared those
statements with (P) and (E) or rebuilt the development, so the grades above
are unchanged.

## Known Results

Not yet compiled.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers]]
- [[../library/arithmetic_functions/pollack_2016_problems_erdos_sum_divisors_function/_index|pollack_2016_problems_erdos_sum_divisors_function]]
- [[../library/arithmetic_functions/pollack_2016_problems_erdos_sum_divisors_function/theorem_p24|pollack_2016_problems_erdos_sum_divisors_function / theorem_p24]]
- [[../library/number_theory/erdos_1974_remarks_problems_number_theory/_index|erdos_1974_remarks_problems_number_theory]]

<!-- END problem library links -->
