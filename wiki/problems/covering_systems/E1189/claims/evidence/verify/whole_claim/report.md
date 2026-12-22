---
name: problems/covering_systems/E1189/claims/evidence/verify/whole_claim/report
title: "Problem 1189 — written proof review"
desc: |
  Review for Problem 1189. For fixed cardinality the theorem gives a
  logarithmic count asymptotic, the exact maximum modulus, bounds on the
  minimum, the order of the reciprocal sum and an infinite divisor family.
created: 2026-12-22T05:10:00Z
updated: 2026-12-22T05:10:00Z
---

# Problem 1189 — written proof review

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer, GPT-6. This was a fresh
refutation assignment. I neither authored nor helped develop the result and
had no prior work based on it. The extraction was frozen on 2026-12-22 at
04:56:46 UTC. I examined it on 2026-12-22, including a check of the
frozen claim and premises at 05:01 UTC.

**Subject.** The Statement and Formulation of
`wiki/problems/covering_systems/E1189/_index.md` and the Claim of
`wiki/problems/covering_systems/E1189/claims/2026_07_28_pickhardt.md`,
as supplied in the frozen extraction. The proof under test is the whole of
Theorem 1.1, including its opening assertions and consequences, in
*Irreducible Covering Sets*, Paratelligent manuscript version 1,
pap_N4zQ0x6W, 22 July 2026,
<https://paratelligent.com/research/papers/irreducible-covering-sets-a-solution-of-erds-problem-1189-N4zQ0x6W>.
The reciprocal maximum is indexed by the number of distinct moduli.
Independent derivations and witnesses are below. There is no computational
proof, code dependency or rerun.

**Allowed and read.** I read the supplied subject and verification contract,
the manuscript pp. 1–17 through §9 with §1.1 and Remark 4.1 excluded,
[1] arXiv:1904.04806v2 pp. 1–4 and 17–21, and [3] arXiv:math/0601017v2
pp. 1–4. These were the frozen reading copies, unchanged in this review.
I used no other mathematical input beyond the stated standard results and
elementary deductions. I did not inspect a live checkout, excluded sections,
private advocacy, prior reviews, sibling findings, or external search results.
There was no excluded communication or search exposure. The original Simpson
paper, the 1980 survey and any further source pages were outside the supplied
material. The source limits below are consequential for attribution.

## Restatement

Take an unordered finite set of $k$ distinct integers above one. A cover
chooses one residue per modulus so the union is all of $\mathbb Z$.
Irreducibility forbids **any** assignment covering with a proper subset.
For positive integers $k\le4$ even a cover is impossible. For **each**
integer $k\ge5$ at least one irreducible set exists. Among such sets, let
$I(k)$ count the sets, $m(k),M(k)$ be the minimum and maximum of their
largest elements, and $R(k)$ the maximum of their reciprocal sums.
I use lcm for least common multiple and take the empty lcm to be one.
With natural logarithms, put $a_j=\log(1+1/j)$,
$\tau=\sum_{j\ge1}a_j^2$ and $g(k)=k^{3/2}/\sqrt{\log k}$. The claims are

1. $\log I(k)/g(k)\to4\sqrt{\tau}/3$ as $k\to\infty$.
2. $M(k)=3\cdot2^{k-3}$ for every $k\ge5$.
3. There is one absolute $C>0$ for which
   $k+1\le m(k)\le Ck(\log k)^2$ for every $k\ge5$, hence
   $\log m(k)/\log k\to1$.
4. Two fixed positive multiples of $\log k$ bound $R(k)$ below and above
   for all sufficiently large $k$.
5. For **every odd prime** $p$, all divisors above one of $2^{p-1}p$
   together form an irreducible covering set. This gives infinitely many
   different integers with the required property.

The first conclusion estimates the logarithm, with no relative asymptotic
for $I(k)$ itself beyond the stated exponential form. The minimum is bounded
to the stated power accuracy. Its exact value for general $k$ is **not**
provided. The maximum modulus is exact. The order of the reciprocal sum
answers the estimate question at fixed $k$. I make no finding on a separately
formulated maximum with a cutoff $n_k\le x$ or on the survey's wording.

