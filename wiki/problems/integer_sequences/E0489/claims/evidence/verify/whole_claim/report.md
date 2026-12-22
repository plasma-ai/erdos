---
name: problems/integer_sequences/E0489/claims/evidence/verify/whole_claim/report
title: "Problem 489 · Independent review of the written proof"
desc: |
  Review for Problem 489. The proof covers every admissible sieve and the
  strict real cutoff.
created: 2026-12-22T05:33:53Z
updated: 2026-12-22T05:33:53Z
---

# Problem 489 · Independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh, isolated
context. I had no part in writing the claim or reconstruction and had not used
them in earlier work. I examined the supplied freeze of 2026-12-22 05:25:22
UTC on 2026-12-22 at 05:26 UTC.

**Subject.** I checked the entire implication for strict positive real
cutoffs, the assertion about infinitude, and the match to the problem. The
frozen passages and proof are identified by these repository paths.

- `wiki/problems/integer_sequences/E0489/_index.md`, Statement.
- `wiki/problems/integer_sequences/E0489/claims/2026_07_15_snyder.md`, Claim,
  including its two concluding sentences.
- `wiki/problems/integer_sequences/E0489/claims/evidence/assets/whole_claim/derivation.md`,
  the proposed snapshot of the complete written reconstruction, lines 1–213.

I read only the supplied assignment, verification rules, statement and premise
extracts, and full reconstruction. Those were the allowed materials. I
reviewed the unchanged frozen copies. I saw no private author reasoning,
standing, other reviews or substantive messages about the proof. I did no
outside search. I treated the source references as provenance only.
Attribution, historical accuracy, the linked outline and archive, formal
statements and formal replay are outside this verdict. The independent
arguments and test cases are below. No code, data files or computational
checks are required.

## Restatement

For every set $A$ of natural numbers with $A(t)=|A\cap[1,t]|=o(\sqrt t)$ as
$t\to\infty$, take the **positive** integers having no divisor in $A$, as
specified in the problem. If $1\in A$ there are none. Otherwise there are
infinitely many. In their increasing enumeration, let $G_b$ be the distance
from $b$ to the next member. For each such $A$ there is a finite real $L$ such
that

$$
\frac{1}{x}\sum_{b\in B,\ b<x}G_b^2\longrightarrow L
\quad (x\to+\infty,\ x\in\mathbb R).
$$

The full gap counts whenever its left endpoint qualifies. The denominator is
the cutoff. No uniform limit in $A$ is asserted.

## Weakest steps and independent checks

### 1. Prefix density, progression restriction and the last successor (lines 18–99)

Zero divides no positive integer. Rounding $t$ down preserves the count and
changes the square root by a factor tending to one. With $1$ absent, a finite
sieve has period the product of its positive moduli, including period one for
the empty sieve. Every block of that length contains a survivor congruent to
one. The next distance is bounded by the period, and repeating the forward
membership pattern repeats the cost. Writing $X-1$ as whole periods plus a
remainder gives the period mean after division by $X$.

For infinite $A$, the sequence $r^2/a_r$ tends to zero, so its supremum $D$ is
finite, including all initial terms. Thus the reciprocal series converges.
Since $a_r\ge2$, integrating $1/(1-u)\le2$ up to $1/a_r$ shows that the
logarithms of the product factors have summable absolute values. Hence
$\delta>0$. Independently, writing $\min(r,s)$ as the count of positive
integers $j\le r,s$ gives

$$
\sum_{r,s\ge h}\frac{\min(r,s)}{a_ra_s}
=\sum_{j\ge1}\left(\sum_{r\ge\max(j,h)}1/a_r\right)^2
\le4D^2\left(1/h+\sum_{j>h}j^{-2}\right)
$$

for integral $h\ge1$. Finite partial sums increase to this identity. This
checks (1) and its tail, using $\sum_{r\ge k}r^{-2}\le2/k$.

I tested overlapping moduli. For $2,4$ the true avoidance proportion is $1/2$
while the product is $3/8$. Independence of avoidance events would be false.
For the general lower bound, take the prime powers exactly dividing the least
common multiple. Uniform residues yield independent prime-power residues and
therefore independent truncated valuations, with the zero residue assigned the
top valuation. A modulus divides precisely when all required thresholds are
met. Its avoidance indicator is nonincreasing in each coordinate and has the
stated mean since the modulus divides the period. For two nonincreasing
functions of a single coordinate, the product of their differences on two
independent draws has expectation twice their covariance and is nonnegative.
In more coordinates the covariance equals the mean conditional covariance plus
the covariance of the conditional means given the last coordinate. The former
is nonnegative by induction. The latter is nonnegative because the remaining
coordinates have the same law at each value of the last one. Iterating on
products of nonnegative indicators gives the claimed lower bound, also valid
for the empty product.

