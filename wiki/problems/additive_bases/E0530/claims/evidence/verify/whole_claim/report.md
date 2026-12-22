---
name: problems/additive_bases/E0530/claims/evidence/verify/whole_claim/report
title: "Problem 530 — whole written claim on the asymptotic"
desc: |
  Review for Problem 530. The proof covers the second question only. No Lean
  replay is assumed.
created: 2026-12-22T05:34:53Z
updated: 2026-12-22T05:34:53Z
---

# Problem 530 — whole written claim on the asymptotic

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context
with no role in constructing the subject and no prior work based on it.
The charge was to refute the entire written argument and its application,
including every consequence in scope.

**Subject.** Frozen 2026-12-22 05:23:49 UTC, examined 2026-12-22
05:28:07 UTC. The following paths identify the supplied texts.

- `wiki/problems/additive_bases/E0530/_index.md`, Statement, second question.
- `wiki/problems/additive_bases/E0530/claims/2026_11_27_gus.md`, Claim and
  Covers. The claim is a strict fixed loss for every Sidon subset of some
  real sets of arbitrarily large size. Repeated summands count.
- `wiki/problems/additive_bases/E0530/claims/evidence/assets/whole_claim/derivation.md`,
  the separate frozen reconstruction proposed for this path, in full.
  All line references below refer to that text unless otherwise indicated.
- `docs/verification.md`, the review contract.

I read the supplied statement and claim extracts, the full reconstruction
and the full contract. My only other permitted material was the two inert
source extracts described under Premises. I read those to the extent
specified there. The subject stayed fixed throughout my review. I saw no
author working context, advocacy, other verdict, standing text or excluded
communication. I made no external search or repository inspection. The
mathematical inputs are the statement, convention and written proof above.
All independent checks are given here. There is no mathematical code,
auxiliary data or computation to rerun.

## Restatement

For a finite set of reals, call a subset Sidon if two pairs from it,
allowing two copies of a point, can have equal sums only when their
unordered multisets agree. There exists a single real $0<\delta<1$ such
that for every positive integer $M$ there are an integer $N\ge M$ and a
set $A\subset\mathbb R$ of cardinality $N$ for which **every** Sidon
$T\subseteq A$ satisfies $|T|<(1-\delta)\sqrt N$. In particular the
liminf of the guaranteed size divided by $\sqrt N$ is strictly below one.
This answers the asymptotic question negatively. The order question and
an optimal constant are outside the claim.

## Weakest steps and checks of their composition

### 1. From near equality in the window bound to uniform overlap (lines 14–108)

A nontrivial equality $a+b=c+d$ gives $a-c=d-b\ne0$ with distinct
ordered pairs. Either zero difference or equal ordered pairs would give
one of the two trivial matchings. Conversely a repeated nonzero ordered
difference from different pairs gives a nontrivial sum equality by
transposition. For instance $0+2=1+1$ is detected by $2-1=1-0$.
This equivalence holds over both integers and reals.

Take positive integers $n,H$ and put $L=n^2$, $I=[0,L)$ on the integer lattice.
Use $D(S)$ for the nonzero signed differences, $b(S,U)$ for the number of
pairs in $U\times S$ whose difference is in $D(S)$, and $X_z$ for the
number of points of $X\subseteq I$ in $[z,z+H)$.
A site $x$ has starts $x-H+1,\ldots,x$ in $[-H,L)$. The extra start
$-H$ is empty. Intersecting two such lists gives
$w(x-y)=(H-|x-y|)_+$. The sum of all weights is
$H+2\sum_{j=1}^{H-1}(H-j)=H^2$. Thus the second moment for a Sidon
$S$ lies between $(H|S|)^2/(L+H)$ by Cauchy–Schwarz and
$H|S|+H^2-H$ by uniqueness, proving (1).

Write $s=|S|$. If $s/n\to1$ and $H=\lfloor n^{3/2}\rfloor$, then
$$
 H^{-2}\sum_z(S_z-H/n)^2\le 2(1-s/n)+s/H+H/L=o(1).
