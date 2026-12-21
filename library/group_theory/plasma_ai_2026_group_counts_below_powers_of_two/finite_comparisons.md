---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two/finite_comparisons
desc: |
  The pointwise comparison through exponent 15, strict below 32768 at
  exponent 15, and the strict cumulative inequalities from 7 to 15.
created: 2026-12-17T08:50:21Z
updated: 2026-12-17T09:06:48Z
---

***

## Statement

Write $g(n)$ for the number of isomorphism classes of finite groups of
order $n$, and $G_m=g(2^m)$. The indices are natural numbers.

1. For each $b$ in $2,4,5,6,7,8,9,11,12,13,14,15$, if $m\le b$ and
   $1\le n\le 2^m$, then $g(n)\le G_m$. Each bound is a separate target.
2. For $1\le n<2^{15}$ one has $g(n)<G_{15}$. A separate target gives
   the same strict upper bound for the number of nonsimple classes of
   order $n$.
3. For each $m=7,8,\ldots,15$ one has
   $\sum_{1\le n<2^m}g(n)<G_m$. Each exponent has its own target.

The sum counts only positive orders and omits the endpoint. It bounds each
individual summand. Equality at the endpoint in item 1 is automatic.

**Source.** The [[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/_index|source card]] identifies the version.
The following names in `Challenge.lean` and `Solution.lean` correspond in
order to the statements above. All are in namespace `Erdos1160`.

- `Erdos1160.erdos_1160_of_le_two`
- `Erdos1160.erdos_1160_of_le_four`
- `Erdos1160.erdos_1160_of_le_five`
- `Erdos1160.erdos_1160_of_le_six`
- `Erdos1160.erdos_1160_of_le_seven`
- `Erdos1160.erdos_1160_of_le_eight`
- `Erdos1160.erdos_1160_of_le_nine`
- `Erdos1160.erdos_1160_of_le_eleven`
- `Erdos1160.erdos_1160_of_le_twelve`
- `Erdos1160.erdos_1160_of_le_thirteen`
- `Erdos1160.erdos_1160_of_le_fourteen`
- `Erdos1160.erdos_1160_of_le_fifteen`
- `Erdos1160.erdos_1160_fifteen_strict`
- `Erdos1160.erdos_1160_nonsimple_fifteen`
- `Erdos1160.cumulative_seven`
- `Erdos1160.cumulative_eight`
- `Erdos1160.cumulative_nine_lt`
- `Erdos1160.cumulative_ten_lt`
- `Erdos1160.cumulative_eleven_lt`
- `Erdos1160.cumulative_twelve_lt`
- `Erdos1160.cumulative_thirteen_lt`
- `Erdos1160.cumulative_fourteen_lt`
- `Erdos1160.cumulative_fifteen_lt`

**Read status.** Claims checked. The statements and their definitions were
read against the source. The graded
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/_index|statement review]]
compares the targets with the Statement above. No replay of the proof
terms is recorded here.

**Bears on.**

- [[../wiki/problems/group_theory/E1160/_index|Problem 1160]]: the first sixteen exponents and nine instances of the stronger cumulative inequality.
