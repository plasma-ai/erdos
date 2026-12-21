---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/review
title: "Statement fidelity of the Lean targets for Erdős Problem 393"
desc: |
  The reviewer's report of 2026-12-20, a second independent cycle, on whether
  ten Lean targets of Hartley's tree say what the claim page, the problem
  page and four result pages say for Problem 393: verdict
  refutation-failed, every target found faithful at the strength the pages
  give it, and the leading-asymptotic question found answered in full.
created: 2026-12-20T05:17:00Z
updated: 2026-12-20T05:17:00Z
---

# Statement fidelity of the Lean targets for Erdős Problem 393

***

## Subject and independence

I am the independent second-cycle statement reviewer. I started in a fresh context.
I had no part in the problem page, claim, library card or formalization.
I had seen none of their working contexts. My charge was to refute the correspondence.
I examined the following frozen texts on 2026-12-20 UTC. The freeze was 2026-12-20T04:41:32Z.

- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_4/mathematical_subject.md`
- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity/Challenge.lean`

I read both in full, as supplied and unchanged. The first is the frozen extraction.
It contains the problem Statement, Claim, Covers and the four result statements.
The priority paragraph of F is outside the cut. The second is the statement copy.
I compared the Claim and Covers sentences with the ten assigned types.
I checked the full inventory of 18 for omitted matches. The domain for the claim is
$n\ge2$ with distinct positive integer factors. The proposed full scope is the leading asymptotic.
The question is whether the targets have the advertised content, including the stated limits on coverage.

I also read `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_4/assignment.md` in full,
all of `docs/verification.md`, “Tiers” and “Problems and claims” in `docs/anatomy.md`,
and “Statement fidelity and data discipline” and “Statement fidelity and validation”
in `docs/lean_authoring.md`. The other permitted reading was pinned library source
for the meanings of the targets. Premises lists the files and declarations used.
I needed only Mathlib and Lean core. I used the assignment's account of the prior
attack routes. I saw no prior report or grade, private context or excluded material.
I did not follow links, consult the live pages, ledger, preprint, replay record or
other external modules, or conduct outside searches or communications.
I did not run Lean or inspect proof terms.

My derivations are below. The report's filing path is
`library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/review.md`.
My only support file is
`library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_4/util/check.py`.
From the report directory run `python3 -I util/check.py`. It needs only Python's standard
library. All inputs are in the file. The exact output is under Computed reproduction.

## Restatement

### The mathematical statements

For each integer $n\ge2$, minimize the positive difference between the last
and first terms of a strictly increasing positive integer tuple of product $n!$.
Call the answer $f(n)$ and write $g(n)=n-f(n)$. The Statement asks about the
behaviour of $f$. The claim reports unconditional results. Its list describes
the paper. It expressly gives the targets only partial coverage of that list.

- D gives precisely the level sets $\{2,3\}$ for 1 and $\{4,5,6,7\}$ for 2.
  In particular, only the first pair of indices permits two consecutive factors.
  The D page's B and C give all positive $(n,x)$ for the products starting at $x$
  of respectively two and three consecutive integers. Their lists are
  $(2,1),(3,2)$ and $(3,1),(4,2),(5,4),(6,8)$.
- G excludes 3 and 5 throughout the domain. Only 8 can give 4.
- F excludes each fixed interval length eventually for products of at least two
  distinct integers. It gives divergence and a lower bound
  $(1/23-o(1))\log n$.
- H gives $\liminf f(n)/n\ge c_0=0.13067/1.464$ on the I page.
  The claim uses the lower coefficient $0.0892$ up to $o(1)$.
  The strict bound $f(n)>n/100$ starts at $10^{13}$ inclusive.
- I gives $g(n)=O(n^{1-c_1}\log n)$ with $c_1=c_0$, hence $f(n)/n\to1$.
  It also gives $f(n)\ge0.98n$ for every $n\ge10^{100}$.
  Proposition 8.3 takes integer $1\le a\le b$ and any set of integers in $[a,b]$
  of product $n!$. It bounds $b-a$ below by $n-s_2(n)-\log_2 b$.
  The page separately attributes $n-s_2(n)-\lfloor\log_2 b\rfloor-2$ to Lean.
  Here $s_2$ counts binary ones.
- J(a) takes integers $k\ge3$ and $n+1=k!r$, where $r=1$ or $r\ge k+1$.
  It gives $g(n)\ge k$. The gap is unbounded. It is at least
  $(1+o(1))\log n/\log\log n$ infinitely often, specifically along $k!-1$.
  The J page gives lower density at least $1/k!$ for $g(n)\ge k$ for each fixed $k$.
- J(b) bounds $g(n)$ above eventually by $2L+\log_2 L+1$, where $L=\log_2 n$.
  The J page also locates every sufficiently large index's qualifying windows
  at $b<n^2/7$. This concerns at least two distinct integer factors of product
  $n!$ in $[a,b]$ with $b-a\le n-2$.
  Covers attributes to Lean a bound $(2+\delta)L$ for each real $\delta>0$
  beyond a natural threshold at least 2 depending on $\delta$.

Both gap displays use $f(n)\le n-2$ for large $n$. Covers reads the main question
as asking for $f(n)\sim n$. It also cites level 1 and two-sided gap bounds.
It reserves the growth order of the largest gaps.

### Definitions and targets in ordinary mathematics

All local names below are in `BrocardErdos` in the frozen `Challenge.lean`.
Naturals include zero. Let $P(S)$ multiply the elements of a finite set of
naturals once each. The empty product is 1. Write $F(n)=n!$ with $F(0)=1$
and $F(n+1)=(n+1)F(n)$. All window endpoints are included.

- `SpreadProduct` (lines 31 to 32), written $P_m(T)$, asks for a finite set
  $S$ of at least two naturals with $P(S)=T$ and some natural $a$ with
  $S\subseteq[a,a+m]$. Write $W_m(n)=P_m(F(n))$.
- `IsWindow` (35 to 37), written $U_K(n)$, asks for a finite set $S$ of
  naturals and a natural $a\ge1$. There must be at least two elements.
  Each satisfies $a\le x\le a+K$, and $P(S)=F(n)$.
- `f393` (40), written $h(n)$, takes the natural infimum of
  $\{K\in\mathbb N:U_K(n)\}$. It is the least member if one exists and zero
  for the empty set. Write $u\mathbin{\dot{-}}v=\max(0,u-v)$ for natural subtraction.

The following are the ten types. Variables are natural unless marked real.

1. `factorial_eq_two_consecutive` (50 to 51). The set of all $n$ for which some
   $x$ has $F(n)=x(x+1)$ is exactly $\{2,3\}$.
2. `factorial_eq_three_consecutive` (55 to 56). The set of all $n$ for which
   some $x$ has $F(n)=x(x+1)(x+2)$ is exactly $\{3,4,5,6\}$.
3. `spread_one` (62). For every $n$, $W_1(n)$ holds just when $n=2$ or $3$.
4. `spread_two` (66). For every $n$, $W_2(n)$ holds just when $2\le n\le7$.
5. `spread_eventually_false` (70). For every $K$ there exists $N$ such that
   for every $n\ge N$, $W_K(n)$ fails.
6. `f393_div_tendsto_one` (74). For every real $\varepsilon>0$ there exists
   $N$ such that for every $n\ge N$, the real quotient $h(n)/n$ differs
   from 1 by less than $\varepsilon$ in absolute value. The quotient at 0 is 0.
