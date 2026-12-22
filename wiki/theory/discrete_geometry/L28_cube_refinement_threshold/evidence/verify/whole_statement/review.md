---
name: theory/discrete_geometry/L28_cube_refinement_threshold/evidence/verify/whole_statement/review
title: "L28 and Problem 769 — whole-statement refutation review"
desc: |
  On 22 December 2026 UTC the independent reviewer reported
  refutation-failed for the complete proof of L28 and for its application
  to the proposed lower bound in Problem 769.
created: 2026-12-22T02:57:02Z
updated: 2026-12-22T02:57:02Z
---

# L28 and Problem 769 — whole-statement refutation review

***

## Subject and independence

I examined the text frozen at 2026-12-22 02:32:25 UTC on 2026-12-22 UTC.
I was the independent mathematical reviewer (GPT-6), in a fresh context.
I did not construct the argument, collaborate on it or previously use it as
a premise. The charge was to refute the entire L28 statement and proof and
then test the full deduction for `n_to_n` against the problem as posed.

The allowed and actual reading was the supplied, unchanged extraction of
the following sections and the complete review contract in
`docs/verification.md`. These are the exact mathematical inputs.

- `wiki/theory/discrete_geometry/L28_cube_refinement_threshold/_index.md`,
  the `statement:` field, including the odd-dimensional limit.
- `wiki/theory/discrete_geometry/L28_cube_refinement_threshold/_proof.md`,
  the whole proof, including its opening dissection convention.
- `wiki/problems/discrete_geometry/E0769/_index.md`, Statement and Formulation.
- `wiki/problems/discrete_geometry/E0769/claims/2026_10_19_plasma_ai.md`,
  Claim, including the bound and the negative answer.

The review uses positive homotheties and translations, closed cubes with
disjoint interiors and the inclusive integer threshold. The independent
derivations and test cases are below. No code, data files or numerical
experiments enter either argument. I read no checkout, search results,
private mathematical context, prior reviews or acceptance text and received
no excluded communication. The assignment specified that L28 acceptance
was pending. I did not inspect a live ledger.

## Restatement

For every pair of integers $d,M\ge2$, put $s_j=j^d-1$ for integers
$2\le j\le M$. If their greatest common divisor is one, then for **each**
integer

$$
k\ge T(d,M)=1+(2^d-2)(M^d-1)
$$

there is a finite cover of $[0,1]^d$ by exactly $k$ closed translates of
positive scalar multiples of $[0,1]^d$, all contained in it and with
pairwise disjoint interiors. For each odd $d\ge3$ the particular integer
$M_d=\lfloor\sqrt{3d}\rfloor+1$ satisfies the hypothesis. With $c(d)$ the
least positive integer from which every count is possible, L28 concludes
$c(d)/d^d\to0$ along the odd dimensions.

The problem claim uses these same assertions and gives
$c(d)\le T(d,M_d)$ for every odd $d\ge3$. Its last assertion means that
for every real $C>0$ and every integer $N$ there is an integer $n\ge N$
with $c(n)<Cn^n$. This answers the second question. It leaves the wider
request for good bounds open to further work.

## Weakest steps

### 1. A reachable residue must lift to a feasible count

A signed integer combination need not describe a dissection. Put $a=s_2$
and $B=s_M$. The integer combinations of the increments contain 1 under
the gcd hypothesis. Indeed, their least positive element divides every
generator by division with remainder and so equals 1. Modulo $a$, replacing
each coefficient by its least nonnegative residue preserves the sum.
Multiplying the combination for 1 by any desired residue before doing this
gives an actual directed walk to it. This checks the subgroup step without
requiring any one increment to generate the group.

Remove the segment between two visits to the same vertex. Every subsequent
edge is still available from that vertex. A shortest walk therefore has at
most $a-1$ steps, including the empty walk for residue zero. Lifting the
remaining labels to their original values gives a sum $w$ between zero and
$(a-1)B$. Removal can change the integer sum, which is why the bound matters.
For $t=k-1\ge(a-1)B$ choose the walk for $t\bmod a$. Then
$q=(t-w)/a$ is an integer and $q\ge0$. The proof's additional increments
are $q$ copies of the increment of size $a$, each obtained with $j=2$.

Start with one cube. At each step a tile of side $h>0$ exists. Dividing
each edge into $j$ equal intervals gives $j^d$ closed subcubes of side
$h/j$ whose union is the tile. Their interiors lie inside the old interior
and are disjoint. Even on a partially subdivided common face there is no
interior overlap. Replacing the tile adds exactly $s_j$. The finite list of
labels followed by the $q$ replacements gives exactly $1+w+qa=k$.

Two boundary tests put pressure on different parts of this argument.

