---
name: problems/additive_combinatorics/E0788/claims/evidence/verify/whole_claim/report
title: "Problem 788 — adversarial review of the written argument"
desc: |
  Independent review of Wang's theorem on distinct-pair sums, including
  the quantitative exponent for all sufficiently large lengths.
created: 2026-12-22T04:35:17Z
updated: 2026-12-22T04:35:17Z
---

# Problem 788 — adversarial review of the written argument

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6). The subject was frozen
on 2026-12-22 at 04:22:45 UTC. I examined the reading copies on 2026-12-22 from
04:24 to 04:27 UTC.

**Scope.** Both bounds, their absolute constants and range, the exponent and the
application to the distinct-pair question in the following frozen sections.

- `wiki/problems/additive_combinatorics/E0788/_index.md`, Statement, including
  the question.
- `wiki/problems/additive_combinatorics/E0788/claims/2026_07_19_wang.md`, Claim,
  including its consequence sentence.
- Wang, *A Proposed Solution to Erdős Problem 788*, the version of
  `788/paper.pdf` specified in `subject.md`, supplied as `wang.pdf`. I read pp.
  1–15 in full, including Theorem 1.1, the proof, remarks and references. The
  external mathematical inputs are listed below.

**Read set and isolation.** I had a fresh review assignment, with no role in
producing the argument and no previous work using it. My allowed material was
the supplied private directory. I read the frozen extraction `subject.md`, the
review contract `verification.md`, the Wang paper, and pp. 1–2 of `aks.pdf`. I
used the original supplied text throughout and observed no changes to it. I had
no author discussion, private rationale, prior verdicts, sibling findings,
repository inspection, network search or outside mathematical input. I saw no
excluded review material. I relied on the extraction for provenance and did not
independently compare it with a checkout or remote source. The PDF filenames
here identify private reading copies. The mathematical derivations and attacks
are in this report. No computation, formalization or code is part of this
verification.

## Restatement

Take a positive integer $n$ and the sets $I=(n,2n)\cap\mathbb N$ and
$J=(2n,4n)\cap\mathbb N$. For each $B\subseteq J$ one may choose a different
$C\subseteq I$. Every pair of **distinct** elements of $C$ must have sum outside
$B$. Let $f(n)$ be the largest threshold on $|B|+|C|$ that can always be met in
this way. With natural logarithms, there exist absolute $c,K>0$ and an absolute
$n_0$ such that for every integer $n\ge n_0$,

$$
c\sqrt{n\log n}\ \le\ f(n)\ \le
n^{1/2+K(\log\log n/\log n)^{1/3}}.
$$

In particular $\log f(n)/\log n\to1/2$. For every fixed $\epsilon>0$ and each
sufficiently large $n$ there is one $B$ for which all admissible $C$ satisfy
$|B|+|C|\le n^{1/2+\epsilon}$. This gives the exponent attributed to Choi in the
supplied paper. The two estimates leave the finer growth rate open.

## Premises and reading depth

There is no native claim used as a mathematical premise, including in the
consequences. The definition is meaningful independently by the finite
optimization below. There are no local standing rows to consult, pending
dependencies, batch order or conditional antecedents. The argument uses these
external results.

- Alon, Krivelevich and Sudakov, *Coloring graphs with sparse neighborhoods*,
  supplied `aks.pdf` (the `logf4.pdf` edition identified in `subject.md`, Wang
  [6], J. Combin. Theory Ser. B 77 (1999), 73–82). I checked the statement on p.
  1, Theorem 1.1, and the context on p. 2. For a graph of maximum degree $d$
  with at most $d^2/F$ induced edges in each open neighborhood it gives $\chi\le
  K_0 d/\log F$ with absolute $K_0$. I use only $2\le F\le d^2$. The degree and
  endpoint transfer is checked below. The source proof was not verified.
- The supplied [9] premise is the finite-alphabet inequality $D(P\Vert
  Q)\ge2d_{\rm TV}(P,Q)^2$ with natural logs, $Q$ positive and $d_{\rm
  TV}=\|P-Q\|_1/2$. I checked its statement and application in Wang pp. 6–7 and
  derive the needed case directly below. I also derive the full Hamming-ball
  inequality used on p. 7. I did not inspect Cover and Thomas, *Elements of
  Information Theory*, 2nd ed. (2006), or verify an attribution within that
  book.