7. `f393_le_of_dvd` (79 to 80). For all $k,n,r$ with $3\le k$,
   $n+1=k!r$ and either $r=1$ or $k+1\le r$, one has $h(n)\le n\mathbin{\dot{-}}k$.
8. `f393_gap_unbounded` (84). For every $C$ some $n$ satisfies $h(n)+C<n$.
9. `f393_gap_upper` (88 to 89). For every real $\delta>0$ there is $N$
   such that every $n\ge N$ satisfies the real inequality
   $n\le h(n)+(2+\delta)\operatorname{logb}(2,n)$.
   The log is $\log n/\log 2$ for positive $n$ and zero at zero.
10. `two_adic_window` (94 to 96). For every $n,a,b$ and finite set $S$ of
    naturals, assume $1\le a\le b$, $a\le x\le b$ for each $x\in S$, and
    $P(S)=F(n)$. Then
    $$n\le (b\mathbin{\dot{-}}a)+\operatorname{Nat.log}(2,b)+2+
          \operatorname{sum}(\operatorname{Nat.digits}(2,n)).$$
    The log is the largest $e$ with $2^e\le b$. The sum adds the remainders
    on repeated division by 2, starting with zero sum for an empty list.
    The implicit indices are universally quantified. There is no size condition.

## Weakest steps

### 1. From exact spans to the infimum (questions 1 to 3)

Let $D_n$ be the set of actual diameters of increasing tuples in the Statement.
Positive $m$ forces at least two entries. A singleton cannot meet the endpoint
equality. Allowing a singleton for mere containment would give width zero for
every $n$ by taking $\{n!\}$. Both window predicates bar this.

For $n\ge2$, $\{1,n!\}$ works. More usefully, $\{1,2\}$ works at 2 and
$\{2,3,\ldots,n\}$ works for $n\ge3$. Thus a minimum exists and it is
at most 1 at 2 and at most $n-2$ thereafter. At 0 and 1 the product is 1.
Two distinct positive integers already have product at least 2.

The Statement omits a factor domain. I used the integer convention made explicit
in the claim. With arbitrary positive reals even $x(x+1)=n!$ always has a
positive solution. That reading would change the problem. Allowing signed
integers does preserve the integer minimum. Zero kills the product. Reflecting
an all-negative tuple with positive product gives a positive tuple of the same
diameter after sorting. In a mixed tuple let $p$ be its maximum and $-q$ its
minimum. Leave positives fixed and send $-j$ to $p+j$. The resulting magnitudes
are distinct in $[1,p+q]$ and the product increases strictly. Thus
$n!<(p+q)!$, so the width $p+q$ exceeds $n$. Such a tuple cannot improve
the exhibited widths. Nor can it create product 1 at 0 or 1.
All magnitudes would have to be 1 and the only
distinct pair has product $-1$. This also deals with “integers” on the F page.

For a positive tuple of span $d\le K$ take its first entry as left end.
Conversely, sort the set in a witness for $U_K(n)$. Its actual diameter $d$
satisfies $1\le d\le K$. So the admissible widths form
$\bigcup_{d\in D_n}\{K:K\ge d\}$. These are widths of containing intervals.
For instance, $2!$ fits width 2, yet has no positive tuple of span 2.
The least admissible width is exactly $\min D_n$ when defined. The width
set is then unbounded above, which does not affect its natural infimum.

The missing positive left end in $P_m$ is real. For example $P_1(0)$ holds
by $\{0,1\}$. But $F(n)>0$ excludes a zero factor. If the left end is zero,
all the factors then lie in $[1,m]$, hence in $[1,1+m]$. A positive left end
already suffices. The reverse direction simply forgets positivity. Therefore
$$W_m(n)\iff U_m(n)\iff (n\ge2\ \land\ h(n)\le m).$$
The first two predicates are false at 0 and 1 for every width. Exactly there
the width set is empty and $h=0$. The bare comparison $h(n)\le m$ would be
true there even for $m=0$. On the common domain $h=f\ge1$. No assigned
conclusion needs the default. In particular, a finite exceptional witness in
the unboundedness type can be discarded as shown below.

### 2. From a family of tail bounds to a single formula (question 9)

The left cast to the reals, real $\delta$ and real log put both sides in
$\mathbb R$. The natural input to `Real.logb` and the value $h(n)$ are
cast exactly. Subtracting in the reals gives $g(n)\le(2+\delta)L$ for $n\ge2$.
The order is $\forall\delta>0\,\exists N\,\forall n\ge N$.
Lean gives $N$ natural. One can increase it to $\max(N,2)$.
In fact $N\le1$ would include $n=1$ and require $1\le0+0$.
At $n=0$ the extended inequality is true, but this cannot rescue that threshold.
Conversely the threshold in Covers is an allowed natural witness.
A real threshold could also be rounded up.

Take $n\ge\max(N,3)$. The positive factors $2,\ldots,n$ give
$$n-(2+\delta)L\le f(n)\le n-2,\qquad 2\le g(n)\le(2+\delta)L.$$
This is the last Covers sentence with the preceding fixed $\delta$.
A common $N$ for all $\delta$ would imply $g(n)\le2L$ on a whole tail
by taking the infimum there. The target allows the starting point to move.

The paper's displayed upper bound implies this family since
$(\log_2 L+1)/L\to0$. The reverse inference would need a rate.
For a test in integer units take the hypothetical gap
$G(n)=\lfloor 2L+\sqrt L\rfloor$ on a tail. It obeys every fixed allowance.
It exceeds $2L+\log_2 L+1$ eventually since $\sqrt L-\log_2 L\to\infty$.
Moreover $2\le G(n)<n$ eventually and $(n-G(n))/n\to1$.
Even the lower demands of J(a) do not fix this inference.
They have $2^{k-1}\le k!\le n+1$, so $k\le1+\log_2(n+1)<2L$
for large $n$. This tests the strength of the scalar bounds.
It does not exhibit a factorial with a false paper bound.
The claim's sharper two-sided display follows by subtracting the paper's
bound and using the same factorization. It is expressly on the paper side.
No sentence of the frozen claim attributes that display to Lean.

### 3. The units and domain of the 2-adic inequality (question 10)

Since $1\le a\le b$, there is no truncation in $b-a$.
Every set of integers in the interval is finite and has only positive members.
It gives an eligible natural finset exactly when its product is $n!$.
Neither endpoint need be used.
There is no $a<b$ test. At $b=1$ the log is zero. For every $b\ge1$,
$2^e\le b<2^{e+1}$ with $e=$ `Nat.log 2 b`. Thus $e=\lfloor\log_2 b\rfloor$.
The digits of a positive $n$ successively record parity and replace $n$ by
$\lfloor n/2\rfloor$. Their sum is $s_2(n)$ including $s_2(0)=0$.
Moving terms in integer arithmetic gives the exact target wording
$$b-a\ge n-s_2(n)-\lfloor\log_2 b\rfloor-2.$$
A negative right side is harmless. The page's stronger inequality has integer
cutoff $\lceil n-s_2(n)-\log_2 b\rceil=n-s_2(n)-\lfloor\log_2 b\rfloor$.
The loss is exactly two units in this cutoff. It need not give two realizable
extra widths. For example $n=2$, $S=\{2\}$, $a=b=2$ gives cutoffs 0 and $-2$.

