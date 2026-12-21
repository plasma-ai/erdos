---
name: group_theory/plasma_ai_2026_group_counts_below_powers_of_two/growth
desc: |
  Doubling an order never decreases its count. The dyadic counts increase
  strictly from order two and satisfy an explicit cubic lower bound.
created: 2026-12-17T08:50:21Z
updated: 2026-12-17T09:06:48Z
---

***

## Statement

For natural numbers $n$ let $g(n)$ count isomorphism classes of groups
of order $n$, with $g(0)=0$. Write $G_m=g(2^m)$.

1. $g(n)\le g(2n)$ for every $n$, strictly if $n$ is positive and even.
2. $G_r<G_s$ for natural numbers $r<s$ with $s\ge2$.
3. For every natural number $m\ge7$,
   $2^{(2m^3-12m^2+6m-54)/27}\le G_m$, with a real exponent.

The third statement uses Higman's construction with the parameters of Li
and Qiao, Proposition 14.5. The second excludes the tie $G_0=G_1=1$.

**Source.** The [[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/_index|source card]] identifies the version.
The following names in `Challenge.lean` and `Solution.lean` correspond in
order to the statements above. All are in namespace `Erdos1160`.

- `Erdos1160.erdos_1160_two_mul`
- `Erdos1160.erdos_1160_two_pow_lt`
- `Erdos1160.erdos_1160_higman`

**Read status.** Claims checked. The statements and their definitions were
read against the source. The graded
[[group_theory/plasma_ai_2026_group_counts_below_powers_of_two/evidence/verify/statement_fidelity/_index|statement review]]
compares the targets with the Statement above. No replay of the proof
terms is recorded here.

**Bears on.**

- [[../wiki/problems/group_theory/E1160/_index|Problem 1160]]: comparison along a fixed odd part and a lower bound at the endpoint.