- The supplied [10] premise is Bertrand's postulate, a prime strictly between
  $m$ and $2m$ for each integer $m>1$. I checked the uses in Wang pp. 8 and 13
  against this supplied statement. I did not inspect the proof or Hardy and
  Wright, *An Introduction to the Theory of Numbers*, 6th ed. (2008).
- References [7] and [8] describe the origins of the method. All needed code,
  design and extraction arguments are supplied. No earlier problem estimate from
  [1]–[5] is used. Wang pp. 1–2, 15 attribute $f(n)\ll_\epsilon
  n^{1/2+\epsilon}$ to Choi's conjecture in the 1971 article [3]. That supports
  the attribution at secondary-source depth. Neither [3] nor the other
  historical sources were supplied for primary verification.

## Formulation and preliminary checks

On the fixed vertex set $I$, each permitted sum $s$ defines a matching. The only
possible partner of $x$ is $s-x$, and equality with $x$ gives no edge. The union
for the empty palette still has vertex set $I$. Thus the best score for a fixed
$B$ is exactly $|B|+\alpha(G_B)$, attained by a largest independent set.
Minimizing over finitely many $B$ gives the maximal universal threshold, an
integer even if real thresholds are allowed. Useless sums only increase the
score, so minimizers omit them.

Write $N=n-1$. Translating $x\mapsto n+1+x$ from $0,\ldots,N-1$ shifts sums by
$2n+2$. For $N\ge2$ the distinct-pair sums run from $1$ through $2N-3$. Up to
$N-1$ use the pair with $0$, and above $N-1$ use the pair with $N-1$. The
shifted endpoints are $2n+3$ and $4n-3$. For $N=0,1$ the inclusive convention
gives $f(n)=N$ directly. For $b$ selected normalized sums the degree is at most
$b$.

I checked the possible strict interpretation of $\subset$ in the question.
Dropping the full $J$ as a candidate never loses a minimizer because it has
useless sums. Requiring proper $C$ can lower the best score only on edgeless
graphs, where the new score is at least $N-1$ for $N\ge1$. For $N\ge4$ the
single normalized sum $N-1$ pairs all vertices except possibly the midpoint,
giving score $1+\lceil N/2\rceil\le N-1$. Thus even this interpretation gives
the same eventual minimum.

For the auxiliary Lemma 3.1 on finite graphs, a minimal induced $k$-chromatic
subgraph of a nonempty graph has minimum degree at least $k-1$, since otherwise
a coloring after deleting one vertex extends. At the two extreme labels the
incident sums lie on opposite sides of their sum, with at most that one common
value. Thus $b\ge2k-3$ (the edgeless case is immediate). A graph with no
vertices needs no colors. The resulting lower expression is $b+\lceil
N/\lfloor(b+3)/2\rfloor\rceil$. For $b\ge1$ the smallest $b$ at a fixed
denominator $q$ is $2q-3$. The preceding matching strictly beats $b=0$ at
$N\ge4$. The arithmetic-geometric mean gives $2q+\lceil N/q\rceil\ge
t=\lceil\sqrt{8N}\rceil$. Completing the square gives
$q(t-2q)=t^2/8-2(q-t/4)^2$.
Rounding $t/4$ to the nearest integer loses $0,1/8$ or $1/2$ according to
$t\bmod 4$, giving precisely $\lfloor t^2/8\rfloor\ge N$. Since $t\ge6$ we can
choose $2\le q\le N$, yielding the reverse inequality for the minimum of the
expression. This proves the stated elementary bound $t-3$ and hence
$2\sqrt{2n}-O(1)$, without claiming that every optimizing expression is
realizable by a graph.

## Weakest steps and independent derivations

### 1. From a global triangle count to a uniform lower bound