On $1\bmod Q$, any prefix modulus sharing a prime with $Q$ is harmless. The
remaining least common multiple $P'$ is coprime to $Q$. In every $QP'$
consecutive integers the $P'$ candidates run through all residues modulo $P'$
once, so at least $\delta P'$ survive. Discarding a partial block loses at
most $QP'$ in the lower estimate at any offset. With $Q=1$ and the indicated
fixed prefix, the full count in $(X,2X]$ is at least $(\delta-2\tau_M)X-P'>0$
eventually. The tail loss bound includes all positive multiples up to $2X$, so
it incurs no error per omitted modulus. This proves infinitude and bounds
every successor needed for the integer cutoff by $2X$, even across the cutoff.

### 2. Obtaining enough primitive pairs after selection (lines 101–142)

I tried concentrating the prefix survivors on very few ranks and choosing
representatives with common factors. Fix an integer $Y\ge256/\delta^2$, then
$Q=Y!$, then $M$ so that $\tau_M\le\delta/(8Q)=\eta$. The progression lower
bound on $G-1$ sites yields $4\eta G$ as soon as $G\ge2+2Q^2P'/\delta$.
Increase this threshold to include $G\ge1/\eta$ and round up. All these
choices depend only on $A$ and the fixed parameters.

Every candidate in the open gap has a tail divisor. In each group of $k$
points with a given label $r$, the excess $k-1$ is at most $G/a_r$ by spacing.
Total excess is therefore at most $\eta G$. Of at least $3\eta G$ distinct
labels, at most $\eta G$ are below $\eta G$. Keeping one per remaining label
gives at least $2\eta G(2\eta G-1)\ge2\eta^2G^2$ ordered distinct pairs.

For any choice of the representatives, a common prime $p$ exceeds $Y$ since
all the points are one modulo $Y!$. Two of its multiples in the selection
differ by a multiple of $Qp$. Thus if there are $k\ge2$ multiples, then
$k(k-1)\le2(k-1)^2\le2G^2/(Qp)^2$. For smaller $k$ the pair count is zero. The
union bound gives at most $2G^2/(Q^2Y)\le\eta^2G^2/2$ bad pairs. This leaves
the required $\eta^2G^2$ good ones. The two powers of $Q$ in this loss are
essential since $\eta$ itself decreases as $1/Q$. The bound uses no
equidistribution after selection.

### 3. One count across all gaps for a pair of ranks (lines 144–181)

For fixed ordered labels, $|m-n|<G\le W=\min(r,s)/\eta$. Interior points from
different gaps cannot coincide. The ordered points are primitive, so the ratio
$m/n$ identifies the point uniquely. In increasing slope order, consecutive
determinants are positive multiples of $a_ra_s$ by factoring the two rows of
the coordinate matrix. This divisibility holds even for composite moduli. The
triangles have disjoint open slope intervals and lie in the stated convex
strip and square. Their combined area is at most $2X\cdot2W$, including when
$W>2X$.

I also checked the constant without using triangle packing. Change coordinates
to $(n,d)=(n,m-n)$, preserving determinants, and order by $q=d/n$. Write
$R=2X$. Insert points on successive connecting segments wherever $q$ crosses
$\pm W/R$. The inserted points stay in $0<n\le R$, $|d|\le W$. Slopes on each
segment increase, and inserting $z=(1-u)v+uw$ preserves the sum since
$\det(v,z)+\det(z,w)=\det(v,w)$. A consecutive determinant is
$n_i n_{i+1}(q_{i+1}-q_i)$. In the middle interval their sum is at most
$R^2(2W/R)=2RW$. On either outer interval each is at most

$$
W^2(1/q_i-1/q_{i+1}),
$$

using $n\le W/|q|$ and like signs. The sum telescopes to at most $RW$ on each
side. Hence the original $t-1$ determinants total at most $4RW=8XW$, giving
the claimed bound for $t\ge2$. For zero or one point it holds directly.

Each used label is at least $\eta G\ge\eta H$ by selection and at most $A(2X)$
because its modulus divides a positive coordinate at most $2X$. Consequently
the additive one is paid at most $A(2X)^2$ times over **all** gaps. Dividing
the upper count by $\eta^2 X$ gives precisely (2), with $8/\eta^3$ multiplying
the double tail. The first term tends to zero since
$A(2X)^2/X=2(A(2X)/\sqrt{2X})^2$. The second can be made arbitrarily small
first, taking $h=\lceil\eta H\rceil$ in the tail estimate. No rate of decay of
the little-oh is needed.

## Strongest attack

I tried to reuse two high ranks in many disjoint gaps so that one ray alone
contributes many points. Even the progression constraint would allow a failure
of the strip estimate without primitivity. For an isolated test of that
estimate, take $W\ge Q(Q+1)$, $c\equiv1\pmod Q$ with $c>8(Q+1)W$, moduli
$c,c+Q$, and $X=(Q+1)(c+Q)$. The two points

$$
(c,c+Q),\qquad ((Q+1)c,(Q+1)(c+Q))
$$