$$
The sum of absolute deviations on **all** starts is $o(nH)$ by
Cauchy–Schwarz. It bounds the error for any choice of starts, even one
chosen using $S$. For $[a,b)\subseteq I$, starts in $[a-H,b)$ cover
each site there $H$ times. Starts in $[a,b-H)$ contribute only sites
there, each at most $H$ times. Their respective start counts are
$b-a+H$ and $\max(0,b-a-H)$. This includes short and endpoint intervals.
Dividing by $H$ gives a maximum interval discrepancy
$q=\sup_J\big||S\cap J|-|J|/n\big|\le H/n+o(n)=o(n)$, as in (2).

Negating (3) at $\eta=1/20$ supplies examples for $e=1/j$, $n\ge j$, with
$s\le n$, $s\ge(1-1/j)n$, $\eta n\le |U|\le n$ and $b(S,U)\le L/j$.
Only on this sequence is (2) needed. For the multiplicities $r(d)$ of
$u-s'$ with $u\in U,s'\in S$, I get the exact identity
$$
 \sum_d r(d)^2=|U|s+
 \#\{(u,v)\in U^2:u\ne v,\ u-v\in D(S)\}\le2L.
$$
Indeed fixing $u,v$ in a collision leaves $s$ choices on the diagonal
and either zero or one off it. This includes $r(0)$ and allows $U$ to
intersect $S$.

I recomputed the missing differences by counting from both endpoints
of each pair. Fix $0<t\le1/8$, reset $H=\lfloor tL\rfloor$, and put
$F=\{d:H\le |d|<2H\}$. For large $n$ it has $2H$ elements. For each
$x\in S$, the possible partners in $I$ form two clipped intervals.
Replacing their $S$ counts by length divided by $n$ costs at most $2q$.
By uniqueness and then changing the order of summation,
$$
\begin{aligned}
 |D(S)\cap F|
 &=\frac1n\sum_{d\in F}|S\cap(I+d)|+O(sq)\\
 &=\frac1L\sum_{d\in F}(L-|d|)+O(sq+Hq/n)\\
 &=2H-\frac{3H^2-H}{L}+o(L).
\end{aligned}
$$
Here $I\cap(I+d)$ has length $L-|d|$ and the absolute differences
sum to $2\sum_{j=H}^{2H-1}j=3H^2-H$. The proof's weaker estimate also
follows directly by retaining only first sites in $[2H,L-2H)$, giving
at least $((L-4H)/n-q)(2H/n-2q)$ pairs for large $n$.

For each $u\in U$ the positive and negative directions give the length
$H$ intervals starting at $u+H$ and $u-2H+1$. At least one fits inside
$I$ since $4H\le L$. Thus $\sum_{F}r(d)\ge |U|(H/n-q)\ge\eta H/2$
eventually. The part on $D(S)$ is at most $b(S,U)=o(L)$. The remaining
mass is at least $\eta H/4$ on at most $12H^2/L$ values, since
$H/L\to t>0$. If there are none this is already impossible. Otherwise
Cauchy–Schwarz charges at least $\eta^2 L/192$ to the second moment
on those values.

For $\eta=1/20$, take exactly $153601$ scales $t=2^{-3-i}$ starting at
$i=0$. Twice a smaller floor is at most the next larger floor, and the
outer endpoints are excluded. Thus the sums are disjoint. Each scale is
fixed before passing to sufficiently large $n$, so all errors above can
be made small enough at once. The combined lower bound is
$153601L/76800>2L$. This proves (3) with a fixed positive $e$ and
threshold $n_0$ independent of $S,U$.

### 2. From witnesses to one deletion valid for all possible survivors (lines 110–177)

For large integers $m$ set $n=m^8$, $L=m^{16}$. I tested repeated supports
using the Sidon set $S=\{0,1,3\}$ and $x=2$. The indices $a=0,3$ give the same support
$\{0,1,3\}$, while $a=1$ gives $a=b=1,c=0$. Sampling all three
witnesses as independent would fail. For a fixed $x\notin S$, a point
appears as first index at most once by difference uniqueness. As $b$ it
fixes $a-c=x-b\ne0$, giving at most one index. As $c$ it fixes
$a+b=x+c$, giving at most two indices by the full Sidon condition.
Thus picking one support removes at most $3(1+1+2)=12$ indices that
meet it. This finite greedy selection terminates because each choice
removes itself. It yields at least $m^7/12$ disjoint supports whenever
the threshold is met.

