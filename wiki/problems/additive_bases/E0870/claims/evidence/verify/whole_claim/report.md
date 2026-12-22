---
name: problems/additive_bases/E0870/claims/evidence/verify/whole_claim/report
title: "Problem 870 and Theorem 1 — independent mathematical review"
desc: |
  Review for Problem 870. Koch disproves the implication when all
  representations count. The question about a growing disjoint count is
  separate.
created: 2026-12-22T04:13:54Z
updated: 2026-12-22T04:13:54Z
---

# Problem 870 and Theorem 1 — independent mathematical review

***

## Subject and independence

**Reviewer.** GPT-6, independent mathematical reviewer in a fresh, isolated
context. I did not construct the argument, help develop it or build on it in
prior work. My charge was to refute the entire written proof and its application
to the stated problem, including by finding an unsupported essential inference.

**Subject.** Examined on 2026-12-22 UTC, using the extraction frozen on
2026-12-22 at 04:02:09 UTC. The repository subjects as reproduced in
`subject.md` are

- `wiki/problems/additive_bases/E0870/_index.md`, Statement and Formulation
  (lines 9–21 of the extraction),
- `wiki/problems/additive_bases/E0870/claims/2026_11_30_koch.md`, Claim and
  Depends on (lines 23–37), and
- `library/additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1.md`,
  Statement (lines 39–53).

I reviewed all clauses of Theorem 1 for all three conventions and the negative
answer for counts of **all** representations by at most $k$ terms. The proof
is B. L. Koch, *Polynomially many representations in additive bases without
minimal subbases*, version 2.0, 30 November 2026, DOI
`10.5281/zenodo.24667305`, pp. 1–6, through the end of the proof in §5.
Proof line numbers below refer to the frozen extract `koch.tex`, lines 1–154
from `Polynomial_Representations.tex`, identified in `subject.md` lines 55–73.

**Reading and exclusions.** I read the entire allowed packet, including
`subject.md`, `verification.md`, the TeX as text, and the six supplied page
images identified under Premises. I read the frozen inputs as supplied and
left them unchanged. I received no prior assessment, private advocacy or
author working context. No excluded communication or search material entered
the review. I did not inspect the live repository, retrieve other sources or
compile the extract. This is a mathematical review. All independent arguments
are below. There is no computational evidence, code or rerun step.

## Restatement

For **each** integer $k\ge3$, real $0<\gamma<1/(k-1)$ and integer
$d\ge1$, there is one set $A$ of positive integers with at least
$n^\gamma$ distinct $k$-subsets summing to $n$ for every sufficiently
large integer $n$. Consider separately sums of exactly $k$ distinct
elements, exactly $k$ elements with repetitions allowed, and one through
$k$ elements with repetitions allowed. For each convention and **every**
$B\subseteq A$, $B$ represents all sufficiently large integers precisely
when $A\setminus B$ is finite. The threshold may depend on $B$. For each
convention, the maximum number $\nu_A(n)$ of representations with mutually
disjoint sets of summands has limit inferior $d$. Infinitely many integers
need $k$ summands even allowing repetitions. Thus the order is exact and
there is no inclusion-minimal subbasis for any of the three conventions.

In particular, for every $k\ge3$ the proposed implication in Problem 870
fails for every positive $c(k)$. Here $r(n)$ counts all representations
using at most $k$ summands. The endpoint exponent, the question with a
growing disjoint count, and the separate observation after §5's proof are
outside this conclusion.

## Checklist

1. **Quantifiers and scope — sustained.** The probability-one statements give
   finite exceptional prefixes, by summable tails. There is no replacement of
   a density-one conclusion by eventual coverage and no omitted exceptional
   set. A single realization works for every subset and all three conventions
   for the fixed parameters. The active subsequence is infinite. Its exact
   value gives a limit inferior, with no upper bound on the intervening values
   claimed. The estimates allow $k=3$, $d=1$, and every interior exponent.