## Premises and source coverage

I traced the premise uses through the conclusions, including padding and the
infinitude assertion. No native L-claim, conditional hypothesis, pending
dependency, or batch order enters. There is no native standing row to check
at filing. These are the external boundaries.

- **Simpson**, Acta Arith. 45 (1985), 145–152, manuscript Theorem 2.1.
  Original unread. **Claims checked** through [1] Theorem 2.4, p. 4,
  which explicitly gives the integer specialization. A minimal cover of a
  product of finite sets of sizes at least two by hyperplanes fixing
  collectively all coordinates needs at least one plus the sum of the
  sizes minus one per coordinate. Indeed a class of modulus dividing its
  system lcm $N$ fixes the first $v_p(d)$ digits for each prime in its
  modulus $d$. All digit vectors occur by the Chinese remainder theorem,
  so minimality transfers and the definition of lcm ensures every digit is
  fixed somewhere. Thus every minimal system needs at least $1+F(N)$
  classes, $F(N)=\sum_p v_p(N)(p-1)$. I rely on that stated theorem,
  without inspecting its appendix proof.
- **[1] Balister, Bollobás, Morris, Sahasrabudhe and Tiba**, 16 November
  2022, version above. **Claims checked** for Theorem 1.1, p. 2, with
  minimality defined in footnote 2. The log count of minimal collections
  of $k$ progressions covering the integers, with repetitions of moduli
  allowed, is $(4\sqrt{\tau}/3+o(1))g(k)$. I rely externally on its upper
  bound. Its full upper-bound proof was outside the excerpts. No premise
  about distinctness is taken from the introductory assertion on p. 2.
  **Proof verified** for the relevant arithmetic correspondence
  (Definition 2.1, p. 3, Observation 5.2, pp. 17–18), Lemma 5.3's
  count for any $N>1$ and prime-wise increasing order, pp. 18–19, and
  Lemma 6.2's upper bound $(k!)^2$ for a specified list of $k$ positive
  moduli, p. 21. The derivations below check them in this application.
  **Proof partially verified** for the printed route to Proposition 5.1
  and Lemma 5.5, pp. 17–20. The former gives the matching lower bound
  for unrestricted systems at every large size. Its proof uses frames at
  Definition 5.4 thresholds and enlarges them at an expense of $o(k)$
  extra classes. The latter evaluates the log frame product (17) as
  $(4\sqrt{\tau}/3+o(1))g(n(x))$, with (21) giving
  $n(x)\sim\tau x^2/(2\log x)$. I found a false uniform estimate in
  the printed proof. I prove the needed statements independently below,
  including the strict size inequality. No reliance on that estimate or
  a distinctness claim by [1] remains.
- **[3] Sun**, 9 September 2006, version above. **Claims checked** for
  Definitions 1.1 and 1.2, pp. 2 and 4, and Theorem 1.4(i), p. 4.
  Among integers $n>1$ with at most two distinct prime factors, the
  primitive covering numbers are exactly $2^{p-1}p$ for odd primes $p$.
  A covering number admits a cover by some distinct divisors above one.
  Primitive means no proper divisor is a covering number. Only sufficiency
  is needed here, and $2^{p-1}p$ has exactly two prime factors. I did not
  read Sun's proof. A direct check of the required special case follows
  below as well.
- I take the three standard facts in the frozen subject as given, with
  their stated scope. The prime number theorem is used as
  $\pi(t)\sim t/\log t$, Bertrand's postulate as a prime strictly between
  any integer $n>1$ and $2n$, and the Chinese remainder theorem as the
  bijection for pairwise coprime factors. No quantitative remainder for
  the prime number theorem is assumed. Their proofs were not supplied.

## Weakest steps and independent derivations

### 1. The frame exponent and arbitrary sizes

