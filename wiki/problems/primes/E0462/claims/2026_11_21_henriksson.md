---
name: problems/primes/E0462/claims/2026_11_21_henriksson
title: "Henriksson's explicit composite bound at coefficient 384"
desc: |
  Adam Henriksson claims a lower bound of $14/9$ from composites alone
  for every real $x\ge9.6\cdot10^{37}$. His Lean development supplies the
  Riemann hypothesis used in the paper.
authors:
- Adam Henriksson
status: claimed
claim: proved
scope: full
published: 2026-11-21
submitted: 2026-11-21
claim_id: 01M7ZDVNV0X4977REY363J1VW8
links:
- url: https://doi.org/10.5281/zenodo.24412768
  kind: preprint
  date: 2026-11-21
- url: https://doi.org/10.5281/zenodo.24414763
  kind: preprint
  date: 2026-11-21
- url: https://doi.org/10.5281/zenodo.24422158
  kind: preprint
  date: 2026-11-21
- url: https://doi.org/10.5281/zenodo.24414348
  kind: code
  date: 2026-11-21
- url: https://doi.org/10.5281/zenodo.24416597
  kind: code
  date: 2026-11-21
- url: https://erdosproblems.ai/problems/462#claim-01M7ZDVNV0X4977REY363J1VW8
  kind: discussion
  date: 2026-11-21
- url: https://github.com/ad-he-nx/erdos-462-lean/tree/ea91e9b861a35eedd2de49364dc6a8976fee3e19
  kind: formalization
  date: 2026-12-04
- url: https://doi.org/10.5281/zenodo.24845093
  kind: code
  date: 2026-12-04
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-04-000094&version=1
  kind: record
  date: 2026-12-04
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-12-04-000094-v1.json
  kind: record
  date: 2026-12-04
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** Adam Henriksson claims that for every real
$x\ge9.6\cdot10^{37}$ the composite terms alone contribute at least
$14/9$ in $(x,x+384\sqrt x(\log x)^2)$. The paper assumes the Riemann
hypothesis. The registered Lean proof supplies it. This gives the
whole Statement of [[problems/primes/E0462/_index|Problem 462]] since
adding primes and endpoints cannot decrease the sum.

**Submission note.** Posted to erdosproblems.ai by Adam Henriksson
on 21 November 2026 as a partial claim, listing GPT-6.2 Astra (OpenAI).
The title, scope, summary and body follow in order.

> A solution to the composite form of Erdős problem 462 under the Riemann
> hypothesis
>
> Assuming the classical Riemann hypothesis, the composite integers alone
> contribute at least 14/9 to the weighted sum in Erdős problem 462 for every
> real x ≥ 9.6 × 10³⁷, with interval coefficient C = 384. This also gives the
> requested lower bound for the sum over all integers as printed by Erdős and
> Graham.
>
> Erdős and Graham’s printed interval sum includes primes. Under RH, Cramér’s
> prime-gap bound already gives a lower bound for that reading, since a single
> prime contributes 1. The contribution claimed here comes entirely from
> composites. Terence Tao identified balanced semiprimes as the relevant case in
> the discussion of problem 462.
>
> The deduction from Chirre and Hagen’s published estimate to the explicit count
> and weighted lower bound has been verified in Lean 4. Their theorem supplies
> the implication from classical RH to the analytic estimate. The results have
> not been independently reviewed.
>
> The research, the programs and a draft of the paper were developed with the
> assistance of AI models. The main AI contributions to the proof came from
> GPT-6.2 Astra.
>
> Let $P^-(n)$ denote the least prime factor of $n$. I prove that, assuming
> classical RH, every real $x\ge 9.6\cdot10^{37}$ satisfies
>
> $$
> \sum_{\substack{x<n<x+384\sqrt{x}(\log x)^2\\ n\ \mathrm{composite}}}
> \frac{P^-(n)}{n}\ge\frac{14}{9}.
> $$
>
> Put $N=\sqrt{x}$, $L=\log N$, and $\delta=512L^2/N$. For $t\in I=[3N/2,2N]$,
> count primes in the two intervals $(t,(1+\delta)t]$ and $(x/t,(1+\delta)x/t]$.
> Chirre and Hagen’s Theorem 3 gives an RH mean-square bound for increments of
> the Chebyshev function $\theta$. Applying it at the two scales $2N$ and
> $2N/3$, and accounting for the change of variables $t\mapsto x/t$, leaves a
> set of starts of measure at least $7N/24$ on which both intervals have
> $\theta$-increment at least half their length.
>
> On this set, the product of the two prime counts is at least
> $\delta^2N^2/(16L^2)$. A fixed pair of primes occurs for a set of starts of
> length at most $2\delta N$. Integrating and dividing by this maximum length
> gives at least
> $$
> \frac{7N}{24}\cdot\frac{\delta^2N^2}{16L^2}\cdot\frac{1}{2\delta N}
> =\frac{14}{3}N
> $$
> distinct products. Indeed, their prime factors satisfy $N/2<q<N<p<3N$, so
> unique factorization recovers the ordered pair from $pq$.
>
> Every product satisfies $x<pq\le(1+\delta)^2x<x+384\sqrt{x}(\log x)^2$. Its
> weight is $P^-(pq)/(pq)=1/p\ge1/(3N)$. Summing gives the stated lower bound of
> $14/9$ from composites alone.

Henriksson's abstract in the Palomar registry, PALOMAR-2026-12-04-000094,
version 1, 4 December 2026:

> For every real x ≥ 9.6 × 10³⁷, the open interval from x to x + 384√x(log x)²
> contains at least (14/3)√x distinct products of two primes, the smaller
> between √x/2 and √x and the larger between √x and 3√x. The sum of their least
> prime factors divided by the respective integers is at least 14/9. Hence the
> same lower bound holds over all composites in the closed interval. The formal
> proof derives the required local mean-square estimate and applies Alpöge’s
> formalized theorem on the Riemann hypothesis.

**Depends on.**
[[../library/primes/henriksson_2026_solution_composite_form_erdos_problem_462/theorem_1_1|Theorem 1.1]]
of the preprint and
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|Alpöge's Riemann hypothesis theorem]].
The registered proof gives
[[../library/primes/henriksson_2026_balanced_semiprimes_short_intervals_erdos_problem_462/composite_sum_384|composite_sum_384]].
The paper's
[[../library/primes/henriksson_2026_solution_composite_form_erdos_problem_462/theorem_1_2|Theorem 1.2]]
also claims a positive lower bound for every fixed $C>0$ under the
Riemann hypothesis. These statements were checked against their sources.

**Dating.** Zenodo posted the first draft on 21 November 2026 at 06:27 UTC.
Version 3, with the constants above, appeared at 15:59 UTC that day.
The erdosproblems.ai posting followed at 16:08 UTC. Palomar registered
the proof on 4 December at 23:53 UTC.

**Standing.** Claimed. The erdosproblems.ai record lists the submission
as unreviewed. Palomar records checks by nanoda and con-ron and a neutral
automated review on 4 December 2026. No build or replay was made here.
