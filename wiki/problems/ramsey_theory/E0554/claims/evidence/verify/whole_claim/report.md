---
name: problems/ramsey_theory/E0554/claims/evidence/verify/whole_claim/report
title: "Problem 554. Independent review of the written proof"
desc: |
  Review of Mills's proposed solution to Problem 554.
  The bound fails at $n=1$ and the proof fails for $n\ge2$.
created: 2026-12-22T06:56:31Z
updated: 2026-12-22T06:56:31Z
---

# Problem 554. Independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context.
I did not write, help develop or previously build on this argument. I was asked
to refute the whole claim, including its consequences and its application.

**Subject.** Frozen 2026-12-22 05:00:27 UTC. Examined 2026-12-22 at 05:27 UTC.
The repository subjects are the Statement and Formulation of
`wiki/problems/ramsey_theory/E0554/_index.md` and the Claim of
`wiki/problems/ramsey_theory/E0554/claims/2026_09_20_mills.md`. The proof is
C. Lando Mills, *The Multicolour Ratio $R_k(C_{2n+1})/R_k(K_3)$ Vanishes*,
Zenodo v2, DOI `10.5281/zenodo.22883486`, manuscript dated 11 August 2026,
deposited 21 September 2026, §§1–2, pp. 1–2, with references on p. 3.
Theorem 2.1 and Corollary 2.2 include fixed $n=1$. The problem starts at
$n=2$. Both use the least forcing order for edge colorings with at most $k$
colors. All independent arguments and inputs are below. No computational
result, code or rerun is needed.

**Read set.** I read only the supplied frozen extracts and instructions
(`subject.md` and `verification.md`), the specified pages of Mills
(`mills.pdf`), Bondy–Erdős §4, p. 53 (`bondy.pdf`) and Ageron et al.,
Corollary 2.9 and proof, p. 7 (`ageron.pdf`). This was the full allowed
mathematical read set. I checked the displays visually, including inequality
directions, subscripts and exponents. The PDF names identify supplied reading
copies. The bibliographic locators here identify the external sources. I used
the frozen text unchanged throughout, with no live repository inspection or
external search. No private argument, sibling assessment, standing text or
other excluded communication reached me.

## Restatement

Let $k$ be a positive integer. $R_k(H)$ is the least $N$ for which every map
from the edges of $K_N$ into a palette of $k$ colors gives a monochromatic
copy of $H$. The map need not be onto. Copies need not be induced. Put

$$
m=2n+1,\qquad A_{n,k}=R_k(C_m),\qquad D_k=R_k(K_3),\qquad
Q_{n,k}=A_{n,k}/D_k,\qquad b=3199/1000.
$$

* Theorem 2.1 asserts that for every integer $n\ge1$ there is an integer
  $K(n)$ such that $Q_{n,k}\le m(2/b)^k$ for every integer $k\ge K(n)$.
* Corollary 2.2 asserts that for each fixed integer $n\ge1$ the full sequence
  $Q_{n,k}$ tends to zero as $k$ tends to infinity.
* Problem 554 asks only for that limit for each fixed integer $n\ge2$.
  Neither uniformity in $n$ nor a rate is required.

These orders exist independently of either disputed estimate. For example,
to force a monochromatic $K_m$, choose $k(m-1)+1$ successive vertices, each
time keeping a largest single-color neighborhood of the chosen vertex within
the remaining set. Starting with sufficiently many vertices permits these
finitely many steps with at least one vertex left, since $kt+1$ vertices
suffice to retain $t$. At least $m$ chosen vertices have the same selected
color. Every edge between them has that color by the earlier choice. A clique
contains the required cycle, and $D_k\ge3$.

## Strongest attack

Take $n=1$. The two graphs coincide, so **$Q_{1,k}=1$ for every $k$**.
Already $3(2000/3199)^3<3(2/3)^3=8/9$, and the bound decreases thereafter.
Thus every $k\ge3$ violates Theorem 2.1 at this fixed $n$, defeating any
choice of threshold. The constant sequence also contradicts Corollary 2.2
directly. The claim page reports the scope of the paper correctly.

The witness is outside Problem 554. To attack the application on its own
domain, I compared what the cited source actually supplies with what the
comparison needs. Even at $n=2$ the cited upper estimate gives
$5(k+2)!$, where the proof uses $5\cdot2^k$. Below I show that even retaining
the **actual** $D_k$ in the division leaves a bound tending to infinity.
This is a failure of the proof for every fixed $n\ge2$. It gives no
counterexample to the problem.

## Weakest steps

### 1. The cycle estimate and the direction of the bound

The two displays in Bondy–Erdős §4 concern $G_i\cong C_\ell$ for all
$1\le i\le k$, with $\ell$ odd, in the discussion of $k>2$.
Substituting $\ell=m$, while keeping $k$ as the number of colors, gives