In fact, searching for a valid product in the two lost units cannot separate
the statements. Write $w=b-a$. For $1\le i\le e$, at most
$1+\lfloor w/2^i\rfloor$ multiples of $2^i$ lie in the interval, by spacing.
There are none for $i>e$. Thus the exponent of 2 in the product is at most
$e+\sum_{i\ge1}\lfloor w/2^i\rfloor\le e+w$. In $n!$ that exponent is
$\sum_{i\ge1}\lfloor n/2^i\rfloor=n-s_2(n)$, since each binary term $2^j$
contributes $2^j-1$. This independent count supplies the sharper inequality.
The Lean conclusion itself still contains the extra 2.

An empty set works only at 0 and 1. A singleton is $\{n!\}$ if the window
contains that value. The conclusion covers both cases. For instance,
$\lfloor\log_2 b\rfloor\ge n-1$ for such a singleton with $n\ge1$
since $b\ge n!\ge2^{n-1}$. Also $s_2(n)\ge1$ there. Both small indices
give $n-s_2(n)=0$. The target extends trivially to these indices if the page
is read only for $n\ge2$. No cardinality condition from the definition of
$f$ or from J(b)'s location clause belongs here.

## Findings on the remaining questions

### 4. The two levels

For $n\ge2$, $W_1(n)$ is equivalent to $f(n)=1$.
A pair of distinct integers in a width-one interval uses both endpoints.
This gives the consecutive-product consequence in both directions.
$W_2$ by itself tests $f\le2$. At 2 and 3 it is true although $f=1$.
The second level is $W_2\land\neg W_1$, exactly $4\le n\le7$.
Thus the two targets give D and also $f(n)\ge3$ for $n\ge8$.
One could supplement the width-two test with a separate exclusion of
consecutive pairs at 4 through 7. That exclusion is supplied by the first test.
At 0 and 1 both tests and both listed memberships are false. The extended
$h$ has neither level there.

### 5. The projections in B and C

The set builder has element type $\mathbb N$. The left side of each product
equality is natural, so $x$, its increments and the product are natural too.
Set equality gives both directions for each $n$. Zero for $x$ gives product
zero. For $x\ge1$ the products are at least 2 and 6, respectively. Neither
0 nor 1 for $n$ can occur. On positive $x$ each product strictly increases
since every factor does. Hence each listed $n$ has at most one starting point.
For B the products at 1 and 2 are 2 and 6. For C those at 1, 2, 4 and 8
are 6, 24, 120 and 720. This recovers exactly the page's pairs.
Conversely the pairs and exclusions give the two projections.
Even allowing negative starts for two consecutive integers adds no indices,
by reflection. The answer to the infinitely-often question is negative.

### 6. Divergence

Given $K$, increase the threshold to at least 2. Excluding $W_K$ then means
$f(n)>K$ for every index on that tail. Such bounds for every natural $K$
are equivalent to divergence to positive infinity by rounding any fixed real
test level up. Conversely divergence excludes each fixed width.
Real interval lengths, if allowed, reduce to integer diameters.
It is containment that is excluded. Excluding tuples of one exact span alone
would require taking the maximum of finitely many thresholds for spans up to $K$.
Width zero is impossible throughout. The signed case was settled in step 1.
There is no common threshold over all widths. Each $n\ge3$ admits width $n-2$.

### 7. The limit

The numerator cast makes the division real, with the denominator cast before
division. Natural division would give 0 throughout $n\ge3$ and destroy the claim.
The positive integer cast preserves order and value. In the natural top filter
a property holds eventually if it holds on an entire tail. The real neighbourhoods
of 1 give exactly the absolute error test in the restatement.
At $n=0$ real division by zero returns zero. At 1 the quotient is zero too.
Increasing each threshold to at least 2 removes both. This is exactly the limit
for the original $f$.

### 8. Divisibility and unboundedness

A positive divisor $k!$ gives a unique natural quotient of $n+1$ when it divides.
The equality forces $r>0$. For $k\ge3$, $k!\ge2k$ and $n\ge k!-1\ge5$.
In particular $n\ge k$, so $n\mathbin{\dot{-}}k=n-k$. Neither default enters.
The alternatives include equality at $r=k+1$ and exclude $2,\ldots,k$.
For $k=3$ both $n=5$ and $n=23$ qualify. The intermediate quotients at
11 and 17 do not. More generally $n=k!-1$ and $n=(k+1)k!-1$ give witnesses
for every allowed $k$.

The strict test $h(n)+C<n$ means the gap exceeds $C$.
At $C=0$ the extra index 1 works. To get a witness on the intended domain
use the target at $\max(C,1)$, which excludes both 0 and 1. Conversely an
unbounded gap on $n\ge2$ supplies all the witnesses. Natural test levels
suffice for real unboundedness too. The gap is positive on the domain.
Taking $k>\max(C,2)$ and $n=k!-1$ already proves the consequence from
the divisibility clause.

### 11. Inventory beyond the ten targets

I checked the other eight headers for possible matches only.

- `brocard_ramanujan` (45 to 46) classifies the indices with $n!+1$ square.
  This corresponds to auxiliary A on the D page. The nonnegative roots are
  uniquely 5, 11 and 71 at 4, 5 and 7. A is outside the no-target rows.
- `pow2_window` (101 to 104) takes $n=2^r$ and $b-a+3\le2^r$.
  It gives $b\ge2\cdot2^r$ and $a\ge2^r+3$. Those are lower bounds for a
  special family. They give neither the J(b) upper location statement nor
  the asserted absence of such windows in the power-of-two conjecture.
  The label “Proposition 8.8” does not state Conjecture 8.8.
- `factorial_mul_factorial_near` (110 to 112) and `factorial_mul_factorial_finite`
  (117 to 119) concern solutions of $a!b!=c!$ with separation conditions.
- `dabrowski_log` (126 to 127) and `dabrowski_le` (132 to 133) bound
  solutions of $n!+a^2=y^2$. Their estimates do not quantify over general
  factorial windows.
- `large_prime_factorial_add_one` (137 to 138) and
  `large_prime_factorial_sub_one` (142 to 143) concern a large prime factor
  of $n!+1$ or $n!-1$.

None fills a missing row. In particular, no type states the two weighted
prime sums for coprime $u+d=v$ in Proposition 8.1. Nor does a type give
Proposition 8.4 with $j=b-n\ge0$, $d=n-1-(b-a)$, the divisibility of
$\binom bn$ by $(j+1)\cdots(j+d)$ for $d\ge1$, and the digit bounds for $d\ge0$.
Those bounds use $d-s_p(d)\le(p-1)\lfloor\log_p b\rfloor$ for every prime
and $n-(b-a)\le\log_2 b+s_2(d)+1$ at 2. The digit argument in `two_adic_window`
is $n$, and it has no divisibility conclusion.

### 12. Claim sentences and the fifteen rows

“Stated” below allows the elementary translations proved above. I separate
a displayed target from further corollaries one can derive.

