---
name: problems/additive_bases/E0530/claims/evidence/verify/whole_claim/grade
title: "Problem 530 — grade of the whole written asymptotic review"
desc: |
  Grade for Problem 530. The proof covers the second question only. No Lean
  replay is assumed.
created: 2026-12-22T05:34:53Z
updated: 2026-12-22T05:34:53Z
---

# Problem 530 — grade of the whole written asymptotic review

***

**PASS.** The report meets the contract and supports **refutation-failed**
for the frozen written proof and its application to the second question.

**Independent grader (GPT-6).** I examined the report on 2026-12-22 at
05:31:37 UTC in a fresh, isolated context. I took no part in the construction
or review. I received only the grading assignment and read only the supplied
packet. The independent mathematical reviewer (GPT-6) records a separate
fresh context, the refutation charge, no earlier involvement, the actual
reading, a fixed subject and no excluded exposure. The supplied commission
and contents agree with that account. I found no evidence of advocacy,
other judgments or an isolation breach.

## Scope and contract

I graded
`wiki/problems/additive_bases/E0530/claims/evidence/verify/whole_claim/report.md`
(the supplied `report.md` for that destination) under `docs/verification.md`.
The report records examination at 05:28:07 UTC of the subject frozen
2026-12-22 at 05:23:49 UTC. I compared it with the following supplied texts.

- `wiki/problems/additive_bases/E0530/_index.md`, Statement, second question.
- `wiki/problems/additive_bases/E0530/claims/2026_11_27_gus.md`, Claim and Covers.
- `wiki/problems/additive_bases/E0530/claims/evidence/assets/whole_claim/derivation.md`,
  the complete separate reconstruction proposed for this path.

The restatement retains one fixed positive loss, unbounded witness sizes,
all subsets of each witness and sums with repetitions. The report addresses
all ten repository checklist items, the seven canonical modes and twelve
named patterns. It rederives three linked steps and tests a concrete
endpoint concentration attack, the order of the limits, dependent witness
events and cross-pair collisions. The premise account, full verdict and
limits are explicit. All checks are mathematical. No calculation relies on
an executable, cached output, numerical enclosure or rerun claim.

## Independent checks

**Differences and overlap.** A sum collision $a+b=c+d$ gives
$a-c=d-b$. Zero or identical ordered pairs give precisely the two trivial
matchings, so a doubled summand cannot escape detection. For window length
$H$ the common starts for two points number $(H-|x-y|)_+$. The weights
off zero sum to $H(H-1)$. With $s=|S|$, $L=n^2$, the mean count over
the $L+H$ starts is $Hs/(L+H)$. Its sum of squared deviations is at most
$$
Hs+H(H-1)-H^2s^2/(L+H)=o(H^2)
$$
when $s/n\to1$ and $H=\lfloor n^{3/2}\rfloor$. Summing the deviations
over any starts costs $o(nH)$ by Cauchy–Schwarz. The inner and outer
window counts for any interval differ from its length by at most $H$
each. After division by $H$ the mean gives density $s/(L+H)$, differing
from $1/n$ by $o(1/n)$. Thus the maximum interval discrepancy $q$ is
$o(n)$, including intervals shorter than $H$.

I checked the missing slots in a band by a different lower bound.
Reset $H=\lfloor tL\rfloor$ for fixed $0<t\le1/8$. Each point in $S$
has one full partner interval of length $H$ and every point in
$[2H,L-2H)$ has a second. Each full interval contributes at least
$H/n-q>0$ eventually. The ordered differences are unique. Consequently
the number of occupied signed slots with $H\le |d|<2H$ is at least
$$
(s+(L-4H)/n-q)(H/n-q)=2H-4H^2/L+o(L).
$$
This suffices for the proof's allowance of $12H^2/L$ missing slots.
The report's sharper count also checks out. Replacing the two clipped
partner counts for each first point by their lengths divided by $n$
costs at most $2sq$. For each signed shift the remaining first points
are counted on one interval, costing another $2Hq/n$ in total.
The boundary loss is $2\sum_{d=H}^{2H-1}d/L=(3H^2-H)/L$.

On the negating sequence $e=1/j$, $n\ge j$, $S,U\subseteq [0,L)$,
$s\le n$, even arbitrary $U$ with
$\eta n\le |U|\le n$ gives at least $|U|(H/n-q)\ge\eta H/2$ pairs in the
band. At most $L/j$ hit occupied slots. For large $j$ this leaves
$\eta H/4$ or more on the missing slots, hence squared multiplicity
at least $\eta^2L/192$. Over all shifts the collision count is at most
$|U|s+|U|(|U|-1)\le2L$, since distinct first sites fix at most one
ordered pair in $S$. This includes zero shifts. With $\eta=1/20$,
$153601$ disjoint bands require at least $153601L/76800>2L$.
The dyadic floors obey $2\lfloor x/2\rfloor\le\lfloor x\rfloor$.
The number of scales is fixed before $j$ grows, so even the smallest
scale has positive limiting ratio to $L$. This refutes the proposed
concentration strategy and yields a uniform $e>0$ in (3).