2. **Circularity and termination — none found.** The induction in Lemma 2
   decreases the number of variables. Each finite row choice has a nonempty
   set of assignments. Each site can be chosen after finitely many previous
   sites. Membership stabilizes by separated edit intervals. Infinitude of
   $A$ follows from non-sites before it is used to prove infinitely many
   activations.
3. **Model and convention changes — sustained.** Each deterministic inventory
   together with $R$ covers all final summands at its site. The surviving
   balanced sets are actual strict representations. The upper obstruction covers
   even the most permissive convention. These implications give the required
   transfers directly. No axiom-extension or model-class classification is
   involved.
4. **Finite and statistical overreach — none found.** No finite test or
   heuristic average supports the universal conclusions. Intersecting sets
   enter the ordered overlap sum. In the deletion argument independence is
   used only for distinct random coordinates, with a common core conditioned
   on when needed. There is no statistical inference from sampled runs.
5. **Uniformity — sustained.** Constants may depend on the fixed parameters
   and auxiliary choices. The initial threshold and the matching constant
   for $R$ may depend on the realization. Lemmas 4–5 control all relevant
   $n$ and families at once at each sufficiently late site, independently
   of activation. No uniformity as $\gamma$ approaches an endpoint is used.
6. **Extremal conclusions — sustained.** Positive summands give finite
   representation families for fixed $n$. The matching number is computed
   by an attained lower bound and a cover of the same size at every active
   site. The off-site matching number grows without bound. The polynomial
   count alone would not establish either assertion about this maximum.
7. **Consequences and composition — sustained.** The size and location of
   every protected inventory, availability of the rows and final membership
   of anchors follow from the recursion. The two directions for subbases,
   minimality, exact order, logarithmic consequence and historical distinction
   are checked separately below. No unproved premise of an intermediate
   construction is carried into the conclusion.
8. **Computation — inapplicable.** The argument is analytic and combinatorial.
   There is no numerical bracket, iteration cap, test harness, failure exit
   or bounded enumeration offered as certification.
9. **Reproduction — inapplicable.** There is no rerun instruction, cached gate,
   reproducibility claim or computational leg.
10. **Source and verdict fidelity — sustained within the extract.** The
    problem and claim match the theorem with the count distinction below.
    I checked the cited theorem interfaces directly against the images.
    There is no prior verifier quotation in the subject. The verdict is
    spelled out below.

## Proof examination

### Parameters and initial random set — `koch.tex` lines 17–52, Lemma 2

Put $q=k-1$. Since $q\gamma<1$, one can take
$(1+\gamma)/k<\theta<1/q$. With $\alpha=1-\theta$,
$\beta=k\theta-1$, one has $0<\gamma<\beta<\theta$,
$\eta=\theta-\beta=1-q\theta>0$, $\lambda=1-q\gamma>0$ and
$\rho=\lambda-\eta=q(\theta-\gamma)>0$. In particular both losses in
§4 will have a strict saving, even if small.

Include each positive integer $x$ in $R$ independently with probability
$x^{-\alpha}$. A strict representation is a $k$-element subset of sum
$n$. It is balanced if contained in $[n/(2k),2n/k]$.

For positive integer coefficients at most $k$, any solution of
$\sum_{i=1}^v a_i x_i=m$ in $1\le v\le q$
distinct positive integers uses a coordinate at least $m/(kv)$ and all
coordinates are at most $m$ for $m>0$. Given its position and the other
entries, that large coordinate has at most one value. The distinct-coordinate
probability product therefore sums to at most
$$
 O_k\!\left(m^{-\alpha}
     \left(\sum_{x\le m} x^{-\alpha}\right)^{v-1}\right)
 = O_k(m^{v\theta-1}).
$$
The weight sum follows by integration. For disjoint solutions the product of
individual probabilities is their joint probability, so expanding the $L$th
power of the mean bounds the probability of a matching of size $L$ by
$O(m^{-L\eta})$. Take $L\eta>2$. Summability and the finite number of
lists give almost sure bounded matching size for all $m$, including the
finite prefix since each positive $m$ has finitely many solutions. Nonpositive
targets give none. A maximal matching supplies a cover of at most $v$ times
that bound. Fix a cover vertex and its position in a solution. Removing the
position gives a shorter list and a shifted target, so the inductive bound
applies even if we drop the prohibition on reusing the removed vertex. With
the one-variable base case this bounds the total number of ordered solutions.
Taking all $q$ coefficients equal to one bounds the number of balanced sets
through any fixed vertex, uniformly in the vertex and $n$.

