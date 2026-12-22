---
name: problems/integer_sequences/E0538/claims/evidence/verify/whole_claim/report
title: "Problem 538 — independent review of the fixed-cap order"
desc: |
  Independent review of the finite bounds and their fixed-cap application.
created: 2026-12-22T05:33:48Z
updated: 2026-12-22T05:33:48Z
---

# Problem 538 — independent review of the fixed-cap order

***


## Subject and independence

**Reviewer.** Independent adversarial mathematical reviewer (GPT-6), in a
fresh isolated context. I had no part in authorship, construction or prior use
of this argument. I examined the frozen texts on 2026-12-22 at 05:27:56 UTC.
The packet is dated 2026-12-22 05:25:53 UTC. It identifies the following
statement extracts as of 2026-12-22 04:57:20 UTC.

- `wiki/problems/integer_sequences/E0538/_index.md`, Statement and
  Statement (modified).
- `wiki/problems/integer_sequences/E0538/claims/2026_07_15_snyder.md`,
  Claim.

I reviewed the entire supplied proof, proposed for
`wiki/problems/integer_sequences/E0538/claims/evidence/assets/whole_claim/derivation.md`.
The subject is both finite inequalities, all intervening mathematics and the
fixed-$r$ conclusion for the modified statement and the claim. The cap counts
distinct pairs with positive primes, for every integer product. The independent
checks and attempted counterexamples are below. There are no computational
inputs, programs or rerun commands.

**Reading limits.** The allowed and actual reading set was the full supplied
`subject.md`, `derivation.md` and `verification.md` (the copy of
`docs/verification.md`). I used the unchanged frozen extraction throughout.
The path and date identifications come from that extraction. I did not inspect
a live checkout or establish the proposed snapshot's filing. No private author
reasoning, sibling findings, other reviews, standing text, advocacy or outside
search results reached me. I followed no links and consulted no external
source. I make no claim of a distinct second review cycle.

## Restatement

For each integer $N\ge2$ and real $r\ge2$, maximize
$S(A)=\sum_{a\in A}1/a$ over subsets of $[N]=\{1,\ldots,N\}$ for which
$\#\{(p,a):p\text{ prime},\,a\in A,\,pa=m\}\le r$ for every $m\in\mathbb Z$.
Only $\lfloor r\rfloor$ matters because the count is integral.
Write $H_n=\sum_{i=1}^n1/i$, $L=\lfloor\log_2 N\rfloor$ and
$D=1+\lfloor\log_2 L\rfloor$. Unmarked logs are natural.

For every such $A$,
$S(A)\log\log(N+1)\le2r(1+\log(N^2))$. For every such $N$ there exists
a set admissible already for $2$ with $8192D\,S(A)\ge H_N$. Thus for each
fixed $r$ the maximum lies between positive multiples of
$\log N/\log\log N$ for all sufficiently large $N$, with constants allowed
to depend on $r$. This answers the modified question. It leaves open any
stronger reading of “best possible” requiring an exact maximum, a leading
constant or matching growth in a varying $r$.

## Strongest attack

I tried to force four representations by making every triple on four colors
favorable. This works up to the selection test. Take $k=3$, so $q=9$, and
use the four columns

$$

(1,0),\quad(0,1),\quad(1,1),\quad(1,-1)

$$

with all four scalars $1$. Every pair of columns is independent in
characteristic three, so each triple spans and its unique relation line has
full support on the triple. A basis for the four-column kernel is
$(-1,-1,1,0),(-1,1,0,1)$. Each vector has square value $3=0$ and their
mixed value is $1-1=0$. Thus the whole kernel has zero restricted form and
all four triples are favorable. With these colors on $2,3,5,7$ and
$N\ge105$, retaining all four would admit the four quotients
$105,70,42,30$ of $210$. But the missing fourth color disqualifies each
triple under the actual selection rule, regardless of the other labels.
The remaining risk is that exclusions of this kind cost too much density.
I checked that risk for every possible favorable assignment below.

## Weakest steps

### 1. From favorable labels to a dense selected family

For each integer $k\ge2$, let $q$ be the least power of three at least
$2k$. Then $q/3<2k$ and $9\le q<6k$. The field construction
does not presume existence at this order. A nonconstant polynomial has an
irreducible divisor by minimizing positive divisor degree. Division and
back-substitution give inverses in the quotient, since every nonzero
residue has a representative coprime to the irreducible divisor. The
old field embeds by constants. Adjoining a root this way and removing a
linear factor reduces the residual degree by one. In the resulting splitting
field, $X^q-X$ has no repeated root since its derivative is $-1$. Its $q$
roots form a field, since iterated cubing is additive in characteristic
three, is multiplicative, fixes $0,1$, and takes nonzero inverses to
inverses. This also ensures $2\ne0$ in the field used below.