$$
2^{k-1}(m-1)+1\ \le\ A_{n,k}\ \le\ (k+2)!\,m.
$$

The exponential term is a **lower** bound. Indeed, start with a one-color
clique on $m-1$ vertices. At each step take two disjoint copies and use a
fresh color for all cross edges. Old monochromatic cycles stay in one copy.
The fresh color is bipartite. This gives a good coloring on
$2^{k-1}(m-1)$ vertices and explains the extra one for the forcing order.

The upper bound used in §1 of Mills is $A_{n,k}\le m2^k$ eventually.
The cited upper bound exceeds this by a factor $(k+2)!/2^k$, which grows
without bound since its successive ratio is $(k+3)/2$. A change by one in
the Ramsey convention cannot account for the discrepancy.

For $n=1$ even the numerator estimate itself fails independently of any
literature. Color a $K_5$ by the edges of a pentagon and its complement,
both 5-cycles. On the $5^q$ words of length $q$ over these five vertices,
color a pair by its first differing position and the color of the two
letters there. A monochromatic triangle would force three distinct letters
at the same first differing position forming a monochromatic triangle in
the $K_5$. Hence $D_k>5^{\lfloor k/2\rfloor}$, allowing an unused color.
For $k=2q$ or $2q+1$, $D_k/(3\cdot2^k)>(5/4)^q/6$, so this
quotient tends to infinity. The construction
itself contains a monochromatic pentagon for $q\ge1$ and does not give the
same obstruction at $n=2$.

### 2. The triangle estimate for every sufficiently large index

The supplied proof of Ageron et al., Corollary 2.9, uses
$S(t+5)\ge380S(t)+148$ and $S(t)\le D_t-2$. The second inequality follows
directly. Given a partition of $[1,N]$ into $t$ sum-free classes, color
the edge between integers $i<j$ in $[0,N]$ by the class of $j-i$.
A monochromatic triangle would give two positive differences and their sum
in the same class, including the possibility of equal summands. Thus
$D_t>N+1$. This also bounds the feasible $N$, and singleton classes show
$S(t)\ge1$ for $t\ge1$.

To avoid interpreting an unspecified growth rate as an eventual lower
bound, write $k=5q+r$, $1\le r\le5$. By iterating the cited recurrence,

$$
D_k\ge S(k)+2\ge380^q S(r)+2\ge380^q.
$$

Take $c=16/5>b$. Then $c^5=1048576/3125<380$, so
$380^q/c^k\ge (380/c^5)^q/c^5\to\infty$. This gives $D_k\ge c^k$ for
all sufficiently large $k$, covering every residue class. Even a recurrence
starting only at some fixed positive index would suffice by starting with
five consecutive indices there. No rounded value or inference from a
subsequence is needed.

### 3. Conditional comparison, limit and failure of the available substitute

If the missing cycle estimate held for a given fixed $n$, then beyond the
larger threshold the positivity of $D_k$ would give

$$
0<Q_{n,k}\le m\,2^k/c^k\le m(2000/3199)^k.
$$

The last expression tends to zero for fixed $m$. Multiplication by the
positive denominator in Theorem 2.1 and the squeeze in Corollary 2.2 are
valid conditional steps. No exchange of limits is needed.

With the actual cited cycle upper bound, division gives only
$Q_{n,k}\le m(k+2)!/D_k$. To test whether the true denominator might rescue
this comparison, let $T_k=D_k-1$. At any vertex of a triangle-avoiding
coloring, the neighbors joined to it in color $i$ have no color-$i$ edge
among themselves. Each of the $k$ classes thus has size at most $T_{k-1}$
for $k\ge2$. Consequently $T_1=2$ and $T_k\le1+kT_{k-1}$, whence

$$
T_k/k!\le\sum_{j=0}^k 1/j!<3,\qquad
D_k\le3k!,\qquad
\frac{m(k+2)!}{D_k}\ge\frac{m(k+1)(k+2)}3.
$$

The strict estimate on the sum follows by bounding $j!$ below by $2^{j-1}$
for $j\ge2$ and using the finite geometric sum. The bound on $D_k$ uses
integrality. Thus this replacement upper bound diverges. More explicitly,
for each fixed $m\ge5$ the numerical choice $A_{n,k}=D_k$ would satisfy
both Bondy–Erdős inequalities eventually, since the lower endpoint grows
like $2^k$ and $D_k$ grows at least as fast as $c^k$. It would give ratio
one. This demonstrates the insufficiency of the inequalities alone. It
makes no claim that these values are realized by cycle Ramsey numbers.

## Premises

* **Local dependencies.** I found no consumed native claim, pending premise or
  batch dependency in the statement, proof or consequences. The reference to
  Problem 183 identifies notation only. Historical comparisons in the
  Formulation are unnecessary to the deductions. In particular, if one uses
  largest avoiding orders instead, the ratio is
  $(A_{n,k}-1)/(D_k-1)$. Its ratio to $Q_{n,k}$ tends to one by the
  doubling lower bound for both orders.
