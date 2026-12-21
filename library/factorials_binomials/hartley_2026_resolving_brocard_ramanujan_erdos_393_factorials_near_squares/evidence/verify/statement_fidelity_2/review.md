---
name: factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/statement_fidelity_2/review
title: "Statement fidelity for Erdős Problem 393"
desc: |
  The reviewer's report of 2026-12-20 on whether ten Lean targets of
  Hartley's tree say what the claim page, the problem page and four result
  pages say for Problem 393: verdict refuted-as-stated, because the targets
  for Theorem J(b) and Proposition 8.3 state weaker bounds than the sentences
  they were put forward for; the other targets found faithful, and the
  leading-asymptotic question found answered in full.
created: 2026-12-20T04:46:00Z
updated: 2026-12-20T04:46:00Z
---

# Statement fidelity for Erdős Problem 393

***

## Subject and independence

I am the independent statement reviewer. I examined the subject on 2026-12-20 UTC.
I started in a fresh, isolated context. I took no part in writing the claim,
problem, library card or Lean development. I had no access to the authors'
working discussions in this review. I received no excluded communication or
search material. I contacted no one.

The subject was frozen at 2026-12-20T03:57:58Z. I used these two supplied files
in full, unchanged throughout the review.

- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_2/mathematical_subject.md`
- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity/Challenge.lean`

The first is the extraction of the problem Statement, Claim, Covers and the four
result Statements. I refer to its lines as M. The second is the copy of
`palomar/Challenge.lean`. I refer to its lines as C. The external source is
`jon-hartley/brocard-ramanujan-erdos393` at
`d2b5a0b45561d0caf55f986a0fe3ad4dd3765498`, on Lean `v4.35.0-rc2`
with Mathlib at the revision pinned by that source's manifest.

I tested the whole correspondence asserted for the ten targets. I also tested
the absences against all 18 statements. I used the result pages' positive
integer convention for $n\ge2$. I tested signed integers separately. I treated
the leading asymptotic as the requested answer, as Covers specifies.
I compared the formulas, constructed witnesses and tested possible inferences
by hand. All reasoning is here. There was no computational verification or
support code.

In addition to the two files above, I was allowed and read the following.

- `library/factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/assets/statement_fidelity_2/assignment.md` in full.
- `docs/verification.md` in full.
- `docs/anatomy.md`, only “Tiers” and “Problems and claims”.
- `docs/lean_authoring.md`, only “Statement fidelity and data discipline” and
  “Statement fidelity and validation”.
- The relevant pinned library sources listed in Premises. The permitted range
  included Mathlib's required packages. I needed only Mathlib and Lean itself.

I used the extraction in place of the linked pages. I did not follow links or
consult the live pages, ledger, history, other reviews, replay record, paper,
other files of the external tree or outside sources. I ran no Lean or build.
Premises lists the two external facts I take on trust.

## Restatement

### Mathematical claim

For each integer $n\ge2$, take a finite strictly increasing list of positive
integers with product $n!$. Minimize the last entry minus the first, subject to
this difference being at least one. Write $f(n)$ for this minimum and
$g(n)=n-f(n)$. M 7–13 does not specify the factor domain. M 59–64, 90–93,
122–126 and 145–148 fix it for the comparison. Below, $\log$ is natural and
$L=\log_2 n$ when $n>0$.

M 17–45 reports unconditional results. I include the corresponding details
from the four result excerpts below. The conditions within each assertion
still apply.

- D classifies the first two levels. Level one occurs precisely at 2 and 3.
  Level two occurs precisely at 4, 5, 6 and 7. Thus only the first pair of
  indices gives products of two consecutive integers. From 8 on, $f\ge3$.
  The supporting B and C in M 75–78 concern positive $n,x$. The respective
  lists of pairs $(n,x)$ are $(2,1),(3,2)$ and
  $(3,1),(4,2),(5,4),(6,8)$.
- G excludes 3 and 5 as values everywhere on the domain. Only 8 can give 4.
  Together with D this gives $f(n)\ge6$ for $n\ge9$.
- F excludes every fixed interval length eventually for products of at least
  two distinct integers. Thus $f$ tends to infinity. The rate says that for
  every $\epsilon>0$, eventually $f(n)\ge(1/23-\epsilon)\log n$.
- H gives $\liminf f(n)/n\ge0.0892$ in the claim. M 128–130 gives the slightly
  larger $c_0=0.13067/1.464$. Also $f(n)>n/100$ for every $n\ge10^{13}$.
- I gives $g(n)=O(n^{1-c_1}\log n)$ with $c_1=c_0$, hence $f(n)/n\to1$.
  It also gives $f(n)\ge0.98n$ for every $n\ge10^{100}$. Its supporting
  Proposition 8.3 says that a set of integers in $[a,b]$ with product $n!$
  requires $b-a\ge n-s_2(n)-\log_2 b$. Here $s_2$ counts binary ones.
- J(a) gives $g(n)\ge k$ whenever $k\ge3$, $n+1=k!r$ and the integer quotient
  is 1 or at least $k+1$. Thus $g$ is unbounded. Infinitely often it is at
  least $(1+o(1))\log n/\log\log n$. M 152–155 specifies $n=k!-1$ and also
  gives lower density at least $1/k!$ for $g(n)\ge k$ at each fixed $k$.
- J(b) gives $g(n)\le2L+\log_2 L+1$ eventually. The elementary factorization
  gives $g(n)\ge2$ for $n\ge3$. M 157–163 also puts $b<n^2/7$ for the stated
  windows of distinct factors with $b-a\le n-2$ for large $n$.

Covers asks for $f(n)\sim n$. It also credits the first level and two sides
of the gap estimate. It leaves the maximal gap order open.

### Lean objects

All local names below belong to `BrocardErdos` in C. Naturals include zero.
The factorial starts at 1 and multiplies by $n+1$ at each successor.
A `Finset ℕ` has no repetitions. Its `card` counts its elements. The product
here multiplies each member once, with empty product 1. Subset means that
every member lies in the indicated set. Both endpoints of `Finset.Icc` count.

- `SpreadProduct` (C 31–32) takes naturals $N,m$. Some finite set of at least
  two naturals has product $N$. For some natural $a$, each member $x$ satisfies
  $a\le x\le a+m$.
- `IsWindow` (C 35–37) takes naturals $n,K$. Some finite set of at least two
  naturals has product $n!$. For some natural $a\ge1$, every member satisfies
  $a\le x\le a+K$.