Put $d=k-1$, $M=2k^2$. Label the $M$ colors independently and uniformly
from $F^d\times F$. On a fixed $k$-set $S$ the label columns define a
uniform linear map $X:F^k\to F^d$, independent of the scalars. I counted
using its rows. Full rank has probability
$\prod_{i=0}^{d-1}(1-q^{i-k})=\prod_{j=2}^k(1-q^{-j})$, since row $i+1$
must avoid the previous $q^i$ combinations. Given full rank the kernel
line is uniform by the bijection on maps from any invertible change of
domain basis. Of $(q^k-1)/(q-1)$ lines, $(q-1)^{k-1}$ have full support,
by scaling the last coordinate to one. For a generator $z$ of such a line,
$\sum c_i z_i^2=0$ is one nontrivial linear equation in the scalars. Exactly
$q^{k-1}-1$ assignments solve it and are nonzero. Scaling the generator
preserves every test. Multiplication and cancellation give

$$

\Pr(S\text{ favorable})
=\frac{(1-1/q)^d}{q}(1-q^{-d})\prod_{j=1}^d(1-q^{-j}).

$$

This also checks the column count. Dependence of the first $d$ columns
would supply a relation zero at the last coordinate. Given that basis,
the last column has unique coefficients $a_i$, all nonzero precisely for
full support. Its scalar must equal $-\sum c_i a_i^2$, so the first $d$
scalars cannot all vanish. The basis count is $\prod_{i=0}^{d-1}(q^d-q^i)$
by avoiding the span at each step. Multiplying by $(q-1)^d$ column choices
and $q^d-1$ scalar choices and dividing by $q^{(d+1)k}$ gives the same law.

For $0\le b_i\le1$, the product loss $1-\prod(1-b_i)$ is the sum of
$b_i$ times the preceding partial products, at most $\sum b_i$. The
three factors other than $1/q$ are bounded below respectively by
$1-d/q\ge1/2$, $1-1/q\ge4/5$ and $1-1/(q-1)\ge3/4$. Their product
is at least $3/10>1/4$.

Fix any favorable labels. For a new column $x_t$, lift $-x_t$ to any
$y\in F^S$ with $Xy=-x_t$. The extended kernel has basis $(z,0),(y,1)$
by surjectivity and their last coordinates. The mixed entry
$B_S(z,y)$ is unchanged on replacing $y$ by $y+\lambda z$, since
$B_S(z,z)=0$. It therefore defines a linear functional of $x_t$. It is
nonzero because some $c_i z_i\ne0$ and every $y$ occurs for some $x_t$.
Exactly $q^{d-1}$ columns kill it. For those columns $B_S(y,y)$ is also
independent of the lift. The sole scalar killing the last diagonal entry
is $c_t=-B_S(y,y)$. Thus precisely $q^{d-1}$ of $q^{d+1}$ labels kill
the form on the plane. This includes $d=1$, where the bad label is just
$(0,0)$. In the proof's basis $y=(-b_1,\ldots,-b_d,0)$ the two tests
indeed become $\sum c_i a_i b_i=0$ and $c_t=-\sum c_i b_i^2$.

The exclusion bound is conditional on the fixed labels, even for sparse
scalar support. The other labels remain uniform. The union bound costs at
most $(2k^2-k)/q^2\le1/2$. Hence each $S$ is selected with probability
at least $1/(8q)>1/(48k)$. Summing indicators over the finite label space
gives some labeling with at least $\binom{M}{k}/(64k)$ selected sets.

### 2. From a nonzero form to a cap on actual pairs

Any $(k+1)$-set $T$ containing a selected set spans, so its kernel is
two-dimensional. Two different selected subsets give different lines,
since a generator extended by zero has precisely one zero coordinate.
Fix one such generator $z$ in the plane and complete it to a basis
$z,w$. All other lines have unique representatives $w+sz$. Their square
value is $B_T(w,w)+2sB_T(z,w)$. This polynomial cannot vanish identically.
Otherwise symmetry, $B_T(z,z)=0$ and invertibility of $2$ give the zero
form, forbidden by selection for this $T$. Even for a degenerate nonzero
form there is at most one additional zero line. Equivalently, taking two
distinct zero lines as basis, a third would have both coefficients nonzero
and would kill the mixed entry. This proves the cap for every labeling.