| Row | Finding |
| --- | --- |
| 1. D, level 1 | Faithful. `spread_one` gives exactly 2 and 3 and answers the consecutive-pair question. |
| 2. D, level 2 | Faithful jointly. `spread_two` gives 2 through 7 for containment. Removing `spread_one` leaves 4 through 7. |
| 3. B and C | Faithful. `factorial_eq_two_consecutive` and `factorial_eq_three_consecutive` give the projections. The unique starts recover every listed pair. |
| 4. F, divergence | Faithful. `spread_eventually_false` excludes every fixed width on its own tail. |
| 5. F, rate | No target states the $1/23$ logarithmic lower estimate. |
| 6. I, limit | Faithful. `f393_div_tendsto_one` gives the full real limit 1. |
| 7. I, error and threshold | No target states the $c_1$ error formula or $0.98n$ starting at $10^{100}$. |
| 8. Proposition 8.3, weaker form | Faithful. `two_adic_window` has exactly the floor and the extra 2, with arbitrary eligible sets. |
| 9. Proposition 8.3, stated form | No target states the bound with $-\log_2 b$ and no further loss. |
| 10. J(a), bound and unboundedness | Faithful. `f393_le_of_dvd` has both quotient cases. `f393_gap_unbounded` gives unboundedness above. |
| 11. J(a), subsequence and density | Neither the logarithmic subsequence estimate nor the lower density is a target. Both follow with additional reasoning. |
| 12. J(b), weaker form | Faithful. `f393_gap_upper` gives exactly the family in Covers for every fixed real $\delta>0$. |
| 13. J(b), stated form and location | No target states the $\log_2\log_2 n+1$ remainder or $b<n^2/7$. |
| 14. G, H, Propositions 8.1 and 8.4 | No target states any of these. In particular no type classifies levels 3 through 5 or gives the H threshold. |
| 15. Statement on the Covers reading | Full. The limit answers the question on that reading. The two lowest levels and gap bounds add information. |

The opening attribution and the record of where the paper's statements are
collected agree with the supplied extracts to the extent checkable there.
The assigned types need no conjectural antecedent. Their arithmetic and window
hypotheses are part of the results. The source's proof basis is outside this check.
The positive-integer convention works. “The Lean targets cover only part of the
list” is accurate. D is complete. G and H have no dedicated statement.
F and I give their qualitative conclusions directly. J(a) gives its bound
and unboundedness directly. J(b) has the specified weaker version.
The final Claim display belongs to the sharper paper statement alone.
I found no erroneous attribution in Claim or Covers requiring replacement.

Several distinctions matter for the consequences.

- D implies $f\ge3$ from 8. Adding the unassigned G would give $f\ge6$
  from 9. D alone does not give this. B and C are consistent with the
  width tests. C need not classify all width-two products, since the middle
  integer may be omitted. For example $7!=70\cdot72$.
- The limit gives $f(n)\ge n/2$ eventually. Since $n/\log n\to\infty$,
  it implies the F rate. It also implies H's asymptotic lower estimate.
  Indeed $0.0892\cdot1.464=0.1305888<0.13067<1.464$.
  The I error would imply its limit since $n^{-c_1}\log n\to0$.
  In the other direction the weak J(b) bound at $\delta=1$, together with
  $g\ge2$ on the tail, gives $g=O(\log n)$. This implies the I error and
  also squeezes $f(n)/n$ to 1. These deductions give no specific starting
  index for the numerical inequalities in H and I.
- For the J(a) subsequence put $n_k=k!-1$. Summing $\log i$ and bounding it
  below by $\int_1^k\log t\,dt$ and above by $k\log k$ gives
  $\log n_k\sim k\log k$. Thus $\log\log n_k\sim\log k$ and
  $k\sim\log n_k/\log\log n_k$. The bound $g(n_k)\ge k$ suffices.
  For fixed $k\ge3$ the indices $k!r-1\le X$ with $r\ge k+1$ number
  $\max(0,\lfloor(X+1)/k!\rfloor-k)$. Dividing by $X$ and taking the
  lower limit gives at least $1/k!$ for the whole set of hits.
  For $k=1,2$ the eventual lower bound 2 suffices as well.
  None of these deduction steps is printed as a target.
- A bound for a minimum does not locate every witnessing set.
  The J page explicitly excludes singletons for location. Otherwise
  $[n!,n!]$ with its singleton has width zero and violates $b<n^2/7$
  for large $n$. The page's caution is warranted.

### Descriptions in the Lean file

I used the types to resolve the following differences.

- Lines 17 to 23 use a last-element inequality. Minimizing with at least
  two factors gives the intended value. Read alone, the introductory inequality
  permits a singleton if $t=1$ is allowed. The bullets and both predicates
  require at least two. Lines 30 and 34 correctly describe the two predicates.
  Line 39 and the module's “least” description need the nonempty qualification.
  A precise version is “For $n\ge2$ this is the least containing width.
  At 0 and 1 it is 0 by default.”
- Lines 49, 54 and 61 say “only for”. Read literally this gives just necessity.
  The types include sufficiency. Line 65 describes width-two containment
  exactly. Lines 69 and 73 correctly give divergence and the limit.
  Neither supplies a rate. Lines 77 to 87 correctly summarize J(a) and weak
  J(b), with the two quotient alternatives grouped after the common hypotheses.
- Lines 92 to 93 can suggest multiplication of the entire interval.
  The type covers any subset and explicitly requires $1\le a\le b$.
  For instance $\{4,6\}$ has product $4!$ in $[4,6]$, while the interval's
  product is 120. Read the subject as “For $1\le a\le b$, let any finite set
  of integers in $[a,b]$ have product $n!$.” The inequality in the description
  is correct.
- For the inventory check, line 44 also uses “only for” for a biconditional.
  Lines 99 to 100 have the same subset ambiguity. The inequalities include
  equality at both stated lower bounds, without requiring either point to be
  in the set. I used no description of a proof or its dependencies as a type.

## Strongest attack

I tried to turn agreement on the limit into a false claim of full coverage.
The most plausible route was to demand a sharp second term, then to treat
the fixed-$\delta$ assertion as if it supplied one. The integer gap in weakest
step 2 separates those specifications even with the other scalar restrictions.
This attack fails against the frozen sentences. They explicitly separate the
two bounds and reserve the order of the largest gaps. I tested this reading
against the following changes and alternative questions.

### Mutations of all ten targets

I use one local edit in an equivalent formulation. Strength here concerns the
requirements imposed by the formula. Separate arithmetic facts may recover
a deleted requirement. There is no unique closest strengthening in general.

For the first four targets write the exact classification as zero witnesses
off the specified list and at least **one** on each listed index.
Count starts $x$ for B and C. Count different factor sets for the width tests,
ignoring alternative interval placements. Keep the exclusions fixed.
Changing one to two strengthens the assertion. Changing one to zero weakens
it to just the exclusions. Each row below applies these edits separately.

| Target | Stronger and fit | Weaker and fit |
| --- | --- | --- |
| `factorial_eq_two_consecutive` | Require two starts at each of 2 and 3. No. At 2 only 1 works. | Require zero or more there. The words “only for” fit the implication. The displayed identities supply existence separately. |
| `factorial_eq_three_consecutive` | Require two starts at each of 3 through 6. No. At 3 only 1 works. | Require zero or more there. The same “only for” ambiguity remains. The four identities restore the missing direction. |
| `spread_one` | Require two width-one sets at each of 2 and 3. No. At 2 the sole set is $\{1,2\}$. | Require zero or more there. No as a rendering of “exactly”. The Lean comment's “only for” would still fit. |
| `spread_two` | Require two width-two sets at every index 2 through 7. No. Even with extra room 2 has just one set. | Require zero or more there. No. Even together with level 1 this omits attainment at 4 through 7. |

