---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two/large_exponents
desc: |
  A restricted cumulative comparison from 35740 and three implications
  using two facts about nonabelian finite simple groups.
created: 2026-12-17T08:50:21Z
updated: 2026-12-17T09:06:48Z
---

***

## Statement

Let $g(n)$ count isomorphism classes of groups of order $n$, $g_s(n)$
those that are solvable, and $G_m=g(2^m)$. Take natural numbers $m,n$.
For $n>0$ put $a=v_2(n)$ and $q=n/2^a$. Say $n$ meets the odd-part
bound at $m$ if $7q\le m\lfloor\log_2 m\rfloor$, for $m\ge35740$.

1. If $m\ge35740$ and $1\le n<2^m$ meets the odd-part bound, then
   $g(n)<G_m$.
2. For $m\ge35740$, sum over $1\le n<2^m$, using $g(n)$ at orders
   meeting that bound and $g_s(n)$ at all other orders. The sum is
   strictly below $G_m$.

The next three implications assume two facts about nonabelian finite
simple groups. Each has a generating set of size at most two and there
are at most fifteen isomorphism classes at any given order. The first
condition is `Group.rank H ≤ 2`. The second counts the classes satisfying
both `IsSimpleGroup` and the negation of `IsMulCommutative`.

3. For $m\ge16$ and $1\le n\le2^m$, assume these facts only at orders
   dividing $n$. If $4a+12\le3m$, and also $4a+16\le3m$ when $m<27$,
   then $g(n)\le G_m$.
4. Assume both facts at every order. For $m\ge35740$ and
   $1\le n\le2^m$, one has $g(n)\le G_m$.
5. Under the same global assumptions, for every $m\ge35740$,
   $\sum_{1\le n<2^m}g(n)<G_m$.

Items 1 and 2 have neither simple-group hypothesis. The classification
of finite simple groups supplies both facts in the written argument.
They remain explicit hypotheses in items 3 to 5.

**Source.** The [[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/_index|source card]] identifies the version.
The following names in `Challenge.lean` and `Solution.lean` correspond in
order to the statements above. All are in namespace `Erdos1160`.

- `Erdos1160.erdos_1160_of_bounded_odd_part`
- `Erdos1160.cumulative_solvable_and_bounded_odd_part`
- `Erdos1160.erdos_1160_of_simple_census`
- `Erdos1160.erdos_1160_tail_of_simple_census`
- `Erdos1160.cumulative_tail_of_simple_census`

**Read status.** Claims checked. The statements and their definitions were
read against the source. The graded
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/_index|statement review]]
compares the targets with the Statement above. No replay of the proof
terms is recorded here.

**Bears on.**

- [[../wiki/problems/group_theory/E1160/_index|Problem 1160]]: the distinction between the restricted sum and the full conditional comparison.
