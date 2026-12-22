---
name: problems/divisors/E0486/claims/evidence/verify/whole_claim/report
title: "Problem 486 — adversarial review of the written proof"
desc: |
  The review of 22 December 2026 returned refutation-failed on Theorem 1.1
  for one fixed system under strict activation, including both bounds.
created: 2026-12-22T03:33:02Z
updated: 2026-12-22T03:33:02Z
---

# Problem 486 — adversarial review of the written proof

***

## Subject and independence

**Subject.** Frozen 2026-12-22 at 03:25:06 UTC. Examined 2026-12-22
from 03:25 UTC.
The independent mathematical reviewer (GPT-6) was charged to refute the whole
argument for Theorem 1.1, including its constants, and its application to the
strictly activated sieve of Problem 486. The review also checks the accompanying
scope statements. The reviewer had a fresh, isolated context and took no part
in producing the argument or the extraction. The independent derivations are
in this report. There is no computational component.

The frozen extracts identify the following subjects.

- `wiki/problems/divisors/E0486/_index.md` lines 27–40 and
  `wiki/problems/divisors/E0486/claims/2026_07_16_wang.md` lines 39–54 and 86–94.
- `library/integer_sequences/wang_2026_proposed_solution_erdos_problem_486/_index.md`
  lines 33–46, and in that directory
  `wang_2026_proposed_solution_erdos_problem_486.pdf` pp. 1–10 and
  `wang_2026_proposed_solution_erdos_problem_486.md` lines 23–587.
  These give the statement and the full written proof in the 22 July 2026
  edition of *A Proposed Solution to Erdős Problem 486*.
- `library/divisors/davenport_1951_sequences_positive_integers/main_theorem.md`
  lines 28–50 and the external statements specified under Premises below.

**Independence.** Access was confined to the supplied packet. I read
`subject.md`, `verification.md`, `proof.md`, the full `proof.pdf`
via local text extraction and all six supplied premise images. The license
was allowed and unused. I used the unchanged frozen text, with the PDF
controlling. No part of the argument had been developed or relied upon in
this review context. I had no author discussion, private rationale, status
text, prior attacks, other verdicts, search results or outside communication
about the mathematics. I make no claim of a distinct second cycle.

## Restatement

There exists one infinite set of positive integers $A$ and for each $n\in A$
one fixed subset $X_n$ of the residue classes modulo $n$. For every positive
integer $m$, keep $m$ exactly when $m\bmod n\notin X_n$ for every $n\in A$
smaller than $m$. Call the resulting set $B$. For real $x>1$ write

$$
L_B(x)=\frac{\sum_{m\in B,\ m<x}1/m}{\log x}
$$

with natural logarithm. For that same system, as $x$ tends to infinity,

$$
\liminf L_B(x)\le 177/200 < 49/50 \le \limsup L_B(x).
$$

This contradicts the proposed existence of a limit for every choice in the
problem. It makes no assertion of equality at either bound. Arbitrary residue
sets are allowed. The construction uses many residues and has divergent
$\sum_{n\in A}|X_n|/n$. The claim about switching to $n\le m$ concerns
logarithmic density for every system.

## Checklist

1. **Quantifiers and scope — sound.** No almost-all upgrade. Every sufficiently
   large integer scale has a deterministic witness. Only moduli from the
   infinitely many selected scales enter $A$. The two sequences of cutoffs
   refer to the same $B$. The collision set and exceptional anchor outcomes
   both enter the probability estimate. The initial inactive region is included
   in the recovery error.
2. **Circularity — absent.** Neither density failure nor an equivalent premise
   is assumed. The recursion needs only convergence for an already fixed
   finite past. That ensures a next index exists at every finite step, including
   the empty past. No termination or infinite-system convergence is presupposed.
3. **Model and convention changes — sound.** The periodic model computes
   finite residue proportions. Exact agreement below recovery cutoffs and
   actual strict exclusions below deletion cutoffs provide the transfers.
   No averaged or relaxed limit replaces the desired one. Classification of
   axiom or certificate extensions is inapplicable. Direct entailment holds
   because (1.1) has exactly the problem's $m>n$ test and $m<x$ sum.
4. **Finite and statistical overreach — absent.** No finite trials or
   heuristic averages are evidence for an infinite claim. Labels are
   independent by construction. Endpoint events can be correlated, as can
   the tests for distinct candidate sets. The proof needs no independence
   within either of those two families of events.