The order in [1] Definition 5.4 uses $y_{p,e}=(p-1)/a_e$. It increases
strictly within each prime. A tie would give
$((e+1)/e)^{q-1}=((f+1)/f)^{p-1}$. Reduce the two exponents by their
gcd. Unique factorization forces the numerator and denominator of each
base to be perfect powers of the opposite reduced exponent. Two
consecutive positive integers cannot both be powers of the same degree
above one. Thus both reduced exponents equal one, then $p=q$ and $e=f$.
The thresholds are locally finite since $a_e\le1/e$.

At a threshold $x$ use all coordinates with $y_{p,e}<x$, so
$N=N(x)=\prod_{y_{p,e}<x}p$. Write
$D(u)=\#\{p:p-1<u\}$ and $T(u)=\sum_{p-1<u}(p-1)$. The prime number
theorem and summation by parts give $D(u)\sim u/\log u$ and
$T(u)\sim u^2/(2\log u)$, the second by subtracting
$\int_0^u D(t)\,dt$ from $uD(u)$. Set

$$
A(x)=n(x)-1=\sum_e T(xa_e),\qquad H(x)=\sum_e a_e D(xa_e).
$$

For $e\le\sqrt x$, $xa_e\ge x/(e+1)$, so $\log(xa_e)\gg\log x$.
The terms normalized by $x^2/\log x$ and $x/\log x$, respectively, are
bounded by an absolute constant times $a_e^2$ and tend for fixed $e$
to $a_e^2/2$ and $a_e^2$. For $e>\sqrt x$ use $D(u)\le u$ and
$T(u)\le u^2$ to bound the two tails by $O(x^{3/2})$ and $O(\sqrt x)$.
This proves $A(x)\sim \tau x^2/(2\log x)$ and
$H(x)\sim\tau x/\log x$ by summable domination.

For each tag at $(p,e)$, the log number of profiles is the sum of $a_f$
over earlier $(q,f)$ with $q\ne p$, since initial segment counts
telescope. It equals $H(y_{p,e})$ less at most
$\sum_{f\le y_{p,e}}a_f=O(\log(1+y_{p,e}))$ from the same prime.
Consequently the whole log product satisfies

$$
Q(x)\sim \tau\!\sum_{3<y_{p,e}<x}(p-1)\frac{y_{p,e}}{\log y_{p,e}}
\sim\frac{\tau^2 x^3}{3(\log x)^2}.
$$

For the first comparison, the relative error is uniformly small beyond
any sufficiently large fixed threshold and the initial part is bounded.
For the second, partial summation gives the sum as
$xA(x)/\log x-\int_3^x A(t)(\log t-1)/(\log t)^2\,dt+O(1)$.
The leading coefficients in units of $x^3/\log^2 x$ are $\tau/2$ and
$\tau/6$. Since $\log n(x)\sim2\log x$, the quotient $Q(x)/g(n(x))$
tends to $4\sqrt{\tau}/3$.

Take the first coordinate whose inclusion reaches or exceeds $k$, and
let $x$ be its ordinate. Then $n_0=n(x)$ excludes this coordinate,
so $1\le s=k-n_0\le p-1=xa_e<x$. As $k$ grows, $x$ tends to infinity
and $x=o(n_0)$ by the estimate just proved. This handles exact jumps,
including when $k$ itself is a frame size.

### 2. Distinct moduli, irreducibility and the count after padding

For any prime-wise increasing order, encode a residue modulo $N$ by
the base-$p$ digits of its residue modulo each $p^{v_p(N)}$.
Fixing initial segments gives exactly one class modulo the product
of those prime powers, by the Chinese remainder theorem. Conversely
that modulus determines which digits are fixed. At $c=(p,e)$, each
$a=1,\ldots,p-1$ specifies a tag with digit $a$, earlier $p$-digits
zero and the selected earlier initial segments zero. The first nonzero
digit of a vector supplies a covering tag. Only zero needs the full
center. The vector with just the tagged digit nonzero witnesses
minimality for each tag, while zero witnesses it for the center. Each tag
has just one fixed nonzero digit, so its location, value and selected
segments can be read from its class. This proves the exact product count
$\prod_c B_c^{p-1}$ of systems for that construction, where
$B_c=\prod_{q\ne p}(1+j_q(c))$ and $j_q(c)$ counts earlier $q$-digits.