For the B and C ambiguity the exact sentences are “Theorem B: $n!=x(x+1)$
with $n,x\ge1$ only for $2!=1\cdot2$ and $3!=2\cdot3$.” and
“Theorem C: $n!=x(x+1)(x+2)$ with $n,x\ge1$ only for $3!=1\cdot2\cdot3$,
$4!=2\cdot3\cdot4$, $5!=4\cdot5\cdot6$ and $6!=8\cdot9\cdot10$.”
The formulas themselves settle existence. For wording that explicitly selects
the two full targets use “For natural $n$, there exists a natural $x$ with
$n!=x(x+1)$ if and only if $n\in\{2,3\}$.” and “For natural $n$, there exists
a natural $x$ with $n!=x(x+1)(x+2)$ if and only if $n\in\{3,4,5,6\}$.”
The positive pairs are as in the restatement. For the level comments use
“A width-one window exists exactly at 2 and 3. A width-two window exists
exactly at 2 through 7.” These make the existence tests explicit.

For the other six targets I keep all unmentioned hypotheses and quantifiers.
I treat “eventually” and “arbitrarily late” as quantifiers on indices.
The former requires an entire tail. The latter requires a hit in every tail.

| Target | Stronger and fit | Weaker and fit |
| --- | --- | --- |
| `spread_eventually_false` | Move $\exists N$ before $\forall K$. No. Each large $n$ has some working width. | Replace eventual failure by arbitrarily late failure for each $K$. No. An unbounded sequence returning to 1 infinitely often passes that test. |
| `f393_div_tendsto_one` | Move $\exists N$ before every $\varepsilon>0$. No. This forces exact equality on a tail, impossible since $f\le n-2$. | For each $\varepsilon$ require only arbitrarily late errors below it. No. Alternating ratios 1 and $1/2$ suffice for that. |
| `f393_le_of_dvd` | Change $\le n-k$ to $<n-k$. No. $k=3,n=5,r=1$ gives equality. | Change to $\le n-k+1$. No. This allows a saving of only $k-1$. |
| `f393_gap_unbounded` | Replace “some $n$” at each $C$ by “every sufficiently large $n$”. No. This asserts divergence of the gap. | Change “every $C$” to “some $C$”. No. A constant positive gap would suffice. |
| `f393_gap_upper` | Lower $2+\delta$ to $1+\delta$. No. The resulting upper limit for $g/L$ is at most 1. | Raise it to $3+\delta$. No. This permits gap $\lfloor 3L\rfloor$ on a tail. |
| `two_adic_window` | Replace the added 2 by 1. No. The new integer lower cutoff is one higher than the Lean cutoff on the page. | Replace it by 3. No. The lower cutoff is one lower. |

There are also changes that no mathematical paraphrase of the result should
distinguish. Replacing $<$ by $\le$ in the unboundedness test is equivalent
by shifting $C$ by one. To identify the exact type say “For each natural $C$
some natural $n$ has $h(n)+C<n$.” Requiring $N\ge2$ in weak J(b) gives
the same assertion, as proved above. To identify the literal binder say
“Lean quantifies over a natural $N$ with no separate lower-bound hypothesis.
The inequality at 1 forces $N\ge2$.” Neither distinction changes fidelity.

### Scope from the question and the sentences of Covers

Here are alternative precise tasks compatible with the open wording.

1. Determine every fibre $\{n\ge2:f(n)=j\}$ explicitly for every $j\ge1$.
   No. The first two are classified. Divergence implies each fixed fibre is
   finite, without specifying its elements.
2. Decide whether $M(X)=\max_{2\le n\le X}g(n)$ is
   $\Theta(\log X/\log\log X)$. No. For $k!-1\le X<(k+1)!-1$ one has
   $M(X)\ge k$, and the estimates above at consecutive factorials give
   $k\sim\log X/\log\log X$. The upper estimate is only $O(\log X)$.
   The finite initial segment adds a fixed maximum. The conjectured upper
   order would close the gap between these estimates.
3. Decide whether $\liminf_{n\to\infty}g(n)=2$. No. The lower bound 2
   is eventual. No target gives equality infinitely often. The conditional
   restrictions on short windows at powers of two do not exclude them.
   The reported power-of-two computations at $r=4$ and $6\le r\le14$
   would be finite evidence only. The conjectured equalities for all
   $r\ge6$ would suffice.
4. Decide whether every fixed width eventually fails. Yes, directly by F.
   This reading asks less than a leading equivalent.

I evaluated the sentences of Covers in order.

1. Reading “behaviour” as the leading asymptotic is fair. The Statement
   specifies no error scale, exact classification or secondary extremum.
   An equivalent describes growth along the entire domain at infinity.
   It is a substantive answer to this open question. The wording does not
   force that unique interpretation.
2. The three achievements hold. The limit gives $f\sim n$. The first level
   is exact. The gap is at least 2 from 3 onwards, at least $k$ in J(a)'s
   cases and unbounded. Its eventual upper bound in Lean is $(2+\delta)L$
   separately for each $\delta>0$. This warrants **full** scope on the stated
   reading. The distinction between an open question and specified parts in
   `docs/anatomy.md` is relevant. No separately demanded part is omitted.
3. The order of the largest gaps remains unspecified by these results, as
   in alternative 2. The J extract reports unboundedness, a logarithmic upper
   estimate and the smaller conjectured order as Conjecture 8.8. I checked
   this attribution against that extract alone.
4. The J extract gives no numerical threshold for J(b). The H and I cutoffs
   concern different inequalities.
5. The target's bound is indeed weaker by the comparison in weakest step 2.
6. The sentence with real $\delta>0$ has the correct constant, dependence,
   inclusive endpoints and threshold.
7. The final two-sided display follows for each such $\delta$ by increasing
   the threshold to at least 3. It does not require a uniform threshold.

### How this cycle differs

The assigned earlier routes compared definitions and levels by hand, tested
rates and cutoffs, deduced a limit and read source. I used those checks where
needed. Three additional tests do different work. The computation below
generates tuples and subsets by different operations and compares all tested
widths. It can detect a mistaken endpoint or cardinality convention even when
the two minima agree. The mutations vary the obligations of each header,
including both directions of each classification. They test how much the prose
specifies. Finally I started from the question and imposed separate possible
success criteria. This tests the word “full” even if all ten formulas match.
These are separate attacks from repeating the six supplied routes.

## Computed reproduction

I ran `python3 -I util/check.py` from the report directory. The inputs are
$0\le n\le23$, widths 0 through 23, $0\le x\le10000$ and $1\le a\le b\le18$.
I searched the original minimum only for $2\le n\le23$.

- `problem` forms $n!$ by multiplication. Trial division extracts each full
  prime power. Extending the earlier divisor list by each positive power of
  that prime gives every possible first entry. For successive $m=1,\ldots,n$
  it forces the last entry to be the first plus $m$. Both must divide the
  product together. The recursion tries each possible next interior divisor
  in increasing order. Each call shortens the remaining interval. If the
  product of **all** remaining entries is too small, no subset can work.
  Residual 1 allows immediate completion. Thus the first success is minimal.
  The tuple $1,\ldots,n$ already guarantees termination with success.
- `challenge` starts afresh with `factorial`. It forms divisors of $i!$ by
  multiplying each divisor of $(i-1)!$ by each divisor of $i$. Splitting
  each prime exponent between those two capacities proves completeness.
  Every successful set uses positive divisors. Its minimum is at most
  $\lfloor\sqrt{n!}\rfloor$ since there are at least two factors. Hence every
  tested successful interval lies below or at that number plus 23.
  Any interval containing two divisors contains two adjacent ones $u<v$
  in the sorted candidates. Its left end lies between $\max(0,v-23)$ and $u$.
  This generates all necessary starts including zero.
