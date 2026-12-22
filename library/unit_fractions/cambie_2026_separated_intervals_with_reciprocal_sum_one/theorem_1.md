---
name: unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/theorem_1
title: Theorem 1 on separated intervals with reciprocal sum one
desc: |
  Every sufficiently large $k$ admits exactly $k$ separated blocks
  with reciprocal sum one, each a pair or one of a fixed finite set
  of intervals of size three or four.
created: 2026-12-22T04:23:11Z
updated: 2026-12-22T04:23:11Z
---

***

**Source.** Cambie, Land and Tang,
[[unit_fractions/cambie_2026_separated_intervals_with_reciprocal_sum_one/_index|Separated intervals with reciprocal sum one]],
release `v2.0-clt-certificate`, Theorem 1 and the definition on
p. 1 (TeX lines 37–49). The proof runs through p. 4 (lines 51–289).

**Statement.** There are an integer $k_0$ and a finite set $S$ of
integer intervals such that for each integer $k\ge k_0$ there are
$k$ intervals $I_i=[a_i,b_i]\cap\mathbb Z$ with $a_1\ge2$,
$a_{i+1}\ge b_i+2$ for $1\le i<k$ and

$$
\sum_{i=1}^k\sum_{n=a_i}^{b_i}\frac1n=1.
$$

Each $b_i-a_i+1$ is two, three or four. Every $I_i$ of size three
or four belongs to $S$.

## Proof

For $D_n=\operatorname{lcm}(1,\ldots,n)$, the group
$G_n=D_n^{-1}\mathbb Z/\mathbb Z$ grows only at prime powers
$q=p^\alpha$. Each new quotient has order $p$. In §2 (pp. 1–2),
Lemma 1 constructs many pairs $\{qm,qm\pm1\}$ with distinct
$1\le m<q$ coprime to $p$. Their weights modulo $G_{q-1}$ are $m^{-1}/q$,
taking the inverse modulo $q$. Lemma 2 uses a character sum to show
that any $s(q)=\lceil q^{3/4}\rceil$ of the inverses have subset sums covering
all residues modulo $q$. Projection then covers the quotient.

Section 3 (pp. 2–3) starts at a large power of two $B$. One small
interval and two chains of pairs, each pair optionally extended by
one integer, allow every residue in a fixed translate $\beta+G_B$
at a fixed count. Adding up to $2s(B)$ more pairs preserves this
coverage at each new count. These initial choices include every
possible interval of size greater than two.

Section 4 (pp. 3–4) matches $3s(q)$ distinct centers to each stage
$q>B$ through any finite cutoff. The centers are multiples of eight
and the pairs lie within distance one of them. Each stage has at
least $9s(q)$ candidates after exclusions. Each center occurs at most
three times before copying stages, enough for Hall's condition even
for a partial selection of the copies.

Of the pairs assigned to $q$, reserve $s=s(q)$ for the quotient.
If the old range of counts is $[u,v]$ with $v-u\ge s$, the new range
is $[u+s,v+2s]$. For a target $k$ in it choose $\max(0,k-v)$ of the
other $2s$ pairs first. Any subsequent quotient correction uses at
most $s$ pairs, so the remaining count lies in $[u,v]$ as required
by (3). Each width grows by $s$ and the next prime power is at most
$2q$. The ranges thus overlap and cover every sufficiently large
count even after $\beta$ enters the group. The initial weight is
below $39/20$ and the later total below $1/20$. Choosing residue
zero gives a positive integer below two.

**Depends on.** For the prime count at lines 79–81 the review uses
[[factorials_binomials/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_6_9|Dusart's Theorem 6.9 (6.5)]]
at $q/64$ and $q/16$ independently of the manuscript's reference
to Hardy and Wright. The allocation at lines 247–255 uses
[[set_systems/hall_1935_representatives_subsets/theorem_1|Hall's Theorem 1]]
for a finite indexed family allowing repeated sets.

**Read status.** Proof verified for the entire written Theorem 1 in
the [[../wiki/problems/unit_fractions/E0289/claims/evidence/verify/whole_claim/report|report]]
and [[../wiki/problems/unit_fractions/E0289/claims/evidence/verify/whole_claim/grade|grade]].
The external statements and applications were checked. Their proofs,
the earlier manuscripts and formalizations are outside that scope.

**Bears on.** Each gap contains an unused integer, so these blocks
satisfy all conditions in
[[../wiki/problems/unit_fractions/E0289/_index|Problem 289]].