I tried to concentrate the triangles on a small set of high-degree vertices and
to reduce the maximum degree drastically when those vertices are removed. For
any triangle the three integer pair sums are distinct. Their sum divided by two
is the sum of all three vertices, so subtracting each pair sum recovers the
opposite vertex uniquely. Incompatible triples, including those of odd total,
can only reduce the count. Thus $T\le\binom b3$. Each triangle contributes once
at each of its vertices to the induced neighborhood edge counts $t_v$. Their
total is at most $b^3/2$. More than $N/2$ vertices exceeding $b^3/N$ is
impossible, and for $b=0$ all counts vanish. Keeping all vertices at or below
this threshold leaves at least $N/2$. Every neighborhood in the induced graph
has only lost edges.

For $2\le b\le N/2$ put $F=\min(b^2,N/b)$. Then $2\le F\le b^2$ and $b^3/N\le
b^2/F$. A disjoint star with $b$ leaves ensures maximum degree exactly $b$ even
if the retained graph is edgeless. Every new neighborhood spans zero edges and
the coloring restricts to the retained graph. This validates the upper-degree
convention. For a real degree bound $d$ one may first round up, costing at most
a constant factor since $F\ge2$ implies $d\ge\sqrt2$.

Theorem 1.1 of the coloring paper does not print bounds on $F$ in its statement.
Reading it for arbitrarily large $F$ would be false even for a fixed star, as
the bound would tend to zero. Page 2 discusses admissible values and Proposition
1.2 uses $2\le F\le2d^2$. Wang needs only the smaller range above. Even if a
strict upper endpoint is required, at $F=d^2$ take $F'=d^2/2$ for large $d$.
This relaxes the local constraint and $\log F'\ge(\log F)/2$. Bounded $d$ or
bounded $F$ costs an absolute constant by greedy coloring. As a check
independent of the omitted range, in the only essential middle regime below,
$b^{8/7}\le (N\log N)^{4/7}\le N$ eventually. Thus $b^3/N\le b^{2-1/7}$, exactly
within **Theorem 2.1** of the same source, p. 2, at its fixed $\epsilon=1/28$.
Its stated $O(b/(\epsilon^3\log b))$ coloring bound also suffices there. This
comparison is at statement depth.

The largest color class therefore proves (3.1) with $c_0=1/(2K)$ for the
coloring constant $K$, since an independent subset of the induced graph remains
independent in the original. When $b\ge\sqrt{N\log N}$ the palette suffices.
When $b<N^{1/4}$ greedy coloring gives at least $N/(b+1)\ge N^{3/4}/2$
independent vertices, including for $b=0,1$. In the remaining range $2\le b\le
N/2$ for large $N$, and both entries of the minimum giving $F$ are at least
$\sqrt{N/\log N}$. Hence $\log F\ge(\log N)/3$ eventually. Here
$$
b+\alpha\ \ge\ b+\frac{c_0 N\log N}{3b}\ \ge\ 2\sqrt{c_0N\log N/3}.
$$
All constants are absolute. Taking the minimum and using $N\log N\sim n\log n$
proves the lower bound.

### 2. The code, ordered overlaps and reconstruction

**Distance and lists.** For every prime $p$, integer $m\ge1$ and $0<\eta<1/2$,
the chosen $\tau=p\eta^2/(2(p-1))$ lies between $\eta^2/2$ and $1/4$. Thus
$\Delta=1-1/p-\tau$ lies strictly inside the Hamming-ball range. In Wang's
distribution one symbol has mass $a=1/p+\tau$ and the others share $1-a$
equally. The total variation from uniform is $\tau$, and the divergence equals
$(1-H_p(\Delta))\log p$. Directly, its value is
$$
a\log(ap)+(1-a)\log\left(\frac{1-a}{1-1/p}\right).
$$
As a function of $a$ it has value and derivative zero at $1/p$, and second
derivative $1/[a(1-a)]\ge4$. Hence the required lower bound is $2\tau^2$.