- `f393` (C 40) takes the natural infimum of the set of all $K$ satisfying
  this second condition. Write $F(n)$ for the result and $W_n$ for the set.
  $F(n)$ is the least member of $W_n$ when nonempty and zero otherwise.
  In the next list, “fits at $K$” means the first condition with $N=n!$.

### The ten types in ordinary mathematics

1. `spread_one` (C 62). For every natural $n$, fitting at 1 is equivalent
   to $n=2$ or $n=3$.
2. `spread_two` (C 66). For every natural $n$, fitting at 2 is equivalent
   to $2\le n\le7$.
3. `factorial_eq_two_consecutive` (C 50–51). The set of all natural $n$ for
   which some natural $x$ satisfies $n!=x(x+1)$ is exactly $\{2,3\}$.
4. `factorial_eq_three_consecutive` (C 55–56). The analogous set for
   $n!=x(x+1)(x+2)$ is exactly $\{3,4,5,6\}$.
5. `spread_eventually_false` (C 70). For every natural $K$ there is a
   natural $N$ such that no natural $n\ge N$ fits at $K$.
6. `f393_div_tendsto_one` (C 74). For every real $\epsilon>0$ there is a
   natural $N$ such that every natural $n\ge N$ satisfies
   $|F(n)/n-1|<\epsilon$ in the reals. The quotient at zero is zero.
7. `f393_le_of_dvd` (C 79–80). For all naturals $k,n,r$, if $3\le k$,
   $n+1=k!r$ and either $r=1$ or $k+1\le r$, then $F(n)\le\max(n-k,0)$.
8. `f393_gap_unbounded` (C 84). For every natural $C$ there is a natural
   $n$ with $F(n)+C<n$.
9. `f393_gap_upper` (C 88–89). For every positive real $\delta$ there is
   a natural $N$ such that for all natural $n\ge N$,
   $n\le F(n)+(2+\delta)\log_2 n$ in the reals. The log is extended by
   zero at zero.
10. `two_adic_window` (C 94–96). For all naturals $n,a,b$ and every finite
    set $S$ of naturals, assume $1\le a\le b$, every member lies in $[a,b]$
    and the product is $n!$. Then
    $n\le(b-a)+\lfloor\log_2 b\rfloor+2+s_2(n)$.
    There is no size condition on $S$.

## Findings by assignment row

| Row | Finding |
| --- | --- |
| 1. D, first level | Faithful. A width of one must be attained exactly. |
| 2. D, second level | Faithful together with row 1. Alone it classifies widths at most two. |
| 3. B and C | Faithful after recovering the unique positive starting points from the sets of indices. |
| 4. F, divergence | Faithful. Each fixed width has its own cutoff. |
| 5. F, rate | No target states the rate. Row 6 implies it. |
| 6. I, limit | Faithful. The real quotient tends to one. |
| 7. I, error and explicit bound | Neither is stated. Row 11 implies the error estimate with the elementary upper bound on $f$. The cutoff $10^{100}$ is absent. |
| 8. Proposition 8.3 | Weaker on positive integer windows. The conclusion allows two extra units. The endpoint hypotheses are explicit in Lean. |
| 9. J(a), bound and unboundedness | Both faithful. The quotient alternatives are exact. |
| 10. J(a), subsequence and density | Neither is stated. Both follow from the quotient bound. |
| 11. J(b) | Weaker. The excess over $2L$ is bounded by $\delta L$ eventually for each fixed $\delta>0$. The stated $\log_2 L+1$ allowance and the window location are absent. |
| 12. G, H, Propositions 8.1 and 8.4 | No target states them. Row 6 implies the asymptotic part of H. |
| 13. Problem Statement under Covers | Full answer on this reading. The ratio limit alone supplies the requested leading term. |

## Findings on the twelve questions

### 1. The function

A single factor would force $a_1=a_1+m$, hence $m=0$. The lower bound on
$m$ rules that out. Sorting a finite set gives a strictly increasing list.
Conversely, taking the entries of such a list as a set preserves the product.
An empty list has no endpoints.

Let $u,v$ be the least and greatest factors. In a positive Lean window,
$a\le u<v\le a+K$, so $1\le v-u\le K$. Conversely, use $a=u$ for every
$K\ge v-u$. This proves equality of the minima whenever they exist.
It does not identify exact spans with all containing widths. For example,
$2!=1\cdot2$ fits at 2 but has no positive factorization of exact span 2.

I tried removing positivity. Zero would annihilate the product. All-negative
factors must occur in even number. Reflecting them preserves product and
span. Mixed signs can repeat an absolute value, so simply taking absolute
values would be unsafe. Write the extremes as $-u,v$ with $u,v\ge1$. Then

$$
n!\le u!v!<(u+v)!.
$$

Each side of zero contributes at most its full factorial. The strict step
follows from $\binom{u+v}{u}>1$. Thus the span exceeds $n$. For $n\ge2$,
the positive list $1,\ldots,n$ already has smaller span. So allowing signed
integers changes neither the minimum nor existence at a given containing
width. Integrality matters. If arbitrary positive reals were allowed, the
positive root of $x(x+1)=n!$ would give width 1 for every $n$. The result
pages consistently specify integers.

### 2. The empty case

$0!=1!=1$. Two distinct positives have product at least 2. Even with signs,
all absolute values would have to be 1. The only distinct pair then has
product $-1$. For $n\ge2$, the list above proves nonemptiness. Hence $W_n$
is empty exactly at 0 and 1. The mathematical minimum there is undefined.
`Nat.sInf_empty` gives $F(0)=F(1)=0$. Elsewhere `Nat.sInf_mem` and
`Nat.sInf_le` give an attained least width, at least 1. Unboundedness above
of the set of widths causes no problem.

No reviewed assertion owes its truth to the default. The spread types do
not use $F$. The two eventual statements using $F$ can start at 2 or later.
The quotient condition forces $n\ge5$. The one small witness to the gap
inequality is dispensable, as shown in item 8. The other types do not use $F$.

### 3. The predicates

For $N=0$, the set $\{0,1\}$ works for `SpreadProduct` at width 1. A
positive window cannot represent zero. For $N=n!>0$, zero cannot be a
member. Even if the left endpoint is zero, moving it to the least member
keeps all factors in the interval. The reverse implication uses the same
positive window. Thus for all natural $n,K$,

$$
\mathrm{SpreadProduct}(n!,K)
\iff \mathrm{IsWindow}(n,K)
\iff (n\ge2\ \land\ F(n)\le K).
$$

The last step uses attainment and enlargement of a window. Omitting $n\ge2$
fails already at $(n,K)=(1,1)$. Every spread test there fails but $0\le1$.
No width zero works at any $n$.

### 4. The levels