* **Bondy and Erdős.** *Ramsey numbers for cycles in graphs*, J. Combin.
  Theory Ser. B 14 (1973), 46–54, DOI `10.1016/S0095-8956(73)80005-X`,
  §4, p. 53. **Claims checked** for the two displays in step 1. The lower
  bound was independently proved above. The excerpt states the factorial
  upper bound without proof. Even granting it in the required convention
  leaves the asserted exponential upper estimate unsupported. I make no
  assertion about other pages or other sources. For $n\ge2$ the missing
  hypothesis in this proof is precisely
  $\exists K(n)\ \forall k\ge K(n),\ R_k(C_{2n+1})\le(2n+1)2^k$.
* **Ageron et al.** `arXiv:2112.03175v2`, 4 April 2022, p. 7, Corollary 2.9
  and proof. **Proof partially verified.** The corollary gives the growth
  lower bound $\gamma\ge\sqrt[5]{380}$ for Schur numbers and triangle
  Ramsey numbers. I used the precise inequalities in its proof, with $t$
  the color count and $S(t)$ the largest interval length partitionable into
  $t$ sum-free sets. Step 2 verifies the transfer and the required eventual
  estimate. I rely on the positive-index Schur recurrence as a stated
  external result. Its construction is outside the supplied excerpt.
  Mills calls the denominator estimate Schur's bound. The supplied Ageron
  result provides separate mathematical support. It is absent from the
  bibliography on p. 3. The other works in that bibliography beyond
  Bondy–Erdős were unread and I do not attribute the numerical constant to
  any of them. The disproof at $n=1$ is independent of all these sources.

## Checklist

1. **Quantifiers and scope — fails for the source.** Every $k\ge3$ at
   $n=1$ refutes the bound, and the limit at $n=1$ is one. The application
   excludes this index. For $n\ge2$ the fixed-$n$ estimate is unproved.
   The denominator check gives an eventual bound over all indices. No
   almost-all upgrade or omitted density exception occurs.
2. **Circularity — no defect found.** Neither the triangle construction nor
   the conditional division assumes the target limit. The inductions run
   over finite color counts or recurrence steps with explicit bases.
   There is no presumed termination or equivalent target used as a lemma.
3. **Model and convention changes — source transfer fails for the bound.**
   The graph and color parameters match, but the cited inequalities do
   not entail the needed upper estimate. The Schur transfer uses actual
   edge colorings. No averaged or relaxed model substitutes for the graphs.
   No axiom-system or certificate-class extension is being classified.
4. **Finite and statistical overreach — inapplicable.** No inference from
   finite tests, heuristics, averages, correlated samples or exceptional
   sets. The pentagon is a seed for a proved construction for all $q$.
5. **Uniformity — unsupported for the numerator.** No threshold is
   established by the citation even for one arbitrary fixed $n\ge2$.
   The denominator has an absolute base and eventual threshold. The
   comparison permits dependence on $n$ and requires no uniform limit.
6. **Extremal conclusions — forcing orders well-defined, ratio claim
   false in the full range.** Existence, positivity and the one-unit
   convention were checked above. The exact ratio at $n=1$ refutes the
   estimate in its own units. No further sharpness or attainment claim.
7. **Consequences and composition — fails.** The missing hypothesis in
   Premises is essential to the given comparison. The conditional
   inequality and squeeze hold. The theorem and the limit each fail
   independently at $n=1$. Restricting to $n\ge2$ leaves the proof gap.
   No other inventory or realizability assumption enters.
8. **Computation — no computational leg.** All rational comparisons are
   exact above. Numerical brackets, caps, periodic windows, harness
   failures and failure exits are inapplicable.
9. **Reproduction — inapplicable to code.** There is no rerun instruction,
   cache, generator, gate, test-count or executable coverage assertion.
   The witnesses and derivations are given in full.
10. **Source and verdict fidelity — fails for the numerator citation.**
    The source claim accurately reports Mills. Mills's use of the
    Bondy–Erdős passage fails the scope and direction check. The triangle
    bound has separate support with the reading limits stated above.
    There is no prior verifier quotation to audit in the supplied subject.
    Verdicts below are spelled out and separated by scope.

## Verdict and grading

* **Theorem 2.1 and the full quantitative claim — refuted-as-stated.**
  The witness is $n=1$ and every $k\ge3$.
* **Corollary 2.2 and the full vanishing claim — refuted-as-stated.**
  At $n=1$ the ratio is identically one.
* **The restriction of the comparison to $n\ge2$ and the proposed solution
  of Problem 554 — proof defective; statement unresolved.** The supplied
  proof lacks the required cycle upper bound. Neither the rate nor the limit
  for this restricted range is refuted by the witness or established by
  these deductions.

These verdicts concern the frozen written argument only. A distinct grader
must assess the review contract and independence.