**Wording at lines 33 and 40.** Line 33 does not explicitly say *integer*
coefficients. The finite-list argument and integer shifted targets at line 40
make that convention clear. Only the all-ones case is consumed. A literal
real-coefficient reading would require an additional uniformity argument.
Here is an independent check of that stronger reading, separate from the
written proof. For real $H\le m<2H$ with $H$ dyadic and $H\ge1$,
all solution vectors lie in $[1,2H]^v$. A basis of at most $v$ vectors
from the deterministic solution set for its linear span determines the whole
set. In that span a vector solves the equation exactly when its basis
coefficients sum to one, since $m\ne0$. Restrict to the grid with distinct
entries. Thus at most $O_k(H^{v^2})$ different solution sets arise, including
the empty set. For each, pick one defining equation. The same large-coordinate
estimate gives $O_k(H^{-\eta})$ uniformly. Take $L\eta>v^2+2$, union
bound over these sets, and sum over dyadic $H$. The bounded matching and
cover induction now work simultaneously for real coefficients in $[1,k]$
and real targets, including the shifted targets. This ambiguity leaves no
gap in Theorem 1.

For the balanced lower count choose distinct interior fractions near $1/k$
summing to one. The first $k-1$ disjoint intervals can be made narrow enough
that even the sum of their half-widths keeps the last fraction inside its own
disjoint interior interval. There are $\gg n^{k-1}$ choices of integers.
The forced last entry is integral and disjoint intervals identify positions
uniquely from the resulting subset. Fixing $k-1$ entries also gives the
upper bound. Each subset has probability $\asymp n^{-k\alpha}$, giving
mean $\mu\asymp n^{k-1-k\alpha}=n^\beta$. Distinct sets with the same sum
cannot share $k-1$ entries. Given $j\in[1,k-2]$ shared entries, two private
entries, one from each set, are determined by the other $2k-j-2$ entries. The union has
$2k-j$ sampled values, each of weight $O(n^{-\alpha})$. The ordered
overlap sum is $O(n^{2\beta-\theta})=O(n^{\beta-\eta})$.
The lower-tail bound in Premises gives a summable failure probability at most
$\exp(-c n^\beta)$ for having at most half the mean. A greedy choice
removes at most $k$ times the uniform vertex bound per selected set.
This gives at least $c_R n^\beta$ disjoint sets eventually with $c_R>0$.

### Site sequence — lines 89–96

At fixed $N$, $L=\lceil N^\gamma\rceil$, $M=3(qdL+1)^q$ and
$D=\lfloor N/(1000k^3M)\rfloor$ have orders $N^\gamma,N^{q\gamma}$
and $N^\lambda$, respectively. Thus the floor still tends to infinity.
List all $d$-subsets of the positive integers once as anchor sets $C_j$,
for instance by maximum and then lexicographically. Choose $N_j$ with
$D_j>100k(N_{j-1}+\max C_j+j+k^2)$, $N_0=1$, and at most
$N_j^\gamma$ prior anchors and fresh points.
The old inventory is finite at each step and its
points are at most $N_{j-1}$ by the positive row sums and the anchor size
bound. Both the strict bound on $D_j$ and the prior count bound are
therefore possible together with $N_j\ge2^j$. Taking all old points as
$P$ gives the smallness assumption of Lemma 3. The new inventory has at
most $N_j^\gamma+d+qdL_j=O(N_j^\gamma)$ points, including even earlier
unused ones. Overlap of anchors with older points causes no increase. The
choices can all be fixed before sampling. In particular, the probabilistic
estimates below condition on no activation decision.