meet the coordinate, divisibility, strip and progression conditions. Yet
$1+8XW/(c(c+Q))<2$. The second point has common factor $Q+1$. This tests the
local bound without the gcd condition and asserts no actual sieve gaps. In the
proof that point is excluded, while the first is primitive since
$\gcd(c,Q)=1$. More generally a second positive integral point on a primitive
ray must be a nontrivial integer multiple or the same point. The coprime
selection excludes the former, and disjoint interiors plus counting once
exclude the latter. Distinct nearby rays incur the determinant cost proved
above. This defeats repeated ranks even if the associated gaps occur at widely
different scales.

## Completion and exact cutoff (lines 183–213)

For fixed integer $H\ge2$, a first later member at distance $H$ or more gives
zero truncated cost. So does a nonmember. Every other cost is determined
within $[n,n+H-1]$. The periodic prefix average therefore converges with its
own fixed period. A discrepancy anywhere through $X+H$ can alter at most $H$
starting windows, each by at most $H^2$. There are at most $(X+H)\tau_M$ such
discrepancies by summing counts of positive multiples. In particular windows
crossing $X$ have been covered. For $X\ge H$ the error is at most
$2H^3\tau_M$. This prefix may grow independently of the one fixed in the
long-gap proof. Choosing it for the given $H$ and tolerance, then comparing
two sufficiently late prefix averages, proves the Cauchy assertion for $U_H$.

The discarded terms are exactly those with $G_b\ge H$. Choose one large $H$ so
that (2) eventually bounds their normalized sum by $\varepsilon/3$. At two
sufficiently large integer cutoffs the two tail errors and the difference of
truncated means then sum to less than $\varepsilon$. Completeness gives a
finite limit. For $x=k$ the start $k$ is excluded, while for $k<x<k+1$ it is
included if it survives. Both agree with the strict cutoff $\lceil x\rceil$.
Successors are unchanged. Multiplication by $\lceil x\rceil/x\to1$ proves the
real limit in both sieve cases.

## Checklist

| Item | Verdict and basis |
| --- | --- |
| Quantifiers and scope | Sound. Every permitted $A$ is covered. Eventual bounds hold for all sufficiently large cutoffs and all qualifying gaps. Zero, one, the empty sieve, and strict endpoints are accounted for. |
| Circularity | Clear. Infinitude follows before using gaps. The correlation argument reduces the number of coordinates, then iterates over a finite list. Neither termination nor the limit is presumed. |
| Model and convention changes | Sound. The periodic approximation has an explicit window error and (2) restores the entire omitted cost. No axiom-system extension or classification is involved. |
| Finite and statistical overreach | Clear. Finite residue counts are exact. Dependence of overlapping divisibility events is handled explicitly. Neither a sample nor a heuristic average supports the general result. |
| Uniformity | Sound. The threshold and constants may depend on $A$. The progression error is independent of location. The large-gap estimate fixes one prefix for all $H,X$. The bounded-cost approximation fixes $H$ before varying the prefix. |
| Extremal conclusions | No sharpness or attainment claim. The bounded rank constant exists by convergence, and the tail is controlled in squared gap units divided by the cutoff. |
| Consequences and composition | Sound. No exceptional gaps are discarded. The lower density and successor bounds, pair inventory, global count, Cauchy comparisons and real transfer supply each successive hypothesis. Infinitude fails exactly for $1\in A$, so the stated answer covers the whole question. |
| Computation | Inapplicable. No numerical enclosures, iteration limits, programs or test harnesses enter the proof. |
| Reproduction | Inapplicable to execution. No rerun, coverage, cache or gate claims are used. The mathematical checks are recorded here. |
| Source and verdict fidelity | The proof entails both supplied statements under the problem's positive-integer convention. No verifier ruling is quoted as evidence. External provenance and formal fidelity were excluded. Verdict words are given in full. |

## Premises and reliance

Reading every deduction including the conclusions, I find no consumed native
claim, pending dependency or batch ordering. The assumptions are precisely the
set and sparsity conditions and the infinite enumeration for the gap
expression. The proof derives that enumeration whenever $1$ is absent.

The Chinese remainder theorem as stated in the supplied written-scope
paragraph gives a bijection between residues modulo a product of pairwise
coprime positive moduli and tuples of individual residues. I checked this
supplied statement and its application at statement depth. The exact prime
powers in the period are pairwise coprime and multiply to the period. Uniform
tuples therefore have independent coordinates. For the progression,
multiplication by $Q$ permutes residues modulo $P'$ by coprimality. The
remaining uses of factorization, elementary inequalities, triangle area and
real completeness are standard. The correlation, sieve, geometry and
convergence steps were checked directly above. No external literature result,
outline, formal theorem or previous verdict supplies an additional premise.

## Verdict and grading

**refutation-failed** for the whole written claim and the proposed
reconstruction, including the strict real cutoff and the consequence about
infinitude. I found no unsupported essential inference. This verdict concerns
the supplied mathematical text alone. Grading is separate.
