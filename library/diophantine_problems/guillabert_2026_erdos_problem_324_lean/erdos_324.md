---
name: diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324
title: Erdos324.erdos_324
desc: |
  Guillabert's Lean theorem states the existence of an integer polynomial
  with distinct sums on the pairs $0\le a<b$, with no hypothesis.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

**`Erdos324.erdos_324`** in
[`Solution.lean`](https://github.com/max-otc/crx-erdos-324/blob/a148f3fc5e2266efb9165090f3c212a829d59a43/Solution.lean)
of
[[diophantine_problems/guillabert_2026_erdos_problem_324_lean/_index|Guillabert's development]].
Guillabert states that there is an $f\in\mathbb Z[X]$ such that the map
$(a,b)\mapsto f(a)+f(b)$ is injective on the pairs of natural numbers
with $a<b$, zero included. The theorem takes no hypothesis.

## Proof pointer

The file applies `minimal_four_term_exception` from OpenAI's Vojta
development through `Four.exists_four_off_lines` and
`Four.four_power_bound`. The witness in `of_four_power_bound`
(`FourPowers.lean`) is $(X+1)^n$ for a large odd $n$. A collision would
give a tuple $Y$ with $h(Y)\ge\log 2$ and $nh(Y)\le4ch(Y)+C$ for
constants independent of $n$, excluded by $(n-4c)\log 2>C$.

**Read status.** Claims checked against `Solution.lean` on 2026-12-20.
The choice of polynomial and contradiction were read in `FourPowers.lean`
and the README. The argument and imports have not been verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0324/_index|#324]] asks for
  exactly this injectivity on strict pairs.