Call this inventory through site $j$ the protected set $U_j$. At that
site consider all sums of $N_j$ in one to $k$ terms from $U_j\cup R$,
with repetitions. If a value outside $U_j$ occurs, mark the largest such
value. Thus every mark belongs to $R\setminus U_j$.

## Weakest steps

### 1. Planting with repetitions — lines 54–87, Lemma 3

The dangerous alternative is a sum mixing rows, possibly repeating a single
label. Write $N=qb+e$, $0\le e<q$. Assign $L$ rows to each anchor,
writing $c(i)$ for the anchor of row $i$. With integers
$1\le u_{i\ell}\le M$, the $q-1$ points $b+Du_{i\ell}$ and final
point $b+e-c(i)-D\sum_{\ell<q}u_{i\ell}$ sum to $N-c(i)$. For any multiset
of $q$ labels the coefficient of displacement $u_{i\ell}$, after
factoring out $D$, is $m_{i\ell}-m_{iq}$. If all vanish, every row
has constant multiplicity across its labels, and total multiplicity $q$
forces one full row. Forbid zero for every other form, as well as ties
between distinct first displacements and between different rows' displacement
sums. Each nonzero form rules out at most a $1/M$ fraction of assignments
by fixing all but one variable. With $h=qdL$ there are at most
$h^q+h^2<3(h+1)^q=M$ forms since $q\ge2$. Hence an assignment survives,
also when $q=2$. First points exceed $b$, last points fall below $b$
for large $D$, and the corrections $e-c(i)$ differ by less than $D$.
All points are distinct.

For $T=qDM+D/(100k)+2q$, all fresh values lie in
$[N/q-T,N/q+T]$. Indeed $DM\le N/(1000k^3)$ and $D\le DM$ give
$kT<N/(2k)$ for large $N$. In particular the fresh values exceed
$D/(4k)$, so avoid all old points and anchors. With at most $k-2$
fresh terms, the largest possible protected subtotal is bounded by
$(k-2)(N/q+T)+2D/(100k)$ even if fewer fresh terms leave extra small
slots, since replacing a small upper bound by the fresh upper bound only
increases the estimate. This is at most $N-N/(2k)$ as
$(k-2)T+2D/(100k)<kT$ and $N/q>N/k$. At the other extreme
$k(N/q-T)>N$. For $q$ fresh terms a full row leaves the positive
protected anchor. Any other multiset leaves
$$
 e-\sum_i m_{iq}(e-c(i))-Dz
$$
with nonzero integer $z$. The first two terms together have magnitude
at most $q+q(q+D/(100k))<D/2$ eventually. The residual cannot vanish
and if positive exceeds $D/2$, too large for a small protected point.
The option of a further fresh point was already excluded. This exhausts
protected sums of every allowed length.

With unprotected terms and at most $k-2$ fresh terms, the subtotal bound
forces the largest unprotected value to be at least $N/(2k^2)$, even
with multiplicities. This includes every case with at least two distinct
unprotected values. Otherwise $q$ fresh terms leave one unprotected term,
necessarily the nonfull residual above. Both lower bounds exceed or equal
$D/(4k)$.

### 2. Uniform losses from several unprotected values — lines 97–123, Lemma 4

Fix a site $N$ and $N/(4k)\le n\le2kN$, $n\ne N$. Write $B$
for a balanced $k$-set and $W$ for the $t\ge2$ distinct unprotected
values of a site sum. For damage one has $s=|B\cap W|\ge1$. If $s=k$
the entire site sum consists of the same $k$ values once each, forcing
$n=N$. The support $S=B\cup W$ has size at most $2k-1$.

Fix $Z\subseteq W\setminus B$, $|Z|=j$, and condition only on its
presence. With multiplicities and protected entries fixed, the $t-j-s$
other outside values contribute at most $O(N^\theta)$ each by summing
their weights. Choose $s-1$ shared entries and solve for the last using
its positive site coefficient. Choose $k-s-1$ other balanced entries
and solve the balanced sum for the final one. The latter variable is outside
$W$. There are at most $O(N^{k-2})$ free choices. Even if some entries
of $B$ coincide with protected terms, fixing those terms is deterministic
and does not certify their presence in $R$. All $k$ distinct balanced
values still cost $O(N^{-k\alpha})$ together. Equality requirements with
fixed protected values only restrict the count. With $O(N^{(k-t)\gamma})$
choices of protected entries and boundedly many patterns, the conditional
mean has exponent at most
$$
 (2k-1-j)\theta-2 -(s-1)\theta-(k-t)(\theta-\gamma).
