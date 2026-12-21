---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis
title: "riemannHypothesis: the Riemann hypothesis"
desc: |
  Every zero of the Riemann zeta function other than the trivial zeros
  -2, -4, -6, ... has real part 1/2: Mathlib's RiemannHypothesis, proved.
created: 2026-11-25T05:15:46Z
updated: 2026-12-04T01:55:10Z
---

***

**Source.** `theorem riemannHypothesis` in `src/Main.lean` of the
development on the
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]],
with the same name and type at both of the card's commits.

**Read status.** Claims checked: the statement was read against Mathlib's
definition of `RiemannHypothesis`; the proof was not read, and nothing was
built here.

## Statement

For every complex $s$ with $\zeta(s)=0$ that is not one of
$-2,-4,-6,\ldots$, $\operatorname{Re}s=1/2$.

The theorem's type is Mathlib's `RiemannHypothesis`. The declaration, quoted
from `src/Main.lean` without its proof, and Mathlib's definition, quoted from
`Mathlib/NumberTheory/LSeries/RiemannZeta.lean` (Apache License 2.0) and the
same at the Mathlib revisions both of the card's commits pin, read:

```lean
theorem riemannHypothesis : RiemannHypothesis

def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

The hypothesis $s\ne1$ in Mathlib's definition only excludes the pole, where
Mathlib gives `riemannZeta` a finite value.

## Standing

Accepted on the public verification records named on the source card,
without a rebuild or kernel replay here. The joint statement of the Lean FRO
and the Mathlib Initiative certifies this theorem's statement and proof.

## Bears on

- [[../wiki/problems/additive_bases/E0030/_index|Problem 30]]: the note
  results/0030 of Manan Gupta's erdos-notes collection states
  $h(N)>\sqrt N-\frac2\pi(N+1)^{1/4}\log(N+1)$ for every $N\ge3$, from Bose's
  construction and Dudek's form of Cramér's bound under the Riemann hypothesis,
  and so states it without hypothesis; its proof was not checked here. The
  route, and the form with $\epsilon$ in place of the logarithm, are older, as
  O'Bryant's survey and his 2022 paper record.
- [[../wiki/problems/primes/E0233/_index|Problem 233]]: Cramér's and
  Selberg's bounds for the squared prime gaps, proved under the Riemann
  hypothesis, hold unconditionally.
- [[../wiki/problems/arithmetic_functions/E0420/_index|Problem 420]]: the
  note results/0420 of the same collection states, from Cully-Hugill and
  Dudek's form of Selberg's mean-value estimate under the Riemann
  hypothesis, and so without hypothesis, that $F(g(n)(\log n)^2,n)\to\infty$
  outside a set of density zero for every $g\to\infty$; its proof was not
  checked here. Erdős, Graham, Ivić and Pomerance's proof of their Theorem
  6 uses the same input and the same count of primes for another statement.
- [[../wiki/problems/primes/E0428/_index|Problem 428]]: the note
  results/0428 of the same collection states $\liminf A(x)/\pi(x)\le1/2$,
  from Büthe's form of Schoenfeld's bound under the Riemann hypothesis and
  Sawin's and Fan's forum argument, and so states it without hypothesis; its
  proof was not checked here.
- [[../wiki/problems/primes/E0462/_index|Problem 462]]: Cramér's bound
  $p_{n+1}-p_n\ll\sqrt{p_n}\log p_n$, proved under the Riemann hypothesis,
  holds unconditionally and puts a prime in every window of the
  erdosproblems.com wording for large $x$, a summand equal to one, a pending
  full claim. Mori, lixiang90, Henriksson and Martins each claim a positive
  lower bound from composites alone under the Riemann hypothesis.
- [[../wiki/problems/factorials_binomials/E0683/_index|Problem 683]]:
  Carneiro, Milinovich and Soundararajan's Theorem 5, a prime in every
  interval $[x,x+\frac{22}{25}\sqrt x\log x]$ with $x\ge4$, proved under the
  Riemann hypothesis, holds unconditionally; through it Plasma AI's native
  claim L297, at tier 1, proves the inequality for every $c$ when
  $1+\frac{22}{25}\sqrt n\log n\le k\le n/2$.
- [[../wiki/problems/factorials_binomials/E0685/_index|Problem 685]]: Younis's
  Theorem 1.3, claimed under the Riemann hypothesis, is claimed without
  hypothesis, and with it Jake Weatherhead's preprint states the asymptotic for
  $\sqrt n<k<n^{17/30}$, a pending partial claim; neither argument was checked
  here. Schoenfeld's explicit form of von Koch's bound, which he proved under
  the Riemann hypothesis as Corollary 1 of his 1976 paper (p. 339), holds
  unconditionally; through it, after Tao's and shoonya's reduction, Plasma AI's
  native claim L298, at tier 1, proves the narrower range
  $n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$, which adds no range to the outside
  claims, shoonya's among them. The deduction under the Riemann hypothesis is
  Younis's, after Hildebrand's: §7.2 of his unrefereed preprint carries out
  Hildebrand's count under the hypothesis, an argument not checked here, and
  L298's written proof, with Schoenfeld's explicit bound and explicit constants,
  is Plasma AI's.
- [[../wiki/problems/primes/E0852/_index|Problem 852]]: the note results/0852 of
  the same collection states
  $h(x)\le4\sqrt2\,x^{1/4}(\log x)^{3/4}+12\log x+140$ for $x\ge50$, from
  Theorem 1.1 of Dudek, Grenié and Molteni under the Riemann hypothesis and a
  template it credits to two posts in the problem's thread. The Riemann
  hypothesis is a theorem, so the bound holds without hypothesis if the note's
  proof is right; the note itself makes no claim about dropping the hypothesis,
  and its proof was not checked here.
- [[../wiki/problems/primes/E0855/_index|Problem 855]]: the range of
  Chahal et al.'s Corollary 1.2, proved under the Riemann hypothesis, holds
  unconditionally. Axler's preprint claims the range of its Theorem 1.5
  under that hypothesis, and so claims it without hypothesis; its proof was
  not checked here.
- [[../wiki/problems/integer_sequences/E0879/_index|Problem 879]]: the note
  results/0879 of the same collection states $G(n)\ge H(n)-6n^{5/4}\log n$
  for all large $n$, from Büthe's form of Schoenfeld's bound under the
  Riemann hypothesis, and so states it without hypothesis; its proof was
  not checked here.
- [[../wiki/problems/primes/E0950/_index|Problem 950]]: Schoenfeld's
  explicit form of von Koch's bound, which he proved under the Riemann
  hypothesis as Corollary 1 of his 1976 paper (p. 339), holds
  unconditionally; through it Plasma AI's native claim L296, at tier 1, gives
  $\liminf f(n)\ge1/2$.
- [[../wiki/problems/diophantine_problems/E0969/_index|Problem 969]]: Liu's
  bound $E(x)\ll x^{11/35+\varepsilon}$ holds unconditionally.
- [[../wiki/problems/primes/E1184/_index|Problem 1184]]: Younis's Theorem 1.3,
  claimed under the Riemann hypothesis, is claimed without hypothesis, and with
  it the asserted asymptotic would follow for every $\alpha<2$, an observation
  of the problem page for which no claim of
  priority is made. Schoenfeld's explicit
  form of von Koch's bound holds unconditionally; through it Plasma AI's native
  claim L298, at tier 1, proves the asymptotic for every fixed $\alpha$ in
  $(1,3/2)$, which adds no range to Younis's theorems. The deduction under the
  Riemann hypothesis is Younis's, after Hildebrand's: §7.2 of his unrefereed
  preprint carries out Hildebrand's count under the hypothesis, an argument not
  checked here, and L298's written proof, with Schoenfeld's explicit bound and
  explicit constants, is Plasma AI's.

The rows for Problems 683, 685, 950 and 1184 name native claims of this
corpus. For each, a search of 2026-11-25 for earlier statements covered the
corpus's own library and the problems' sources, the cached erdosproblems.com
pages and threads, arXiv, the formal-conjectures files, the community database
and public repositories of AI-assisted work; it did not cover MathSciNet,
zbMATH, books or the survey literature outside the library. On Problem 685
it found the outside claims these rows name, which came first; on Problem
1184 it found no earlier statement of the asymptotic; on Problem 683 it found
no statement of L297's range, and on Problem 950 no explicit constant below
$\liminf f(n)$. The cards of L296, L297 and L298 record what each search
found. No claim of priority is made for L296, L297 or L298.