**Labels and simultaneous deletion.** For $x\notin S$ and
$x-a=b-c$ with $a,b,c$ in the Sidon set $S$,
fixing $a$ or $b$ gives a unique ordered pair by the nonzero difference
rule. Fixing $c$ gives at most two orders by the sum rule. Thus each
site meets at most four indices. A greedy choice excludes at most twelve
indices, even if some supports coincide. In the report's example
$x=2$, $S=\{0,1,3\}$, the triples are $(0,3,1),(1,1,0),(3,0,1)$,
confirming the dependence issue. With $n=m^8$ and independent site
probability $1/m$, the selected disjoint
supports give failure probability at most $\exp(-m^4/12)$ per target.
The union over $m^{16}$ sites and the size failure of at most $1/2$
leave positive success probability for each $S$. A shared label forbids
a threshold witness in either set difference, since $x$ and $b$ would
be distinct first sites with the same nonzero difference.

For fixed $0<\varepsilon\le\min(e,1/200)$, let $p=3\varepsilon/2$ and
$\rho=\varepsilon^2/20000$. The representatives precede the deletion.
Padding a sorted label and recording two endpoints gives at most
$(m^{16}+1)^{2m^7+2}$ tests. For $h\le n$ and a binomial deletion count
$Y$, the exponential Markov bound for $Y<ph-\rho n$ has log bound
$-\rho^2n+ph(\rho+e^{-\rho}-1)\le-\rho^2n/2$.
The log test count is $o(n)$, so total failure is at most
$6/7+o(1)<1$, using Markov for the overall deletion count. No
independence between tests or simultaneous random choice of all labels
is needed.

**Packing and application.** Put $k=\lceil(1-\varepsilon)n\rceil$.
For a surviving Sidon $k$-set $T$ and its
representative $S$, both bad counts are at most $L/m$. The forward
bound gives $|T\setminus S|<n/20$ by (3) once $1/m\le e$ and $n$
is large enough. Thus $B=S\cap T$ has size greater than $0.945n$.
With $R=S\setminus T$, the reverse bound pays for both signs of at
most $L/m$ collisions of $R\times B$ with differences of $T$.
The report's example with $R=\{0\}$ and $B=\{1\}$ indeed loses both
signs. The remaining signed pairs and the off-diagonal of $T^2$ use
distinct differences. For $H=\lceil\varepsilon L/100\rceil$ this gives
$$
Q=H^{-2}\sum_z(T_z^2+2R_zB_z)
\le 1+(100/\varepsilon)(1/n+2/m).
$$
Every clipped window is a deletion test, and every deleted site of $S$
lies in $R$. Thus $R_zB_z\ge pB_z^2-\rho nB_z$. Using the two first
moments and Cauchy–Schwarz gives
$$
Q\ge\frac{(1-\varepsilon)^2+3\varepsilon(47/50)^2}
 {1+\varepsilon/50}-\frac{200\rho}{\varepsilon}.
$$
The coefficient $3(47/50)^2-2$ is $1627/2500$. Subtracting
$(1+\varepsilon/50)(1+61\varepsilon/100)$ from the numerator
leaves $(52/2500)\varepsilon+(4939/5000)\varepsilon^2>0$.
After the error $\varepsilon/100$, the lower bound exceeds
$1+3\varepsilon/5$, contradicting the upper bound for fixed loss.

Heredity permits trimming. The maximum surviving size is at most
$\lceil(1-\varepsilon)n\rceil-1<(1-\varepsilon)n$ even at integer
thresholds. For $c=1-7\varepsilon/4$, the actual $N$ satisfies
$N\ge cn^2$ and $c-(1-\varepsilon)^2=\varepsilon(1/4-\varepsilon)>0$.
Hence $\delta=1-(1-\varepsilon)/\sqrt c$ is fixed and positive.
The real embedding preserves cardinalities and reflects all sums.
The attainable maximum sizes for real $N$-sets form a nonempty subset
of $\{0,\ldots,N\}$, with minimum $\ell(N)$ by heredity.
Unbounded witness sizes therefore give
$\liminf\ell(N)/\sqrt N\le1-\delta<1$. They defeat the eventual
uniform lower guarantee at tolerance $\delta$ regardless of the upper
guarantee.

## Premises and limits

Tracing the deductions and consequences gives no consumed native claim,
pending standing, nonstandard external theorem or formal premise.
The finite probability and counting inequalities and limiting arguments
above suffice. I checked the two companion definitions and the reported
passages of the unversioned Conjectures.io Solution identified in
`derivation.md` as inert text. The integer witness in
`assembly_int_counterexample` and the use of the first conjunct in
`target` support the report's distinction between exhibiting a loss
and merely negating a conjunction. The written proof establishes that
loss on its own. This grade covers neither the order question nor an
optimal constant. It establishes no source chronology, live catalog
expansion, Lean build, kernel replay or repository filing.