At a threshold, every smaller prime $q<p$ has $(q,1)$ earlier, so
$B_c\ge2^{\pi(p)-1}\ge p-1$. Indeed $p_{i+1}-1\le2(p_i-1)$ by
Bertrand and integrality, with $p_1-1=1$. The greatest digit fixed by
a tag identifies $c$ even from the modulus alone. Thus collisions
between tags are confined to a single coordinate. At the last coordinate
the unique full profile also collides with the center. Its profile count
is at least $2^{\pi(P)-1}$ for $P$ the largest prime in $N$. This is
at least $P$ from $P=7$ onward by Bertrand, and $P\to\infty$.
Even if the last coordinate is binary, deleting that profile leaves
at least $p-1$ choices there.

Choose different profiles for the $r=p-1$ labeled values from the $B$
remaining profiles. Since $B-r+1\ge B/r$ when $B\ge r$, the falling
factorial is at least $(B/r)^r$. Summed losses in the logarithm are at
most $(n_0-1)\log n_0$ plus at most $r\log(B_c/(B_c-1))\le r$ at the
last coordinate. This is $o(g(n_0))$. In particular no assumption of
automatic distinctness for the unrestricted product was needed.

Put $N=2^\gamma u$ with $u>1$ odd, true for all large thresholds.
Remove the center, add the $s$ classes
$2^{\gamma+j-1}\bmod 2^{\gamma+j}$ for $1\le j\le s$ as in (8.6),
and add zero modulo $2^sN$. On a missing point $Ny$, the valuation of $y$
selects the added class $j=1+v_2(y)$ if $2^s\nmid y$ and the new
center otherwise, including $y=0$. The added powers have binary
exponent above $\gamma$ and are smaller than the new center. These are
ordinary tags for the extended order followed by the full center.
In particular an old private witness can be lifted by setting **all**
new digits zero. An arbitrary lift might be lost to a new tag.

For any subcollection of tags of lcm $L$, at most $v_q(L)(q-1)$
tags can come from prime $q$, since a tag at level $e$ requires
$q^e\mid L$. Thus their count is at most $F(L)$. A proper subset
containing the full center has full lcm and size at most
$F(2^sN)=F(N)+s=k-1$. If any proper subset could cover with any
residues, first choose a minimal subcover by finitely many deletions.
Simpson contradicts the bound applied to **that subcover and its own
lcm**. This proves irreducibility, independent of private witnesses.

Fix $s$ at each $k$. From the largest modulus recover $N$ by division
by $2^s$, hence $\gamma$. Deleting the new powers and center and
restoring zero modulo $N$ recovers the old system with residues.
For fixed moduli, order a minimal system backwards by repeatedly
maximizing coverage of the uncovered part of one lcm period. With
$i$ classes left this part is nonempty by minimality and at least one
remaining class covers at least $1/i$ of it. For the chosen modulus
there are at most $i$ such residues by disjointness. At most $k!$
orders times $\prod_i i$ residue choices suffice. The log count of
sets therefore loses at most $2\log(k!)=O(k\log k)=o(g(k))$.
Since $n_0/k\to1$, we have $g(n_0)/g(k)\to1$. This gives the
required lower limit. For the reverse inequality choose one covering assignment per
irreducible set. Each is minimal and different sets give different
systems. The upper half of [1] Theorem 1.1 now gives the same upper limit.

### 3. Exact cardinality with a small center and enough reciprocal mass

