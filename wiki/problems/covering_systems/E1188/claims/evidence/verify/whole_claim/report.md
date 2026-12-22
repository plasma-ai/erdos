---
name: problems/covering_systems/E1188/claims/evidence/verify/whole_claim/report
title: "Independent review of the estimate in Problem 1188"
desc: |
  The independent review on 22 December 2026 returned refutation-failed
  for the two bounds and the double-logarithmic limit.
created: 2026-12-22T05:39:21Z
updated: 2026-12-22T05:39:21Z
---

# Independent review of the estimate in Problem 1188

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer, GPT-6. I examined the written
argument on 2026-12-22 at 05:30 UTC in a fresh, isolated context. I had no
role in creating the subject and had done no prior work using it.

**Subject.** I read the frozen extraction dated 2026-12-22 05:28:56 UTC.
The allowed and actual reading consisted of the following material in full.

- The packet's statement and assignment, including the **Statement** from
  `wiki/problems/covering_systems/E1188/_index.md` and the **Claim** from
  `wiki/problems/covering_systems/E1188/claims/2026_07_12_snyder.md`.
- The separate frozen written proof for
  `wiki/problems/covering_systems/E1188/claims/evidence/assets/whole_claim/derivation.md`.
  This is the reconstruction under review.
- The contract from `docs/verification.md`.

I assessed those fixed texts unchanged. I read no author working material,
other reviews, live repository pages, linked sources or search results. There
was no excluded exposure. My charge was to refute the two eventual bounds
with a fixed positive constant, the limit or a necessary deduction, including
the passage to minimal families of residue classes with distinct moduli.
All independent checks and their inputs are mathematical and appear below.
No code, numerical data or rerun instructions are needed.

## Restatement

For each real cutoff $x$, take integers $d$ from $2$ through $\lfloor x\rfloor$.
At each $d$ allow absence or a single class in $\mathbb Z/d\mathbb Z$.
Count a family once if its classes cover $\mathbb Z$ and every proper
subfamily fails to cover $\mathbb Z$. Choices of representatives have no
effect. The distinctness condition is internal to each family. Write $F(x)$
for the count.

There are absolute $D>0$ and $x_0$ such that every real $x\ge x_0$ satisfies
$$
2^{x/(2048D b(x)^4)}\le F(x)\le (x+2)^{x+1},
\qquad b(x)=1+\lfloor\log_2(x+1)\rfloor.
$$
Consequently $\log\log F(x)/\log x$ tends to $1$ as $x\to\infty$, or
equivalently $F(x)=\exp(x^{1+o(1)})$, with natural logs unless marked.
The order of $\log F$ remains undetermined by these inequalities.

## Weakest steps

### 1. Enough primes and enough distinct subsets

I checked the potential loss from repeated prime powers by comparing the
central coefficient with $L=\operatorname{lcm}(1,\ldots,y)$ for even $y\ge2$.
Counting the multiples of $p^k$ in a factorial counts one copy of $p$ for
each such $k$ per divisible factor. In $\binom{y}{y/2}$ the contribution at
$k$ is $\lfloor 2t\rfloor-2\lfloor t\rfloor$ with $t=y/(2p^k)$, hence
either zero or one, and zero for $p^k>y$. The exponent is therefore at most
the number of powers up to $y$, precisely the exponent in $L$. Since the
successive coefficient ratio $(y-j)/(j+1)$ crosses $1$ at the middle,
$$
2^y/(y+1)\le \binom{y}{y/2}\le L
=\prod_{p\le y}p^{\lfloor\log_p y\rfloor}\le y^{\pi(y)}.
$$
This gives the stated prime inequality without a distribution assumption.

For $y=2^{i-1}$, $\log(y+1)\le i\log 2$ and $y\ge i^2$ for $i\ge8$,
starting at $128\ge64$ and using $2i^2\ge(i+1)^2$. Thus
$\pi(y)\ge (y-i)/(i-1)\ge i$. For $i=1$ through $7$ the required
numbers of subsets are $1,2,4,6,10,12,16$, each at most $2^{i-1}$.
The list follows by eliminating multiples of $2$ and $3$ larger than
the factors themselves through $17$, since $5^2>17$.
In particular the empty subset is allowed where capacity is tight,
and its class still has modulus $p_i$.

For $y=2\lfloor4r\log r\rfloor=8r\log r+O(1)$, the lower bound for
$\pi(y)/r$ is
$$
\frac{y}{r\log r}\frac{\log r}{\log y}\log 2
-\frac{\log(y+1)}{r\log y}\longrightarrow 8\log 2>1.
$$
Here $\log y=\log r+\log\log r+O(1)$. The strict excess gives at least
$r+1$ primes up to $y$ for every sufficiently large integer $r$, so
$p_{r+1}\le y\le8r\log r$. Taking $r=i-1$ shows
$(p_i-1)/\binom{i-1}{2}\to0$. Hence a fixed $i_0$ works for the
entire intermediate range.