A successful width 1 forces exactly the two endpoints. It gives $f=1$ by
minimality. Width 2 allows missing endpoints. It gives $f\le2$ on the
domain. At $n=2,3$ the products $1\cdot2$ and $2\cdot3$ witness the overlap.
Subtracting the first success set from the second gives exactly $4,5,6,7$.
At 0 and 1 both tests fail and neither Lean value is 1 or 2.
In particular $f\ge3$ for $n\ge8$.

One can also finish the second classification without the first target by
ruling out adjacent pairs at the four remaining indices. In order, the
factorials $24,120,720,5040$ lie strictly between $x(x+1)$ and
$(x+1)(x+2)$ for $x=4,10,26,70$, respectively. This extra check is needed
if no first-level exclusion is used. The second biconditional by itself is
a test for a sublevel set.

### 5. B and C

The set builders bind natural $n$. In each factorial equality, natural
multiplication and addition determine the type of $x$. The right sides are
sets of indices, with membership given by disjunction. They say both
existence and exclusion. With $x=0$ the product is zero. With $x\ge1$ its
minimum is 2 or 6, so $n=0,1$ cannot enter. Each product increases strictly
with positive $x$. Substitution of $1,2$ gives $2,6$ for B. Substitution of
$1,2,4,8$ gives $6,24,120,720$ for C. Thus there are no missing or extra
pairs. The negative consecutive pair starting at $-x-1$ gives the same
product as the positive pair starting at $x$. It adds no index to the
consequence about consecutive integers. Thus the answer to the question
about infinitely many such indices is no.

### 6. Divergence

On replacing $N$ by $\max(N,2)$, C 70 reads
$\forall K\in\mathbb N\ \exists N\ \forall n\ge N,\ f(n)>K$.
It excludes all smaller spans at once. Every real threshold is dominated by
a natural one. Conversely divergence gives that exclusion for each $K$.
This also works for intervals with real endpoints, since the span of integer
factors is integral. Item 1 handles signs. The threshold depends on $K$.
One common threshold for all $K$ would contradict the available width $n-1$.
No dependence yielding the stated logarithmic rate is specified in C 70.
For instance, a sequence growing as $\lfloor\sqrt{\log n}\rfloor$ would
eventually exceed each fixed width while missing that rate.

### 7. The limit

In C 74 the numerator is explicitly real. The homogeneous division instance
and natural cast make the denominator real too. The index stays natural.
There is no integer rounding. `div_zero` gives value zero at $n=0$.
At $n=1$ the numerator is zero. Neither term affects a tail.

`Filter.Tendsto` asks that the preimage of every neighborhood of the real
number 1 belong to the natural tail filter. By `Metric.tendsto_atTop` and
`Real.dist_eq` this is precisely the epsilon statement in the restatement.
It concerns every term beyond a cutoff, with no averaging or exceptional set.
It gives the leading asymptotic directly.

### 8. J(a)

For $k\ge3$, $k!=k(k-1)!\ge2k$. In either quotient case,
$n\ge k!-1\ge2k-1\ge5$ and $n-k\ge k-1$. Natural subtraction is exact here.
Writing the positive quotient as a variable is equivalent to the divisibility
condition. It excludes exactly the intervening quotients $2,\ldots,k$ among
positive ones.

Both branches have witnesses. For $k=3$ they include $n=5$ and $n=23$
with $r=1,4$. In general the list $k+1,\ldots,n+1$ has product
$(n+1)!/k!=r n!$. Keep it for $r=1$. Otherwise remove the member $r$,
which lies in the list. At least two entries remain. This constructs the
required span at most $n-k$ and checks the endpoint $r=k+1$ as well.

C 84 says the ordinary gap strictly exceeds each natural bound. At $n=0$
the inequality is impossible. At $n=1$ it holds only for $C=0$. Apply the
type at $\max(C,1)$ to force a witness in the domain. Conversely unbounded
gaps give all the witnesses in C 84. Natural bounds suffice for real bounds.
Taking $r=1$ and $k>\max(C,2)$ in C 79–80 independently gives the same
consequence. This is unboundedness above, with no claim of eventual divergence
of the gap.

For fixed $k\ge3$, among $2\le n\le X$ the progression $n=k!r-1$ contributes
at least $\lfloor(X+1)/k!\rfloor-(k-1)$ indices. Only $r=2,\ldots,k$ were
discarded. Dividing by $X$ gives the stated lower density. For smaller
nonnegative $k$, $g(n)\ge2$ from $n=3$ suffices. Along $n=k!-1$,

$$
k\log k-k+1=\int_1^k\log t\,dt\le\log(k!)\le k\log k.
$$

Thus $\log n\sim k\log k$ and $\log\log n\sim\log k$. The lower bound $k$
has the stated asymptotic size along infinitely many distinct indices.
Neither consequence has its own type here.

### 9. J(b)

`Real.logb 2 n` is $\log(n)/\log(2)$ on real casts, with positive
denominator. At zero it is zero by convention. It is also zero at 1.
The real left side, real $\delta$ and real logarithm make the sum and
comparison real. Thus $F(n)$ is cast before adding. Moving it to the other
side uses ordinary real subtraction. On $n\ge2$ the resulting statement is

$$
\forall\delta>0\ \exists N_\delta\ \forall n\ge N_\delta,\qquad
g(n)\le (2+\delta)L.
$$

This is equivalent on the tail to $\limsup g(n)/L\le2$.
The printed allowance over $2L$ is $\log_2 L+1=o(L)$, so the printed
bound implies this one. The reverse comparison fails. There is no control
on $N_\delta$ as $\delta$ decreases. See Strongest attack. There is no
statement about the location $b<n^2/7$ of all the eligible windows either.

The location sentence in M 161–163 needs the convention of at least two
factors. If it allows a singleton, take $S=\{n!\}$ and $a=b=n!$.
For every $n\ge2$ the width is $0\le n-2$, yet $b\ge n(n-1)>n^2/7$.
This tests the wording of the result excerpt. It does not affect the
minimum, which already excludes singletons.

Taking $\delta=1$ gives the eventual $O(\log n)$ upper bound. The list
$2,\ldots,n$ has at least two entries exactly when $n\ge3$. It gives the
other side $g(n)\ge2$ there. Hence the combined inequality warranted by
these statements for each fixed $\delta>0$ is eventually

$$
n-(2+\delta)L\le f(n)\le n-2.
$$

### 10. Proposition 8.3