Write $A_0(z)=\sum_{q\le z}(q-1)\sim z^2/(2\log z)$ over primes,
as in the first derivation. Take $P$ largest prime with $A_0(P)+1\le k$.
It grows unboundedly. The deficit $\delta=k-1-A_0(P)$ is nonnegative
and less than the next prime minus one, hence less than $2P$.
Let $B=3\sqrt{P\log P}$. Eventually $B<P$ and
$A_0(B)\sim9P$. Write $W_j=\sum_{i\le j}(p_i-1)$ for consecutive primes.
From $W_0=0=p_1-2$, $W_{j-1}\ge p_j-2$ gives
$W_j\ge 2p_j-3\ge p_{j+1}-2$. Thus the next weight is at most $W_j+1$.
The integer intervals $[0,W_j]$ and its translate by the next weight
leave no hole. This proves all deficits attainable, with the empty
selection allowed. Add a second digit for each selected prime $\le B$
and a first digit for every prime $\le P$, in increasing prime blocks.
Then $F(N)=k-1$ and the last digit is $(P,1)$.

For squarefree seeds, the indicator identity
$\mu^2(n)=\sum_{b^2\mid n}\mu(b)$ follows by multiplying over primes.
Counting multiples gives
$S(X)=\sum_{n\le X}\mu^2(n)=cX+O(\sqrt X)$, since the floor losses
and the omitted tail $X\sum_{b>\sqrt X}b^{-2}$ are each $O(\sqrt X)$.
Here $c=\sum_b\mu(b)/b^2=1/\sum_b b^{-2}>1/2$ by absolute convergence,
divisor cancellation and the integral bound for the tail of $\sum b^{-2}$.
Even this inequality suffices. For the printed value $6/\pi^2$, the
finite sine product for $\sin(mt)$ (factor $z^m-1$ at $z=e^{2it}$)
gives $m\cot(mt)=\sum_{j=0}^{m-1}\cot(t+j\pi/m)$. Differentiate
and take $t\to0$ to obtain
$\sum_{j=1}^{m-1}\csc^2(j\pi/m)=(m^2-1)/3$.
Divide by $m^2$ and pair symmetric terms for odd $m$. Each unpaired
summand in the first half is bounded by $1/(4j^2)$ by concavity of
sine. The limit is $2\sum j^{-2}/\pi^2=1/3$.

Of the squarefree integers at most $4q$, at most $4\pi(4q)=o(q)$
have a prime factor at least $q$. Thus for large $q$ we have more
than $q$ admissible choices. For the finitely many remaining $q$,
the $2^{\pi(q)-1}$ subset products of earlier primes include $1$
and suffice by the Bertrand induction. A single enlarged absolute
constant bounds all chosen seeds by $Cq$. For level $e=1,2$ use
$q-1$ distinct such seeds $d$. Then $q^ed$ identifies $q$ by its
largest prime and $e$ by valuation. Reuse of seeds across levels
therefore causes no collision.

For the terminal $P-1$ tags prescribe $q^{v_q(N)}$ once for each
prime $q<P$. There are $\pi(P)-1<P-1$ different prescriptions.
Their lcm is $N/P$. The squarefree supply at $P$ suffices even after
excluding $1$ and the prescriptions, because each excluded prescription
also fills a slot. No terminal tag has modulus $P$, the center.
Coverage follows from the first nonzero digit and the center.
If a proper subset contains the center but omits a terminal tag, its
lcm still contains $P$ and the tag capacity bound has one unused
place to pay for the center. If all terminal tags are present their
lcm is $N$, so properness alone gives the bound. Without the center
use ordinary tag capacity. The same minimal-subcover argument proves
irreducibility for arbitrary reassignment.

The nonterminal bounds are $O(P^2)$ and $O(B^3)$ at levels one and
two. The prescribed terminal seeds are at most $\max(P,B^2)$ and
the others $O(P)$. Thus all moduli are $O(P^2\log P)$, since
$B^3/(P^2\log P)=27\sqrt{\log P/P}$. We have
$k=A_0(P)+O(P)\sim P^2/(2\log P)$, so
$\log P\sim(\log k)/2$ and $P^2\log P=O(k\log^2 k)$.
The construction for the exact maximum below gives finite witnesses
for every smaller $k\ge5$, allowing one absolute constant. A largest
element less than $k+1$ gives fewer than $k$ available integers.
Taking logarithms of the two bounds gives the claimed limit.