5. **Uniformity — sound.** The arithmetic error is uniform over all subsets.
   The probability bounds eventually depend only on $k$, and the exclusion
   of collisions is uniform in the labels. Integration is a finite average
   at each scale. The recovery error depends on the finite family, which
   is fixed before the next cutoff is chosen.
6. **Extremal conclusions — sound.** The averages are eventually bounded
   between zero and $1+1/\log x$. The lower and upper limits exist as real
   numbers. The bounds below are in harmonic mass divided by $\log x$.
   No sharpness, optimization or attainment is asserted.
7. **Consequences and composition — sound.** The construction realizes all
   required moduli and residues simultaneously. The tail bound, uniqueness
   within each modulus, grouping, disjoint scale ranges and permanence of
   past decisions are checked below. The difference of the stated bounds
   is $19/200>0$. The auxiliary comparisons have no role in this deduction.
8. **Computation — inapplicable.** The constants follow from analytic
   inequalities. There are no numerical enclosures, stopping caps, test
   harnesses, failure exits or finite search coverage to certify.
9. **Reproduction — inapplicable.** No program, rerun claim, sample count,
   cached result or validation gate is used. The independent checks below
   need no executable inputs.
10. **Source and verdict fidelity — sound for the theorem.** The PDF on
    p. 1 and the extracted problem, claim and source statement agree in
    convention and conclusion. The comparison with the printed notation
    of Theorem 3.25 has the limitation recorded below. No verifier quotation
    or prior ruling is in the subject. The verdict is written in full.

## Weakest steps

### 1. Can one block satisfy both demands? (§3, pp. 3–7)

Let $Q=2^j$ and $k=2\lfloor\sqrt j/8\rfloor$. The prime intervals
$(4^{k+i},2\cdot4^{k+i})$ are disjoint. Their upper endpoints give
$\log_2 P<3k^2+2k$ for the product $P$ of the $k$ chosen primes, so
$P^2/Q\le 2^{-5j/8+\sqrt j}\to0$. For each subset $S$ of the indices
with $\bigl||S|-k/2\bigr|\le\sqrt k$ let
$d_S=\prod_{i\in S}p_i$. Rounding $Q/d_S$ in $1+P\mathbb Z$ costs at most
$P/2$. Since $Q/d_S\ge Q/P>P$ eventually, the rounded value is positive.
Multiplication by $d_S$ produces $q_S$ within $P^2/2$ of $Q$, hence within
$Q/20$ eventually. The rounded factor is a unit modulo every $p_i$.
Thus exactly the indexed primes in $S$ divide $q_S$, and unequal $S$ give
unequal moduli. Other common factors of the moduli are unrestricted.

The integer interval $J$ from $11Q/10$ through $19Q/10$ has at least
$4Q/5-1$ members and diameter at most $4Q/5$. It lies inside every
$(q_S,2q_S]$, and two different members cannot coincide modulo any $q_S$.
In particular the lower endpoint clears the strict activation threshold.

For each $m$, the labels indexed by $(i,m\bmod p_i)$ are independent fair
bits. Let $K(m)$ be the indices of ones and $E$ the points in $J$ where
$|K(m)|$ falls in the central band.
The sum of the bits has variance $k/4$, so the chance of missing the band of radius
$\sqrt k$ about $k/2$ is at most $1/4$. Thus $Z=|E|/|J|$ has mean at least
$3/4$ even if many integers read exactly the same labels. In the worst
case a single label change flips every membership in its residue class.
The change in $Z$ is still at most $1/p_i+1/|J|\le2/p_i$, since
$p_i\le P=o(\sqrt Q)$. With $p_i$ labels for each index, the sum of
squared bounds is $4\sum_i1/p_i<k/4^k$. The lower tail at deviation $1/4$
therefore costs at most $\exp(-4^k/(8k))$, as in Lemma 3.2.

Combined with the bound from step 2, the probability of either failure is
at most $\exp(-4^k/(8k))+3e^{-k/100}<1$ eventually. This makes no joint
independence assumption. A successful labeling gives at least
$2Q/5-1/2\ge3Q/8$ endpoints for $Q\ge20$. One can choose the least primes,
break rounding ties downward and take the first successful finite bit string
in a fixed order at each scale. No common random outcome across infinitely
many scales is required. Finally
$e^{-k/100}\le e^{1/50}e^{-\sqrt j/400}$, and each group
$r^2\le j<(r+1)^2$ contributes at most
$e^{1/50}(2r+1)e^{-r/400}$. This proves the needed convergent tail.

