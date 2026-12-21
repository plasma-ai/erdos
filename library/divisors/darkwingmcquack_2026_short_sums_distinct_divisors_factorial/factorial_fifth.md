---
name: divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial/factorial_fifth
title: E18Global.factorial_fifth
desc: |
  The Lean submission claims that the practical height of n! is eventually
  bounded by a constant times the fifth power of log n.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial/_index|DarkWingMcQuack]],
[submission 1331, Lean file](https://github.com/lefttosolve2/open-math-agents/pull/1331/files),
`proofs/Erdos18.erdos_18c.lean`, `E18Global.factorial_fifth` following
`local_exact`.

**Statement.** The source claims a real constant $C\ge0$ such that
for all sufficiently large natural numbers $n$,

$$
h(n!)\le C(\log n)^5.
$$

Here $h$ is `Erdos18.practicalH` imported from formal-conjectures.

**Proof pointer.** The proof uses branching levels in binary trees to
cover bit positions by shifts. For targets below $2^u$, `local_exact`
uses distinct divisors of $2^u\operatorname{lcm}(1,\ldots,128u)$.
The deduction via `fifth_power_of_local` transfers this to factorials.
The file ends by applying `factorial_polylog` to the imported target.

**Read status.** Claims checked on 2026-12-20 in the patch. The final
declarations and selected steps were read. The proof was not verified
or replayed here.