At every first digit with $q\le P/2$ require all squarefree $d<q$.
There are at most $q-1$, including the unit, and they belong to the
available pool. Distinctness across blocks means contributions add.
Partial summation of $S(X)$ gives
$\sum_{d<q}\mu^2(d)/d=c\log q+O(1)$. Thus the sum is bounded below
by a constant times $\sum_{q\le P/2}(\log q)/q$ apart from a fixed
initial range. The prime number theorem alone in its supplied form
gives the needed asymptotic by partial summation, but does not directly
give the bounded error written in (7.3). For that stronger estimate take
$m=\lfloor x\rfloor$ and count prime factors of $m!$. Prime powers
of exponent at least two contribute at most
$m\sum_{q}\log q/(q(q-1))=O(m)$. Replacing the first-power floors
costs at most $\pi(m)\log m=O(m)$. Hence
$m\sum_{q\le m}(\log q)/q=\log(m!)+O(m)=m\log m+O(m)$
by integral comparison. This proves (7.3), giving a lower bound
$\gg\log k$. The sorted moduli satisfy $n_i\ge i+1$, so the sum
is at most $\sum_{j=2}^{k+1}1/j=\log k+O(1)$.

## Other deductions and boundary attacks

**Small sizes and exact maximum.** Any purported cover with at most
four classes has a minimal subcover with lcm $L$ and $F(L)\le3$.
Only $2,3$ can divide $L$, with $v_2(L)+2v_3(L)\le3$.
For $L=1,2,3,4,6,8$ the counts of nonunit divisors are
$0,1,1,2,3,3$, each at most $F(L)$. This contradicts Simpson for
distinct moduli. For an irreducible set all covering assignments are
minimal. Thus $F(N)\le k-1$ for its lcm $N$. A power of two has only
$F(N)$ nonunit divisors, impossible. Each odd prime contributes a factor
$p/2^{p-1}\le3/4$ to $N/2^{F(N)}$ per occurrence, by monotonicity
for integers from three on. It follows that
$n_k\le N\le(3/4)2^{k-1}=3\cdot2^{k-3}$.

To test equality let $r=k-3\ge2$. Use $2^j$ for $1\le j\le r$
together with $3,3\cdot2^{r-1},3\cdot2^r$. They are distinct even
at $r=2$. The residues $2^{j-1}-1$ cover exactly the integers with
$2^r\nmid x+1$. The survivors modulo $3\cdot2^r$ are
$t2^r-1$ for $t=1,2,3$. Zero modulo three covers $t=1$ for even
$r$ and $t=2$ for odd $r$. Use the other of $1,2$ to specify the
residue modulo $3\cdot2^{r-1}$, which cannot also hit $t=3$,
and take $-1$ for the last modulus. At $r=2$ this uses $7\bmod6$
and $11\bmod12$. For a proper subset of lcm $2^a3^b$, if $b=0$
at most $a$ elements occur. With $b=1$, the extra elements number
at most one for $a\le r-2$ and at most two for $a=r-1$.
For $a=r$ properness bounds the size by $r+2$. All are at most
$a+2b$. This proves irreducibility and attains the largest element
itself. Existence and a finite universe of moduli now justify every
extremum and the use of $\log I(k)$.

