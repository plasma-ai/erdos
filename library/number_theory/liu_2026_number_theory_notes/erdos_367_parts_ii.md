---
name: number_theory/liu_2026_number_theory_notes/erdos_367_parts_ii
title: Erdos367.erdos_367.parts.ii
desc: |
  Peilin Liu's Lean argument for the failure of the quadratic bound uses
  triples with arbitrarily high powers of five dividing the middle term.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Peilin Liu, with assistance from OpenAI Codex,
[`JSP303.lean`, lines 77–103](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/169e1368586f65b0a468dc5e55f40328df5132d7/JSP303.lean#L77-L103),
12 December 2026 UTC, companion to the
[[number_theory/liu_2026_number_theory_notes/_index|notes]]. The file
carries an Apache-2.0 notice, read on 2026-12-20.

The theorem denies that $D_k(n)=\prod_{n\le m<n+k}B_2(m)$ is $O_k(n^2)$
as $n\to\infty$ for every integer $k\ge1$. Here $B_2(m)$ retains all
powers of primes occurring at least twice, with their full multiplicity.
The lemma `not_quadratic` states failure for every $k\ge3$. The theorem
uses $k=3$.

## Proof pointer

In `JSP777/Recurrence.lean`, `sequence` starts at $x=5$ and applies
the step $x\mapsto x(16x^4-20x^2+5)$ of `climb`.
Each step multiplies the two neighbors by squares and adds a factor
of five to $x$. For arbitrarily large $j$ this gives $x$ with
$x-1=a^2$, $x+1=6b^2$ and $5^{2j}\mid x$. At $n=x-1$, `triples`
uses $D_3(n)\ge n\cdot5^{2j}\cdot b^2$, where $b^2=(n+2)/6$.
The extra factors for longer blocks are at least one.

**Read status.** Claims checked on 2026-12-20 against the statement and
the cited steps in `JSP303.lean` and `JSP777/Recurrence.lean`. No proof
was verified or rebuilt here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for the quadratic bound in its second part. The
  [[number_theory/liu_2026_number_theory_notes/erdos_367|written argument]]
  gives a different construction and claims a squared logarithm.
