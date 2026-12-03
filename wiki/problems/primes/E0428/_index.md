---
name: problems/primes/E0428
title: Problem 428
desc: |
  Asks whether there is a set $A\subseteq\mathbb{N}$ with
  $\liminf\lvert A\cap[1,x]\rvert/\pi(x)>0$ such that, for infinitely many $n$,
  $n-a$ is prime for every $a\in A$ with $0<a<n$.
tags:
- Number theory
- Primes
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-11-26T00:27:26Z
---

# Problem 428

[[problems/primes/_index|..]]

***

**Statement.** Is there a set $A\subseteq \mathbb{N}$ such that, for infinitely
many $n$, all of $n-a$ are prime for all $a\in A$ with $0<a<n$ and

$$
\liminf\frac{\lvert A\cap [1,x]\rvert}{\pi(x)}>0?
$$

**Status.** Open.

**Source.** [erdosproblems.com/428](https://www.erdosproblems.com/428), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #428,
https://www.erdosproblems.com/428.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/428.lean).

## Current assessment

The displayed `open` label is retained from the cited erdosproblems.com. No
dated current-status search or independent proof review is recorded on this
page.

Erdős and Graham's monograph (printed p. 85) is the source of the exact
question and of a separate conditional variant, both described below. The
historical passage does not resolve the displayed question, and the
conditional proof it reports is not compiled on this page.

The erdosproblems.com discussion holds three posts on the exact question; as
thread posts they have no claim page. On 2 July 2026 Steve Fan posted an
argument that every set $A$ with the problem's property has
$\limsup A(x)/\pi(x)\le2$: the numbers $n-a$ with $a\le x$ are primes in an
interval of length $x$, and the Brun–Titchmarsh inequality bounds their count
by $(2+o(1))x/\log x$. Fan also posted a construction of such a set with
$\limsup A(x)/\pi(x)\ge1$, assuming Dickson's conjecture. On 3 July 2026
Will Sawin observed that the prime number theorem in all intervals
$[n-n^\delta,n]$, $\delta>0$, would give the answer no. Fan combined that
argument with the Guth–Maynard prime number theorem in intervals of length
$x^{\theta}$, $\theta>17/30$, to obtain unconditionally
$\liminf A(x)/\pi(x)\le17/30$ for every such set. The note results/0428 of
Manan Gupta's
[[../library/number_theory/gupta_2026_erdos_problem_notes/_index|erdos-notes collection]],
first public on 23 November 2026, states $\liminf A(x)/\pi(x)\le1/2$ for
every such set. It runs Sawin's and Fan's argument with an upper bound for
the number of primes in a window of length about $\sqrt n(\log n)^3$ below
$n$, which the Riemann hypothesis for $\zeta$, a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), supplies through Büthe's form of
Schoenfeld's bound, and calls the result "a two-line consequence of the
Sawin–Fan forum argument". The collection is AI-assisted and unrefereed, and
the proof was not checked here. The bound settles no instance of the
question, so it has no claim page.

## Known Results

### Historical formulation

[[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|Erdős and Graham's 1980 monograph]],
printed p. 85, asks the positive-$\liminf$ follow-up with the same
simultaneous-primality condition: for infinitely many $n$, every
$n-a$ with $a\in A$ and $0<a<n$ is prime. With
$A(x)=|A\cap[1,x]|$, the density requirement is
$\liminf_{x\to\infty}A(x)/\pi(x)>0$. This is historical provenance for
the exact displayed question, not a theorem answering it.

### Conditional variant

The preceding sentence of the source reports that, assuming the prime
$k$-tuple conjecture, one can obtain a set $A=\{a_1<a_2<\cdots\}$ with
the density display

$$
\limsup_x\frac{A(x)}{\pi(x)}\to1
$$

(the source's notation), and infinitely many $n$ for which every $n-a_i$
with $0<a_i<n$ is prime. This conditional statement uses a nonuniform
density requirement. It is a different variant from the positive-$\liminf$
question; no implication between the two density requirements is asserted
here. Neither the historical question nor this conditional report gives
an unconditional resolution or a new status claim for Problem 428.

The author-recorded [[research/covering_prime_interfaces/prime_pattern_uniformity|prime-pattern comparison]] states the parameter ranges and missing uniformity needed to use the available results here. Its source dependence and unresolved implications remain explicit.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]]
- [[../library/number_theory/gupta_2026_erdos_problem_notes/_index|gupta_2026_erdos_problem_notes]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / riemann_hypothesis]]

<!-- END problem library links -->