At any $0<v\le1-1/p$ let $z=v/((p-1)(1-v))\in(0,1]$. For integers $j\le vR$ the
multiplier $z^{j-vR}$ is at least one. The binomial theorem bounds the ball size
by $z^{-vR}(1+(p-1)z)^R=p^{RH_p(v)}$, including nonintegral radii. Choose
$R=2^\ell$ the first power strictly above $T=(m+1)\log p/(2\tau^2)>1$. Then
$R\le2T\le8m\log p/\eta^4$. Each fixed nonzero input gives independent uniform
dot products with independent uniform matrix rows. The union bound for any such
input having weight below $\Delta R$ is at most
$$
(p^m-1)e^{-2R\tau^2}<1/p.
$$
This includes nonzero inputs mapping to zero. One matrix works simultaneously,
is injective and has the required pairwise distance by linearity. There is no
independence assumption across different inputs.

Represent a symbol by $\sqrt{p/(p-1)}(e_a-\mathbf1/p)$ and concatenate with
scale $1/\sqrt R$. Agreement $v$ gives inner product $(pv-1)/(p-1)$. For a
nonempty list of size $k$ at agreement $>1/p+\eta$ with any word, each
projection onto its unit vector exceeds $\gamma=p\eta/(p-1)$. Mutual inner
products are at most $p\tau/(p-1)=\gamma^2/2$. Squaring the projection of the
sum yields
$k^2\gamma^2<k+k(k-1)\gamma^2/2$,
so $k<2/\gamma^2-1\le 2/\eta^2$. Empty lists are trivial. The stated
$J=2/\eta^2+1$ works for all received words, including ones chosen after seeing
the matrix.

**Ordered overlaps.** With $R_b$ rows left and $m_b=\lceil R_b/2\rceil$, the
next remainder $\lfloor R_b/2\rfloor$ is at least $m_b-1$ and strictly decreases
until zero. Bertrand applies to the integer
$Q=\max(2,\ell,\lceil\sqrt{m_b}\rceil)$ and gives the least eligible prime
$q<2Q$. The first $\ell$ residues can serve as abscissas. There are $q^2\ge m_b$
distinct coefficient pairs. Two different affine polynomials coincide at at most
one abscissa. If $\ell=1$ two restricted graphs may coincide, still giving
overlap one. The lemma uses an indexed sequence of sets. Pairwise distinctness
would be impossible for general $\ell=1$ with the claimed dimension, but is
unnecessary and $\ell>1$ in the application since $T>2$.

At local index $t$ starting with zero, only the $t$ earlier rows in that block
can contribute positive excess. Each contributes at most one. Thus for global
index $i$,
$$
\sum_{j<i}2^{|S_j\cap S_i|}\le(i-1)+t
\le(i-1)+R_{b+1}\le r-1.
$$
This also covers $i=r$ with no excess and $r=1$. The block cost is
$O(\ell\max(\ell,\sqrt{m_b}))$. The bound $m_b\le r/2^{b-1}$ with blocks
numbered from one gives $\sum_b\sqrt{m_b}=O(\sqrt r)$. Once $m_b<\ell^2$, fewer
than $2\ell^2$ rows remain including that block and halving takes
$O(\log(\ell+1))$ blocks. Disjoint universes therefore use $D=O(\ell\sqrt
r+\ell^2\log(\ell+1))$ bits, with an absolute constant.

**Strong extraction.** Set $\epsilon=1/20$, $h=\epsilon/(r(p-1))$, $\eta=h/2$,
$m=2r$, $d=\lceil D\log_p2\rceil$. Fix any source $X$ of min-entropy at least
$r+s$ in base $p$, independent of the uniform binary seed $Y$. Let $Z$ be the
$r$ evaluations at the indicated restrictions of $Y$. Each fixed-seed map is
linear even if evaluations repeat.

Consecutive hybrids share the law of $(Y,Z_{<i})$ and append the same
independent uniform suffix. Summing half the absolute mass differences over that
suffix and the common prefix gives exactly the expected conditional total
variation of $Z_i$ from uniform. If the endpoint distance exceeded $\epsilon$,
some single $i$ would give expectation $>\epsilon/r$. Positive deviations sum to
variation and occupy at most $p-1$ symbols. A most likely symbol at every
context, with ties and null contexts fixed arbitrarily, thus predicts with
probability $>1/p+h$.