$$
Impossible patterns, including $j>t-s$, contribute zero.

For $j\ge1$ this is at most $-2\eta$. Disjoint remainders $S\setminus Z$
depend on disjoint Bernoulli coordinates after conditioning. Expansion of the
mean to power $K_0$ bounds the chance of $K_0$ such configurations by
$O(N^{-2\eta K_0})$. Multiplication by the probability of $Z\subset R$
can only lower the bound. All possible core values are at most $N$.
Union over $O(N^k)$ cores of sizes 1 through $k$ and $O(N)$ targets
costs $O(N^{k+1-2\eta K_0})$, summable for $2\eta K_0>k+2$.

Choose one witnessing configuration for each damaged member of any disjoint
balanced family. Two of their supports cannot coincide, since that support
would contain $2k$ distinct balanced entries. A vertex of sufficiently
high incidence supplies $K_0+2k$ supports with constant pairwise intersection
$Z$ containing that vertex, by the finite set theorem in Premises. At most
$|Z|\le2k-1$ of their disjoint balanced sets meet $Z$. After discarding
those, at least $K_0$ supports remain and every point of $Z$ belongs to
each remaining $W$, so $|Z|\le k$. Their remainders are disjoint. This
contradicts the preceding eventual exclusion. Thus the maximum incidence is
bounded by a fixed constant $H$. A greedy choice removes at most
$(2k-1)H$ supports at each step.

For $Z=\varnothing$ the mean is $O(N^{2\beta-\theta})$, possibly
growing. The expected number of unordered disjoint $K$-families is at
most the $K$th power of the mean divided by $K!$, since events on disjoint
supports factor and all $K!$ orders enter the expansion. For
$\max(0,\beta-\eta)<\xi<\beta$, $K=\lceil N^\xi\rceil$, this is
at most $(C N^{\beta-\eta-\xi})^K$ by $K!\ge(K/e)^K$ (integrate
$\log x$ up to $K$). This beats any inverse power, including after the
union over $n$. The greedy bound now gives $O(N^\xi)$ damage for
every disjoint family simultaneously.

### 3. Small residuals and all scales — lines 125–142, Lemma 5

For one distinct unprotected value and at most $k-2$ fresh occurrences,
each protected list and multiplicity determines at most one candidate,
of size at least $N/(2k^2)$. The expected number sampled is at most
$O(N^{q\gamma-\alpha})=O(N^{\beta-\rho})$. Markov at
$N^{\beta-\rho/2}$ costs $O(N^{-\rho/2})$, even if the threshold
is below one. A balanced interval containing such a mark has $n\asymp N$.

With $q$ fresh terms the residual occurs once, exceeds $D/2$, and can
be much smaller than $N$. Modulo $D$ each fresh term has one of at most
$d+1$ residues by the point formulas. Hence there are at most
$(d+1)^q$ residue classes for residuals, including repeated labels.
For a dyadic block $[u,2u)$ with candidates, $D/4<u\le N$, so each
class contributes $O(1+u/D)=O(u/D)$ distinct candidates. Their expected
sampled count divided by $u^\beta$ is $O(u^\eta/D)=O(N^{-\rho})$.
Markov at $N^{-\rho/2}u^\beta$ and a union over the blocks cost
$O((1+\log N)N^{-\rho/2})$, summable since eventually this is
$O(N^{-\rho/4})$ and $N_j\ge2^j$. Every balanced window has ratio
four, so meets boundedly many blocks with $u\asymp n$. This proves the
uniform estimate for all $n$, without needing $n\asymp N$ in this case.

## Strongest attack

