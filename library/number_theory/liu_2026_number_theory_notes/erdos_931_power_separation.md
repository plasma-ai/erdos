---
name: number_theory/liu_2026_number_theory_notes/erdos_931_power_separation
title: Liu's power separation theorem
desc: |
  Liu claims that for fixed ordered lengths the start of the second block
  eventually exceeds a fixed power greater than one of the first index.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Theorem.** Peilin Liu,
[Power separation for disjoint blocks with equal prime divisors](https://github.com/peilinliu66-dev/number-theory-notes/blob/91db66fdde17e974c5cecf371941b7efee8b918a/Erdos-931-power-separation.md),
version 1, dated 13 December 2026 and linked in the
[[number_theory/liu_2026_number_theory_notes/erdos_931|finiteness note]]
posted on 12 December UTC. The note and
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
show no license for this work as read on 2026-12-20.

Fix $k\ge\ell\ge3$. Consider nonnegative integers $x,y$ with $x+k\le y$
such that the products of $x+1,\ldots,x+k$ and $y+1,\ldots,y+\ell$ have
the same prime factors. Liu claims there exists $\delta(k,\ell)>0$ with
$y>x^{1+\delta}$ for all but finitely many such pairs. The stated
consequences are finiteness when $y\le C(x+k)$ for any fixed $C>0$ and
a prime strictly between $x$ and $y$ outside finitely many exceptions.
The separation alone leaves
[[../wiki/problems/diophantine_problems/E0931/_index|Problem 931]]
open for faster growth.

**Proof pointer.** Section 1 uses OpenAI's truncated height inequality
and Siegel's theorem to reduce to finitely many curves. It invokes
[Venkat, Section 4.8](https://hexagonmath.org/pdf/2611.00599v1#page=13)
for the two-pole case. The
[[number_theory/liu_2026_number_theory_notes/erdos_931_proposition|polynomial proposition]]
and Section 3 address equal degrees with one pole.

**Read status.** Claims checked. The statement, reduction and conclusion
were read on 2026-12-20. The proof was not verified.