With independent site probability $1/m$, a selected support has inclusion
probability at least $m^{-3}$, even if a point repeats. For this $x$ the
events on the selected supports are independent. The probability of any
missed target or excessive label size for a fixed $S$ is at most
$$
 m^{16}(1-m^{-3})^{m^7/12}+\frac{|S|/m}{2m^7}
 \le m^{16}\exp(-m^4/12)+1/2<1
$$
eventually, uniformly for $|S|\le n$. This proves the deterministic
existence of a label separately for every such Sidon set. For a Sidon
$T$ containing the label, an outside witness $x\in T\setminus S$
would produce equal differences from $(x,a)$ and $(b,c)$ in $T$, which
are distinct since $x\ne b$. Hence each such $x$ contributes fewer
than $m^7$ pairs to (4). A common label has this property both ways.

Fix $0<\varepsilon\le\min(e,1/200)$ and
$k=\lceil(1-\varepsilon)n\rceil\le n$. A representative is fixed
**before** deletion for each realized label of a Sidon $k$-set. A sorted
list padded to $2m^7$ with one non-site symbol records the label
injectively. With the two interval endpoints there are at most
$(L+1)^{2m^7+2}$ tests, of log count $O(m^7\log m)=o(n)$. This also
covers empty clipped windows. If there are no such sets, no test is
needed.

For $p=3\varepsilon/2$ and $\rho=\varepsilon^2/20000$, let $Y$
count independent deletions in a fixed test of size $h\le n$. Applying
Markov to $\exp(-\rho Y)$ gives
$$
 \Pr(Y<ph-\rho n)
 \le\exp\{ph(\rho+e^{-\rho}-1)-\rho^2n\}
 \le\exp(-\rho^2n/2).
$$
This uses the product $(1+p(e^{-\rho}-1))^h$, $1+v\le e^v$,
$\rho+e^{-\rho}-1=\int_0^\rho (1-e^{-x})\,dx\le\rho^2/2$ and
$ph\le n$. The union of these failures has probability $o(1)$ for the
fixed $\rho>0$. Markov on the total gives another failure probability
at most $p/(7\varepsilon/4)=6/7$. This proves (5) for a single $A$.
Neither overlapping tests nor later selection of a survivor requires
independence between tests.

### 3. The two directions of overlap, the window contradiction and the ratio (lines 179–227)

A surviving Sidon set of size at least $k$ contains a Sidon $k$-set $T$
by heredity. Its label has a preselected representative $S$. Each direction
of (4) costs at most $nm^7=L/m$.
For $n\ge n_0$ and $1/m\le e$, (3) applies to
$S,U=T\setminus S$ since $k\ge(1-e)n$. Hence
$|B|=|S\cap T|>(1-\varepsilon-1/20)n\ge0.945n$.

Put $R=S\setminus T$. Both orders of the cross pairs between $R$ and
$B$ lie off the diagonal in $S^2$. Each signed difference occurs there
at most once. In $R\times B$ the number repeated in $D(T)$ is at most
$b(T,R)$ since $B\subseteq T$. Reversing the pairs preserves membership
in $D(T)$. The factor two is essential, as the pair $S=\{0,1\}, T=\{1,2\}$
has $b(T,R)=1$ and two colliding orders. Removing these collisions
leaves disjoint difference sets for the retained pairs and the
off-diagonal of $T^2$. Adding back at most weight $H$ per removed
pair and per diagonal element of $T^2$ gives, for
$H=\lceil\varepsilon L/100\rceil$,
$$
 Q=H^{-2}\sum_z(T_z^2+2R_z B_z)
 \le 1+\frac{100}{\varepsilon}\left(\frac1n+\frac2m\right).
$$
This uses the reverse direction of (4), which (3) alone would not give.