Let $q_x$ be success over the seed at fixed $x$, and let $W$ consist of the
points with $q_x>1/p+h/2$. Independence gives $\mathbb E q_X>1/p+h$. Bounding
$q_x$ by one on $W$ and by the threshold elsewhere forces $\Pr[X\in W]>h/2$.
This uses the actual source probabilities, allowing nonuniform $X$.

For each $x\in W$ some assignment of the outside bits maintains that strict
threshold over the remaining uniform bits on $S_i$. In their fixed order these
range bijectively over the code coordinates. Each earlier output is then a table
indexed by precisely the available overlap bits, with at most $p^{2^{|S_i\cap
S_j|}}$ possible tables. The number of descriptions is at most
$$
2^{D-\ell}\,p^{\sum_{j<i}2^{|S_i\cap S_j|}}\le p^{d+r-1}.
$$
The fixed predictor, outside assignment and tables define a received word on all
$2^\ell$ coordinates. Every $x\in W$ belongs to at least one of the
corresponding lists. Consequently for $s\ge d+\lceil\log_p(4J/h)\rceil+2$,
$$
\Pr[X\in W]\le p^{-r-s}Jp^{d+r-1}
\le h/(4p^3)<h/2.
$$
This proves the joint distance bound in Proposition 4.4.

**Entropy and rank.** Take equality in this choice of $s$. With $u=\log(pr)$ and
$\lambda=\log p$, the length bound gives $2^\ell=O(r\lambda(pr)^4)$, so
$\ell=O(u)$. Since $4J/h=32/h^3+4/h$, $s-d=O(1+u/\lambda)$. Under
$u^2\log(2+u)=o(r\lambda)$ the ratios $u^2/(r\lambda^2)$,
$u^2\log(2+u)/(r\lambda)$ and $u/(r\lambda)$ all vanish, since
$\lambda\ge\log3$. Thus $d,s=o(r)$ and $r+s\le2r$ eventually, with the
quantitative bounds of Theorem 4.1.

Joint variation equals the seed average by direct summation. On the uniform
input a rank $t<r$ map has equal fibers over $p^t$ outputs and distance
$1-p^{t-r}\ge2/3$. At most $3/40$ of seeds are deficient. The retained set is
nonempty, fixed independently of the eventual source, with multiplicities
preserved. For every eligible source the nonnegative average on the retained
indices is at most $(1/20)/(37/40)=2/37<1/3$. The index count is at most $2^D\le
p^d$.

### 3. From the retained maps to the exponent for every length

Each surjective linear map from dimension $2r$ to $r$ has $p^r$ kernel elements.
Their union $S$ has size between $p^r$ and $p^{r+d}$. For an independent set $A$
of the sum graph, any one image $F_y(A)$ meets at most one member of each
nonzero pair $\{v,-v\}$. Otherwise odd characteristic forces distinct preimages,
with sum in that kernel. Two distinct preimages of zero are also forbidden,
while a single point with double in $S$ is allowed. Thus the support has at most
$(p^r+1)/2$ points. Even with arbitrary weights on this support, its complement
witnesses variation at least $(p^r-1)/(2p^r)\ge1/3$. Equality in the last
inequality at $p^r=3$ is sufficient. If $|A|\ge p^{r+s}$, the uniform source on
it qualifies and contradicts the strict average bound. This proves Proposition
5.1. For the two-sided exponent description in the abstract, greedy coloring
also gives $\alpha\ge p^{2r}/(1+|S|)\ge p^{r-d}/2$.

I checked carry propagation using a second count. Write $u_i$ for the
representative in $0,\ldots,p-1$ of each coordinate sum. Before any carries,
$x_i+x'_i=u_i+p k_i$ for some $k_i\in\{0,1\}$. Hence
$$
x+x'=\sum_{i=0}^{2r-1}u_i p^i+\sum_{i=0}^{2r-1}k_i p^{i+1}.
$$
Fixing $u$ leaves at most $2^{2r}$ ordinary sums. This includes the top place
$p^{2r}$ and all chains of carries. In the paper's count the incoming carry is
binary because $2(p-1)+1<2p$, the digit is $(u_i+c_i)\bmod p$ and the last carry
is recorded separately. Both counts permit unattainable bit patterns. Including
equal summands in forming the palette creates no loop in the simple graph.