C 94–96 quantifies over arbitrary subsets of the closed interval.
It requires neither endpoint to occur. The implicit $n,a,b$ are universal.
The conditions $1\le a\le b$ ensure $b>0$ and exact subtraction $b-a$.
The binary digits are successive remainders on division by 2, least
significant first. Each is 0 or 1. Their sum counts ones. The list for
zero is empty and sums to zero. For $q=\mathrm{Nat.log}\ 2\ b$,
$2^q\le b<2^{q+1}$. Thus $q=\lfloor\log_2 b\rfloor$, including at $b=1$.

Put $D=b-a$ and $T=n-s_2(n)-D$ in ordinary integers. The page requires
$T\le\log_2 b$, exactly $T\le q$. Lean requires $T\le q+2$.
Rounding costs nothing here. The extra 2 allows both $q+1$ and $q+2$.
In real width units Lean lowers the printed lower bound by
$2-(\log_2 b-q)$. In integer width units the two cutoffs differ by exactly
two before imposing $D\ge0$. For example $n=8,a=6,b=8$ gives $T=5,q=3$.
The relaxed numerical test accepts equality and the page test rejects it.
These numbers separate the conclusions only. No subset there has product $8!$.

M 136–139 does not expressly require positive ordered integer endpoints.
On the surrounding convention of positive integer windows the hypotheses
agree for $n\ge2$. Lean also covers $n=0,1$ if the surrounding domain
restriction was intended to carry over.
Taken literally for wider classes of intervals, the page needs care.
For positive factors, one can tighten to their integer extrema for a nonempty
set. Enlarging the interval only increases $D+\log_2 b$ for $b>0$.
With integral endpoints and $b\ge1$, signed factors spanning zero already
force $D>n$ by item 1. If all are negative, their maximum magnitude $u$
satisfies $u!\ge n!$, so $u\ge n$ for $n\ge2$ and $D\ge u+1$.
These are extra arguments outside the Lean hypotheses. For $b\le0$ the
ordinary real logarithm is undefined. Even $0<b<1$ can cause trouble if
real endpoints and signed factors are allowed. For $n=2$ the set
$\{-2,-1\}$ in $[-2,1/16]$ has product 2 but width $33/16<1-(-4)=5$.
The comparison above uses integer windows.

The empty set is allowed by both set formulations. Its product 1 forces
$n=0$ or 1, and $n-s_2(n)=0$ then. A singleton must be $\{n!\}$.
It is allowed even for $n\ge2$, for example $\{2\}$ with $a=b=2$.
These cases do not turn C 94–96 into a statement about the minimum over
such small sets. The count in Weakest steps covers singletons too.

### 11. Search for other targets and check of descriptions

I checked the remaining eight types in C for omitted clauses.

- `brocard_ramanujan` (45–46) states the square classification A behind D
  by its $n$ values. The nonnegative roots of $25,121,5041$ recover
  $5,11,71$. This is additional background coverage.
- `pow2_window` (101–104) concerns only $n=2^r$ and $b-a+3\le2^r$.
  It gives $b\ge2n$ and $a\ge n+3$. These are lower bounds. It supplies
  neither the J(b) location nor G nor the conjectured order of large gaps.
  Its label “Proposition 8.8” does not identify Conjecture 8.8 in M 174.
- `factorial_mul_factorial_near` (110–112) and
  `factorial_mul_factorial_finite` (117–119) concern products of two
  factorials. `dabrowski_log` (126–127) and `dabrowski_le` (132–133)
  concern $n!+a^2=y^2$. `large_prime_factorial_add_one` (137–139) and
  `large_prime_factorial_sub_one` (142–144) concern prime factors of
  $n!+1$ and $n!-1$. None states a missing row.

In particular there is no Proposition 8.1 bound for pairwise coprime
positive integers $u,d,v$ with $u+d=v$. M 100–110 sets all three weights
to zero at zero. It sets $\gamma_\pm(1)=-1/2$ and for $k\ge2$ uses
$0.309(k-2)$ and $0.155(k-2)$ for $\gamma_+$ and $\gamma_-$ respectively.
It uses $\kappa(k)=\min(0,k/3-1)$ for $k\ge1$. The cost is $-3$ at 2 and 3.
At larger primes it is
$\gamma_+(v_p(u))+\gamma_-(v_p(v))+\kappa(v_p(d))$.
Neither bound on the sum of costs times $\log p$ appears in C.
The bound is $\max((\log v)/3,10)+2.333$ in both orientations of the weights.

For Proposition 8.4 take a set of integers in $[a,b]$ with $a\ge1$ and
product $n!$. Write $d=n-1-(b-a)$ and $j=b-n$.
No target states $j\ge0$ in that generality or the divisibility of
$\binom bn$ by $\prod_{i=1}^d(j+i)$ when $d\ge1$. Neither
$d-s_p(d)\le(p-1)\lfloor\log_p b\rfloor$ for all primes $p$ nor
$n-(b-a)\le\log_2 b+s_2(d)+1$ occurs. The argument of the digit sum in
C 96 is $n$. Proposition 8.4 uses the saving $d$. The absence findings
concern the supplied file only.

The module description at C 17–23 uses containment. This preserves the
minimum with at least two factors. Without that condition a singleton would
always work at zero. The `SpreadProduct` and `IsWindow` comments match their
types. Calling `f393` a least width needs $n\ge2$. The B, C and first D
comments say “only” although the types also assert existence. The second
D comment correctly describes fitting. F names divergence alone in its
formula. I explicitly says “limit form”. The two J(a) comments match
their respective parts. J(b) explicitly says “weak form” in C 87.
The assignment row and Claim contain no such qualification. The 8.3
comment prints the actual $+2$ but does not flag the loss against M.
“A window ... whose elements multiply” can suggest the entire interval.
The type allows a subset, as in $\{1,3,8\}$ inside $[1,8]$ for $4!$.
The same distinction applies to the nearby power-of-two comment, where
“above” would overstate the conclusion if read strictly. The actual lower
bound on $a$ is inclusive. A heading or a remark on proof provenance
cannot supply an omitted conclusion.

### 12. Coverage of the Claim sentences

The introductory attribution and the last sentence identifying the four
library pages concern the source. The four excerpts are present. No named
target assumes a conjecture. This says nothing about the provenance of
proofs. D and its consequence are covered in full. G has no classification
here. F has its divergence, I its limit, J(a) its exact implication and
unboundedness. H has no direct target. J(b) and the resulting two-sided
display have the weaker lower bound on $f$ in item 9. No target states the
full numerical conjunction in M 23–39.