- For $d=2,M=3$, the increments are 3 and 8. Residue 1 needs two steps
  of size 8, attaining $(a-1)B=16$. The first promised count is 17 and
  needs no padding. The next two increment totals are $17=8+3\cdot3$
  and $18=6\cdot3$, testing padding and the empty walk.
- For $d=6,M=7$, no single increment is coprime to $a=63$. The increments
  through $j=6$ are divisible by 7, and $7^6-1$ is divisible by 3.
  Yet $\gcd(63,728)=7$ and $7\nmid7^6-1$. Collective generation is
  essential, and the argument handles it. With $M=2$ the sole increment
  is $a>1$, so the conditional assertion there is vacuous.

### 2. A common prime on either side of the cutoff

Fix odd $d\ge3$ and write $M=M_d$. Then $M\ge4$ and $M^2>3d$, even if
$3d$ is a square. Any common prime $p$ must exceed $M$, since otherwise
$s_p\equiv-1\pmod p$. In particular $p$ is odd. The roots of $X^d-1$
in the nonzero field elements form a subgroup $H$ by multiplication and
inversion. It contains $1,\ldots,M$. Each distinct root removes a linear
factor, so $|H|\le d$ even if $p$ divides $d$. Also
$(x^{(d+1)/2})^2=x$ for $x\in H$.

For $p\le M^2$, the squaring map pairs $x$ with exactly $-x$ on the
nonzero elements, so there is a least positive nonsquare $r$ with
$2\le r<p$. Test the possibility $r\ge M+1$. Then
$m=\lceil p/r\rceil\le M$, and $r$ cannot divide the prime $p$.
Thus $1\le mr-p<r$. Both $m$ and $mr-p$ represent nonzero squares,
the first by membership in $H$, the second by minimality of $r$.
Their quotient gives $r$ modulo $p$, a contradiction. Equivalently, in
the proof's unrestricted ceiling argument $m<p$ since $r\ge2$ and
$p\ge5$. A nonsquare $m$ must satisfy $m\ge r$, whence
$(r-1)^2<r(r-1)\le r(m-1)<p$. This confirms the strict rounding step.

For $p>M^2$, denominators through $M$ are units. Two ordered coprime
pairs $(b,c),(b',c')$ mapping to the same quotient in $H$ would give
$p\mid bc'-b'c$. The two products lie in $[1,M^2]$, so the difference
has absolute value at most $M^2-1$. Equality over the integers follows,
and positive reduced representatives are unique. Both orders of a pair
are legitimate here. The diagonal contributes just $(1,1)$.

Each rejected pair has a common divisor $j$ from 2 to $M$. Counting all
such divisors overcounts rejected pairs, in the required direction.
The rejected fraction is at most $\sum_{j=2}^M j^{-2}$. For $j\ge6$,
$j^{-2}<1/(j-1)-1/j$, so the infinite tail is strictly below $1/5$.
This also checks the proof's decreasing-integrand estimate. The first
four terms and the tail bound sum to

$$
(900+400+225+144+720)/3600=2389/3600<2400/3600.
$$

Consequently there are more than $M^2/3>d$ distinct elements of $H$,
impossible. Both prime ranges are exhausted. The positive gcd can have
no prime factor, so it is one.

### 3. Minimality and the scale of the conclusion

For every $d\ge2$ even the choice $M=a=2^d-1\ge3$ includes $a$ and
$a^d-1$ among the increments. They are coprime. Thus the proved general
construction makes the set of positive integer thresholds nonempty in
every such dimension. It has a least element by well-ordering. In dimension
one equal subintervals suffice. In particular the definition of $c$ does
not require a separate eventual-existence theorem.

For odd $d\ge3$ the proved gcd statement puts $T(d,M_d)$ in that set.
Using $M_d\le\sqrt{3d}+1$ gives a direct check in the requested units,

$$
0<\frac{c(d)}{d^d}\le\frac{T(d,M_d)}{d^d}
   <\left(\frac{2M_d}{d}\right)^d
   \le\left(\frac{2\sqrt3}{\sqrt d}+\frac2d\right)^d.
$$

The base is eventually below $1/2$. The proof's logarithmic estimate
also holds. The error from rounding up is at most
$d\log(1+1/\sqrt{3d})\le\sqrt{d/3}$ above
$\tfrac12 d\log d+d\log(2\sqrt3)$. After subtracting $d\log d$,
the upper bound tends to $-\infty$. Given $C>0$ and $N$, take any odd
$d\ge\max(3,N)$ sufficiently large that the base is below $1/2$ and
$2^{-d}<C$. This supplies the required violation of the proposed lower
bound, regardless of what happens in even dimensions.

## Strongest attack

