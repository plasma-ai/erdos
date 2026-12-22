---
name: problems/additive_combinatorics/E0876/claims/evidence/verify/whole_claim/report
title: "Problem 876 — adversarial review of the written proof"
desc: |
  Review for Problem 876. The two integral cases and the sharp power for recurring bounded gaps
  include both readings of the strict inequality and finite patterns.
created: 2026-12-22T05:14:56Z
updated: 2026-12-22T05:14:56Z
---

# Problem 876 — adversarial review of the written proof

***

## Subject

I reviewed the whole claim as an independent mathematical reviewer (GPT-6),
in a fresh context, with no role in its authorship, development or prior use.
The supplied extraction was frozen **2026-12-22 05:02:10 UTC**. I examined
the following text on **2026-12-22**, starting at **05:04 UTC**.

- `wiki/problems/additive_combinatorics/E0876/_index.md`, Statement and
  Formulation, gives the target and its two readings of the strict bound.
- `wiki/problems/additive_combinatorics/E0876/claims/2026_09_22_korsky.md`,
  Claim, gives the two integral cases, the lower bound with recurring bounded
  gaps and its attainment, including prescribed finite sets.
- Samuel Korsky, [An Integral Criterion for Gaps in Sum-Free Sequences](https://hexagonmath.org/pdf/2612.00286v1),
  Hexagon 2612.00286v1 (3 December 2026, manuscript dated 22 September),
  supplied as `korsky-gaps.pdf`, pp. 1–7, Theorems 1.1–1.2 and §§2–4,
  is the proof under attack. I use strict increase, positive integers and
  distinct earlier summands, with at least two summands.
- The two supporting source excerpts and their exact uses are identified
  under Premises. The independent mathematical checks are in this report.
  There is no computational proof, code, dataset or rerun command.

## Independence

The allowed material and actual read set coincide. I read the frozen
`subject.md`, `verification.md`, the supplied seven pages of Korsky, the
excerpts of Bergelson and Simmons (pp. 1, 9–10) and Cameron (printed
pp. 24–25, 31–32, 34–36). These file labels identify private copies.
I used the supplied text unchanged. No different version entered the review.
I received no author discussion, plans, status, prior decisions or sibling
reports and had no outside search or other mathematical exposure.
The version labels and relation to the named native paths are from the
extraction. I did not inspect a repository, other editions or live websites.

## (a) Restatement

Let $A$ run over infinite strictly increasing sequences of positive integers
with no term equal to a finite sum of at least two distinct terms of smaller
index. Put $\Delta_n=a_{n+1}-a_n$, starting at $n=1$.

1. Fix any real $x_0\ge1$ and any nondecreasing real function $F\ge1$ on
   $[x_0,\infty)$ such that $F(cx)/F(x)\to1$ as $x\to\infty$ for each
   fixed $c>0$. Write $G(x)=xF(x)$. If $\int_{x_0}^\infty dx/G(x)$
   diverges, then for **every** $A$ and each $M>0$ there are arbitrarily
   large $n$ with $\Delta_n>M G(n)$. If it converges, **some** $A$ admits
   constants $0<c_1\le c_2<\infty$ with
   $c_1G(n)\le\Delta_n\le c_2G(n)$ for all sufficiently large $n$.
2. Thus no $A$ has $\Delta_n<n$ eventually or at every index.
   The question of individual small gaps has a different answer.
3. Put $\gamma=(1+\sqrt{13})/2$. Every $A$ with
   $\liminf_n\Delta_n<\infty$ has
   $\limsup_n\Delta_n/n^\gamma>0$, possibly infinite. Some $A$ has
   $\Delta_n=O(n^\gamma)$ and infinitely many unit gaps. More generally
   for **each** nonempty finite set $P\subset\mathbb Z$, there is an $A$
   with that upper bound and infinitely many translates of $P$ occurring
   in increasing order at consecutive indices. The sequence and constant
   may depend on $P$.

## (b) Checklist

| Item | Verdict and reason |
| --- | --- |
| Quantifiers and scope | Survives. The divergence argument excludes an eventual upper bound for each sequence. It does not discard a sparse subsequence of exceptional gaps. The bounded-gap hypothesis requires only an infinite subsequence. The obstruction includes $d=1$. The construction admits singleton patterns. |
| Circularity and termination | Survives. The counting inequality follows directly from sum-freeness. Each rotation search has a candidate. Each finite stage has a fixed stopping value before the final fill begins and creates at least one new term. Neither induction assumes the desired infinite sequence. |
| Model and convention changes | Survives. Scaling, averages and residue representations lift to actual distinct terms as shown below. The external nonempty-sum requirement is met separately at residue zero. There is no classification of axiom systems or certificate classes. |
| Finite and statistical overreach | Survives. No finite test, heuristic average, density argument or inference from samples is used. The averages in §4.1 encode disjoint exact sums. No exceptional set or correlation assumption enters. |
| Uniformity | Survives. The denominator-block bound allows arbitrary successive ratios. Eventual thresholds can depend on $F$, the sequence and the fixed irrational. The finite modulus argument uses a bound on a single fixed sequence. Stage constants do not grow under iteration. |
| Extremal conclusions | Survives. Both comparisons in the convergent case hold at the actual gap index. The lower obstruction excludes little-oh at $\gamma$, and the construction has a positive finite normalized limsup. There is no assertion of an optimal constant. |
| Consequences and composition | Survives. The residue, rotation and growth tests hold for one partition. The resulting positive difference gives a forbidden sum. The applications to strict bounds, logarithms, unit gaps and prescribed sets are checked below. |
| Computation | Inapplicable. No numerical decisions, certified brackets, iteration limits, periodic windows, harness legs or exit-code claims support any step. |
| Reproduction | Inapplicable. There are no rerun, generator, gate, cache or computational coverage claims. The proof checks are analytic. |
| Source and verdict fidelity | Survives for the mathematical statements. I checked the theorem interfaces against the extracts. I retain the explicit slow-variation assumption and the finite-set meaning of pattern. No verifier quotation was supplied. Prior rulings are outside this review. Verdict words are written in full. |

## (c) Weakest steps and independent derivations

### 1. Divergence for every irrational, including extreme denominator jumps

Fix an irrational $\theta$ and a strictly increasing integer sequence
with $x_{i+1}-x_i\le KG(i)$ eventually, enlarging $K$ to at least one.
For large consecutive convergent denominators $q<Q$, put $q\theta=p+\xi$.
The bounds derived under Premises give
$1/(2Q)<|\xi|<1/Q$ and $(p,q)=1$.

I tried to keep a block of $L=\lceil\sqrt{Q/q}\rceil$ consecutive points
close to integers by using positive steps $h\le Q/8$ divisible by $q$.
Consider arbitrary positive steps up to $Q/8$ in such a block. A single
error of magnitude at least $1/(8q)$ gives that lower bound on the sum
of distances. Otherwise let $e_i=x_i\theta-z_i$ be the signed nearest-integer errors.
For adjacent points, $q(e_{i+1}-e_i)-h\xi=hp-q(z_{i+1}-z_i)$ is integral
with absolute value below $3/8$. It vanishes. Hence every step **must** be
a positive multiple of $q$, and the errors move in one direction at least
$1/(2Q)$ per step. Pair opposite ends. For $L=2s$ the separations in steps
sum to $s^2$, and for $L=2s+1$ to $s(s+1)$. Thus
$\sum |e_i|\ge\lfloor L^2/4\rfloor/(2Q)\ge1/(16q)$, including $L=2$.

For any $\eta>0$, the eventual inequality $F(2x)\le2^\eta F(x)$ iterated
to the first doubling past $y\ge x$ gives
$F(y)/F(x)\le2^\eta(y/x)^\eta$ for sufficiently large $x$. In particular
$F(x)=x^{o(1)}$. Also $G(an+b)/G(n)\to a$ for fixed $a>0$ and fixed $b$,
by sandwiching $F(an+b)$ between $F(an/2)$ and $F(2an)$.

Take the largest dyadic integer $N$ satisfying $8KG(2N)\le Q$ with $2N$
in the domain. It exists for large $Q$, tends to infinity, and satisfies
$16KN\le Q<8KG(4N)\le32KN F(Q)$. Therefore $N/L\gg_K
\sqrt{Qq}/F(Q)\to\infty$. The gaps inside $[N,2N)$ qualify, and its
$\lfloor N/L\rfloor$ disjoint blocks give
$$
\sum_{N\le i<2N}\|x_i\theta\|
\gg_K \frac{\sqrt{Q/q}}{F(Q)}.
$$
With $\eta=1/2$ the integral on $[q,Q]$ is at most
$2\sqrt{2}(\sqrt{Q/q}-1)/F(Q)$. It is covered even if $Q/q$ is unbounded.
For fixed $N$ the admissible $Q$ lie in a range of ratio
$G(4N)/G(2N)\to2$. Eventually that ratio is below four. Five successive
denominators span a factor at least four, so each dyadic interval is charged
at most four times. Different dyadic intervals are disjoint. Summing finite
prefixes of integral intervals, then letting the last denominator grow,
proves divergence with no exchange of signed series or assumption on typical
irrationals.

### 2. One partition meeting every completeness condition

Let $w_i$ be any sequence under the stated sum-free convention, and let
$s_j$ sum its first $j$ terms. For $0\le i<j\le r$, equality between
$s_i+w_u$ and $s_j+w_v$ with $r<u,v\le n$ would give
$w_u=w_v+w_{i+1}+\cdots+w_j$. All terms on the right are distinct and
smaller. Counting the disjoint translates in $[1,w_n+s_r]$ yields
$w_n\ge(r+1)(n-r)-rw_r$. When $4w_r\le n$, $r\le n/4$, so
$w_n\ge rn/2$. This proves (2) independently of the gap assumptions.

Write $\Sigma$ for finite subset sums including zero and $e_X(d)$ for the
count of elements of $X$ not divisible by $d$. Suppose $\Sigma(X)$ misses
a class modulo $k$. Its image is a union of cosets of its translation
stabilizer. Factoring by that subgroup gives reduction modulo a divisor
$d>1$ of $k$, still with a proper image, now with trivial stabilizer.
If a nonzero term modulo $d$ failed to enlarge the current finite sumset,
translation by it would preserve that set by equality of cardinalities.
Every later sumset and the union would inherit this symmetry. Thus there
are at most $d-2$ such terms, since growth starts at size one and ends at
most $d-1$.

For fixed sum-free $X=(x_j)$ with $x_j\le j^{2+o(1)}$, I tested whether
the constants could deteriorate as $d$ changes. If $e_X(d)\le d$, divide
the divisible terms by $d$ to obtain another sum-free sequence $w$ with
$w_j\le x_{j+d}/d$. For all large indices use the single bound
$x_j\le j^{21/10}$. Then $d\le w_d=O(d^{11/10})$. With $n=4w_d$,
(2) gives $w_n\ge2d^2$, whereas
$w_n\le x_{n+d}/d=O(d^{131/100})$. This excludes all sufficiently large
$d$ with no uniform estimate assumed for a varying family of $w$.

Now suppose the integral diverges and $\Delta_n=O(G(n))$. Summation and
monotonicity give $a_n=O(n^2F(n))$. Hence $X=(a_{2j})$ qualifies for the
finiteness result, and a largest $D$ with $e_X(D)\le D$ exists since $D=1$
qualifies. Let $W$ be the members divisible by $D$ divided by $D$. If
$\Sigma(W)$ failed at any modulus, the divisor argument would give $d>1$
with
$$
e_X(Dd)=e_X(D)+e_W(d)\le D+d-2\le Dd,
$$
contradicting maximality even when $D=1$. The identity counts two disjoint
kinds of failures and needs no coprimality.

Write $W=(w_j)$ and $Y=(w_{4j})$. Eventually $w_j=a_{2(j+c)}/D$ for the
fixed number $c$ of omissions. Thus $Y$ remains sum-free and satisfies
the growth bound. The finitely many $d>1$ with $e_Y(d)\le d$ can be
covered by one finite initial segment $E$ of $W$, taking one finite
witness per class per modulus. A missing residue for $C=Y\cup E$ would
give a missing residue modulo some $d>1$ with
$e_Y(d)\le e_C(d)\le d-2$, which $E$ already covers. For each modulus
$k\ge1$ two of the $k+1$ prefix sums of $k$ distinct terms of $C$ agree
modulo $k$, giving a nonempty zero representative.

Use the other three index classes of $W$ **after** $E$ as $B_i$.
These sets and $C$ form a disjoint partition. Each class has gaps
$O(G(j))$ by the eight original gaps and fixed index scaling above.
The rotation derivation applies to $Y\subset C$. In each $B_i=(b_j)$,
$b_{j+1}-b_j=o(j^2)$ while $\sum_{\ell<j}b_\ell\ge j(j-1)/2$.
This gives the required eventual inequality. The external theorem below
now supplies all sufficiently large integers in the nonempty sums of $W$.
Scaling back gives all sufficiently large multiples of $D$ from $X$.
One residue contains infinitely many odd-indexed terms. Fix one $u$ and
take $v>u$ there with $(v-u)/D$ above the threshold. Adjoining $u$ to
the even-index representation of $v-u$ gives at least two distinct terms,
all below $v$ by positivity. This contradicts the defining condition.

### 3. Turning arbitrarily sparse short gaps into an actual forbidden sum

Assume $\Delta_n=o(n^\gamma)$. Summing after a fixed cutoff and then
sending the coefficient bound to zero gives $a_r=o(r^{\gamma+1})$.
For $r=\lfloor n^{1/(\gamma+1)}\rfloor$, eventually $4a_r\le n$.
By (2), $a_n\gg n^{1+1/(\gamma+1)}=n^{\gamma-1}$, since
$\gamma^2-\gamma-3=0$.

A bounded subsequence of positive integer gaps supplies one difference
$d\ge1$ infinitely often. Fix also the left index modulo three and the
left value modulo $d$, say $t$, within an infinite subfamily. The retained
pairs are disjoint. The third index class is entirely free, even if the
pairs occur at enormous separations. In each successive group of $d^2$
members of this class, at least $d$ have a common residue modulo $d$.
Choose exactly $d$ of them. Their average $b_j$ is integral, and
$d b_j$ lifts to their sum. These
averages increase strictly because their groups are ordered. The groups
have indices comparable to $j$ with constants depending on $d$. Two
adjacent groups span at most $6d^2$ original gaps. Thus
$b_j\gg_d j^{\gamma-1}$ and $b_{j+1}-b_j=o(j^\gamma)$ for fixed $d$,
and $\sum_{i<j} b_i\gg_d j^\gamma$ by summing over the last half of the
indices. Hence $b_{j+1}\le\sum_{i\le j}b_i$ eventually.

For the finite subset sums up to $j$, including zero, take the largest
gap $H$ at a point from which that inequality always holds. Each new
sumset is the old one united with its translate. The two closed spans
overlap, so any open gap between successive union points lies in at
least one span and has length at most $H$. This remains true of the
infinite sumset since its two candidate gap endpoints already occur at
a finite stage and the finite maxima tend to infinity.

Choose $k\ge\max(2,H)$ with $k\equiv1\bmod d$, and fix $k$ retained
pairs. If $T$ sums their left endpoints, then $T\equiv t\bmod d$.
Choosing the right endpoint in $j$ pairs and the left in the others
realizes $T+jd$ for every $0\le j\le k$.
Adding $d$ times the subset sums of the averages therefore covers
$T+d\mathbb Z_{\ge0}$, since the intervals of integer offsets of length
$k$ overlap. Choose a later retained left endpoint in this progression.
All groups used for its representation are disjoint from each other and
from the pairs. Positivity and $k\ge2$ force every lifted summand to be
strictly earlier. This works also for $d=1$. The contradiction rules out
a zero limsup of the nonnegative normalized gaps.

### Checks of both existence proofs and the applications

**Convergent integral (§2).** Let $\alpha=(\sqrt5-1)/2$. The denominators
in Premises give a nondecreasing choice $u_n$ of the largest denominator
at most $G(n)$, with $G(n)/2\le u_n\le G(n)$. The integral test for the
decreasing reciprocal gives $\sum1/u_n<\infty$. Start sufficiently far
out that the remaining $8\sum1/u_n<1$. This puts every target interval
$(4/u_n,8/u_n)$ strictly inside $(0,1)$.

For a corresponding reduced convergent $p/u$, the $u$ rotations in any
translated block differ on the circle from a translated full $1/u$ grid
by less than $1/u$ each, using $|k(\alpha-p/u)|<1/u$ for $0\le k<u$.
The midpoint of the target interval has a grid point within $1/(2u)$.
Its rotation lies strictly inside the interval, irrespective of wraparound
or endpoint alignment. The integers after the previous term at distances
$u_n+1,\ldots,2u_n$ form such a block, starting from zero for the first
choice. Earlier fractional parts each exceed $4/u_n$. Any sum of at least
two of them exceeds $8/u_n$, and the full tail sum is below one. Distinct
summands therefore cannot wrap around and hit the new fractional part.
After renumbering the tail the gap at index $n$ lies between $u_{n+c}$
and $2u_{n+c}$ for one fixed shift $c$. The fixed-shift comparison above
gives the two bounds in units of $G(n)$.

**Pattern construction (§4.2).** Normalize the finite set to have minimum
zero and maximum $M$, and write $p=|P|$. Take the first term to be
$\max(2,M+1)$. At a stage with $N$ terms of sum $S$, append $S+1+P$.
Each new value exceeds $S$, two new values exceed the largest in sum,
and the difference of two new values is at most $M$, below every positive
old subset sum. These terms are consecutive. This also handles negative
original offsets by undoing the initial translation.

The new total plus one is $m=(p+1)(S+1)+\sum_{z\in P}z$. Set $q=4m$
and $h=q\lceil m^{\gamma-1}\rceil$. After the $m$ terms $1+jq$,
$1\le j\le m$, take $m$ steps of size $h$. Their last value $U$ and
the sum $T$ of all $2m$ terms are
$$
U=1+mq+mh,\qquad
T=2m+q(3m^2+m)/2+h m(m+1)/2.
$$
Fill with further steps $q$ strictly below $T$. Every block value is
above the pre-block total $m-1$, below $T$, and one modulo $q$. A putative
representation uses $r\ge1$ earlier block terms and a pre-block sum
$0\le t<m$, with $r+t\equiv1\bmod q$. The value one forces a singleton.
Otherwise $r\ge q+1-t\ge3m+2$. Any $2m$ distinct block terms sum to at least
$T$, so this case is impossible.

Here $4m^\gamma\le h\le8m^\gamma$, $U=O(m^{\gamma+1})$ and
$T\asymp m^{\gamma+2}$. The fill count is exactly
$\lceil(T-U)/q\rceil-1$, so the full block length $L\asymp m^{\gamma+1}$.
Since $\gamma(\gamma+1)=2\gamma+3$,
$$
S_{\rm next}\le m-1+LT=O(m^{2\gamma+3})=O(L^\gamma)
=O((N+p+L)^\gamma).
$$
This estimate uses absolute constants directly from the block sizes,
independent of the previous stage's bound. Together with the fixed
initial value it gives $S=O_P(N^\gamma)$ at every stage. The jump to
the pattern, its internal gaps, the jump into the block and the $q$ steps
are all $O_P(m)=O_P(S)$ at indices at least $N$. Each $h$ step occurs
at an index at least $m$. Every stage is finite, and $N$ increases
without bound. Thus all gaps are $O_P(n^\gamma)$. At the first $h$ step
$n=N+p+m\le2m$ since $m$ exceeds the pre-block term count. There
$\Delta_n/n^\gamma\ge4/2^\gamma$ infinitely often. This checks sharpness
even for a singleton $P$, which alone would not imply a recurring bounded
gap. Taking $P=\{0,1\}$ gives infinitely many unit gaps.

**Application to Problem 876.** For $F=1$ the divergent integral gives
$\limsup\Delta_n/n=\infty$, ruling out the eventual inequality and hence
the all-index one. Already $\Delta_1\ge1$. Infinitely many individual
strict inequalities are possible by the unit-gap example, and a positive
integer gap cannot be smaller than one. On a sufficiently late half-line
$F=\log x$ and $F=(\log x)^{1+\delta}$ for fixed $\delta>0$ both qualify.
The substitution $u=\log x$ gives divergence and convergence respectively,
justifying the two examples on p. 2. Repeating this substitution handles
the usual finite iterated-log products with preceding powers one and
a last power at the threshold one. The comparison applies to the stated
class of functions. It does not classify arbitrary irregular envelopes
or address the reciprocal-sum question.

## (d) Strongest attack

I tried to break §3.3 by putting all the residue witnesses outside the
rotation subsequence. Full residue coverage of $W$ alone does not pass
to $Y$. For instance, even the set of all positive integers has full
coverage but its every-fourth subsequence misses three classes modulo
four. Merely fixing one bad modulus would also leave open the possibility
of new failures at larger products. The stabilizer argument in step 2
shows that **any** missed class after enlargement entails a failure at
some divisor already on the finite list for the original $Y$. Choosing
all witnesses from $W$ first and moving one finite prefix into $C$ blocks
this attack simultaneously for every modulus. It leaves the other three
classes with the required growth and leaves all of $Y$ inside $C$.
The separate prefix-sum argument eliminates the last loophole at zero.
This explains why the completeness conclusion survives without assuming
inheritance by subsequences.

## (e) Premises and reading depth

There are no consumed native claim rows, including in the consequence
sentences. No pending or stale local standing, live ledger comparison or
batch acceptance order is involved. The stipulated sequence, function,
integral case, recurrence hypothesis and prescribed finite set are exactly
the hypotheses in (a). The only external theorem used without an
independent derivation here is completeness.

- **Bergelson and Simmons**, [arXiv:1507.02208v2](https://arxiv.org/abs/1507.02208v2),
  24 September 2016, supplied `bergelson-simmons.pdf`, Definition 1.1
  (p. 1) and Main Theorem 2.1 (pp. 9–10, (2.1)–(2.3)).
  **Claims checked.** $\mathrm{FS}(A)$ uses nonempty finite subsets,
  and completeness means cofiniteness in the natural numbers.
  For pairwise disjoint $B_1,B_2,B_3,C\subseteq\mathbb N$ the theorem
  requires, for each $i$, a finite upper bound on
  $n-\sum_{m\in B_i,\,m<n}m$ over $n\in B_i$. It also requires
  $\sum_{n\in C}\|n\alpha\|=\infty$ for every irrational circle element
  $\alpha$, and $\mathrm{FS}(C)+q\mathbb Z=\mathbb Z$ for every positive
  modulus $q$. Then their union is complete. Step 2 gives the first
  condition by eventual nonpositivity and finitely many exceptions, the
  second via step 1, and the third including a nonempty zero residue.
  This is ordinary reliance on the supplied theorem statement. Its proof
  is outside the excerpt and was not inspected.
- **P. J. Cameron**, [A Course on Number Theory](https://webspace.maths.qmul.ac.uk/p.j.cameron/notes/nt.pdf),
  supplied edition dated 20 April 2009, `cameron.pdf`, pp. 24–25
  (Proposition 3.6, Theorem 3.7 and Fibonacci example), 31–32
  (Theorem 4.2), 34–36 (golden ratio example, §4.3 and the error formula
  before Proposition 4.4). **Proof verified for the consumed facts**
  by the following derivation. Shift an arbitrary irrational by an integer
  to $y>1$, preserving integer rotations modulo one and transferring
  numerators back by the same integer times the denominator. Recursively
  take $a_i=\lfloor y_i\rfloor$, $y_0=y$ and
  $y_{i+1}=1/(y_i-a_i)>1$. Irrationality persists. Multiplying the matrices
  $\left(\begin{smallmatrix}a_i&1\\1&0\end{smallmatrix}\right)$
  from $i=0$ through $n$ gives columns $(p_n,q_n)$ and
  $(p_{n-1},q_{n-1})$. Each new column is the new digit times the last
  plus its predecessor. The determinant is $\pm1$, proving coprimality.
  The associated fractional linear map at $y_{n+1}$ equals $y$ by
  substitution. With $q=q_n$, $Q=q_{n+1}$ this gives
  $|qy-p_n|=1/(Q+\{y_{n+1}\}q)$, strictly between $1/(Q+q)$ and $1/Q$.
  The denominators begin with $1,a_1$, grow strictly after the possible
  initial tie, and at least double every two steps. For
  $y=1+\alpha=(1+\sqrt5)/2$ every digit is one, so the denominator
  ratios are at most two. These checks avoid a misprint on p. 35,
  where the distance between adjacent convergents is printed as strictly
  below $1/(qQ)$ although the determinant gives equality. The strict
  inequality needed for the irrational's error is valid. I did not rely
  on the example recurrence on p. 35 or inspect Khinchin.

The named historical antecedents, other problem numbers and attribution
of earlier techniques supply no further premise. The counting and
construction arguments stand on their displayed deductions. I did not
verify historical wording or bibliographical priority. Korsky defines slow
variation immediately before Theorem 1.1 and uses it in (1). I assess the
explicitly qualified frozen claim only.

## Verdict and grading boundary

| Reviewed conclusion | Mathematical verdict |
| --- | --- |
| Theorem 1.1, divergent integral | **refutation-failed** |
| Theorem 1.1, convergent integral | **refutation-failed** |
| Impossibility of the strict bound in Problem 876, all indices and eventual readings | **refutation-failed** |
| Theorem 1.2, lower bound under recurring bounded gaps | **refutation-failed** |
| Theorem 1.2, attainment with unit gaps and arbitrary nonempty finite sets | **refutation-failed** |

**Whole frozen claim — refutation-failed.** The scope is the written
argument with the external completeness theorem as stated above. This
is a mathematical verdict only. A distinct grader assesses the report
and independence.