Several missing formulas are mathematical consequences. By C 74,
$f(n)>n/2$ eventually. Since $n/\log n\to\infty$, this gives F's rate.
It also gives H's asymptotic lower bound in both versions.
Indeed $1.464\cdot0.0892=0.1305888<0.13067<1.464$.
The claim rounds down the page's constant. The bound $2\le g(n)\le3L$
eventually gives I's error term since $0<c_1<1$.
Conversely that error term suffices for the stated limit since
$n^{-c_1}\log n\to0$. Item 8 gives the other two J(a) consequences.
An unspecified cutoff cannot certify $10^{13}$ or $10^{100}$. G's exclusions
are universal. Eventual avoidance of fixed widths leaves an uncontrolled
initial segment.

## Covers and scope

1. **Reading of the question, M 47–48.** The question is open-ended.
   It specifies no error term, maximal order or table of all values.
   A leading equivalent is a defensible precise reading. The targets answer
   that reading.
2. **Full answer, M 48–50.** Yes. C 74 gives $f(n)\sim n$, C 62 decides
   $f(n)=1$, and C 79–84 gives lower bounds on an explicit family and
   unboundedness. The elementary factorization gives $g\ge2$ for $n\ge3$.
   C 88–89 gives the upper side for every fixed $\delta>0$. Both sides are
   present at the level of precision stated in this Covers sentence.
3. **Largest gaps and conjecture, M 50–52.** Accurate against M 152–175.
   Unboundedness and $O(\log n)$ both follow. Even the lower bound along
   $k!-1$ leaves a factor of order $\log\log n$ between the available
   scales. No target states the conjectured $O(\log n/\log\log n)$ upper
   bound. “Open” here means left undecided by these statements. I make
   no finding on the state of the literature.
4. **Threshold, M 52–53.** M 163 expressly reports no threshold. I cannot
   independently check that report about the paper. The Lean upper bound
   also has no numerical cutoff. It allows a different cutoff for each
   $\delta$. It does not assert existence of a cutoff for the exact J(b)
   inequality.

**Scope is full for the problem on the stated reading.** The coverage of the
list of results is partial. In particular, full scope does not certify the
printed secondary terms or any explicit threshold. The problem as extracted
makes no extra definite demand that would require them.

## Exact wording for the covered results

M reports what the paper claims. A report of that claim can be accurate even
where the Lean statement is weaker. The quotations below are the affected
sentences. Each replacement states the corresponding Lean coverage. They
do not change what the paper is reported to claim.

**Introduction, M 21.**

> Its statements about $f$ are these.

Replacement. “The paper makes the following claims for $n\ge2$. The separate
Lean statements cover the parts specified below.”

**G, M 26–27.**

> Theorem G: $f(n)\ne3$ and $f(n)\ne5$ for every $n$, and $f(n)=4$ only for $n=8$.

Replacement. “No supplied target states Theorem G for $n\ge2$.”

**F, M 28.**

> Theorem F: $f(n)\to\infty$, with $f(n)\ge(1/23-o(1))\log n$.

Replacement. “The target for Theorem F states $f(n)\to\infty$. Its logarithmic
lower bound follows separately from the ratio limit.”

**H, M 29.**

> Theorem H: $f(n)\ge(0.0892-o(1))\,n$, and $f(n)>n/100$ for $n\ge10^{13}$.

Replacement. “The ratio limit implies $\liminf f(n)/n\ge0.13067/1.464$.
No target states Theorem H or supplies its cutoff $10^{13}$.”

**I, M 30–31.**

> Theorem I: $f(n)=n-O(n^{1-c_1}\log n)$ with $c_1=0.13067/1.464$, so $f(n)/n\to1$; and $f(n)\ge0.98\,n$ for $n\ge10^{100}$.

Replacement. “The target for Theorem I states $f(n)/n\to1$. The gap upper
bound with the elementary factorization implies the stated error term.
No target gives the $0.98n$ bound from $10^{100}$.”

**J(a), M 32–34.**

> Theorem J(a): if $k\ge3$ and $k!$ divides $n+1$ with quotient $1$ or at least $k+1$, then $f(n)\le n-k$; so $n-f(n)$ is unbounded, and it is at least $(1+o(1))\log n/\log\log n$ for infinitely many $n$.

Replacement. “For $k\ge3$ and $n+1=k!r$ with $r=1$ or $r\ge k+1$,
the target gives $f(n)\le n-k$. Another states that $n-f(n)$ is unbounded.
The lower bound along $n=k!-1$ and the density estimate follow by further
argument.”

**J(b), M 35–36.**

> Theorem J(b): $n-f(n)\le2\log_2n+\log_2\log_2n+1$ for all sufficiently large $n$.

Replacement. “For every real $\delta>0$ there exists $N_\delta\ge2$ such
that $n-f(n)\le(2+\delta)\log_2 n$ for every integer $n\ge N_\delta$.”

**Combined bound, M 38–39.**

> With the factorization $n!=2\cdot3\cdots n$ this reads $n-2\log_2n-\log_2\log_2n-1\le f(n)\le n-2$ for large $n$.

Replacement. “Using $n!=2\cdot3\cdots n$, for each fixed $\delta>0$ we get
$n-(2+\delta)\log_2 n\le f(n)\le n-2$ for all sufficiently large $n$.”

**Supporting result, M 136–139.**

> If $n!$ is the product of a set of integers in $[a,b]$, then $b-a\ge n-s_2(n)-\log_2b$, where $s_2(n)$ is the number of ones in the binary expansion of $n$.

Replacement. “Let $n,a,b$ be natural numbers with $1\le a\le b$. If a set
of integers in $[a,b]$ has product $n!$, then
$b-a\ge n-s_2(n)-\lfloor\log_2 b\rfloor-2$, where $s_2(n)$ counts binary ones.”

**Window location, M 161–163.**

> The same part locates the windows: when $n!$ is a product of distinct integers in $[a,b]$ with $b-a\le n-2$, it states $b<n^2/7$.

Replacement. “Read the location claim for sufficiently large $n$ and
windows $[a,b]$ of width at most $n-2$ containing at least two distinct
positive integers with product $n!$. The claimed conclusion is $b<n^2/7$.
No supplied target states this location bound.”

**Covers, M 52–53.**

> The bound of Theorem J(b) holds from a point that the paper does not give.

Replacement. “The result page reports no numerical threshold for Theorem
J(b). The Lean target gives an unspecified threshold for each fixed
$\delta>0$ in the weaker bound above.”

## Checklist

These findings concern statement correspondence and my deductions. They do
not evaluate the external proofs.

### Erdős checklist

1. **Quantifiers and scope. Partial match.** D and B/C have exact exception
   sets. F and I apply to all sufficiently large indices. J(b) gives a limsup upper bound with
   a parameter, without the printed remainder. The two fixed thresholds
   are absent.