- At a start $a$, step $m$ offers the new element $a+m$ exactly once. The
  state begins with product 1 and size 0. Retaining old states or multiplying
  them by the new element enumerates subsets. Products failing to divide
  $n!$ cannot lead to it. Sizes above two behave identically to two for the
  test. This calculation records all successes for `SpreadProduct` and
  requires a positive start for `IsWindow`. It uses no minimum from `problem`.
- `levels` validates each tuple and checks both predicates at every width
  against the independently computed comparison. It checks both raw width
  tests and both exact levels. For each nonempty row of output the full
  set of widths is every natural from the printed first width onwards.
  Beyond 23 the existing witness at 23 persists. The two empty rows stay
  empty by the product-1 argument. The methods share integer arithmetic
  and the positive-factor convention. They do not share divisor generation,
  endpoint selection, recursion or the stopping test for a successful width.
- `consecutive` checks each bounded pair, its projection and the solution
  lists. `divisibility` divides $n+1$ for every possible $k\ge3$ up to
  $N+1$. Larger $k$ have $k!>N+1$. It checks the unique admissible quotients
  against a second generation from $k,r$ and tests both subtractions.
- `two_adic` enumerates every subset of $[1,18]$ once. It matches its product
  to **all** corresponding indices, including both indices for product 1.
  It then visits every containing interval. For an empty set this is all
  171 intervals. Every omitted tuple fails a hypothesis. I compared
  `bit_length` and a count of binary ones with successively doubled powers
  and division remainders, respectively. I compared the integer cutoffs
  themselves as well as the truth values. For the stronger page inequality
  I used $2^{\max(0,n-s_2(n)-(b-a))}\le b$, equivalent since $b\ge1$.
  All arithmetic is exact.

The program exited zero. Its output was

```text
N X B 23 10000 18
n problem IsWindow SpreadProduct f393  (first widths, - for empty)
0 - - - 0
1 - - - 0
2 1 1 1 1
3 1 1 1 1
4 2 2 2 2
5 2 2 2 2
6 2 2 2 2
7 2 2 2 2
8 4 4 4 4
9 6 6 6 6
10 7 7 7 7
11 6 6 6 6
12 9 9 9 9
13 9 9 9 9
14 9 9 9 9
15 12 12 12 12
16 14 14 14 14
17 12 12 12 12
18 15 15 15 15
19 16 16 16 16
20 17 17 17 17
21 18 18 18 18
22 19 19 19 19
23 19 19 19 19
D passed, 576 width comparisons per predicate
2 consecutive, 240024 pairs, [(2, 1), (3, 2)]
3 consecutive, 240024 pairs, [(3, 1), (4, 2), (5, 4), (6, 8)]
J(a) (k,n,r) [(3, 5, 1), (3, 23, 4), (4, 23, 1)] excluded quotients [(3, 11, 2), (3, 17, 3)]
largest gap in prefix 5
8.3 subsets 262144 valid tuples by size 0,1,2+ [342, 148, 6267] tight at stronger integer cutoff 5
No finite discrepancy.
```

I found no false target instance and no true instance paired with a false page
statement. In particular this covers 6,757 valid $(n,a,b,S)$ tuples.
Failed checks raise an uncaught exception. Concrete tests of sensitivity follow.

- A singleton counted at $(n,m)=(2,0)$ would create a false success.
  Omitting the right endpoint at $(2,1)$ would lose a true one.
  Removing the factor 1 from the tuple search would lose $2!=1\cdot2$.
  Treating width two as level two fails at 2. Dropping 7 or adding 8 to
  the width-two list changes a tested answer.
- Dropping $(3,2)$ from B or $(6,8)$ from C loses a measured solution.
  Adding $(4,4)$ to B or $(7,8)$ to C introduces a false one.
- Omitting $r=k+1$ loses $(3,23,4)$. Admitting $r=k$ adds $(3,17,3)$.
  Tightening the conclusion by one fails at $(3,5,1)$.
- For $S=\{2\}$ and $a=b=n=2$, changing the Lean constant by either sign
  changes the cutoff comparison. A one-unit tightening of the stronger
  integer cutoff fails here. This illustrates why comparing just the two
  truth values could miss a change of constant.

The bounded $x$ test does not exclude larger starts. This finite work tests
no assertion about all large $n$, no infinite family of allowances or
thresholds, no limit, density or unboundedness.

## Checklist

These findings apply to the statements and the arguments for their
correspondence. They do not evaluate the external proofs.

### Erdős checklist

1. **Quantifiers and scope. Pass.** I checked the two exceptional indices,
   all inclusive bounds, dependence on $K$ and $\delta$, the full limit
   and the different lower-limit questions.
2. **Circularity. Pass.** The existence of a minimum follows from explicit
   tuples. Neither computation needs a target classification as input to
   its search. I used the claimed types only to test their consequences.
3. **Model and convention changes. Pass.** Weakest step 1 transfers the
   objects in both directions. The casts, default, floor and digit order
   were checked separately.
4. **Finite and statistical overreach. Pass.** The examples are finite
   tests. There is no statistical inference or independence assumption
   about overlapping windows.
5. **Uniformity. Pass.** The parameter may move the threshold. Neither
   limit is exchanged with a family supremum. The density count fixes $k$.
6. **Extremal conclusions. Pass.** The infimum is attained exactly on the
   common domain. The calculation compares actual widths. No optimal gap
   order or best constant is inferred.
7. **Consequences and composition. Pass.** I checked the consecutive case,
   the level deductions, both displays, the gap consequences and the
   asymptotic implications separately. No conjecture supplies a premise.
8. **Computation. Pass within the stated bounds.** Exact arithmetic, range
   arguments and failing inputs are above. There is no numerical cap treated
   as a certified answer.
9. **Reproduction. Pass for the independent program.** I ran the retained
   file with the printed command. No external build or source computation
   is a required reproduction here.
10. **Source and verdict fidelity. Pass within the extraction.** The
    assignment labels the two weaker forms correctly. I separated source
    reports, type content and further deductions. No prior verdict is used.

### Shared canonical modes

| Mode | Finding |
| --- | --- |
| Almost all upgraded to all | Absent. The tail assertions include every index on the stated tail. |
| Induction assuming termination | Absent. The recursion shortens a finite interval. Trial division exhausts the factors of a positive factorial. |
| Probabilistic or averaging heuristic as proof | Inapplicable. There is no such argument. |
| Circular use of an equivalent result | Absent. The minimum comparison starts with tuples and sets. The classification tests are outputs. |
| Exceptional sets dropped in density arguments | Absent. The quotient count subtracts the excluded initial segment for each fixed $k$. |
| Finite verification overreach | Absent. No tail result is inferred from the prefix. |
| Relaxed or averaged convergence | Absent. The limit is of the actual minimum divided by the actual index. |

### Shared named patterns

| Pattern | Finding |
| --- | --- |
| Model-class transport instead of entailment | No axiom extension to classify. For the analogous object question, I proved containment and exact-span equivalence at the minimum. |
| Uniformity from finitely many instances | Absent. Thresholds depend on width, error tolerance or allowance. The density bound depends on $k$. |
| Extremal claims in their own units | Pass. Both searches return widths. The gap comparison uses integer savings and the limit uses a real ratio. |
| Consequence sentences | Pass. Each inference in Claim and Covers is tested above at its own strength. |
| Carry hypotheses actually used | Pass. Distinctness, product positivity, quotient alternatives, size tests and ordered endpoints are explicit. |
| Composition inherits unproved premises | Pass within the commission. The two mechanical premises remain explicit. The paper-only clauses are not used to fill a target. |
| Reproducibility notes | Pass for the printed command and finite counts. The cited power-of-two data are only reported by the source. |
| Verifier quotations | Inapplicable. No ruling is quoted or supplied for verification. |
| Verdict words in full | Pass. The verdict is spelled out. |
| Certified brackets fail loudly | Inapplicable. There are no numerical enclosures, periodic estimates or iterative tolerances. A missing minimum raises an error. |
| Harness leg with no failing input | Absent. Concrete lost hits, spurious hits and cutoff changes are given above. |
| Gate reads cached results | Absent. Each run regenerates the tuples, states and checks. There is no external gate certified here. |