Use $M=p^{2r}$. The digit map is bijective, and the ordinary palette $B_M$
contains the sum of each group edge. An additional ordinary edge can only
decrease the independence number. On the first $N\le M$ vertices, intersecting
the palette with $[1,2N-3]$ preserves every induced group edge. This
intersection is the trimmed palette $B_N$ even if $N=M$, in which case trimming
still removes $0$. Independence there implies independence on that vertex subset
in the full group graph. Thus
$$
|B_N|\le 2^{2r}p^{r+d},\qquad \alpha(H_{B_N})<p^{r+s}.
$$

For every large $N$ take $L=\log N$, $w=\log L$, $\lambda_0=(L/w)^{1/3}$ and
$P=\lceil e^{\lambda_0}\rceil$. Bertrand at $P>1$ gives an odd prime between $P$
and $2P$, so $\lambda=\log p=\lambda_0+O(1)$ uniformly. With $r=\lceil
L/(2\lambda)\rceil$,
$$
L/2\le r\lambda<L/2+\lambda,\quad
N\le M<Np^2,\quad
r=\Theta(L^{2/3}w^{1/3}).
$$
As $\log r=O(w)=o(\lambda)$, $u=O(\lambda)$ and
$u^2\log(2+u)=O(\lambda^2\log\lambda)=O(L^{2/3}w^{1/3})=o(r\lambda)$. The
extractor applies without any subsequence. In detail,
$$
D=O(\sqrt{L\lambda}+\lambda^2\log\lambda)
=O(L^{2/3}w^{-1/6}+L^{2/3}w^{1/3}).
$$
Now $d\lambda\le D\log2+\lambda$ and $s\lambda=d\lambda+O(u+\lambda)$. This
yields $d,s=O(L^{1/3}w^{2/3})$ and $d/r,s/r=O((w/L)^{1/3})$. The carry cost in
the logarithm is $2r\log2=L(\log2)/\lambda+O(1)$. Even adding this to the worse
of $d\lambda,s\lambda$ and the rounding loss $\lambda$ costs only
$O(L^{2/3}w^{1/3})$. Both bounds in (7.3) therefore hold with one absolute
constant.

Translation preserves the palette size and the independence number. The sum of
these two bounds costs at most another $\log 2$ in the logarithm. Replacing
$N=n-1$ by $n$ in the upper estimate is valid directly by monotonicity of $L/2+K
L^{2/3}(\log L)^{1/3}$ for large $L$ and positive $K$. This proves the claimed
upper estimate and the equivalent expression $\sqrt n\exp(O((\log
n)^{2/3}(\log\log n)^{1/3}))$. Together with the lower estimate it forces the
limit $1/2$ of $\log f(n)/\log n$. The same palette works for all its admissible
sets, and the exponent correction tends to zero. This entails the
fixed-$\epsilon$ assertion and the conjectured bound as reported, with any
finite exceptions absorbed into an $\epsilon$-dependent constant.

I read “Equivalently” in Remark 1.2 as referring to the qualitative upper
exponent and its quantifiers. The fixed-$\epsilon$ assertion alone would not
imply the quantitative rate. For example an exponent correction $1/\log\log n$
vanishes but exceeds every constant multiple of the stated correction
eventually. The written argument derives the rate independently.

## Strongest attempted refutation

I tried to invalidate the reconstruction by making the predictor's dependence on
the full seed transmit uncounted information about each input. The worst rows
are those with a long prefix and positive overlaps. In a block starting with
$2m-1$ remaining rows, the bound allows $m-1$ earlier intersections at its last
local row, exactly as many as the remaining global rows. This is attainable, for
instance with $r=3$ and $m=2$ using the functions $0$ and $x$ on a set of
abscissas containing zero. The second row then needs two entries for its single
earlier table, and the third row needs two constants. Ignoring even the constant
entries of disjoint tables or charging one field symbol per overlapping row
regardless of overlap would invalidate a generic count.