I tried to make many disjoint balanced sets fail through a single common
sampled value outside them. Checking only disjoint configuration supports
would miss this possibility, and an unconditional first moment need not
even tend to zero. A further risk is that a common value might be protected,
or that the kernel might be chosen after looking at $R$. In step 2 the
supports contain protected values only as balanced entries. Removing the
balanced sets touching the kernel therefore forces the entire nonempty kernel
into the unprotected part of each remaining witness. The union over all fixed
kernels precedes the choice of witnesses. This rules out the high-incidence
obstruction even for families chosen after sampling. The separate factorial
bound controls the low-incidence case. The attack fails. The exclusion
$n\ne N$ matters, and the final argument respects it.

## Final composition and consequences — lines 143–152

Intersect the three probability-one events and skip a finite prefix.
Start from $R$. At each remaining site activate precisely when every
anchor lies in the current set. Add that site's fresh points and delete
all its marks if active. Leave the set unchanged otherwise.
Every actual change is in $[D_j/(4k),N_j]$, including fresh additions
by the bound in step 1. Its lower end exceeds $25N_{j-1}$. An anchor
is below that interval and all later ones, so its membership at the
activation decision is final. Every eventual summand at most $N_j$
was either sampled or listed by that stage. At an active site any hypothetical
sum using an unprotected term would have been among the candidates, and
its marked value was deleted and cannot return. All current anchors and
fresh row points survive. By Lemma 3 the only sums, even allowing shorter
lengths and repetition, are the $dL_j$ unordered row-anchor sums.
These are distinct strict subsets. They yield at least $N_j^\gamma$
representations. The $d$ anchors hit every sum and one row per anchor
attains $d$ disjoint sums, so $\nu_A(N_j)=d$ for all conventions.

For any large $n$ other than an active site, including inactive sites,
start with $\lfloor c_R n^\beta\rfloor$ disjoint balanced sets in $R$.
Their common window can intersect at most one edit interval because
$4<25$. A damaging mark of the type in Lemma 4 lies between
$N/(2k^2)$ and $N$, so $N/(4k)\le n\le2kN$ and $n\ne N$.
Its class costs $O(N^\xi)=o(n^\beta)$ sets. Each remaining mark harms
at most one selected set. Lemma 5 charges $O(N^{-\rho/2}n^\beta)$
for that class. Along any sequence of such intersections with $n\to\infty$,
the intersected site goes to infinity. Thus losses are uniformly negligible.
At least a positive realization-dependent multiple of $n^\beta$ remains
eventually, exceeding $n^\gamma$.

The site gaps leave unbounded non-sites, hence unbounded represented integers
and an infinite $A$. Infinitely many $d$-subsets of $A$ occur beyond
the skip and necessarily activate. This proves the exact lower limit and
the infinitely many failures of shorter sums, hence exact order $k$.

For finite $F\subseteq A$, off-site matchings eventually exceed $|F|$.
Only finitely many anchor lists lie in $F$. At each other sufficiently
late active site a surviving anchor has $L_j>|F|$ pairwise disjoint rows,
one avoiding $F$. Thus $A\setminus F$ is a strict basis. If $F$ is
infinite it contains infinitely many enumerated $d$-sets. Except for the
finite skip they activate and deletion of $F$ destroys every sum at their
sites even in the broadest convention. This proves the equivalence for
every subset without any probabilistic union over subsets. Each cofinite
subset is infinite and deleting one more element leaves it cofinite, so
none is minimal.

Each $k$-subset of sum $n$ contributes a distinct representation to the
Problem 870 count. Ordering multiplies each unordered count of length $\ell$ by a
factor between 1 and $\ell!\le k!$. For fixed admissible $\gamma$,
$n^\gamma/\log n\to\infty$, so the same $A$ defeats every proposed
positive constant at that $k$. Conversely the disjoint maximum equals
$d$ infinitely often and fails every eventual positive logarithmic lower
bound.

## Premises

