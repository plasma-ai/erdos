---
name: divisors/takeyama_2026_erdos_problem_872_part_i_disproof_lean_4/l_o_n
title: Erdos872Solution.L_o_n
desc: |
  Takeyama claims that for every positive epsilon the value with Prolonger
  first is less than epsilon times the board parameter for all sufficiently
  large boards.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/takeyama_2026_erdos_problem_872_part_i_disproof_lean_4/_index|Takeyama]],
version 1.0.0, `Erdos872Solution.lean`, Section 6, `L_o_n` (line 3607).

**Statement.** Let $L(n)$ be the minimax length when Prolonger starts
with the empty set, both players choose from $\{2,\ldots,n\}$ and no two
chosen integers may be comparable by divisibility. Takeyama claims that
for every $\varepsilon>0$, eventually $L(n)<\varepsilon n$. The file
deduces the failure of both proposed linear lower bounds of
[[../wiki/problems/divisors/E0872/_index|Problem 872]] at lines 3690–3708.

**Proof pointer.** Sections 2–3 reduce the upper bound to controlling
terminal plays against one Shortener strategy. It prioritizes divisors
whose sets of multiples form a tree, disjoint at each level and nested
between levels. Sections 4–6 use a thirteenth moment estimate for the
part of an integer supported on small primes to bound the uncovered
set. The number of levels is chosen in terms of $\varepsilon$.

**Read status.** Claims checked on 2026-12-20 against the game definitions
(lines 44–83), the main statement and both deductions. Selected proof
steps and the README outline were read. No build or verification was
made here.