Here every earlier row is charged one symbol even when disjoint, and an
overlapping row costs two symbols because its argument has two possible bit
values. At the indicated boundary the total can reach $r-1$, with no omitted
prefix. In the final row all $r-1$ prefix entries are constants after the
fixing. The outside assignment itself is charged separately. The predictor sees
the whole seed, but that seed is determined by the description and the free
coordinate. A different predictor chosen separately for each $x$ would indeed
defeat the count. The hybrid chooses one index and one predictor for the **law**
before the individual inputs are considered. Arbitrarily dependent tables only
reduce the number of possible descriptions. The all-words list bound and
pointwise entropy bound then contradict the necessary success mass. This attack
failed.

## Checklist verdicts

- **Quantifiers and scope — holds.** Every sufficiently large integer is
  covered. The lower bound is universal in $B$. The upper bound uses one $B$ per
  $n$, uniformly in $C$. No almost-all upgrade occurs.
- **Exceptional sets — accounted for.** Deleting vertices retains at least half,
  discarding seeds retains at least $37/40$, and trimming sums loses no required
  edge. Small sizes, degree thresholds and endpoint cases are treated above.
- **Circularity — absent.** No conjectured estimate enters the construction. The
  uniform full source is eligible before rank filtering. No equivalent target is
  assumed.
- **Induction and termination — holds.** The integer remainder in the block
  construction strictly decreases while positive. No induction assumes
  completion.
- **Probabilistic or averaging overreach — absent.** A finite union bound gives
  one code. Hybrid differences, conditional averages and probability masses are
  exact. Correlated inputs and tables are never counted as independent trials.
- **Finite verification overreach — absent.** The estimates are analytic for the
  full parameter families. No sample establishes a universal bound.
- **Model and convention changes — holds.** There is no appeal to convergence of
  a relaxed system. Strong average extraction contradicts a violation for every
  retained seed. The simple group graph transfers by edge inclusion, then the
  integer graph transfers by translation. The proper-subset ambiguity has no
  eventual effect.
- **Model-class transport — inapplicable to axiom extensions.** No such
  extension is classified. The required mathematical entailments between the
  graph and distribution statements were checked directly.
- **Uniformity over an infinite family — holds.** Absolute constants survive the
  growing alphabet, the block tail, all ceiling operations and the carry factor.
  Only the qualitative fixed-$\epsilon$ threshold needs to depend on $\epsilon$.
  All probabilistic sums before asymptotic estimates are finite.
- **Extremal conclusions — holds.** The finite maximum and minimum exist in
  original score units. The optimized elementary expression is a lower bound. No
  exact asymptotic constant or sharper order follows.
- **Consequence sentences — holds at stated scope.** The log limit,
  fixed-$\epsilon$ claim, affirmative answer, abstract's group exponents and
  final subpolynomial gap follow separately. The historical attribution is
  secondary as recorded above.
- **Carried hypotheses — holds.** Nonempty retained index set, odd
  characteristic, valid entropy threshold, prime sizes and table domains are all
  available where used. No additional realizability assumption on a family of
  tables is needed.
- **Composition — holds.** Both chains meet at the same finite minimum. The
  literature applications use precisely the supplied restricted coloring result,
  entropy inequality and prime existence. No unsupported mathematical clause is
  needed.
- **Computation and certified brackets — inapplicable.** No numerical enclosure,
  capped search or period-sensitive estimate occurs.
- **Reproduction and reproducibility notes — inapplicable.** No computational
  rerun, numerical coverage claim or output file supports the proof.
- **Failing inputs for harnesses — inapplicable.** There is no test harness.
- **Cached gates — inapplicable.** No cached result or computational gate enters
  the verdict.
- **Source and verdict fidelity — holds within the reading limits.** The
  mathematical statement matches Theorem 1.1. The coloring source's implicit
  range is treated explicitly above. Verifier quotations are inapplicable to the
  frozen text, which contains no ruling to compare.
- **Verdict wording — satisfied.** The verdict below is written in full.

## Verdict and grading

**refutation-failed** for the entire mathematical claim and the submitted
written proof, including the quantitative exponent and its application to
Problem 788. I found no counterexample or unsupported essential deduction.
Reliance on external theorems is limited to the stated interfaces. This
assessment does not certify the primary historical attribution, a formalization,
or any later revision. A distinct grader must assess the report and
independence.