2. **Circularity. Clear in this comparison.** Existence and attainment use
   an explicit list and natural order. Neither uses a growth conclusion.
   No induction assumes its own termination.
3. **Model and convention changes. Mixed.** The signed, positive and
   containment conventions give the same minimum where defined. The default
   is harmless. Proposition 8.3 restricts endpoints and loses two units.
4. **Finite and statistical overreach. Clear.** The small products identify
   witnesses for already specified indices. No samples or averages support
   a universal conclusion.
5. **Uniformity. Mismatch in J(b).** A different threshold for each positive
   $\delta$ cannot control the required shrinking excess. No fixed cutoff
   follows from a limit alone.
6. **Extremal conclusions. Clear on the domain.** Attainment was checked in
   exact span units. Empty sets were separated. Unbounded gaps say nothing
   about a sharp growth order. They rule out a maximum.
7. **Consequences and composition. Partial match.** The first-level
   consequence, density, subsequence and asymptotic implications follow.
   The printed two-sided bound requires the stronger J(b) input.
8. **Computation. Inapplicable.** The argument is analytical and uses only
   hand calculations. There is no numerical search or certification routine.
9. **Reproduction. Inapplicable.** No computational result or rerun claim
   supports this verdict. Replay is a stipulated boundary.
10. **Source and verdict fidelity. Mismatch identified.** C 87 labels a weak
    form and C 96 includes $+2$. The associated rows do not specify those
    losses. Quotations are from M. No verifier ruling is inferred.

### Shared canonical failure modes

| Mode | Finding |
| --- | --- |
| Almost all upgraded to all | Clear. The tails include every later index. Density is a separate consequence. |
| Induction assuming termination | Inapplicable. No such induction is used. Successive binary quotients strictly decrease while positive. |
| Probability or averages used as proof | Inapplicable. The progression count is deterministic. |
| Circular use of an equivalent statement | Clear. The predicate equivalence was proved from the factors and the minimum. |
| Density exceptions dropped | Clear. The count subtracts all $k-1$ excluded positive quotients. |
| Finite checks used beyond their coverage | Clear. Small witnesses supply existence only at the named indices. The exclusions elsewhere come from the types under comparison. |
| Relaxed or averaged convergence | Clear for I. The quotient uses the attained minimum itself on the entire tail. |

### Shared named patterns

| Pattern | Finding |
| --- | --- |
| Model-class transport instead of entailment | No axiom extension is being classified. The relevant transfer between the two window predicates was proved in both directions. |
| Uniformity over an infinite family asserted from finitely many instances | No finite extrapolation. The separate uniformity problem is the dependence of $N_\delta$ on $\delta$. |
| Extremal claims in the claim's own units | Checked. Width is greatest minus least. The real ratio uses $n$ itself. The two missing units in 8.3 are integer width units. |
| Consequence sentences as claim surfaces | Checked separately. The combined lower bound on $f$ loses precision just as J(b) does. |
| Carry hypotheses used by a quantified argument | Checked. Positivity, distinctness, size, membership, endpoint order, quotient cases and tail restrictions were retained where used. |
| A composition inherits its unproved premises | Defect for full correspondence. Substituting C 88–89 into the printed combined inequality leaves its secondary term unsupported. C 96 also cannot be quoted at the sharper strength. |
| Reproducibility notes are claims | Inapplicable. No such notes in the mathematical claim are used. |
| Verifier quotations are claims | Inapplicable. Standing and prior verdicts are outside the extraction. |
| Verdict words spelled in full | Observed. The one verdict appears in full below. |
| Certified-bracket functions fail loudly | Inapplicable. No bracket routine or iteration cap occurs. |
| A harness leg with no failing input is decoration | Inapplicable. There is no harness. Item 10 and Strongest attack give separating tests for the inequalities. |
| A gate that reads caches instead of re-running is defective | Inapplicable. No gate or cached output was used to establish correspondence. |

There are no correlated observations or statistical inferences. No claim of
coverage rests on a statement digest, numerical table or generated summary.

## Weakest steps

1. **Passing from existence to a level.** For any admissible set, shrink
   the interval to its two extremes. Its span is a positive integer and
   remains admissible. Every enlargement from the same left endpoint works.
   A nonempty $W_n$ is therefore exactly the tail starting at its least
   member. For $m\ge1$, membership at $m$ and failure at $m-1$ together
   characterize $F(n)=m$. Both sides are false for an empty $W_n$. This
   explains why C 66 must be combined with an exclusion at width 1.
2. **The two units in 8.3.** I checked whether the product condition
   could account for the discrepancy. Count powers of 2 independently.
   If $n=\sum_i e_i2^i$ with binary digits $e_i$, double counting gives
   $$
   v_2(n!)=\sum_{j\ge1}\lfloor n/2^j\rfloor
   =\sum_i e_i(2^i-1)=n-s_2(n).
   $$
   In a positive interval of width $D$, multiples of $2^j$ are spaced by
   $2^j$. At most $\lfloor D/2^j\rfloor+1$ can occur and none occur for
   $j>q$. Thus $v_2(\prod S)\le D\sum_{j=1}^q2^{-j}+q\le D+q$.
   The sum is zero at $q=0$. This proves the sharper inequality on the
   common domain by an additional argument. It explains why a search for
   an actual factorial counterexample there would fail. The Lean conclusion
   still permits two more units.
3. **What follows from the gap estimates.** For $n\ge3$ the factors from
   2 to $n$ give nonnegative gap. Fixing just $\delta=1$ bounds that gap
   eventually by $3\log_2 n$. Dividing through by $n$ squeezes
   $1-f(n)/n$ to zero. Hence the full leading answer survives even if
   one uses the weaker gap estimate in place of the independent limit
   target. This argument never varies $\delta$ with $n$.

## Strongest attack

I tried to recover the printed J(b) by setting
$\delta=(\log_2 L+1)/L$. That substitution needs $n\ge N_{\delta(n)}$.
The target gives no such comparison. Integrality does not rescue it.

For $n\ge2$ consider the integer sequence
$h(n)=\lfloor2L+\sqrt L\rfloor$. For each fixed $\delta>0$ it satisfies
$h(n)\le(2+\delta)L$ once $L\ge\delta^{-2}$. Yet at $n=2^{4^m}$ for every
integer $m\ge3$, it is $2L+2^m$, strictly above $2L+2m+1$.
Indeed $2^3>7$ and doubling preserves $2^m>2m+1$.
Even $n-h(n)$ is eventually positive and asymptotic to $n$.