### 2. Does the small periodic union estimate survive shared labels? (Lemma 3.3, pp. 5–6)

Take $\omega$ uniform modulo the least common multiple of $P$ and all
$q_S$ at this scale. This finite law gives the Haar probabilities of every
event used here. For a given $S$, lift $\omega\bmod q_S$ to the unique
$m_S$ in $(q_S,2q_S]$, taking $2q_S$ for residue zero. If a cylinder
contains $\omega$, its endpoint must be exactly this lift for its own
$S=K(m)$. Conversely $m_S\in J$ and $K(m_S)=S$ supply that cylinder.
This proves both directions of (3.2), including the endpoint convention.

For $i\notin S$, fixing $\omega\bmod q_S$ fixes $m_S$. Coprimality makes
$\omega\bmod p_i$ uniform given that residue. The chance of agreement
with $m_S\bmod p_i$ is $1/p_i$. The union $C$ of all such coincidences
has measure at most $2^k k/4^{k+1}=k/2^{k+2}$. Its definition uses no
labels. For $i\in S$ agreement is automatic.

Fix $\omega\notin C$ and expose its $k$ anchor labels. Let $T$ be the
indices of ones. A successful $S$ must be contained in $T$. For this
fixed $S$, the other $k-|S|$ required zeros concern distinct independent
coordinates disjoint from the exposed ones. The conditional cost is at
most $2^{-(k-|S|)}$. On $|T|\le3k/5$ the injection $S\mapsto T\setminus S$
gives subsets of a padded set of size $N=\lfloor3k/5\rfloor$ of size at most
$M=\lfloor k/10+\sqrt k\rfloor$. Both roundings respect the integer bounds.
With $\rho=M/N$ eventually in $(0,1/2)$, each such subset has Bernoulli
product mass at least $\rho^M(1-\rho)^{N-M}$. Total mass at most one
gives the count $\le e^{NH(\rho)}$ of (3.6).

The exponent per $k$ tends to
$\log(6)/10+\log(6/5)/2<0.28$. Indeed the terms through degree six of
$e^{9/5}$ sum to $6.0341032$ exactly and $\log(1+1/5)<1/5$.
Thus $0.29k$ is eventually an upper bound. Also $\sqrt k\le k/100$
for $k\ge10^4$ and $0.49\log 2>0.49(56/81)>0.33$ by the first two
terms of the positive series for $2\operatorname{arctanh}(1/3)$.
The union bound now gives $e^{-0.04k}$ for each such anchor pattern.
The complement $|T|>3k/5$ costs at most $e^{-k/50}$.

Average over labels and the finite residue space in either order. Charging
all of $C$ gives

$$
\mathbb E\mu(U)\le k/2^{k+2}+e^{-k/50}+e^{-0.04k}\le3e^{-k/50}
$$

eventually since $\log 2>1/50$. Markov at $e^{-k/100}$ gives the claimed
$3e^{-k/100}$ failure bound. The estimate concerns the union, even when
many cylinders cover the same point.

### 3. Can the final fixed system lose either subsequence? (§§2 and 4, pp. 2–3, 7–9)

For a fixed nonempty finite family let $L$ be the common period and $h$
its greatest modulus. If $r$ classes modulo $L$ survive full activation,
then $d=r/L=1-\mu(U_{\mathcal F})$ by uniform projection. The positive
integer survivor count through $N$ differs from $dN$ by at most $L+h$,
from one incomplete period and the possibly inactive initial segment.
Partial summation with weights $1/m$ bounds the discrepancy from $dH_N$
by $L+h$, since $1/N+\sum_{m<N}(1/m-1/(m+1))=1$. Set
$N=\lceil x\rceil-1$. This gives Lemma 2.1 for real cutoffs, also immediate
for the empty family. On p. 3 the Haar measure language about the trace
must refer to the corresponding union of cylinders. The embedded integers
alone form a countable null set. The finite residue count supplies the
stated identity without assigning positive Haar mass to that set.

Take $j_0$ large enough for both conditions (4.1) and all block estimates.
With disjoint past runs, grouping equal moduli gives exactly their union
of cylinders and exactly the same activation tests. Its measure is below
$1/100$ by the tail sum, even with arbitrary overlaps. The past average
therefore tends to a value above $99/100$. For any finite past we can
choose $a_t\ge j_0$, also $a_t>2a_{t-1}+3$ when $t>1$, so that at
$x_t=2^{a_t-1}$ the past average is at least $98/100$. The error above
may grow arbitrarily between choices. It need only decay after division
by $\log x$ for the particular past under consideration.