Every deleted site of $S$ belongs to $R$, so even at the boundary (5)
gives $R_z\ge pB_z-\rho n$. Multiplication by $B_z\ge0$ is valid
even for a negative right side. The first moments and Cauchy–Schwarz
on all $L+H$ starts give
$$
 Q\ge\frac{|T|^2+2p|B|^2}{L+H}-\frac{2\rho n|B|}H
 \ge\frac{1+(1627/2500)\varepsilon+\varepsilon^2}
 {1+\varepsilon/50}-\varepsilon/100 .
$$
Indeed $3(47/50)^2-2=1627/2500$, the error is at most
$200\rho/\varepsilon$, and $H\le\varepsilon L/50$ as soon as
$\varepsilon L/100\ge1$. Subtracting
$(1+\varepsilon/50)(1+61\varepsilon/100)$ from the displayed
numerator gives $(52/2500)\varepsilon+(4939/5000)\varepsilon^2>0$.
Even the proof's rounded numerator $1+0.65\varepsilon$ exceeds that
product by $\varepsilon(0.02-0.0122\varepsilon)>0$.
So $Q>1+3\varepsilon/5$, impossible for large $m$ at fixed $\varepsilon$.

Finally the maximum Sidon size $f(A)$ is at most
$k-1<(1-\varepsilon)n$, including when the threshold is integral.
The injective additive integer embedding preserves sizes, and every
subset of its image pulls back with exactly the same sum equalities.
For $N=|A|$ and $c=1-7\varepsilon/4$,
$$
 \frac{f(A)}{\sqrt N}<\frac{1-\varepsilon}{\sqrt c}=1-\delta,
 \qquad c-(1-\varepsilon)^2=\varepsilon(1/4-\varepsilon)>0.
$$
Thus $0<\delta<1$ independently of $m$. The nonempty family of
attainable maxima on real $N$-sets takes integer values in $[0,N]$,
so it has a minimum. Heredity identifies that minimum with $\ell(N)$.
Since $N\ge c m^{16}\to\infty$, every tail contains a size with
$\ell(N)/\sqrt N<1-\delta$. Its liminf is at most $1-\delta$.
In particular the eventual uniform lower guarantee already fails
at tolerance $\delta$. No behavior of the separate upper guarantee
is required.

## Strongest attack

I tried to defeat (3) by concentrating $U$ at an endpoint and routing
most differences through the complement of $D(S)$. Globally about half
the signed positions can be vacant, and a single difference can have
multiplicity of order $n$ in $U-S$. A comparison of total counts would
not rule this out. Even the extreme choice of the first
$\lceil n/20\rceil$ sites for $U$ leaves a full inward interval at
each fixed scale. The two-endpoint count in step 1 bounds the vacant
positions there by order $H^2/L$, while the pairs that must use them
number at least $\eta H/4$. Concentration then costs a fixed fraction
of $L$ in squared multiplicities per scale. The exact collision identity
bounds the sum over all scales, even for arbitrary $U$. I also tried
taking the smallest scale below the interval error or letting its floor
vanish. Neither works on the hypothesized counterexample sequence
because the finite list, including its positive minimum, is fixed first.

## Checklist

### Problem-specific checks

1. **Quantifiers and scope — sound.** One fixed loss, unbounded sizes,
   every subset, liminf only. Trimming and the strict ceiling boundary
   are valid.
2. **Circularity — none.** The overlap contradiction uses only previous
   counts. Representatives are chosen without knowing what survives.
3. **Model and convention changes — sound.** Signed nonzero differences,
   sums with repetitions and real embedding were checked in steps 1 and 3.
4. **Finite and statistical overreach — none.** Product probabilities
   use disjoint coordinates. Correlated tests use a union bound.
5. **Uniformity — sound.** The discrepancy controls all intervals, the
   scales are fixed, and $e,\varepsilon,\rho$ are fixed before $m$ grows.
6. **Extremal conclusions — sound.** Step 3 checks attainment and the
   normalized bound at the actual surviving size. No sharpness follows.
7. **Consequences and composition — sound.** Both directions of (4)
   have separate uses. The contradiction and the liminf conclusion
   follow with the indicated strictness.
8. **Computation — inapplicable.** The estimates use exact inequalities
   without numeric search or certification.