This separates the two quantitative conclusions. The example tests the
inference alone. I make no claim that $h$ arises from factorials.
The separation refutes correspondence at the stated precision.
The general error is to replace a fixed positive tolerance by a prescribed
vanishing one without a bound on the cutoff.
The same error would affect the lower endpoint of the combined display.
The separate 8.3 discrepancy is visible after exact integer rounding.

## Premises

No native corpus claim is consumed. I checked M including its consequences
and found no omitted ledger row. No standing check, pending dependency or
batch order applies. This is one review with no earlier cycle or computation
to reproduce. I use the definitions independently of any theorem claimed
about them.

I take exactly two facts about the external work as given.

1. The supplied C is `palomar/Challenge.lean` of the external source and
   commit identified in Subject and independence.
2. The theorems proved by that tree's `Solution.lean` have the types written
   in C. Every definition reached by those statements is the same in both.

I read C in full, including the comments. I checked its three definitions
and the ten types at the lines in Restatement. For the remaining eight I
checked only the coverage issues in item 11. The proof placeholders supply
no evidence here. I read no solution proof. The stated hypotheses of each
implication are retained as hypotheses.

### Source reading and specialization

The following references are to the supplied revisions on the examination
date. In each entry I read the indicated definitions, notation, instance
fields or relevant elaborator branches. For every lemma cited I checked
the statement and its specialization. I did not independently verify
library proofs. Anonymous instances are identified by class and type.
The lists give the files used for interpretation. Searches for declaration
locations supplied no other premises.

#### Lean source root

- `Init/Prelude.lean`. `Nat`, `Nat.zero`, `Nat.succ`, `Nat.le`, `Nat.lt`,
  `Nat.add`, `Nat.mul`, `Nat.pow`, `Nat.pred`, `Nat.sub`, `Nat.div`,
  `Nat.mod` and `Nat.mod_lt`. I used `instOfNatNat`, `instLENat`,
  `instLTNat`, `instAddNat`, `instMulNat`, `instNatPowNat`, `instSubNat`,
  `Nat.instDiv` and `Nat.instMod`. Also `GE.ge`, `GT.gt`, `instHAdd`,
  `instHSub`, `instHMul`, `instHDiv`, `instHMod`, `instHPow` and `instPowNat`.
  These fix the natural operations and homogeneous operator choices.
- `Init/Notation.lean`. The infixes and macros for `Eq`, `LE.le`, `LT.lt`,
  `GE.ge`, `GT.gt`, `Membership.mem`, `HAdd.hAdd`, `HSub.hSub`,
  `HMul.hMul`, `HDiv.hDiv` and `HPow.hPow`. Equality has precedence 50.
- `Init/Core.lean`. The `⊆` notation for `Subset`. The finset membership
  test below fixes its meaning.
- `Init/BinderPredicates.lean`. The bounded universal and existential
  macros, `satisfies_binder_pred%` and predicates for `≥` and `∈`.
  The bounded universal gives an implication.
- `Init/NotationExtra.lean`. Brace macros for `singleton` and `insert`.
- `Init/Data/Zero.lean`. `Zero.toOfNat0`, `One.toOfNat1`,
  `Zero.ofOfNat0` and `One.ofOfNat1` link the first two literals to
  zero and one.
- `Init/Data/Cast.lean`. `NatCast.natCast`, `Nat.cast` and the
  `CoeTail Nat R` and `CoeHTCT Nat R` instances from `NatCast R`.
- `Lean/Elab/Extra.lean`. In `Lean.Elab.Term.Op` I checked `elabBinOp`,
  `elabOp`, `elabBinRel`, `elabBinRelCore` and the helpers `toTree`,
  `analyze`, `hasCoe`, `hasHomogeneousInstance`, `hasHeterogeneousDefaultInstances`,
  `applyCoe`, `toExpr`, `toExprCore` and `mkBinOp`.
  For B and C the only fixed numeric type in the equality
  is natural, from the factorial. For C 74 and 89 the explicit real
  operands allow the natural leaves to be cast to the common real type.
  `Real.logb` itself expects real arguments.
- `Init/Data/Nat/Basic.lean`. `Nat.sub_add_cancel` for ordered subtraction
  and `Nat.sub_eq_zero_of_le` for truncation.
- `Init/Data/Nat/Div/Basic.lean`. `Nat.mod_add_div` and `Nat.div_lt_self`
  at divisor 2 justify the binary recursion.
- `Init/Data/List/Basic.lean`. `List.sum`, `List.sum_nil` and `List.sum_cons`
  give addition from zero for the list of natural digits.

#### Mathlib paths from the packages folder

**Natural arithmetic, sets and intervals**

- `mathlib/Mathlib/Data/Nat/Notation.lean`. The notation `ℕ` means `Nat`.
- `mathlib/Mathlib/Data/Nat/Basic.lean`. `Nat.instLinearOrder` uses
  the natural relations above.
- `mathlib/Mathlib/Algebra/Group/Nat/Defs.lean`. `Nat.instCommMonoid`
  uses natural multiplication with unit 1.
- `mathlib/Mathlib/Data/Nat/Factorial/Basic.lean`. `Nat.factorial`,
  `Nat.factorial_zero`, `Nat.factorial_one`, `Nat.factorial_succ` and
  `Nat.factorial_pos` give the recursion and positivity for every index.
- `mathlib/Mathlib/Data/Set/Defs.lean`. `Set`, `Set.ofPred`, `Set.Mem`,
  `Set.ext`, `Set.insert`, `Set.singleton` and the membership, insertion
  and singleton instances. `Mathlib.Meta.setBuilder` and
  `Mathlib.Meta.elabSetBuilder` give the predicate sets in C 40, 51 and 56.
- `mathlib/Mathlib/Data/Finset/Filter.lean`. `Mathlib.Meta.knownToBeFinsetNotSet`
  checks the expected type.
- `mathlib/Mathlib/Data/Fintype/Defs.lean`. `Mathlib.Meta.elabFinsetBuilderSetOf`
  requires a known finset expectation for the simple builders here. None
  is present. In C 40 the infimum expects a set.
- `mathlib/Mathlib/Data/Set/Insert.lean`. `Set.mem_insert_iff` and
  `Set.mem_singleton_iff` decode the finite lists of indices.
- `mathlib/Mathlib/Data/Finset/Defs.lean`. `Finset.val`, `Finset.nodup`,
  the `SetLike` and `PartialOrder` instances for `Finset`, `Finset.mem_def`
  and `Finset.subset_iff` give distinct members and pointwise containment.
- `mathlib/Mathlib/Data/Finset/Card.lean`. `Finset.card` and
  `Finset.one_lt_card_iff` identify the required two distinct members.