I tried to place a common prime just below $M^2$, where cross-products
can collide modulo $p$ and the counting argument alone cannot exclude
the prime. A least nonsquare just beyond the initial block would defeat
the other argument if its rounding were off by one. Besides the direct
ceiling check above, division gives an independent obstruction. Write
$p=qM+v$. Because $M<p\le M^2$ and $p$ is prime, we have
$1\le q<M$ and $1\le v<M$. Then $q,M,v\in H$ would imply
$qM/v=-1$ in the field. But $(-1)^d=-1\ne1$. Above the cutoff the
cross-product bound rules out even one collision among reduced pairs.
The parity restriction is real. For $d=6$ the prescribed formula gives
$M=5$ and 7 divides every increment, as the sixth powers of $2,3,4,5$
are all 1 modulo 7. This fails to refute any asserted case.

For the application I tested whether an arbitrarily large even-dimensional
ratio could preserve the proposed lower bound. Such behavior could defeat
a claim of full convergence. It cannot remove any of the arbitrarily late
odd violations constructed above.

## Checklist

These findings cover L28 and its use in the problem claim.

- **Quantifiers and scope — sound.** All counts from the inclusive
  threshold occur. The prescribed $M_d$ and the limit concern every odd
  dimension from 3 and the odd subsequence respectively. No exceptional
  set or density argument occurs. The final negation needs arbitrarily
  late violations, with no upper-limit assertion over all dimensions.
- **Circularity — absent.** Generation uses integer divisibility, the
  walk shortens by a positive number of edges, and refinement runs for
  a specified finite number of steps. No induction assumes termination,
  threshold existence or an equivalent target.
- **Model and convention changes — sound.** The directed walk lifts to
  nonnegative integer increments and each has a geometric realization.
  The stated decomposition permits shared boundaries and unequal sizes.
  No relaxed limit replaces a dissection. There is no axiom extension or
  model-class classification to compare.
- **Finite and statistical overreach — absent.** The finite examples
  test possible failures only. The divisor union bound is deterministic
  and needs no independence. There is no sampling, averaging or inference
  from correlated observations.
- **Uniformity — sound.** The walk bound uses the displayed $d,M$ only.
  The divisor estimate is absolute, and the rounding error has the explicit
  bound above for all odd $d\ge3$. No exchange of limits is needed.
- **Extremal conclusions — sound.** An admissible integer threshold exists
  and bounds the minimum from above. The ratio itself is squeezed to zero
  along odd dimensions. No sharp threshold or attainment of zero is claimed.
- **Consequences and composition — sound mathematically.** The supply
  of refinable tiles never runs out. The odd gcd supplies precisely the
  general theorem's hypothesis. Its all-count conclusion bounds $c(d)$,
  the bound yields the limit, and the limit defeats every eventual positive
  lower constant. The standing condition below applies separately.
- **Computation — inapplicable as a software check.** Arithmetic and
  inequalities were checked exactly above. Neither argument uses a
  numerical bracket, iteration cap, periodic window, test harness or
  program exit status.
- **Reproduction — inapplicable to executable evidence.** There are no
  rerun or coverage assertions, generated data, gates or caches. The
  mathematical checks use only the stated inputs.
- **Source and verdict fidelity — sound within the extraction.** The
  problem claim keeps the scope of L28 and interprets $\gg$ as a positive
  uniform eventual lower factor. No literature or verifier ruling is
  quoted. Checking later standing text against a ruling lies outside the
  blind subject. Verdicts below are written in full.

## Premises

**L28 consumes no local claim.** The opening link identifies its target.
Grid subdivision, integer combinations, the elementary field arguments,
the divisor sum and the logarithm bound require no source-owned result.
The gcd is an explicit hypothesis for general $d,M$ and is independently
discharged for the specified odd cases. No external-source interface or
literature reading applies.

**The application consumes L28 alone.** Its general construction, odd gcd
and odd limit match the three clauses reviewed above. Minimality yields the
displayed bound from the first two. The problem supplies the definition and
the question, with existence checked above. The final negation uses just
the meaning of the quantifiers. I found no omitted premise in either text.

**Current reading.** L28 acceptance is pending. The extraction supplies
the statement and proof but no live standing row. The application cannot
yet rely on L28 as an accepted premise. Its deduction is assessed on the
explicit assumption of L28.

**Prospective reading.** Apply the unconditional reading only after the
grader confirms at filing that the actual L28 row is at least tier 1,
is not stale and covers the statement and proof reviewed here. L28 must
be accepted first. Otherwise retain the conditional reading. This is an
individual review.

## Verdict and grading

- **L28 — refutation-failed** for the whole frozen statement and proof.
- **Problem 769, `n_to_n` — refutation-failed** for the deduction assuming
  L28. With the prospective standing confirmed, **refutation-failed** for
  the complete negative answer under the stated convention. Unconditional
  reliance remains pending under the current reading.

This review certifies no optimal bound, even-dimensional asymptotic or
resolution of the full open-ended bounds question. A separate grader
must assess the report and independence and select the applicable premise
reading. I assign no grade or tier.