9. **Reproduction — inapplicable to execution.** No computed result or
   rerun claim is used. The independent derivations are above.
10. **Source and verdict fidelity — sound for the mathematical scope.**
    The source comparison and historical limits are below. No prior
    verification ruling is invoked.

### Canonical failure modes

- **Almost all upgraded to all — absent.** A single successful deletion
  satisfies all tests at once.
- **Induction presupposing termination — absent.** No such induction.
  The greedy step strictly reduces a finite index set.
- **Probabilistic or averaging heuristic — absent.** Both existence
  arguments bound the probability of failure strictly below one.
- **Equivalent statement assumed — absent.** No estimate for the desired
  extremum enters the construction.
- **Exceptional sets dropped — absent.** Boundary windows are clipped,
  the diagonal is counted, and repeated cross differences are charged.
- **Finite checks overextended — absent.** The fixed number of scales
  exhausts an energy bound proved for arbitrarily large instances.
- **Relaxed or averaged convergence substituted — absent.** The
  discrepancy estimate holds for the actual sets. The deletion supplies
  a concrete existence statement for each sufficiently large $m$.

### Named patterns

- **Model-class transport — inapplicable to classification.** No axiom
  extension is classified. The needed entailment for Sidon sets is exact.
- **Uniformity from finitely many instances — absent.** Thresholds may
  depend on the fixed scales and loss, never on the surviving set.
- **Extremal units — checked.** The ratio uses $\sqrt{|A|}$ after deletion.
- **Consequence sentences — checked.** The uniform lower bound fails,
  giving the claimed negative asymptotic answer alone.
- **Inventory hypotheses — checked.** The finite label and interval
  counts include every possible survivor's representative and window.
- **Inherited unproved premises — none.** All mathematical links are
  established within the argument or elementary as specified below.
- **Reproducibility notes — inapplicable.** No run or coverage is claimed.
- **Verifier quotations — inapplicable.** No such quotation was supplied.
- **Verdict words — checked.** The mathematical verdict is written in full.
- **Certified brackets — inapplicable.** No enclosure or iteration cap.
- **Harness failing inputs — inapplicable.** No harness supports the proof.
- **Cached gates — inapplicable.** No gate or cached result is used.

## Premises and reading limits

At verdict, tracing the proof, consequences and scope yields **zero
consumed native claims**. There is no standing row to look up, pending
premise, batch order or second-cycle reliance. The definitions of Sidon
and the guaranteed size are meaningful by the elementary arguments above.
No additional conjecture, computation or nonstandard external theorem
is assumed. The proof uses finite counting, Cauchy–Schwarz for finite
sums, independent Bernoulli trials, Markov for nonnegative variables,
the union bound, elementary exponential inequalities and ordinary limits.
The sample spaces are finite, and the estimates above specify where
independence and positive thresholds enter.

I read the optional unversioned Conjectures.io result identified at lines
3–6 of the reconstruction as static text only. For the companion
Statements excerpt (source lines 159–173) I read both definitions in
full. For the Solution extract I inspected headings, comments and
selected text at lines 1–24, 264–274, 430–438, 553–566, 740–747, 774–778,
1116–1129, 1262–1272, 1304–1315, 1602–1615, 1694–1708, 1724–1746 and
1939 through the end. Reading depth was a comparison of statements,
conventions and construction, without verification of the formal proof.
The supplied text has the same signed differences, label mechanism,
overlap and deletion obstruction. The integer witness statement
`assembly_int_counterexample` gives the fixed-loss construction.
The final `target` uses the negation of a catalog proposition and its
argument attacks the lower guarantee. Negating the companion's conjunction
alone would not identify which guarantee fails. The written proof supplies
the stronger specific witnesses directly.

The packet identifies attribution. It does not independently establish
the earliest recorded event, priority or public release chronology.
I did not check a live source, catalog expansion, compiler or kernel.
None supplies a mathematical premise.

## Verdict and grading

**refutation-failed** for the entire frozen written claim and its exact
application to the second question. I found no unsupported essential
deduction or omitted mathematical premise. This finding excludes the order
question, optimal constant, publication history and formal verification.
A distinct grader must assess independence and the report contract.