Fix a family of the guaranteed size and color the primes up to $N$
independently and uniformly in $[M]$. For squarefree $n\in[N]$ with
$k\ge2$ factors the probability of $k$ different colors is
$\prod_{i=0}^{k-1}(1-i/M)$. Its loss is at most
$k(k-1)/(2M)=(k-1)/(4k)<1/2$. Conditional on distinctness, each
set has $k!$ equally likely orderings. Thus the probability of retention
is at least $1/(128k)$.
Taking the expectation of the sum with individual weights $1/n$ gives
a coloring achieving at least $S(E_k)/(128k)$ for the squarefree layer
$E_k$. Common prime factors create dependence but do not alter this sum
of expectations. An empty layer requires no choice.

I tested whether repeated colors could turn two color sets into more than
two pairs. For $N\ge15$, give $2,3$ one color and $5$ another, using any
selected pair of colors for $k=2$. Such a pair exists by the positive
size bound. For $30$ both $15$ and $10$ survive with exactly the same
color set. But $6$ fails distinctness. In general, a fixed collision
requires deleting one of its two primes. This bounds the number of
possible deleted primes by two even with multiple collisions. In the
absence of collisions the deletions are injective into the color subsets
of $T$, so the plane argument applies.

Every representation has $m>0$ and fixes its quotient once $p$ is given.
For a prime $\ell$ with $\ell^2\mid m$, deleting any other prime leaves
an intact square factor. If a prime $\ell>N$ divides $m$, deleting
any other prime leaves a quotient too large. Each case permits at most one
pair, even if several obstructions coexist. This covers uncolored primes and arbitrarily large products.
Otherwise the preceding deletion argument applies to squarefree $m$ with
all prime factors at most $N$, and the quotient cutoff only removes pairs.
The layer $\{1\}$ permits at most one representation and the prime layer
at most two by unique factorization. Counting factors with multiplicity,
$\Omega(pa)=1+\Omega(a)$ even if $p\mid a$. All representations of a
product must therefore use the same layer. The product $1$ has none.
Independent choices of families and colorings across layers preserve
the cap on the finite union.

### 3. Prime bounds, weighted mass and order

Monotonicity of $1/x$ on each unit interval bounds $H_n$ between
$\log(n+1)$ and $1+\log n$. Each $n\in[N]$ occurs by factorization in
the finite Euler product, including the all-zero exponents for $1$.
Indeed $2^N\ge N+1$, so exponents through $N$ suffice. Each geometric
sum is at most $p/(p-1)$. Taking logs and integrating $1/(1+x)\le1$
for $x\ge0$ gives

$$

\log\log(N+1)\le\log H_N\le\sum_{p\le N}1/(p-1)\le2P_N,
\qquad P_N=\sum_{p\le N}1/p .

$$

The pairs with $p\le N$ contribute exactly $S(A)P_N$, with weight
$1/m$ per pair and $1\le m\le N^2$. They are a subset of the pairs
under the cap at each $m$. Thus $S(A)P_N\le rH_{N^2}$, proving the
finite upper bound with its stated factor $2$.

In the reverse prime estimate, for $u=2^j$ each prime $u<p\le2u$
occurs in $(u+1)\cdots(2u)$ and cannot cancel against $u!$. Their
product divides $\binom{2u}{u}\le 2^{2u}$ by unique factorization and
the binomial theorem. If there are $h$ primes, $jh\le2u$ and their
reciprocals sum to at most $h/u\le2/j$. Taking $1\le j\le L$ reaches
$2^{L+1}>N$, so only $2$ needs separate counting. Overshooting $N$
is harmless for this upper bound. Grouping $1,\ldots,L$ into intervals
starting at $2^i$ and ending before $2^{i+1}$ gives at most $2^i$
terms each at most $2^{-i}$. Thus $P_N\le1/2+2H_L\le(5/2)D$.
At $N=2$ one has $L=D=1$, $P_N=1/2$, and the two smallest layers
already have mass $H_2$. All estimates allow this endpoint.

For $W=\sum_k S(E_k)$, splitting each exponent into twice its quotient
by two plus its remainder gives the unique $n=b^2 e$ with $e$
squarefree. Shared primes between $b$ and $e$ cause no duplication.
For each $b$ the allowable $e$ have mass at most $W$, so
$H_N\le W\sum_{b\le\sqrt N}b^{-2}\le2W$ by telescoping
$1/(b(b-1))$ from $b=2$. Each squarefree $n$ contributes $1/n$ for
each of its $k$ prime divisors. Allowing all multiples of each prime
therefore gives

$$

\sum_k kS(E_k)\le\sum_{p\le N}H_{\lfloor N/p\rfloor}/p\le H_NP_N.

$$

