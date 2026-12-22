---
name: divisors/xu_2026_erdos_1054_lean/limsup_on_every_density_one
title: Erdos1054.Palomar.limsup_on_every_density_one
desc: |
  Xu proves that $f(n)/n$ has infinite limsup on every set of natural
  density one, even when restricted to the odd members of that set.
created: 2026-12-22T03:14:38Z
updated: 2026-12-22T03:14:38Z
---

***

**Source.** [[divisors/xu_2026_erdos_1054_lean/_index|Linmiao Xu]],
`erdos-1054/Challenge.lean`, definitions and Section 1. The proofs are
in `erdos-1054/Solution.lean`, lines 61–148, in `Erdos1054.Palomar`.

**Statement.** For $n\ge1$, let $f(n)$ be the least positive integer
$m$ such that the first $k$ positive divisors of $m$ in increasing order
sum to $n$ for some $k\ge1$. Set $f(n)=0$ if no such $m$ exists.
For every set $S$ of natural density one,

$$
\limsup_{\substack{n\to\infty\\ n\in S}}\frac{f(n)}n=+\infty.
$$

In fact `odd_subtype_limsup` gives the same conclusion along the odd
members of any $S$ omitting only $o(X)$ odd integers up to $X$.
There is no restriction on the even members in this assertion.

**The three questions.** `answer_i` rules out $f(n)=o(n)$ and `answer_ii`
rules it out on every set of natural density one. `answer_iii` asserts
that some set of density one exists and that the **global** limsup is
infinite. Its limit runs over all natural numbers. The three
`official_answer_i`, `official_answer_ii` and `official_answer_iii`
express the same answers as equivalences with false, false and true.
The separate theorem `limsup_on_every_density_one` takes its limit
within each $S$. This stronger statement alone implies all three answers.

**Conventions.** `Nat.find` minimizes $m$. The divisor list in the sum
is padded with zeros, so a prefix longer than the list gives the sum of
the full list. The empty list at $m=0$ contributes only zero. The two
targets `f_undefined_at_2` and `f_undefined_at_5` give $f(2)=f(5)=0$.
They leave open which other inputs, if any, lack a representation.
Every witness to $f(n)>An$ for $A\ge1$ is represented.

**Proof pointer.** In `erdos-1054/Proofs/`, `Unconditional1054.lean`
supplies the three answers using the almost-all binary Goldbach theorem
proved in the development. For each fixed $A\ge1$, the represented
integers with $f(n)>An$ have positive lower density. Removing a set of
density zero leaves arbitrarily large witnesses. `StatementAudit1054.lean`
uses this fact for every threshold on $S$, and `OddTail1054.lean` gives
the odd version. Xu also gives a
[[divisors/xu_2026_erdos_1054_lean/quantitative_odd_sharp_second_moment_logarithmic_endpoint|bound uniform in the threshold]].

**Read status.** Proof verified for all ten Section 1 targets by
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/replay_receipt|kernel replay]]
on 22 December 2026. The
[[divisors/xu_2026_erdos_1054_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
checks the minimum, the density and the set on which each limit is taken.

**Bears on.** [[../wiki/problems/divisors/E1054/_index|Problem 1054]].
Parts (i) and (ii) have negative answers and part (iii) a positive one.
