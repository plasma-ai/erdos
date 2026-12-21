---
name: number_theory/liu_2026_number_theory_notes/erdos_943
title: "JSP-000784, Corollary 2: a pointwise bound for powerful sums"
desc: |
  Liu claims $O_\varepsilon(N^\varepsilon)$ ordered representations of
  $N$ by two positive powerful summands for every $\varepsilon>0$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu, *A pointwise bound for sums of two powerful numbers*,
[JSP-000784, version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/0e04ff68b4b7857485c1eb0e4cf837f4778b5969/JSP-000784.md),
Corollary 2 in
[[number_theory/liu_2026_number_theory_notes/_index|Liu's notes]].
The [prize submission](https://github.com/TheJustinSunPrize/awards/pull/5774)
opened on 12 December 2026 UTC. The note prints 13 December and gives
no license.

Let $R(N)$ count ordered pairs of positive powerful integers with sum
$N$. For every $\varepsilon>0$ Liu claims a constant $C_\varepsilon$
with $R(N)\le C_\varepsilon N^\varepsilon$ for every positive integer
$N$. The summands need not be coprime. This is the upper bound asked for
in [[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

## Proof pointer

Section 2 sets $a=sx^2$ and $b=ty^2$ with $s,t$ squarefree. Outside the
exceptions in
[[number_theory/liu_2026_number_theory_notes/erdos_943_theorem_1|Theorem 1]],
the number of choices of $(s,t)$ is bounded by
$4^{\omega(N)}N^\delta(1+\delta\log N)$, where $\omega$ counts distinct
prime factors. For fixed $s,t$, the element $sx+y\sqrt{-st}$ has norm
$sN$ in $\mathbb Q(\sqrt{-st})$. Counting ideals and units gives at most
$6\tau(sN)$ possibilities, where $\tau$ counts divisors. Liu takes
$\delta=\varepsilon/2$ and applies the divisor bound.

## Lean statement

Liu's
[JSP784.lean](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/35d055a1034b2b5ede397f0439c3d73014717ecc/JSP784.lean#L78-L79)
of 12 December UTC credits OpenAI Codex with assistance and carries an
Apache-2.0 header. In `Erdos943.erdos_943` the count includes zero and
is bounded eventually by $N^{o(N)}$ for some real function $o(N)\to0$.
The two possible extra pairs change the count by at most two.
The Lean proof uses `subpower`, `total_count` and `tau_bound`. Its
exceptional count in `JSP784/Savings.lean` uses OpenAI's unrefereed
`jointRadicalBound` for each fixed common divisor.

**Read status.** Claims checked. The corollary and Section 2, the Lean
statements and definitions in `JSP784.lean`, `JSP784/Factors.lean` and
`JSP784/Total.lean` and the call to `jointRadicalBound` were read on
2026-12-20. Neither proof was verified here.