## Premises

No native corpus claim is consumed. I checked the frozen statements and
consequences for such a dependency. I found no omitted ledger row and did
not read the ledger. There is no batch or acceptance order.

The external source is the public `brocard-ramanujan-erdos393` repository
identified in section 3.2 of the assignment, at external commit
`d2b5a0b45561d0caf55f986a0fe3ad4dd3765498`.
The toolchain is Lean `v4.35.0-rc2` with Mathlib at the revision pinned by
that tree's manifest. I used the supplied pinned sources. I assume both of
the following, as commissioned.

1. The supplied corpus copy is that commit's `palomar/Challenge.lean`.
2. The theorems proved in `palomar/Solution.lean` have exactly the types
   written in `palomar/Challenge.lean`. Every definition those statements
   reach is the same in both.

The declarations reviewed are named above with their lines in the one
supplied module. I read their statements, definitions and descriptions.
The proof positions there contain `sorry`. The solution, manifest, replay
and paper were unread. The paper's claims mean the versions recorded in
the supplied material. There is no independent premise here about what
a proof of the paper establishes.

### Library reading

Paths below are relative to the Lean source root or the packages folder.
For every entry I read the relevant definition, instance, syntax or elaborator
source where listed. For lemmas I checked their statements and the indicated
specialization. I did not audit library proofs. The reading was by declaration,
including searches for the relevant notation and instances. I did not rely on
an elaboration run.

#### Lean core

- `Init/Prelude.lean`. `Nat`, `instOfNatNat`, `Nat.add`, `Nat.mul`,
  `Nat.sub`, `Nat.le`, `Nat.lt`, `instAddNat`, `instMulNat`,
  `instSubNat`, `instLENat`, `instLTNat` and `GE.ge` give the natural
  operations including zero, predecessor subtraction and reversed order
  for $\ge$. `instHAdd`, `instHSub`, `instHMul` and `instHDiv` give the
  homogeneous operations at a fixed type.
- `Init/Notation.lean`. The infixes and macros for `HAdd.hAdd`, `HSub.hSub`,
  `HMul.hMul`, `HDiv.hDiv`, `GE.ge` and `Membership.mem` give the operator
  precedence, relation and membership readings.
- `Init/Core.lean`. `HasSubset.Subset` and the `⊆` infix supply the subset relation.
- `Init/BinderPredicates.lean`. The `binderPred` universal macro and
  `≥` and `∈` predicates make the restrictions implications. In particular
  the threshold is included.
- `Init/NotationExtra.lean`. The collection literal macros for `singleton`
  and `insert` recursively form the lists of solutions as sets.
- `Init/Data/Nat/Basic.lean`. `Nat.sub_add_cancel` for $m\le n$ and
  `Nat.sub_eq_zero_of_le` for $n\le m$ settle $n-m$ in both regions.
- `Init/Data/Cast.lean`. `NatCast.natCast`, `Nat.cast` and its `CoeTail Nat R`
  and `CoeHTCT Nat R` instances supply the natural coercion.
- `Lean/Elab/Extra.lean`. Under `Lean.Elab.Term.Op` I checked `elabBinOp`,
  `elabOp`, `elabBinRel`, `elabBinRelCore` and the local helpers `toTree`,
  `analyze`, `hasCoe`, `hasHomogeneousInstance`, `applyCoe` and `toExpr`.
  They compare known operand types and insert coercions for homogeneous
  operations. In B and C the factorial fixes the natural type. In the limit
  the numerator is real. In J(b) both the left side and the log expression
  are real. These force real division and real addition respectively.
- `Init/Data/List/Basic.lean`. `List.sum`, `List.sum_nil` and `List.sum_cons`
  add the natural digits with empty sum zero.

#### Mathlib sets, products and order

- `mathlib/Mathlib/Data/Nat/Notation.lean`. `ℕ` denotes `Nat`.
- `mathlib/Mathlib/Data/Nat/Basic.lean`. `Nat.instLinearOrder` uses
  `Nat.le` and `Nat.lt`.
- `mathlib/Mathlib/Order/Lattice.lean`. `LinearOrder.toLattice` uses maximum
  for join, giving the natural upper bounds needed for tails.
- `mathlib/Mathlib/Data/Nat/Factorial/Basic.lean`. `Nat.factorial`,
  `Nat.factorial_zero`, `Nat.factorial_one`, `Nat.factorial_succ` and
  `Nat.factorial_pos` fix the recurrence, boundary values and positivity.
- `mathlib/Mathlib/Data/Set/Defs.lean`. `Set`, `Set.ofPred`, `Set.Mem`,
  `Set.ext`, `Set.insert`, `Set.singleton` and `Mathlib.Meta.elabSetBuilder`
  give predicate sets and pointwise equivalence.
- `mathlib/Mathlib/Data/Finset/Filter.lean` and
  `mathlib/Mathlib/Data/Fintype/Defs.lean`. Respectively
  `Mathlib.Meta.knownToBeFinsetNotSet` and `Mathlib.Meta.elabFinsetBuilderSetOf`
  require a known finset expectation for the plain builders here.
  There is none for the solutions. The infimum explicitly expects a set.
  `mathlib/Mathlib/Data/Fintype/EquivFin.lean` also has the instance
  `Infinite ℕ`.
- `mathlib/Mathlib/Data/Set/Insert.lean`. `Set.mem_insert_iff` and
  `Set.mem_singleton_iff` give disjunction and singleton equality.
- `mathlib/Mathlib/Data/Multiset/Defs.lean`. `Multiset`,
  `Multiset.Nodup` and `Multiset.card` give lists modulo permutation,
  absence of duplicates and length.
- `mathlib/Mathlib/Data/Finset/Defs.lean`. `Finset`, its `SetLike`
  instance, `Finset.mem_def` and `Finset.subset_iff` give finite sets
  without repetitions and universal inclusion.
- `mathlib/Mathlib/Data/Finset/Card.lean`. `Finset.card` and
  `Finset.card_def` count those elements.
- `mathlib/Mathlib/Order/Interval/Finset/Defs.lean`. `Finset.Icc` and
  `Finset.mem_Icc` give both endpoint inequalities. `s` in the subset
  test is a natural finset. The open namespace is `Finset`.
  `mathlib/Mathlib/Order/Interval/Finset/Nat.lean` gives
  `Nat.instLocallyFiniteOrder` and `Nat.Icc_eq_range'` with length
  $(b+1)\mathbin{\dot{-}}a$ starting at $a$.
- `mathlib/Mathlib/Algebra/Group/Nat/Defs.lean`. `Nat.instCommMonoid`
  uses natural multiplication and 1.
- `mathlib/Mathlib/Data/Fintype/Sets.lean`. `finsetStx` leaves the
  supplied finset as the range of the product.
