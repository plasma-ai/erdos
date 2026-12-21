# Mathematical subject

Frozen 2026-12-17T08:52:43Z.

## wiki/problems/group_theory/E1160/_index.md

**Statement.** Let $g(n)$ denote the number of groups of order $n$. If $n\leq
2^m$ then $g(n)\leq g(2^m)$.

## wiki/problems/group_theory/E1160/claims/2026_12_17_plasma_ai.md

**Claim.** For natural numbers $m,n$, let $g(n)$ be the number of
isomorphism classes of groups of order $n$. Plasma AI gives a written
proof that $g(n)\le g(2^m)$ whenever $1\le n\le2^m$, strictly for
$m\ge2$ and $n<2^m$ in this range. The proof uses the classification of
finite simple groups and presentation estimates from version 3 of Li
and Qiao's unrefereed preprint.

The separate Lean formalization states 41 targets. The
[[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/growth|growth bounds]],
[[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/finite_comparisons|finite comparisons]],
[[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/restricted_orders|restricted comparisons]] and
[[../library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/large_exponents|large-exponent results]]
give their statements. They include the full weak comparison through
exponent 15 and the strict cumulative comparison for $7\le m\le15$.
Three targets have explicit simple-group hypotheses.

**Covers.** The written proof addresses the whole Statement for positive
orders. At order zero there are no groups. The 41 Lean targets give
partial results and conditional implications. The unrestricted weak
inequality in `Erdos1160.erdos_1160_of_written_proof` lies outside
the 41 and assumes four inputs. Two assume that very inequality for
remaining orders at exponents 16 to 18 and 19 to 32. The others require
counting bounds at exponents 33 to 330 and from 331 onward. Thus even
a successful replay of all 41 targets would leave the full written
argument to be assessed.

## library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/finite_comparisons.md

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

## library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/growth.md

## Statement

For natural numbers $n$ let $g(n)$ count isomorphism classes of groups
of order $n$, with $g(0)=0$. Write $G_m=g(2^m)$.

1. $g(n)\le g(2n)$ for every $n$, strictly if $n$ is positive and even.
2. $G_r<G_s$ for natural numbers $r<s$ with $s\ge2$.
3. For every natural number $m\ge7$,
   $2^{(2m^3-12m^2+6m-54)/27}\le G_m$, with a real exponent.

The third statement uses Higman's construction with the parameters of Li
and Qiao, Proposition 14.5. The second excludes the tie $G_0=G_1=1$.

## library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/restricted_orders.md

## Statement

Let $g(n)$ count isomorphism classes of groups of order $n$ and let
$G_m=g(2^m)$. All numerical parameters are natural numbers. In each item
assume $1\le n\le 2^m$. A restricted count counts only the classes
specified. Write $a=v_2(n)$ and $q=n/2^a$. Write $D$ for the condition

$$
m\le15\quad\text{or}\quad m\ge35740\quad\text{or}\quad
4a+16\le3m\quad\text{or}\quad(m\ge27\text{ and }4a+12\le3m).
$$

The conclusion is $g(n)\le G_m$ in each item except 5 and 8, where
the indicated restricted count is at most $G_m$.

1. Neither 8 nor 12 divides $n$.
2. The number of prime factors of $n$, with multiplicity, is at most five.
3. $n=2^u p$ for a prime $p>2^u$. The prime may be 2 when the
   displayed exponent is zero.
4. None of $12,32,56,80$ divides $n$.
5. Under $D$, count only solvable groups.
6. Under $D$, $n$ has at most two distinct prime divisors.
7. For every $1\le i\le a$, $\gcd(q,2^i-1)=1$, and either $D$ holds
   or both $a+12\le m$ and $6a+22\le5m$ hold.
8. Count only groups with a normal subgroup of odd order and index at
   most 1024.
9. $n=p^u b$, with $p$ an odd prime, $1\le b\le1024$ and $p\nmid b$.
   Every divisor $d$ of $b$ with $d\equiv1\pmod p$ equals 1.
10. $n=p^u b$ for an odd prime $p$ with $1\le b\le1024$ and $b<p$.

In items 9 and 10 the exponent $u$ may be zero. In item 7 the target
quantifies over $a,q,m$ with $q$ odd, so $2^a q$ is positive and has
the stated odd part. In items 5 and 8 the predicate is imposed inside
the count on the left, with no restriction on the right.

## library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/large_exponents.md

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

## library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two/written_proof.md

## Where the formalization stops

Write $G_m=g(2^m)$. For $m\ge16$ the formal reduction first eliminates
orders already covered by the development. `IntervalOrder m n` in
`Erdos1160/WrittenProofInputs.lean` restricts what remains to
$2^{m-1}<n<2^m$ with additional conditions. The theorem
`Erdos1160.erdos_1160_of_written_proof` in `Solution.lean` derives
the weak inequality for all positive orders in range from four inputs.

1. `PointwiseSixteenToEighteen` assumes the weak inequality itself
   for each remaining order at $16\le m\le18$.
2. `PointwiseNineteenToThirtyTwo` assumes the same at $19\le m\le32$.
   The paper uses a chief-factor count and treats 147 exceptions separately.
3. `MiddleBounds` covers remaining orders at $33\le m\le330$. For
   odd part at least five it bounds the solvable and nonsolvable counts
   by $5G_m/8$ and $G_m/2^{19}$ respectively. For odd part three it
   bounds the entire count by $G_m/256$.
4. `OddPartBounds 331` in `Erdos1160/Hypotheses.lean` gives five sums
   over families with odd part greater than one, together at most
   $7G_m/8$ from $m=331$. The paper combines the two contributions
   at odd parts 9 and 15 to get a sharper total of $129G_m/256$.

This implication is outside the 41 targets. The full strict result is
a claim of the written proof. A check of the implication alone would
still leave its four premises to be established.