The runs $[a_t,2a_t]\cap\mathbb Z$ are disjoint. Each supplies a modulus
at each scale and $21/20<2(19/20)$ separates the modulus ranges. Thus
the resulting $A$ is infinite and no later block can change an old $X_q$.
All moduli from epoch $t$ onward are at least $(19/20)2^{a_t}>x_t$,
so the past and final survivor sets coincide below $x_t$. This proves
the required limsup inequality for the single fixed system.

At $y_t=2^{2a_t+1}$ all endpoints of the run are strictly below the
cutoff. Each is excluded by its own modulus $q<m$. Since
$19/10<2(11/10)$ the endpoint intervals are disjoint. Prior exclusions
cause no overcount because the subtraction is from **all** integers.
Each scale removes at least $(3/8)/(19/10)=15/76$ in harmonic mass. Thus

$$
L_B(y_t)\le\frac{H_{y_t-1}}{\log y_t}
 -\frac{15}{76}\frac{a_t+1}{(2a_t+1)\log2}.
$$

The first term is below $1+1/100$ by (4.1) and $H_N\le1+\log N$.
The second term exceeds $15/(152\log2)>5/38>1/8$ since
$1+3/4+(3/4)^2/2+(3/4)^3/6>2$. Hence the value is below
$101/100-1/8=177/200$. Both cutoff sequences go to infinity, which
gives the stated directions of the two inequalities for real $x$.

## Strongest attack

The sum of individual cylinder measures is at least $5/14$ on a successful
block. Could the arithmetic force a comparable lower bound for their union?
At fixed $\omega$, each eligible $S$ (meaning $m_S\in J$) has unconditional
hit probability $2^{-k}$. There really can be many candidates even off $C$.
The mean number eligible over $\omega$ is $\sum_S |J|/q_S$ by injectivity
on $J$. There are at least $(3/4)2^k$ central subsets by the same variance
bound as in step 1. Thus this mean is at least
$(3/4)2^k(4Q/5-1)/(21Q/20)$. The part over $C$ is at most $2^k\mu(C)$.
Consequently even off $C$ some $\omega$ have more than $2^k/2$ candidates
for large $k$. A bound by the expected number of hits alone would lose the
entire exponential saving. Candidate tests can also reuse labels, so
multiplication across candidates is unsafe.

I reversed the conditioning to test this directly, without counting
subsets by entropy. Off $C$, fix any eligible $S$ of size $s$ and
condition on its successful hit $K(m_S)=S$. Under this conditioning the
anchor count is exactly $s+\operatorname{Bin}(k-s,1/2)$. Its mean is at
least $3k/4-\sqrt k/2$. For $\sqrt k\le k/100$ this is more than
$0.14k$ above $3k/5$. Applying the upper-tail inequality to the
**complemented** free bits gives probability at most
$\exp(-2(0.14k)^2/(k-s))\le e^{-0.0392k}$ of a typical anchor count
($|T|\le3k/5$) given the hit. The required average deviation
$0.14k/(k-s)$ is below $1/2$ since $k-s\ge0.49k$.
Multiply by $2^{-k}$ and sum over at most $2^k$ candidates. Even allowing
all atypical anchors and all collisions gives the same final bound
$3e^{-k/50}$ on expected union measure. This independent estimate explains
why the large sum of measures does not refute Lemma 3.3. Hits can be
concentrated on rare anchor patterns.

## Premises and scope checks

**Dependency inventory.** No native claim or ledger row is used as a
premise, including in the scope deductions. There is no pending standing,
batch order or conditional hypothesis. The introductory comparisons do
not enter §§2–4. The proof uses ordinary finite probability, the Chinese
remainder theorem, uniform residue projections, harmonic integral bounds
and elementary limits. The finite averaging argument above also verifies
the interchange attributed to Tonelli. For the following external results
I checked statements at the identified reading depth, without reviewing
their proofs.