There are no layers above $L$ since $2^k\le n$. With $K=16D$ the
mass above $K$ is at most $H_NP_N/K\le5H_N/32$ even if $K>L$.
At least $11H_N/32\ge H_N/4$ remains. Each retained layer contributes
at least its mass divided by $128K$, including layers zero and one kept
whole. Disjointness and the cap proved above yield
$S(A)\ge H_N/(512K)=H_N/(8192D)$. This implies
$\log(N+1)\le8192D\,S(A)$, so the displayed consequence with an added
$4$ follows as well.

The admissible family is nonempty (it contains the empty set) and finite,
and all sums are bounded by $H_N$. A maximum $V_r(N)$ is attained.
The cap-$2$ construction works for every $r\ge2$. The floors give
$L=\log N/\log2+O(1)$ and hence $D=\log\log N/\log2+O(1)$.
Also $\log(N+1)-\log N\le1/N$, so
$\log\log(N+1)\sim\log\log N$. In particular, eventually
$D\le2\log\log N/\log2$ and $1+2\log N\le3\log N$. In the stated units,

$$

\frac{\log2}{16384}
\le \frac{V_r(N)\log\log N}{\log N}
\le 6r .

$$

This is the two-sided order for all sufficiently large $N$.

## Checklist

- **Quantifiers and scope — sound.** No almost-all upgrade. The finite
  arguments work at every integer $N\ge2$ and for every product. Only
  the comparison to $\log N/\log\log N$ is eventual. No exceptional set
  is dropped. The weight outside the cutoff is charged explicitly.
- **Circularity — absent.** Neither the target nor an equivalent result
  enters as a premise. No induction assumes termination. The splitting
  degree decreases and the finite product bound follows by telescoping.
- **Model and convention changes — sound.** No relaxed or averaged
  convergence substitutes for an admissible set. The deletion argument
  proves the cap on pairs, including collisions. Classification by model
  class versus entailment is inapplicable because no axiom or certificate
  system is being classified.
- **Finite and statistical overreach — absent.** No finite verification
  is extrapolated. The examples test vulnerabilities. Finite averaging
  proves existence twice, with the required conditional laws justified.
  There is no heuristic inference from correlated samples.
- **Uniformity — sound.** The field and selection estimates hold for
  arbitrary $k\ge2$, including $d=1$. Constants follow from inequalities
  uniform in $N,k$, with $1/k$ retention explicit and only the upper
  comparison depending on $r$. No infinite interchange is needed.
- **Extremal conclusions — sound.** The attained maximum is bounded above
  and below directly in reciprocal weight and in the claimed normalized
  units. No exact constant is inferred.
- **Consequences and composition — sound.** The family size, simultaneous
  subset cap, weighted retention, admissible union, additive-$4$
  consequence and asymptotic application each follow at the strength used.
  Inventory hypotheses are present. All color and label spaces are finite
  and realizable, $M\ge k+1$, and the layer count is bounded. No unproved
  component is imported.
- **Computation — inapplicable.** No numerical routine, bracket,
  iteration limit, periodic window or test harness supplies evidence.
  Certified failure exits and failing harness inputs therefore do not
  apply.
- **Reproduction — inapplicable.** There is no computational coverage
  claim, rerun instruction, cached gate or batch reproduction leg.
  All independent checks are mathematical and retained here.
- **Source and verdict fidelity — sound within the extraction.** The
  mathematical application matches the supplied Claim and Statement
  (modified). No verifier ruling is quoted in the mathematical subject.
  Any comparison to standing prose lies outside the blind review.
  Verdict words are written in full. External provenance is unassessed.

## Premises

I traced both inequalities and their consequences. The consumed native
claim list is empty, so no standing, pending dependency or batch order
enters the verdict. I did not consult a ledger. The claim extract is
the target. Its definitions are meaningful using finite sets and integer
factorization alone. I used unique factorization, polynomial division over
a field, elementary linear algebra, finite counting and probability, the
binomial theorem and elementary real logarithms and integration. There
is no additional conditional hypothesis.

No external theorem supplies a step. The 1973 paper, p. 124 (4.5), the
external claim of 15 July 2026 beyond the supplied extract, the Star Fleet
Math report and its source archive are **unread**. I rely on none
of the historical or source-file attributions. The
prime estimates and field argument were checked here from elementary
premises. The finite inequalities were assessed as mathematics without
using a formal proof or a third party's verification.

## Verdict and grading

**refutation-failed** for the two finite inequalities, the whole written
argument and its application to the fixed-cap order claim and modified
statement. This verdict covers the frozen mathematics only. It does not
assess attribution, priority, publication, external acceptance, formal
sources or stronger optimization questions. A distinct grader must assess
the report and independence separately.
