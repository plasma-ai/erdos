---
name: diophantine_problems/an_2026_powerful_sums_erdos_problem_939
desc: |
  Xiru An claims an existence classification for Problem 939 and a lower
  bound for the number of distinct sums in prescribed residue classes.
license: unstated
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/an_2026_powerful_sums_erdos_problem_939

[[diophantine_problems/_index|..]]

[[diophantine_problems/an_2026_powerful_sums_erdos_problem_939/theorem_1|theorem_1]]: An claims that for $r\ge4$ a jointly coprime set of $r-2$ positive
$r$-full summands with $r$-full sum exists exactly for $r\ge5$.

[[diophantine_problems/an_2026_powerful_sums_erdos_problem_939/theorem_2|theorem_2]]: An claims a lower bound in every unit $r^2$-power class for the number
of $r$-full sums of $k\ge\lceil r/2\rceil+1$ distinct summands.

***

Xiru An, *Powerful sums in Erdős problem 939. Existence, finite exclusion and
a quantitative construction*,
[preprint](https://github.com/dawncx0825/jsp-000780-erdos-939-paper/blob/eef414229d7b18d6bebe1fe521825c262bcf2c0d/Erdos-939.pdf),
15 December 2026, linked in
[submission 5833](https://github.com/TheJustinSunPrize/awards/pull/5833)
that day. The paper credits Codex with help on the argument, checks and
writing. Neither the paper nor the repository root gave license terms
when read on 20 December 2026. No file of this source is held.

[[diophantine_problems/an_2026_powerful_sums_erdos_problem_939/theorem_1|Theorem 1]]
combines a height estimate of OpenAI and a new finite calculation with
Cambie's example and
[[diophantine_problems/an_2026_powerful_sums_erdos_problem_939/theorem_2|Theorem 2]],
a quantitative form of the binomial construction shared by Liam Price.
The
[[diophantine_problems/an_2026_weighted_exclusion_primitive_fourth_full_sums/_index|Lean development and its companion]]
use a different finite argument.

**Read status.** Claims checked in the three-page paper. The proofs were
read, without verifying the height bound, computations or counting argument.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  asks about $r-2$ summands. Finiteness for $r=5$ remains undecided.