With $s=\sqrt{m\log m}$ and $h=\lceil6s\rceil$, one has $h\to\infty$
and $h/m\to0$. For all large $m$,
$$
\binom h2\ge18s^2-3s\ge16m\log m\ge2p_{m+1}=2q.
$$
This gives two distinct options per nonzero residue for **each**
$h<i\le m$, since $2(p_i-1)<2q$. The same set of pairs also suffices
for the $q-m$ remaining closing residues. The count relies on reuse
across indices, justified below.

### 2. Actual integer systems, private integers and recoverable choices

At a prime $p$ dividing a squarefree product $M$, the least positive
integer combination of $M/p$ and $p$ divides both by division with
remainder, hence is $1$. So a multiple of $M/p$ has coordinate $1$ at
$p$ and zero at every other factor. Adding these multiples weighted by
the prescribed residues realizes any vector. Equality of vectors forces
the difference divisible by the product, by successive coprime
cancellation. Applied to each specification this gives exactly one
congruence class, and applied to the full product it supplies integer
witnesses even though the full product may exceed $x$.

For an arbitrary vector let $S$ be its nonzero base indices and $c$ its
closing residue. If $S$ is nonempty, its least member $i$ has all indices
of its chosen subset outside $S$. The class for that coordinate and value
therefore covers the vector. For empty $S$ exactly the closing class for
$c$ applies. This latter case proves necessity for every closing class,
including the one for zero. For $S=\{i\}$ with value $a$ at $i$, exactly
one base class applies. Choosing $c=i$ defeats the only possible closing
class because $K(i)=\{i\}$. These choices are simultaneously available
since the $j$th prime is at least $j+1$, giving $q\ge m+2$. Every class
thus has an integer missed by all others, even after any further deletions.

I tried to identify two outcomes by permuting residue assignments or
using a closing pair again at a late index. Factoring a modulus recovers
its greatest prime and then its remaining index set. The former tells
which group used the pair, even when the same pair occurs in many groups.
Inside any group the selected subsets are distinct, including the
singletons versus pairs at $q$. In a late group no candidate pair is
offered to two residues in that group. Thus one can read every bit back
from the set of moduli alone by testing which candidate product is present.
No ordering or residue labels need to be retained for this decoding. With
the initial, intermediate and closing assignments fixed, all bit strings
are admissible.

### 3. Cost, count and passage to every real cutoff

I separated the high singleton indices from the early pairs. For large
$m$, $h\le7s<m$ and $p_h\le p_{h+1}\le8h\log h\le56s\log m$.
A variable class with two earlier factors costs at most
$$
q p_h^2\le 8\cdot56^2\,m^2(\log m)^4
=25088m^2(\log m)^4.
$$
This also bounds the intermediate and closing pair classes. A singleton
can involve $p_m>p_h$ but costs at most $q^2\le64m^2(\log m)^2$.
The first $i_0-1$ groups have a fixed bound $\prod_{j\le i_0}p_j$,
even if they use whole initial prime products. It is eventually absorbed
in $C m^2(\log m)^4$ with $C=30000$. Thus the construction avoids
growing primorial moduli without excluding fixed small ones.

Since $h<m/2$, the late indices include all integers in $(m/2,m]$.
Each contributes $p_i-1\ge i>m/2$ bits and there are at least $m/2$
such indices. This yields at least $2^{m^2/4}$ different minimal families.
Set $T=\sqrt{x/C}/(\log x)^2$. Since $T\to\infty$, for all sufficiently
large real $x$ one has $T/2\le m=\lfloor T\rfloor\le T\le x$ and all
conditions on $m$ hold. Then $C m^2(\log m)^4\le C T^2(\log x)^4=x$
and
$$
\log_2 F(x)\ge T^2/16=\frac{x}{16C(\log x)^4}
\ge\frac{x}{2048C b(x)^4}.
$$
The final weakening holds even at a jump of $b$ since
$b(x)>\log_2(x+1)>\log x$ for $x>1$.