**Divisor family.** Let $n=2^{p-1}p$ for an odd prime $p$.
A minimal subcover of any cover by its nonunit divisors must have
lcm $n$ by Sun's primitivity, since any smaller lcm would itself be
a covering number dividing $n$. Its size is at least
$F(n)+1=2p-1$, equal to the entire inventory $2p-1$. Sun provides
existence, so every divisor is necessary. As a separate test, use
residues $2^{j-1}$ modulo $2^j$ for $1\le j\le p-1$. Only multiples
of $2^{p-1}$ remain. Assign the $p$ residues modulo $p$ bijectively
to the $p$ moduli $p2^i$, $0\le i\le p-1$, imposing zero modulo
$2^i$. They cover those multiples. For lcm $2^ap$ with $a\le p-2$
the whole inventory is at most $2a+1\le a+p-1=F(2^ap)$.
Pure powers have the previous bound and at full lcm properness
suffices. This independently confirms the special case by Simpson.
There are infinitely many odd primes by Bertrand, and the odd part
recovers $p$. The case $p=2$ would give just $\{2,4\}$, which fails.

**Constant.** Since $a_j\le1/j$ the series converges. For a check on
the approximate decimal, $1/(j(j+1))-a_j^2$ is the variance of
$1/(j+U)$ for $U$ uniform on $[0,1]$. It lies in $[0,1/(12j^4)]$
by the Lipschitz bound $1/j^2$ applied to two independent copies.
Hence the tail after five is between $1/6-1/(36\cdot5^3)$ and $1/6$.
For the first five logs, summing
$2\sum_{i=0}^5 z^{2i+1}/(2i+1)$ with $z=1/(2j+1)$ leaves at most
$2z^{13}/(13(1-z^2))$. Squaring these bounds gives
$0.8106<\sum_{j=1}^5 a_j^2<0.8107$. Thus $0.9770<\tau<0.9774$,
consistent with the printed approximation.

## Strongest attack

I tried to invalidate the leading constant by taking exponents comparable
to the threshold in [1], p. 20. The claimed **uniform** domination just
after (20) is false. Take $x=2e$ and let $e\to\infty$.
Since $1<xa_e<2$ for large $e$, only the prime 2 enters the left side
at that level. Its inner log sum is $H(1/a_e)$ minus at most
$O(\log e)$, hence of order $x/\log x$. The proposed majorant is
a constant times $x^3a_e^2/\log^2 x$, of order $x/\log^2 x$.
The ratio is unbounded. Also the untruncated prime number theorem
expression in (21) has a singular denominator at $x=1/a_e$ for arbitrarily large $e$.
Termwise substitution at small arguments cannot justify that display.

This attack succeeds against the cited intermediate estimate. It fails
against Theorem 1.1 because the manuscript consumes the frame exponent
and size asymptotics, both proved in derivation 1 by bounding the tails
before taking limits. The external upper-count theorem remains an
identified literature input. I do not certify its unseen proof.

## Source fidelity and limits

- The introductory necessity sentence on manuscript p. 1 fails as
  written. At $k=5$, take the irreducible set $\{2,3,4,6,12\}$ just
  checked and $T$ equal to the whole set. Then $5>F(12)=4$.
  In fact Simpson forces this strict direction at the full set.
  Lemma 3.1 correctly gives a **sufficient** condition on proper
  subsets of an already coverable set. No step needs a converse.
- In the sentence spanning pp. 11–12, the $O(P^2)$ first-level
  bound from (6.8) applies to **nonterminal** coordinates only.
  To see the risk, take primes $q$ between $B/2$ and $B$ for large
  $P$, possible by the prime number theorem. Choose
  $k=1+A_0(P)+q-1$ and select just $q$ for the extra digit. This
  leaves $P$ as selected in §6 and prescribes a terminal modulus
  $Pq^2\gg P^2\log P$. The separate (6.10) and combined (6.11)
  already use the valid bound.
- Section 8.4 and [1] p. 20 use the same division into missing
  residue classes on multiples of $N$. Their progressions on the
  integers differ. [1] uses modulus $2^jN$ for a new tag, whereas
  (8.6) uses $2^{\gamma+j}$. For odd part $u>1$ these are unequal.
  The latter works on its own as checked above. Also [1] uses
  $n(x)\le n$ where the manuscript requests $n_0<k$. The first
  threshold argument verifies the strict variant.