- `mathlib/Mathlib/Order/Interval/Finset/Defs.lean`. `Finset.Icc` and
  `Finset.mem_Icc` give both weak inequalities.
- `mathlib/Mathlib/Order/Interval/Finset/Nat.lean`.
  `Nat.instLocallyFiniteOrder` supplies this interval for naturals.
- `mathlib/Mathlib/Data/Fintype/Sets.lean`. The `finsetStx` elaborator
  for `finset%` keeps a finset argument as supplied.
- `mathlib/Mathlib/Algebra/BigOperators/Group/Finset/Defs.lean`.
  `Finset.prod` and `Finset.prod_empty`. In `BigOperators` the `bigprod`
  syntax and macro use `processBigOpBinder`, `processBigOpBinders`,
  `bigOpBindersPattern` and `bigOpBindersProd`. One membership binder uses
  exactly its stated set. The body has precedence 67, leaving the equality
  outside the product in C 37 and 95.
- `mathlib/Mathlib/Algebra/BigOperators/Group/Finset/Basic.lean`.
  `Finset.prod_insert` for a fresh member and `Finset.prod_singleton`
  evaluate the identity product.

**The minimum**

- `mathlib/Mathlib/Order/SetNotation.lean`. `InfSet.sInf` is exported
  as `sInf` and takes a set.
- `mathlib/Mathlib/Order/Lattice/Nat.lean`. The `InfSet ℕ` instance chooses
  `Nat.find` on existence and 0 otherwise. I checked `Nat.sInf_def`,
  `Nat.sInf_empty`, `Nat.sInf_mem`, `Nat.sInf_le`,
  `Nat.eq_Ici_of_nonempty_of_upward_closed` and
  `Nat.sInf_upward_closed_eq_succ_iff` at $W_n$. The `Lattice ℕ` instance
  uses the natural linear order.
- `mathlib/Mathlib/Data/Nat/Find.lean`. `Nat.findX`, `Nat.find`,
  `Nat.find_spec`, `Nat.find_min` and `Nat.find_min'` give the least witness
  for membership when existence is known.

**Casts, limit and logs**

- `mathlib/Mathlib/Basic/Real/Basic.lean`. `Real` and the `ℝ` notation,
  its `Zero`, `One`, `Add`, `Mul`, `LT` and `LE` instances, `Real.instNatCast`,
  `Real.commRing`, `Real.instIsStrictOrderedRing`, `Real.linearOrder`,
  `Real.instDivInvMonoid` and `Real.instField` supply real ordered field
  arithmetic. `mathlib/Mathlib/Data/Real/Basic.lean` only redirected to
  this source.
- `mathlib/Mathlib/Algebra/Order/Ring/Defs.lean`. `IsStrictOrderedRing.toCharZero`
  applies to the reals.
- `mathlib/Mathlib/Data/Nat/Cast/Defs.lean`. `instOfNatAtLeastTwo`,
  `Nat.cast_ofNat`, `Nat.cast_zero`, `Nat.cast_one`, `Nat.cast_succ` and
  `Nat.cast_add` identify the real numerals and natural embedding.
- `mathlib/Mathlib/Data/Nat/Cast/Order/Basic.lean`. `Nat.strictMono_cast`,
  `Nat.cast_le` and `Nat.cast_lt` preserve the comparisons in $\mathbb R$.
- `mathlib/Mathlib/Algebra/GroupWithZero/Basic.lean`. `div_zero` at
  $\mathbb R$ gives the value at index zero.
- `mathlib/Mathlib/Order/Filter/Defs.lean`. `Filter.Tendsto`, `Filter.map`
  and `Filter.le_def` give the inverse image test.
- `mathlib/Mathlib/Order/Filter/AtTopBot/Defs.lean`. `Filter.atTop` is
  generated by upper tails.
- `mathlib/Mathlib/Order/Filter/AtTopBot/Basic.lean`.
  `Filter.mem_atTop_sets` and `Filter.eventually_atTop` specialize to
  one inclusive natural cutoff.
- `mathlib/Mathlib/Topology/Defs/Filter.lean`. `nhds` and the scoped
  `𝓝` notation give the open neighborhood filter.
- `mathlib/Mathlib/Topology/MetricSpace/Pseudo/Defs.lean`.
  `Real.pseudoMetricSpace`, `Real.dist_eq`, `Metric.tendsto_nhds` and
  `Metric.tendsto_atTop` give the absolute error test for real sequences.
- `mathlib/Mathlib/Topology/MetricSpace/Basic.lean`. `Real.metricSpace`
  uses that same distance.
- `mathlib/Mathlib/Analysis/Complex/Exponential.lean`. `Complex.exp'`,
  `Complex.exp` and `Real.exp` fix the usual exponential via its series.
- `mathlib/Mathlib/Analysis/SpecialFunctions/Exp.lean`.
  `Real.expOrderIso` identifies its positive range.
- `mathlib/Mathlib/Analysis/SpecialFunctions/Log/Basic.lean`. `Real.log`,
  `Real.log_of_pos`, `Real.exp_log`, `Real.log_zero`, `Real.log_one` and
  `Real.log_pos` give the natural log on positive inputs and positivity
  at 2.
- `mathlib/Mathlib/Analysis/SpecialFunctions/Log/Base.lean`. `Real.logb`,
  `Real.logb_zero`, `Real.logb_one` and `Real.natFloor_logb_natCast` fix
  the base change, small cases and link to the natural floor at base 2.
- `mathlib/Mathlib/Data/Nat/Log.lean`. `Nat.log`, `Nat.pow_log_le_self`
  and `Nat.lt_pow_succ_log_self` bracket $b\ge1$ by successive powers
  of 2.
- `mathlib/Mathlib/Data/Nat/Digits/Defs.lean`. `Nat.digits`, `Nat.digitsAux`,
  `Nat.digits_zero`, `Nat.digits_of_two_le_of_pos` and `Nat.digits_lt_base`
  give the binary expansion and zero convention.

## Verdict and grading

**refuted-as-stated** for the whole statement correspondence. The J(b)
row loses the specified secondary term. Proposition 8.3 loses two units on
the common domain. Neither loss is specified in the assignment table or
Claim. The weak-form label in a Lean comment does not amend them.
The full answer to the leading-asymptotic question survives.

This is a finding about the supplied types. It does not disprove the
mathematical claims. It is limited to the frozen extracts and the two
assumptions above. I did not run Lean, inspect proof correctness, check the
replay, verify the paper's wording independently or assess priority,
novelty or public acceptance. There is no unresolved elaboration issue in
the comparisons above. This report confers no tier.