- **Bertrand, Lemma 3.1.** Stanford Math 155,
  [*Bertrand's Postulate*](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf),
  p. 1, accessed for the packet 2026-12-22, states a prime between $n$ and $2n$ for integers
  $n\ge2$. With $n=4^{k+i}$ both ends are composite, so both inequalities
  are strict. This checks the premise independently of [9], which was unread.
- **Bounded differences, Lemma 3.2.** Warnke, arXiv:1212.5796v1, p. 2,
  Theorem 1, (1)–(2) and preceding lower-tail observation. For independent
  inputs and coordinate changes bounded by $c_i$, either one-sided deviation
  by at least $t\ge0$ has probability at most $\exp(-2t^2/\sum c_i^2)$
  for positive denominator. Apply to $-Z$, $t=1/4$, with the positive
  bounds in step 1. This checks the premise independently of [11], unread.
- **Hoeffding, Lemma 3.3.** JASA 58 (1963), pp. 13 and 15, (1.1)–(1.2)
  and Theorem 1 through (2.3). For independent variables in $[0,1]$
  with average of mean $\mu$, the upper deviation by at least
  $0<t<1-\mu$ costs at most $e^{-2nt^2}$. The $k$ fair anchors at fixed
  $\omega$ have $\mu=1/2$, $t=1/10$. The strict upper-tail event is
  contained in the weak one. The second use above satisfies the same
  hypotheses.
- **Behrend, Remark 1.2.** Alexeev et al., arXiv:2605.00301v1, p. 4,
  Theorem 1.5 with $y=x$, (1.3), attributes to Behrend the bound
  $\sum_{d\in D,\ d\le x}1/d\ll\log x/\sqrt{\log\log x}$ for primitive
  $D$ and $x\ge3$. Original [3] unread. Inclusive survivors are contained
  in strict survivors. Any point $d$ of the difference has $d\in A$ and
  $0\in X_d$. A larger multiple of $d$ already fails the strict test.
  Hence the difference is primitive, and its normalized contribution tends
  to zero, preserving existence and value of logarithmic density.
- **Davenport–Erdős comparison.** I checked the supplied statement extract
  for *On sequences of positive integers* (1951), pp. 19–20, main theorem.
  The original 1936 and 1951 papers were unread.
  For an increasing infinite sequence of distinct positive
  integers the set of all their multiples has logarithmic density equal
  to the limit of the finite union densities. Enumerating infinite $A$
  this way, taking complements and applying Remark 1.2 gives the strict
  zero-residue conclusion. Changing $\le x$ to $<x$ costs at most $1/x$
  before normalization. Finite $A$ follows directly from Lemma 2.1.
- **Araújo comparison.** I checked the printed Theorem 3.25 in
  arXiv:2602.24031v1, p. 26. For positive $b_i$, it displays
  $R_i=\{r_i^{(k)}:0\le k\le c(i)\}+b_i\mathbb N$ with
  $0\le r_i^{(k)}<b_i$, and under $\sum_i|R_i|/b_i<\infty$ equates
  the natural density of the complement of the union with the limit for
  finite prefixes. The excerpt alone does not define $|R_i|$ as a count
  of residues or specify whether $\mathbb N$ starts at one. Literal
  cardinality of a nonempty progression is infinite. The attribution of
  the precise notation is therefore limited. With positive multipliers
  and residue counts it gives the inclusive convention in the paper.
  The comparison itself is independently verifiable. Through $N$, each
  tail modulus $n>M$ removes at most $|X_n|\lfloor N/n\rfloor$ points
  under either convention. Dividing by $N$ bounds the discrepancy from
  the finite sieve by $\sum_{n>M}|X_n|/n$, tending to zero under
  summability. Finite sieve densities exist by eventual periodicity and
  decrease to a limit, which the tail estimate forces for the full sieve.
  Also the set of $n$ with $0\in X_n$ then has convergent reciprocal
  sum, hence natural density zero by the same head and tail split.

**Scope of the example.** Within a scale distinct endpoints at the same
modulus have distinct residues. Thus the sum of $|X_q|/q$ on that scale
is at least $(3/8)/(21/20)=5/14$, and the disjoint ranges give divergence.
Every used label pattern repeats modulo $P$ throughout $J$. Each used
modulus therefore has at least $\lfloor |J|/P\rfloor$ residues, tending
to infinity. Also $19Q/10$ is nonintegral for dyadic $Q$, so all endpoints
satisfy $q<m<2q$ and give nonzero residues. This system is outside both
the zero-residue and singleton cases. No conclusion follows here for the
singleton problem. Historical references [2], [4], [7] and [8] were
unread and supply no premise of the proof or its application.

## Verdict and grading

**refutation-failed.** The full written argument proves both bounds for
one fixed system and gives a negative answer to Problem 486 as extracted.
The trace wording and the limited notation available for the Araújo
comparison do not affect any required inference. This is a mathematical
review of the frozen paper and application only. It does not establish
publication history, independent proofs of the cited literature, formal
verification or a grade. Grading is reserved for a distinct grader.
