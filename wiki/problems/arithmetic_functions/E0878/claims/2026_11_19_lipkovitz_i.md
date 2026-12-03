---
name: problems/arithmetic_functions/E0878/claims/2026_11_19_lipkovitz_i
title: Lipkovitz's Lean asymptotic formula for the sum H(x)
desc: |
  Rivka Lipkovitz's Lean 4 development, registered in the Palomar registry,
  claims that $H(x)=\sum_{n<x}f(n)/n$ is asymptotic to $x$ times an explicit sum
  over the primes $p\le(\log x)^2$ of weights depending on $\log x$ modulo
  $\log p$. Its README and metadata say that OpenAI Codex developed the
  argument and the Lean proof.
authors:
- Rivka Lipkovitz
status: claimed
claim: answered
scope: partial
settles: [h_asymptotic]
published: 2026-11-19
submitted: 2026-11-19
links:
- url: https://github.com/rivkalipko/erdos-878-asymptotics/tree/4c47e6de8732037482450e83c71869aad107c1f4
  kind: formalization
  date: 2026-11-19
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-19-000034&version=1
  kind: record
  date: 2026-11-19
created: 2026-11-25T08:25:05Z
updated: 2026-11-25T09:29:52Z
---

***

**Claim.** The fifth question of
[[problems/arithmetic_functions/E0878/_index|Problem 878]] asks for an
asymptotic formula for $H(x)=\sum_{n<x}f(n)/n$. For a prime $p$ write
$r_p(x)=\log x-\lfloor\log x/\log p\rfloor\log p$, the remainder of $\log x$
modulo $\log p$. The theorem `Erdos878.erdos_878.parts.v` of Rivka Lipkovitz's
repository `rivkalipko/erdos-878-asymptotics` (the `formalization` link) states
that, as $x\to\infty$ through the natural numbers,

$$
H(x)\sim x\sum_{p\le(\log x)^2}\frac{e^{-r_p(x)}}{p}\Bigl(r_p(x)+\frac{\log p}{p-1}\Bigr),
$$

where $H(x)=\sum_{1\le n<x}f(n)/n$ with $f$ as in the formal-conjectures
statement, and $p$ runs over the primes up to $\lfloor(\log x)^2\rfloor$. The
README outlines the proof. The summands are grouped by prime divisor and then by
the largest power of that prime; harmonic-sum bounds give the weights above with
total error $o(x)$; a Selberg sieve bound for primes in short intervals, from
the PrimeNumberTheoremAnd project, controls the primes above the cutoff; and the
term $p=2$ keeps the main term above a positive multiple of $x$. Each prime's
weight takes the same value, $\log p/(p(p-1))$, at both ends of the range of
$r_p(x)$, so between consecutive integers the main term changes by a factor
$1+o(1)$ and the restriction to natural $x$ is immaterial (a check made here).
The README and the repository's formalization metadata (`formalization.yaml`,
the file the registry entry names) say that Rivka Lipkovitz selected the
target, directed the investigation and maintains the formalization, and that
OpenAI Codex, with GPT-6 family models, developed the mathematical argument and
wrote and checked the Lean proof. That file adds that the formula and the
argument came from a private AI-assisted session and that their priority
relative to unpublished work is unknown.

**Submission note.** The Palomar registry's description of entry
PALOMAR-2026-11-19-000034, version 1, registered on 19 November 2026 by its
maintainer Rivka Lipkovitz:

> Let f(n) be the sum over prime divisors p of n of the greatest power of p at
> most n. The weighted sum of f(n)/n over 1 ≤ n < x is asymptotic to an explicit
> sum over primes p ≤ (log x)^2. Each prime contributes a term depending on the
> remainder of log x modulo log p. The proof combines a finite harmonic-sum
> estimate with a uniform short-interval prime bound.

**Covers.** The fifth question (the part `h_asymptotic`), with the displayed
formula as its answer. By
[[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_6|Theorem 6]]
of [Er84e], $H(x)/x$ has upper limit infinity, and by
[[../library/arithmetic_functions/erdos_1984_two_unconventional_number_theoretic_functions_related/theorem_8|Theorem 8]],
which Erdős states without proof, a finite lower limit; so no formula
$H(x)\sim xg(x)$ with a monotone $g$ exists, and an asymptotic formula must
oscillate. The main term here is an explicit sum, over the primes up to
$(\log x)^2$, of elementary functions of $x$, which this page counts as the
asymptotic formula the question asks for. The sixth question, whether
$H(x)\ll x\log\log\log\log x$, is not answered: through the formula it becomes a
question of how large the prime sum can be, which the development does not
address. The other questions are not covered.

**Depends on.** Nothing in this wiki; the development imports Mathlib and the
PrimeNumberTheoremAnd project, whose short-interval sieve bound it uses.

**Standing.** Claimed. The registry's record reports Lean v4.35.0, which the
repository's `lean-toolchain` also pins, with Mathlib at its v4.35.0 tag; the
permitted axioms `propext`, `Quot.sound` and `Classical.choice`; acceptance of
the proof against a 71-line challenge file by the kernel checkers nanoda and
con-ron; high trust; and an automated review by a language model
(`codex:gpt-6-sol`) with a neutral outcome and no warnings. These are the
registry's reports. The linked commit, the repository's first, contains no
`sorry` except the challenge file's placeholder, no `axiom` declaration and no
`native_decide`. Read on 2026-11-25, the repository had one later commit, of the
same day, which changes only the README. This corpus has not built the
development, replayed its proof or audited its statement, so no `formalized`
evidence is listed. The formal-conjectures statement file, read on 2026-11-25,
marks the fifth question research open. No paper or outside review is known, and
searches of arXiv and Hexagon on 2026-11-25 found none.