On the other side, for $n=\lfloor x\rfloor\ge2$ the unrestricted choice
count is $\prod_{d=2}^n(d+1)\le(x+1)^{n-1}\le(x+2)^{x+1}$.
The lower bound makes $F(x)>1$ eventually. Taking two natural logarithms
of both estimates gives endpoint expressions
$$
\log x-4\log b(x)+\log\!\left(\frac{\log 2}{2048C}\right)
\quad\text{and}\quad
\log(x+1)+\log\log(x+2).
$$
As $b(x)=(\log x)/\log 2+O(1)$, both divided by $\log x$ tend to
$1$. Setting $\epsilon(x)=\log\log F(x)/\log x-1$ gives exactly
$F(x)=\exp(x^{1+\epsilon(x)})$, and reversing the logs proves the
converse. The lower bound for $\log F$ is of order $x/(\log x)^4$,
with fixed factors absorbed into $(\log x)^{o(1)}$. The upper bound
for $\log F$ is $O(x\log x)$.

I tested the stronger reading that the bounds settle the order of
$\log F$. Both $2^n$ and $n^n$ satisfy the displayed bounds eventually
as functions of $x$, yet their logs have orders $x$ and $x\log x$.
They demonstrate the ambiguity of the inequalities alone. No conclusion
about the state of the literature follows.

## Strongest attack

I tried to make the last base group redundant by using the closing
classes to cover every candidate private integer. For any $(m,a)$, if
a vector in this class has an earlier nonzero base coordinate, the first
such coordinate already covers it. Thus **every** possible private vector
must have $S=\{m\}$. If every closing subset missed $m$, all such vectors
would be covered whatever the closing residue. This is an actual failure
if one replaces the singleton $\{m\}$ by a pair unused by other closing
classes. Such a pair exists among the first $h$ indices by the pair
bound. All closing subsets would still be distinct. In the frozen
construction $K(m)=\{m\}$ blocks precisely
that attack. Taking $c=m$ leaves a private integer for every nonzero
$a$ at $p_m$, independently of the selected pairs. The same singleton
argument works at every earlier index.

## Checklist

1. **Quantifiers and scope — sound.** The rounding estimates apply to
   every sufficiently large real $x$. There is no almost-all step or
   discarded exceptional set. Both sides yield the same limit.
2. **Circularity — absent.** The prime bounds use elementary integer
   counts. The only doubling induction has a base and a direct step.
   The least nonzero index belongs to a finite set, with no assumed
   termination or prior covering result.
3. **Model and convention changes — sound.** Exact coordinate realization,
   uniqueness modulo the relevant product and recovery of the choices
   establish transfer for the actual families. No relaxed or averaged
   limit is substituted. Classification of axiom extensions is inapplicable.
4. **Finite and statistical overreach — absent.** The initial prime list
   covers just its stated range. The remaining bounds are analytic.
   Binary choices give an injective finite product count, with no sampling,
   averaging or statistical independence assumption.
5. **Uniformity — sound.** The prime threshold, $i_0$, $C$ and hence
   $D$ are absolute. The modulus estimates hold simultaneously for every
   choice. No exchange of infinite sums or limits is needed.
6. **Extremal conclusions — sound.** Private integers prove inclusion
   minimality. No least cardinality, optimal constant or sharp order of
   $\log F$ is asserted by this proof. The two endpoint logs check the
   ratio in its stated units.
7. **Consequences and composition — sound.** The required subset supplies,
   distinctness, simultaneous realizability, cost and decoding hold for the
   same construction. The double logarithm, equivalent exponential form
   and limits of the estimate follow separately above.
8. **Computation — inapplicable.** The argument is symbolic with exact
   elementary arithmetic. There are no certified brackets, iteration caps,
   harness tests, failure exits or computed inputs.
9. **Reproduction — inapplicable.** There is no executable claim, rerun
   instruction, cached result or gate. The manual derivations above supply
   the independent checks.
10. **Source and verdict fidelity — sound within scope.** The reconstruction
    proves the quantitative claim in the supplied excerpt. It uses no
    quotation of a verifier or source theorem. The historical credit and
    links are outside this check. The verdict below is written in full.

## Premises

At verdict, my reading of the statement, complete proof and consequences
identifies **no consumed native ledger rows**, pending dependencies,
outside computations or nonstandard external results. No ledger lookup or
batch order applies. The definition of $F$ makes sense independently of
existence by the finite product count. No conditional hypothesis is needed.
The elementary inputs are prime factorization and coprime divisibility,
binomial counting, and elementary logarithm and growth laws. The required
Chinese remainder construction and prime bounds are justified above.
The linked solution and bundle were unread and serve only as credit.
I found no omitted premise.

## Verdict and grading

**refutation-failed.** The written argument establishes both bounds with
$D=30000$ for all sufficiently large real $x$ and the claimed limit.
This finding concerns the frozen written proof alone. It does not verify
priority, any source bundle constant, a build, a formal proof or a sharper
estimate. Grading belongs to a separate independent grader.