- `mathlib/Mathlib/Algebra/BigOperators/Group/Finset/Defs.lean`.
  `BigOperators.bigprod`, `BigOperators.processBigOpBinder`,
  `BigOperators.processBigOpBinders`, `BigOperators.bigOpBindersPattern`
  and `BigOperators.bigOpBindersProd` give one binder over that finset.
  `Finset.prod` with the identity multiplies its members.
  `Finset.prod_empty` gives 1.
- `mathlib/Mathlib/Algebra/BigOperators/Group/Finset/Basic.lean`.
  `Finset.prod_insert` for a fresh element and `Finset.prod_singleton`
  give multiplication once per element.
- `mathlib/Mathlib/Order/SetNotation.lean`. `InfSet.sInf` takes a set
  and returns an element of its ambient type.
- `mathlib/Mathlib/Order/Lattice/Nat.lean`. The `InfSet ℕ` instance,
  `Nat.sInf_def`, `Nat.sInf_empty`, `Nat.sInf_eq_zero`, `Nat.sInf_mem`
  and `Nat.sInf_le` give the empty default and attained minimum.
- `mathlib/Mathlib/Data/Nat/Find.lean`. `Nat.findX`, `Nat.find`,
  `Nat.find_spec` and `Nat.find_min'` select a satisfying index no larger
  than any other, given existence.

#### Mathlib real arithmetic, limits and digits

- `mathlib/Mathlib/Data/Real/Basic.lean` redirects to
  `mathlib/Mathlib/Basic/Real/Basic.lean`. There I read `Real`, `ℝ`,
  the real zero, one, addition, multiplication and order instances,
  `Real.instNatCast`, `Real.commRing`, `Real.instIsStrictOrderedRing`,
  `Real.linearOrder`, `Real.instDivInvMonoid` and `Real.instField`.
  These give the ordered real field and its natural map.
- `mathlib/Mathlib/Algebra/Order/Ring/Defs.lean`.
  `IsStrictOrderedRing.toCharZero` supplies characteristic zero here.
- `mathlib/Mathlib/Data/Nat/Cast/Defs.lean`. `instOfNatAtLeastTwo`,
  `Nat.cast_zero`, `Nat.cast_one`, `Nat.cast_two` and `Nat.cast_add`
  identify literals and natural addition in the reals.
- `mathlib/Mathlib/Data/Nat/Cast/Order/Basic.lean`. `Nat.cast_le` and
  `Nat.cast_lt` preserve and reflect order for these casts.
- `mathlib/Mathlib/Algebra/GroupWithZero/Basic.lean`. `div_zero` gives
  zero for a real quotient with denominator zero.
- `mathlib/Mathlib/Order/Filter/Defs.lean` and
  `mathlib/Mathlib/Order/Filter/Tendsto.lean`. `Filter.Tendsto` and
  `Filter.tendsto_def` test inverse images of members of the target filter.
- `mathlib/Mathlib/Order/Filter/AtTopBot/Defs.lean` and
  `mathlib/Mathlib/Order/Filter/AtTopBot/Basic.lean`.
  `Filter.atTop` and `Filter.tendsto_atTop'` specialize to entire natural tails.
- `mathlib/Mathlib/Topology/Defs/Filter.lean`. `nhds` and the
  `Topology` notation `𝓝` use open neighbourhoods of the given point.
- `mathlib/Mathlib/Topology/MetricSpace/Pseudo/Defs.lean`.
  `Metric.tendsto_atTop` gives the positive-error test for natural indices.
  `Real.pseudoMetricSpace` and `Real.dist_eq` give absolute difference.
  `mathlib/Mathlib/Topology/MetricSpace/Basic.lean` gives `Real.metricSpace`.
- `mathlib/Mathlib/Analysis/SpecialFunctions/Log/Basic.lean`.
  `Real.log`, `Real.exp_log`, `Real.log_zero`, `Real.log_one` and
  `Real.log_pos` identify the ordinary log on positive inputs, its extension
  and the positive denominator at 2.
- `mathlib/Mathlib/Analysis/SpecialFunctions/Log/Base.lean`.
  `Real.logb`, `Real.logb_zero`, `Real.logb_one` and
  `Real.natFloor_logb_natCast` give the real base change, the small
  values and the floor identity for natural arguments.
- `mathlib/Mathlib/Data/Nat/Log.lean`. `Nat.log`, `Nat.log_one_right`,
  `Nat.pow_log_le_self` for nonzero input and `Nat.lt_pow_succ_log_self`
  for base greater than 1 bracket the input between successive powers.
- `mathlib/Mathlib/Data/Nat/Digits/Defs.lean`. `Nat.digits`, `Nat.digitsAux`,
  `Nat.digits_zero` and `Nat.digits_eq_cons_digits_div` give the empty
  list and the remainder recursion at base 2.

#### Source searches

The following additional files appeared only in declaration searches.
I read matching lines to locate or distinguish names. No premise depends
on those hits.

- Core matches included `Init/Data/Nat/Lemmas.lean`,
  `Init/Grind/Interactive.lean` and `Lean/Elab/BuiltinNotation.lean`.
- Arithmetic and set matches included `mathlib/Mathlib/Data/Nat/Digits/Lemmas.lean`,
  `mathlib/Mathlib/Data/Nat/Nth.lean`, `mathlib/Mathlib/Data/Set/Basic.lean`,
  `mathlib/Mathlib/Order/OrderIsoNat.lean`, `mathlib/Mathlib/Algebra/Ring/Nat.lean`,
  `mathlib/Mathlib/Algebra/CharZero/Defs.lean` and
  `mathlib/Mathlib/Algebra/CharZero/Infinite.lean`.
- Filter and topology matches included
  `mathlib/Mathlib/Order/Filter/AtTopBot/Tendsto.lean`,
  `mathlib/Mathlib/Order/Filter/AtTopBot/Map.lean`,
  `mathlib/Mathlib/Order/Filter/Germ/Basic.lean`,
  `mathlib/Mathlib/Topology/EMetricSpace/Defs.lean`,
  `mathlib/Mathlib/Topology/EMetricSpace/Weak.lean`,
  `mathlib/Mathlib/Topology/MetricSpace/Dilation.lean`,
  `mathlib/Mathlib/Topology/MetricSpace/Isometry.lean`,
  `mathlib/Mathlib/Topology/MetricSpace/PiNat.lean`,
  `mathlib/Mathlib/Topology/MetricSpace/Pseudo/Constructions.lean`,
  `mathlib/Mathlib/Topology/Instances/PNat.lean`,
  `mathlib/Mathlib/Topology/Instances/Nat.lean`,
  `mathlib/Mathlib/Topology/Instances/Rat.lean`,
  `mathlib/Mathlib/Topology/Instances/Int.lean`,
  `mathlib/Mathlib/Topology/UniformSpace/Real.lean` and
  `mathlib/Mathlib/Topology/Order/Real.lean`.

## Verdict and grading

**refutation-failed**. All ten assigned types match at the specified strengths.
The absence rows are accurate. The answer is full on the stated leading-asymptotic
reading. Only part of the paper's list is stated in the targets.

This verdict concerns statement fidelity under the two mechanical assumptions.
It carries no proof audit, kernel or build check, priority finding, tier or claim of
public acceptance. I checked paper attributions only against the frozen extracts.
The finite search is bounded as recorded. It establishes no asymptotic assertion.
The sharp gap remainder, window location, explicit numerical thresholds and
order of the largest gaps receive no independent warrant from this review.