- **Local dependencies.** Reading the statement, proof and consequences,
  I find no native L-claim consumed. There is no ledger row or pending
  standing to resolve. The source theorem is examined here before applying
  it to the problem. Lemmas 2 and 3 supply respectively the initial
  matchings and deterministic sites, Lemmas 4 and 5 control losses, and
  §5 combines them. There is no separate batch dependency.
- **Koch, version 2.0, cited above — proof verified** for the extracted
  Theorem 1 and its use here. The definitions at lines 7–15 require only
  finite families for each sum and eventual coverage. Lemma 2 is read with
  integer coefficients as explained above. I make no claim about material
  beyond this extract.
- **Y. Zhao, *Probabilistic Methods in Combinatorics*, MIT 18.226, Fall
  2022, lectures 16–17, Setup 8.1.1 p. 115 and Theorem 8.2.2 p. 121**
  (`zhao-115.png`, `zhao-121.png`, Koch lines 49–51 and 154).
  **Claims checked.** For containment indicators of fixed subsets of a
  finite independent Bernoulli sample with possibly unequal probabilities,
  $X$ their sum, $\mu=EX$, and $\Delta$ the sum of joint probabilities
  over ordered distinct intersecting pairs, the bound for
  $0\le t\le\mu$ is
  $\Pr(X\le\mu-t)\le\exp(-t^2/(2(\mu+\Delta)))$.
  Take ground set $[n]$, the deterministic balanced subsets of sum $n$,
  weights $x^{-\alpha}$, and $t=\mu/2$ for large $n$, giving the
  denominator $8(\mu+\Delta)$ under $-\mu^2$. The supplied page shows
  only the beginning of the source proof. I rely on the stated inequality.
- **P. Erdős and R. Rado, *Intersection theorems for systems of sets*,
  J. London Math. Soc. 35 (1960), 85–90, DOI `10.1112/jlms/s1-35.1.85`**,
  definitions p. 85 and Theorem I(i) p. 86 (`er-85.png`, `er-86.png`,
  Koch lines 116 and 153). **Claims checked.** For finite $a,b\ge1$
  the stated threshold is more than $(b+1)b^b a^{b+1}$ indexed sets
  of size at most $b$, yielding more than $a$ with all pairwise
  intersections identical. Here $b^+=b+1$ in the source's notation.
  Set $b=2k-1,\ a=K_0+2k-1$. Distinct selected supports qualify,
  and the common vertex belongs to the intersection. The statement
  directly covers unequal sizes. Padding with private points as in the
  proof also preserves pairwise intersections. I rely on the theorem
  statement, whose proof is outside the supplied images.
- **Elementary probability.** I assume the ordinary countable independent
  Bernoulli model for $R$. The bound $\Pr(X\ge t)\le EX/t$ follows
  from $X\ge t\,1_{\{X\ge t\}}$ for nonnegative $X$, $t>0$.
  A union bound on the tail of a summable series of event probabilities
  tends to zero, proving the first Borel–Cantelli implication without
  independence across sites or targets.
- **Historical terminology only.** P. Erdős and M. B. Nathanson,
  *Partitions of Bases into Disjoint Unions of Bases*, J. Number Theory
  29 (1988), 1–9, DOI `10.1016/0022-314X(88)90088-1`, abstract p. 1 and
  Problem 3 p. 8 (`en-1.png` and `en-8.png`). **Claims checked** for
  the distinction only. The abstract defines $f(n)$ by the maximum
  number of pairwise disjoint nondecreasing $h$-term representations.
  Problem 3 uses $f(n)$ for $h>2$ without a new definition there.
  The examples fail the growing disjoint-count hypothesis. No theorem
  or resolution of that historical question is inferred from those pages.

## Verdict and limits

**refutation-failed** for Theorem 1 in full and its negative answer to the
all-representations formulation of Problem 870. I found no unsupported
essential step. The only coefficient wording issue is addressed above.
The warrant rests on the identified external statements in their checked
forms and the supplied frozen proof. It does not extend to the endpoint,
the separate disjoint-count problem, source material outside the extract,
or any formal verification. This is a mathematical verdict only. Grading
and any standing decision are separate.