- The extracted Claim should specify **odd prime** and describe
  (v) as deduced from Sun's primitivity theorem using Simpson.
  The supplied Theorem 1.4(i) alone states primitivity. A proper
  subset of divisors could retain the full lcm, so the distinction
  matters. Sun's abstract also announces an affirmative answer to
  the infinitude question. I have not checked any later corollary
  outside the excerpt. The theorem under review explicitly restricts
  to odd primes. I have not checked historical or priority remarks,
  forum quotations, or the contents of another edition.

## Checklist verdicts

1. **Quantifiers and scope — survives.** No almost-all to all upgrade
   and no exceptional set dropped. The strict threshold argument
   and deficit construction work for every sufficiently large integer.
   Smaller sizes use the explicit family. The limiting count has
   both upper and lower bounds. The odd-prime restriction is essential.
2. **Circularity — survives.** No equivalent of the target is assumed.
   Deletion strictly decreases a finite cardinality. The subset-sum
   induction advances by one prime and starts with the empty selection.
   Neither presupposes termination or the desired cover.
3. **Model and convention changes — survives.** Digit conditions
   are exact classes by initial segments and coprimality. Periodic
   covers transfer exactly. Arbitrary reassignment on proper subsets
   is ruled out using their own minimal subcovers. No relaxed or
   averaged dynamics is substituted. Classification of extensions of
   an axiom system is inapplicable. The relevant entailments between
   covers, minimal systems and irreducible sets are checked above.
4. **Finite and statistical overreach — survives.** The list for
   $F\le3$ is exhaustive by factorization. All other universal bounds
   are analytic or inductive. No sample inference, correlated trials
   or heuristic averaging occurs. The finite-period averaging in the
   multiplicity bound is an exact partition argument.
5. **Uniformity — survives for the consumed results.** The printed
   uniform assertion in [1] fails the test above. The separate tail
   bounds prove the needed limits with absolute constants, independent
   of exponent and threshold. The seed constant absorbs only a fixed
   finite set of primes, and the final constant only a fixed finite
   set of sizes. The estimate for (7.3) is justified separately.
6. **Extremal conclusions — survives.** Every extremum is over a
   nonempty finite family for $k\ge5$. The exhibited largest element
   reaches the actual maximum. Bounds for the minimum and reciprocal
   sum are in their own units. No assertion of an exact minimum or
   optimal reciprocal coefficient follows.
7. **Consequences and composition — survives.** The tag inventories
   have enough distinct realizable seeds, both before and after
   excluding the center. Proper subsets are controlled even when
   their lcm drops. Frame counts survive both padding and the
   system-to-set multiplicity loss. The logarithmic limits, size
   consequences and distinct integers for (v) follow as shown.
   No unproved inventory clause or native premise is imported.
8. **Computation — inapplicable.** There is no numerical proof,
   capped enclosure, periodic window routine, executable verifier
   or harness leg needing a failing input or failure exit. The
   decimal check uses explicit analytic bounds.
9. **Reproduction — inapplicable.** There is no rerun instruction,
   cached gate, pass count or computational coverage assertion.
   The mathematical inputs and independent derivations are identified
   above.
10. **Source and verdict fidelity — survives for the theorem with
    the scope limits above.** The statements used match the supplied
    results at the indicated depth. The false intermediate estimate,
    introductory overstatement and attribution limits are expressly
    excluded from the finding. Verifier quotations are inapplicable
    because standing and prior reports are outside this subject.
    The mathematical verdict is written in full.

## Verdict and grading

**refutation-failed** for the opening assertions and each of Theorem
1.1(i)–(v), including their stated consequences, for the size-$k$
formulation. The finding relies on Simpson's bound and the unrestricted
upper-count theorem at the stated source depth. It does not validate
the faulty subsidiary assertions identified above. The count is an
asymptotic on the logarithmic scale and the minimum an estimate, so
an exact enumeration or exact minimum at general $k$ remains beyond
the result. This is a written mathematical review. Grading is reserved
for a separate independent grader.
