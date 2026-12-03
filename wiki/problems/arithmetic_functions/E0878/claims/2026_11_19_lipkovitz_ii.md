---
name: problems/arithmetic_functions/E0878/claims/2026_11_19_lipkovitz_ii
title: Lipkovitz's Lean asymptotic equivalent for the equality count
desc: |
  Does not improve the best known bound ($E(x)\gg x/\log x$, from the primes).
  Rivka Lipkovitz's Lean 4 development, registered in the Palomar registry,
  claims that the number $E(x)$ of $n<x$ with $f(n)=F(n)$ is asymptotic to a
  sum over cofactors of logarithmic integrals. That sum does not determine the
  order of growth, so it is not counted as the asymptotic formula the fourth
  question asks for.
authors:
- Rivka Lipkovitz
status: rejected
claim: proved
scope: partial
published: 2026-11-19
submitted: 2026-11-19
links:
- url: https://github.com/rivkalipko/erdos-878-cofactor-asymptotic/tree/38d5164065e85d6ef02d1c39253389da1ca64fff
  kind: formalization
  date: 2026-11-19
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-19-000035&version=1
  kind: record
  date: 2026-11-19
created: 2026-11-25T08:25:05Z
updated: 2026-11-25T12:04:16Z
---

***

**Claim.** The fourth question of
[[problems/arithmetic_functions/E0878/_index|Problem 878]] asks for an
asymptotic formula for the number $E(x)$ of $n<x$ with $f(n)=F(n)$. The theorem
`Erdos878.erdos_878.parts.iv` of Rivka Lipkovitz's repository
`rivkalipko/erdos-878-cofactor-asymptotic` (the `formalization` link) states
that, as $x\to\infty$ through the natural numbers,

$$
E(x)\sim\sum_{\substack{1\le m<x/Y\\ \omega(m)\le K}}\int_{I_m(x)}\frac{du}{\log u},
$$

where $E(x)$ counts the $n$ with $1\le n<x$, $f$ and $F$ are as in the
formal-conjectures statement, which is the problem page's Formulation,
$Y=\exp((\log x)^{2/3})$ and $K=\lfloor(\log x)^{1/20}\rfloor$. The set $I_m(x)$
consists of the real $u$ with $\max(Y,P^+(m))<u<x/m$, where $P^+(m)$ is the
largest prime factor of $m$ and $P^+(1)=0$, that pass a finite test: every
product of powers of the primes of $m$ and of $u$, with exponents at most
$\lfloor\log_2x\rfloor$ and value in $[2,mu]$, is at most the sum of the largest
powers not above $mu$ of the bases it uses. At a prime $u=p$ the test is the
criterion for $f(mp)=F(mp)$. The README outlines the proof. The integers that
are smooth, divisible by a large square or with too many prime factors number
$o(x/\log x)$; every other $n$ is $mp$ with $p$ its largest prime, which divides
it once; polynomial roots cut each $I_m(x)$ into finitely many intervals, few
enough to sum the errors of a quantitative prime number theorem, from the
PrimeNumberTheoremAnd project, over all intervals and cofactors; and the primes
alone give $E(x)\gg x/\log x$, which turns the additive error into an asymptotic
equivalent. The README and the repository's formalization metadata
(`formalization.yaml`, the file the registry entry names) say that Rivka
Lipkovitz selected the target, directed the investigation and maintains the
formalization, and that OpenAI Codex, with GPT-6 family models, developed the
mathematical argument and wrote and checked the Lean proof. That file adds
that the formula and the argument came from a private AI-assisted session and
that their priority relative to unpublished work is unknown.

**Submission note.** The Palomar registry's description of entry
PALOMAR-2026-11-19-000035, version 1, registered on 19 November 2026 by its
maintainer Rivka Lipkovitz:

> The equality count for the functions f and F of Erdős Problem 878 is
> asymptotic to an explicit sum of logarithmic integrals indexed by the cofactor
> of the largest prime. Finite polynomial tests determine the sets of
> integration. The argument controls the discarded integers and sums a
> quantitative prime number theorem over the resulting intervals.

**Covers.** No part is counted as settled. The claim states an asymptotic
equivalent for the count in the fourth question (the part `equality_count`), but
its main term is a sum, over the $x^{1-o(1)}$ cofactors $m<x/Y$ with at most $K$
prime factors, of integrals over sets that the equality criterion itself
defines, with the largest prime replaced by a real variable. Such a sum does
not show the order of growth of $E(x)$, which the development claims to bound
below by $x/\log x$ only. This page therefore does not count it as the
asymptotic formula the question asks for. The other questions are not covered.

**Depends on.** Nothing in this wiki; the development imports Mathlib and the
PrimeNumberTheoremAnd project, whose quantitative prime number theorem it uses.

**Standing.** Rejected: the claim does not improve the best known bound. It is
not counted as the asymptotic formula the fourth question asks for, because
its main term is a sum over about $x^{1-o(1)}$ cofactors of integrals over
sets that the equality condition itself defines, and so does not determine the
order of growth of $E(x)$; the lower bound it does give, $x/\log x$, is the
one the primes already give. The rejection concerns what the claim answers,
not its mathematics: the development was not built here, and nothing on this
page says it is wrong. The registry's record reports Lean v4.35.0, which the
repository's `lean-toolchain` also pins, with Mathlib at its v4.35.0 tag; the
permitted axioms `propext`, `Quot.sound` and `Classical.choice`; acceptance of
the proof against a 119-line challenge file by the kernel checkers nanoda and
con-ron; high trust; and an automated review by a language model
(`codex:gpt-6-sol`) with a neutral outcome and no warnings. These are the
registry's reports. The linked commit, the repository's first, contains no
`sorry` except the challenge file's placeholder, no `axiom` declaration and no
`native_decide`. Read on 2026-11-25, the repository had two later commits, of
the same day, which change only the README. This corpus has not built the
development, replayed its proof or audited its statement, so no `formalized`
evidence is listed. The formal-conjectures statement file, read on 2026-11-25,
marks the fourth question research open. No paper or outside review is known,
and searches of arXiv and Hexagon on 2026-11-25 found none.
