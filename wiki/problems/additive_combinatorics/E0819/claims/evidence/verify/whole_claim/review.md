---
name: problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/review
title: "Independent review of the written proof for Problems 819 and 840"
desc: |
  Review of 22 December 2026. The verdict is refutation-failed for the
  construction and each answer to Problems 819 and 840.
created: 2026-12-22T04:51:02Z
updated: 2026-12-22T04:51:02Z
---

# Independent review of the written proof for Problems 819 and 840

***

## Subject and independence

**Role.** Independent adversarial mathematical reviewer, GPT-6. I had a fresh
assignment to find a counterexample, an unsupported inference or a failure of
the audit criteria. I had no part in creating the argument, no earlier work
using it, no access to the author's working context and no role in grading
this review.

**Subject.** Frozen 2026-12-22 at 04:35:35 UTC. Examination as of 2026-12-22
at 04:42:03 UTC. I reviewed the following sections in the supplied extraction.

| Repository path | Scope |
| --- | --- |
| `wiki/problems/additive_combinatorics/E0819/_index.md`, lines 24–26 | Statement, integer interval and exact size |
| `wiki/problems/additive_combinatorics/E0819/claims/2026_12_11_davis.md`, lines 31–35 | Claim, leading term through all lengths with doubles and the inclusive cutoff |
| `wiki/problems/additive_bases/E0840/_index.md`, lines 25–32 | Statement, quasi-Sidon sumset condition |
| `wiki/problems/additive_bases/E0840/claims/2026_12_11_davis.md`, lines 35–41 | Claim, family upper limit and matching limit through all lengths for the probability-density constant |

The joint proof is Cinna Davis, *Sharp asymptotics for the Erdős–Freud sumset
problems*, 11 December 2026,
[frozen external version](https://github.com/1337isnot1337/solved-conjectures/tree/a86ffb2afdd3490c3ea73829e9b96f75854173a8/research/erdos-819-quasi-sidon/sharp).
The paths relative to that repository are
`research/erdos-819-quasi-sidon/sharp/README.md` (heading and mathematical
text, editorial paragraph at line 3 excluded),
`research/erdos-819-quasi-sidon/sharp/sparse.md`,
`research/erdos-819-quasi-sidon/sharp/packing.md` and
`research/erdos-819-quasi-sidon/sharp/lifting.md`. Reading depth for the Davis
text is **proof verified** in the scope of the full finite-vector assertion
and both applications below. The other literature input is identified below.

**Read set and separation.** The permitted material and what I read coincide.
They comprise `subject.md` with the above extracts, `verification.md`, all
four proof files in the supplied form, and `jy.pdf` (the supplied pages 1–3).
I used these frozen texts unchanged. I did not consult the live repository,
links, earlier digit construction, private research material, other
assessments, standing text or outside sources. No excluded communications or
search results reached this review. Identification of the copies with their
indicated versions rests on the supplied freeze. This is a written
examination. All independent mathematical checks are here. No computational
result, program, rerun, build or formal proof is involved.

## Premises and order of review

The statements, proofs and consequences use no native L-claim rows. There is
no live or pending local dependency to reconcile for either problem. The
earlier digit construction is cited for history only. I checked the following
order.

1. Check the needed prime supply and elementary inputs. Derive the labelled
   cyclic sets.
2. Check the finite lifting lemma on its own hypotheses. Check that the
   placement and deletion argument using the cyclic sets supplies every one of
   those hypotheses. Combine them and prove the size and coverage statements
   for each fixed vector.
3. Apply only the one-cell instance to 819. Separately use the general
   instance and approximation of the continuous infimum for the lower bound in
   840. The upper bound in 840 needs neither the construction nor 819. Neither
   answer presupposes the other.

**External estimate, claims checked.** Johnston and Yang, *Some explicit
estimates for the error term in the prime number theorem*,
[arXiv:2204.01980v2](https://arxiv.org/pdf/2204.01980v2), page 2, Corollary
1.3, (1.6), gives for every real $x\ge2$

$$
 |\pi(x)-\operatorname{li}(x)|\le
 9.59x(\log x)^{0.515}\exp(-0.8274\sqrt{\log x}).
$$

I checked the printed formula, including the radical, its range and its use.
Its proof in Section 4 is outside the supplied pages. The ratio of this error
to $x/\log x$ tends to zero since the exponential dominates every power of
$\sqrt{\log x}$. The derivative ratio for $\operatorname{li}(x)$ and
$x/\log x$ tends to 1. Subtraction at $2H,H$ gives $(1+o(1))H/\log H$ primes,
up to at most two endpoint changes. Only a constant times this many are
needed. The different expression printed in (1.9) with $\pi(x)-x$ would be
inconsistent with this asymptotic and is unused.

**Independent check of the needed lower bound.** I also tested whether prime
supply could fail without the quoted error estimate. Write
$\theta(m)=\sum_{p\le m}\log p$. The primes in $(\lceil m/2\rceil,m]$ divide
the central binomial coefficient of order $m$, giving
$\theta(m)\le\theta(\lceil m/2\rceil)+m\log 2$.
Iteration to 1 gives $\theta(m)\le(2m+O(\log m))\log 2$. In $\binom{2H}{H}$
each prime power contributes at most one copy of its prime to the factorial
valuation sum, by subtracting the floors. Primes up to $\sqrt{2H}$ thus
contribute at most $\sqrt{2H}\log(2H)$ to the logarithm. Larger primes occur
at most once, and those in $(2H/3,H]$ contribute zero for large $H$. The
largest of the $2H+1$ binomial coefficients is at least $4^H/(2H+1)$. It
follows that

$$
 (\pi(2H)-\pi(H))\log(2H)
 \ge 2H\log 2-\log(2H+1)-\sqrt{2H}\log(2H)-\theta(\lfloor 2H/3\rfloor).
$$

The right side is at least $(2/3)H\log 2-O(\sqrt H\log H)$. This suffices
independently for the construction. It does not verify the full explicit
estimate.

**Standard inputs.** I use cyclicity of the multiplicative group of a finite
field, the Chinese remainder theorem for pairwise coprime moduli and the
lattice index formula for square nonsingular integer matrices. The last is
also avoidable by the direct kernel check below. For 840 I use compactness of
probability measures on a compact interval for weak subsequences, convergence
of product measures on the compact square and regularity of finite Borel
measures. These are the standard facts allowed in the subject. The other
operations use elementary counting, finite probability, linear algebra,
integration of nonnegative functions and approximation of continuous
functions. No external extremal or inverse theorem is assumed.

## Shared realization

**Restatement.** Fix an integer $L\ge1$ and real weights $w_i\ge0$ for
$0\le i<L$ of total mass one. Extend them by zero on the other integers. Set
$\lambda=\max_k\sum_i w_iw_{k-i}$, so $1/(2L-1)\le\lambda\le1$ by total mass
and support. There are sets $A_N\subseteq\{1,\ldots,N\}$ for all sufficiently
large integers $N$ with

$$
 \frac{|A_N|}{\sqrt N}\longrightarrow\sqrt{\frac{2}{L\lambda}},
 \qquad \frac{2|A_N+A_N|}{|A_N|^2}\longrightarrow1.
$$

This asserts a coefficient for every fixed vector. It does not require a
prescribed point count in each cell or any uniform threshold over vectors.

### Weak step 1. Resolving all three types of digit blocks

For each fixed integer $t\ge4$ take $u$ tending to infinity through integers,
$k=2(t-2)$ and $D=ku\binom t2$. The average prime count per piece of length
$u^5$ in $[u^8,2u^8)$ is at least a positive constant times $u^5/\log u$,
larger than $D$ eventually. Choose $D$ distinct primes in one such piece. No
selected prime can divide any $r_j=p_j-1$, as the latter is positive, even and
less than twice that odd prime. Thus $R=\prod_j r_j$ together with the primes
gives independent residue coordinates for $Q=R\prod_j p_j$. The mixed-radix
coordinate is bijective from digit tuples to $[0,R)$, so each label has $n=R$
elements. In particular

$$
 n^2/Q=\prod_j(1-1/p_j)\in[1-O_t(u^{-7}),1],
 \qquad \log Q=O_t(u\log u).
$$

The upper inequality matters for the multiplicity cutoff. Adjoining zero to
the coefficient list preserves divisibility of each endpoint by its difference
from the other. Translating by a positive common multiple of the differences
preserves it again and leaves all entries positive. This finite iteration
supplies the coefficients for any fixed $t$. Each unordered label pair has $u$
private blocks, each of length $k$. Its two special maps at position $j$ are
$g_j^{x_j}$ and $-g_j^{r_j-1-y_j}$ for a primitive root $g_j$. Each remaining
label uses the preceding digit of that same block, cyclically, multiplied by
its coefficient except at its assigned pair of consecutive zeros. The $2(t-2)$
positions accommodate all these pairs disjointly, so distinct ordinary labels
never both have a zero at a given position.

I compared two retained pairs with the same observed sum. At the start the
mixed-radix carry is zero. Each block has to determine the digits and its
outgoing carry from its incoming carry. No carry wraps from the last digit
back to the first.

* With two special labels the known carry yields $s=x_j+y_j\bmod r_j$. The
  prime observation is $g_j^{x_j}(1-g_j^{r_j-1-s})$. The factor vanishes only
  for $s=r_j-1$, a fraction $1/r_j$ of digit pairs. Otherwise the primitive
  root determines $x_j$ and subtraction modulo $r_j$ determines $y_j$, hence
  the carry.
* With one special label, call its digit $x$. Both possible special maps are
  injective. The ordinary zero rows expose $x_a,x_{a+1}$. I tried an incoming
  carry of 1 and the top ordinary digit at $a$. This makes $z_a=x_a$ despite a
  carry out, but precisely this digit $y_a=r_a-1$ is excluded. On retained
  inputs $0\le y_a+e_a<r_a$, so $z_a<x_a$ detects the outgoing carry exactly.
  This recovers $y_{a+1}$, then the tail of the block using the preceding
  ordinary digit each time. If a prefix remains, it starts with the known last
  ordinary digit and the original incoming carry. It ends by determining $e_a$
  and then $y_a$. This gives a finite order even if the two zeros are the
  first or the last two positions.
* With two ordinary labels, the successor prime observation uses the current
  digits even at the last position. Write $r$ for the current radix, $p$ for
  that prime, $A,B$ for the distinct coefficients and $c=B/(A-B)\in\mathbb Z$.
  For large $u$, $p$ cannot divide $A-B$. Differences $v,w$ of the two
  solutions obey $v+w=hr$, $h\in\{-1,0,1\}$ and $v\equiv-ch(r-p)\pmod p$. Put
  $E=(K+2)(1+|p-r|)$ for fixed $K>|c|$ over all coefficients. Both differences
  have size at most $r-2E$ after the endpoint exclusions. Every representative
  except $-ch(r-p)$ has size at least $p-K|p-r|>r-2E$, even if $p<r$. Thus
  $|v|<E$. A nonzero $h$ would give $|w|>r-E$. Therefore both differences
  vanish, and so the carry is determined. Each margin costs $O_t(u^{-3})$ in
  fraction because $|p-r|\le u^5+1$.

There are $O_t(u)$ positions. The union of the exclusions costs $O_t(u^{-2})$
in fraction, with no independence needed. Each excluded pair can spoil at most
one retained pair because the latter already have distinct sums. Losing those
additionally leaves uniqueness against the entire product of the two labels,
at cost $o(Q)$ pairs.

For a private position of labels $i<l$, swapping $x_j$ and $r_j-1-y_j$ leaves
both $x_j-y_j$ and the sum of the two corresponding powers unchanged. The
former contributes linearly to the mixed-radix difference even if subtraction
would borrow. The latter is the prime-coordinate difference. Both labels are
special throughout this block and predecessor references elsewhere stay within
their own blocks. Hence each private position costs at most $r_j(r_j+1)/2$
choices in a description of the difference. Keeping ordered pairs elsewhere
gives at most $Q(3/4)^{ku}$ differences. Reversing labels only negates them.
For a repeated label there is an ordinary block with a zero prime coordinate,
giving at most $Q/u^8$ differences. If $Q$ has $m$ distinct prime factors,
their increasing order gives
$Q/\varphi(Q)\le\prod_{j=1}^m(1+1/j)=m+1\le1+\log_2Q$. Both bounds are
$o(\varphi(Q))$ uniformly over the fixed labels.

**Strongest attack on realization.** The sum and difference multiplicities of
two labels have equal sums of squares by exchanging the two second entries in
an equality of sums. Sparse differences therefore force the average sum
multiplicity seen by an input pair to be at least $n^2/|A_i-A_l|$, which
diverges. This would contradict even a uniform constant bound on multiplicity.
The claim has no such bound. In each private position with $x_j+y_j=r_j-1$ one
can freely vary $x_j$ and adjust $y_j$ with no change to the integer digit sum
or the zero prime sum. These choices multiply across positions. On a uniform
pair the resulting lower bound on average multiplicity is
$\prod_{\rm private}(2-1/r_j)$, although the union of those positions' bad
events has probability at most $\sum_{\rm private}1/r_j=o(1)$. Large second
moments are thus compatible with the exact deletion estimate. Only edges
remaining after deletion need uniqueness.

### Weak step 2. Multiplicity, witnesses and simultaneous deletions

For a fixed integer $B\ge2$, use vertices $(i,x)$ with $x\in A_i$. Mark them
by $h_{i,x}=d_i Q+[Ux+b_i]_Q$ with the representative in $[0,Q)$, one common
uniform unit $U$, a uniform residue $b_i$ and a cell $d_i$ of law $w$ for each
label, all choices independent. Marks lie in $[0,LQ)$, and vertices remain
distinct even when their marks coincide. All original edges are fixed before
drawing any random variable. Only unique cross-label sums are joined. There
are $\binom t2 n^2-o_t(Q)$ such edges. Dilation by the same unit and
translation by the two label shifts preserve injectivity within a label pair
modulo $Q$, so one exact integer sum receives at most one edge from it.

Fix the unit $U$. Each input edge has independent uniform low representatives
and independent cell indices of law $w$. At $s=kQ+r$, $0\le r<Q$, the two
possible low sums $r$ and $Q+r$ have $r+1$ and $Q-1-r$ representations. In
particular the second has none at $r=Q-1$. The mean contribution is

$$
 \frac{(r+1)(w*w)_k+(Q-1-r)(w*w)_{k-1}}{Q^2}
 \le\lambda/Q.
$$

This uses the sum of the two weights, exactly $Q$. It covers edge cells and
vectors with zero entries. Summing gives conditional mean at most
$g=\lceil\binom t2\lambda\rceil$ because $n^2\le Q$. For that exact sum the
count $Z_s$ is a sum of indicators indexed by label pairs. Disjoint pairs are
independent conditional on $U$. Each pair overlaps at most $2t$ pairs
including itself and each covariance is at most 1 in absolute value. Thus the
variance is $O(t^3)$ with an absolute constant. The conditional expectation of
$(Z_s-g)_+$ is at most the mean absolute deviation, hence $O(t^{3/2})$.
Summing this quantity over at most $2LQ-1$ sums costs $O(LQt^{3/2})$. No
independence across different sums was used.

The potentially larger loss is from witnesses sharing a bucket at opposite
ends of a fixed edge $vz$ with labels $i,j$ and entries $x,y$. If $vz'$ and
$zv'$ have sums differing by $\delta$ with $|\delta|<B$, the signed difference
of these sums modulo $Q$ forces

$$
 U(x-y)+b_i-b_j-b_{i'}+b_{j'}-\delta\in U(A_{i'}-A_{j'}),
$$

where $v',z'$ have labels $i',j'$. I tried allowing all witnesses adaptively
after the placement. For fixed labels and $\delta$ the right side already
includes every such choice. One must not multiply the probability by the
number of input pairs again.

* Different ordered label pairs leave a nonzero shift coefficient in
  $\{1,-1,2,-2\}$ because $i\ne j$. Exposing all other shifts and $U$ leaves
  at most two preimages per allowed residue. This costs at most
  $2|A_{i'}-A_{j'}|/Q$, including $i'=j'$.
* For the same labels and nonzero $\delta$, each possible value of
  $U^{-1}\delta$ has at most $\gcd(|\delta|,Q)\le|\delta|$ preimages among
  units. The probability is at most $B|A_i-A_j|/\varphi(Q)$, even for a highly
  composite modulus.
* For the same labels and zero difference, $x+y'=x'+y\bmod Q$. The two witness
  edges themselves are unique in this product. This forces $x=x'$ and $y=y'$.

There are at most $t^2(2B-1)$ label and shift options, fixed before $Q$ grows.
The expected number of edges with a nontrivial witness is $o_{t,B}(Q)$. Delete
all such edges. One witness may be the tested edge itself, so distinct
surviving edges through one vertex cannot have sums at distance less than $B$.
This ensures a matching in each bucket. A second common incident bucket for a
surviving edge would also supply a forbidden witness. These properties survive
further deletion.

For an independent uniform bucket origin each edge has probability $1/B$ of
being last. Deleting last positions, witnesses and excess multiplicity
together costs at most the sum of the three losses computed before deletion.
Some outcome has loss at most that expectation. For it,

$$
 \frac{2|E|}{(tn)^2}\ge
 (1-1/B)(1-1/t)-O\!\left(\frac{LQ}{n^2\sqrt t}\right)-o_{t,B}(1).
$$

Since $Q/n^2\to1$ for each fixed $t$, the right side can approach one with
$L,w$ fixed, $t,B$ chosen large and then $Q$ sufficiently large. This proves
existence of a single finite graph with all the required properties at each
tolerance.

### Weak step 3. Simultaneous maps, integral kernel and carry recovery

Fix a finite simple graph on integer marks in $[0,M)$. Each exact mark sum has
at most $g$ edges. The width-$B$ buckets partition the integers at a common
origin, contain a matching each and have no edge sum at a last position. For
each edge, its bucket is the only one incident to both endpoints. Here $g,B$
are positive integers. The preceding construction gives these hypotheses with
$M=LQ$. In the general lemma $B=1$ would force no edges. Fix an orientation
and slots injective at each exact sum. Matching makes the two incident rows
well-defined at a vertex even if it changes orientation in a different bucket.
Pad the occupied buckets to a total $b\ge2|V|+2$. In the concatenation of the
endpoint matrices for an edge delete its own slot row. This removes zero on
both sides. Replacing the global row by the sum of the retained rows gives
$T_v+T_w$ and the position row reads $T_v$ for left endpoint $v$. They isolate
the two $T$ columns.

There are $2b-2$ remaining rows on the $Z$ columns. No other bucket is
incident to both ends. Each row thus has at least one side free on those
columns. At most $2(|V|-1)$ rows are forced to each particular side, within
its $b-1$ columns. Give each forced row a distinct available column there and
each remaining row one of the leftover columns. The resulting permutation
submatrix witnesses a nonzero determinant polynomial for this one edge. The
polynomials use shared variables, but their product is nonzero in the integral
polynomial ring. A nonzero coefficient in the last variable can be kept
nonzero by induction on the number of variables, then only finitely many
last-variable values are roots. Hence a single integer assignment works for
every edge. This avoids assuming simultaneous compatibility of the individual
permutations.

Fix those matrices. Here $d=2b+1$, $D$ is a multiple of $d!$ and of every
$|\det W|$, $p\equiv1\bmod D$, $m_j=p+jD$ and $P=\prod_{j=0}^{d-1}m_j$. A
prime dividing two moduli divides $(j-k)D$ and hence $D$ since $0<|j-k|<d$.
All moduli are 1 modulo $D$, a contradiction. Each retained square matrix $W$
is invertible modulo each modulus. Solving separately for the desired row
modulo its modulus and combining the vector solutions coordinatewise proves
surjectivity. In particular the kernel has index $\det\Lambda$ for the
retained diagonal $\Lambda$.

I attacked the asserted kernel by allowing an arbitrary vector of independent
row quotients, since $W$ need not be unimodular. Suppose $Wu=\Lambda z$ for
integral $u,z$. Then $z-Wu\in D\mathbb Z^{2b}\subseteq W\mathbb Z^{2b}$ by the
adjugate identity. Thus $z=Wy$ for an **integer** vector $y$. Conversely every

$$
 u=W^{-1}\Lambda Wy=(pI+J)y,\qquad
 J=W^{-1}\operatorname{diag}(jD)W
$$

with retained row indices and integral $y$ is integral by that same
divisibility and belongs to the kernel. This independently gives the stated
lattice, whose determinant also equals $\det\Lambda$. Take $H$ to bound all
absolute row sums of $J$. A nonzero such $u$ has sup norm at least
$(p-H)\|y\|_\infty\ge p-H$ for large $p$. If there are no edges the kernel
obligations are vacuous. All constants here depend on the fixed finite data.

Let $q=\lfloor\sqrt{p/g}\rfloor$. Each scalar $r_v$ lies in $[0,q)$ and the
incident slot offset is $r_v$ on the left or $\ell q^2+qr_v$ on the right. All
are bounded by $p$ since $gq^2\le p$. The global offset cancels their sum.
With $X_v$ integral in $[0,p)^b$ the unreduced rows $Y_{v,j}$ are uniformly
$O(p)$ for the fixed graph and sum to $T_v$. In the assigned integer point,

$$
 \left|L_v/P-h_v-T_v/p\right|
 \le\sum_j |Y_{v,j}|\frac{jD}{p(p+jD)}\le K/p .
$$

Reducing the rows first could break this estimate. The written assignment
keeps the signs. Choose the integer margin $C_0>2K+H+2$ (the lifting file's
$C$). Then $[C_0,p-C_0)^b$ confines each point to its designated interval and
has coordinate span less than $p-H$. Each vertex contributes
$F=q(p-2C_0)^b\sim\sqrt{P/g}$ formal choices since $P\sim p^{2b+1}$.

I tried to make adjacent mark sums sharing a slot produce the same lifted
integer $S$. The integer part of $S/P$ equals the mark sum or its successor.
Both identify the same bucket because the earlier mark sum cannot be a last
position. Reduction modulo $m_j$ followed by division by $P/m_j$ is legitimate
by coprimality and isolates the sum of the two rows modulo $m_j$. In this
bucket the slot value $\ell q^2+r_v+qr_w$ is less than $gq^2\le m_j$. It
determines the slot and both oriented scalars. The position row gives the left
$T_v$ in $[0,p)$ without knowing the edge. Now

$$
 S/P-T_v/p=s_{vw}+T_w/p+\epsilon,\qquad |\epsilon|\le2K/p.
$$

The fractional part after the integer $s_{vw}$ lies strictly between zero and
one. Taking the floor identifies that exact sum, so a reused slot at a
neighboring sum cannot interfere. The exact sum and slot identify an edge,
hence both full offset vectors, including global entries. Subtracting them
gives the linear residues on the retained rows. Two different input vectors
there would have a nonzero kernel difference shorter than $p-H$. Thus the
$|E|F^2$ edge sums are distinct, even across edges. Nonedge sums need no
decoding.

### Counting and passage to all integer lengths

Translating by one places the actual set in $[1,LQP]$ and shifts every sum
equally. Write $m=tnF$, $a=|A|$, $s=|A+A|$. Repeated formal images can only
decrease $a$. The injection of edge choices and the unordered-pair bound give

$$
 \frac{2|E|}{(tn)^2}\le\frac{2s}{m^2}\le
 (a/m)^2+a/m^2\le1+1/m.
$$

Hence $a/m$ and $2s/m^2$ tend to one as the graph error tends to zero and
$m\to\infty$. In particular $2s/a^2\to1$. Directly in the requested
normalization,

$$
 \frac{a}{\sqrt N}=
 \frac a m\frac n{\sqrt Q}\frac t{\sqrt{Lg}}
 \frac{F}{\sqrt{P/g}}\sqrt{\frac{LQP}{N}},
 \qquad
 \frac{g}{t^2}=\frac{\lambda}{2}(1-1/t)+O(t^{-2}).
$$

The middle factor $t/\sqrt{Lg}$ therefore approaches $\sqrt{2/(L\lambda)}$.
For a fixed graph, consecutive products obey the exact identity
$P(p+D)/P(p)=(p+dD)/p$.
Thus for the largest allowed $p$ with $LQP(p)\le N$, the final squared factor
is between $p/(p+dD)$ and 1. This tends to one through **every** large $N$
with that graph fixed.

Given a tolerance first choose $t,B$, then one sufficiently large $Q$ and a
graph, then a length threshold beyond which the lift and rounding errors stay
within tolerance. For tolerances decreasing to zero take strictly increasing
unbounded integer thresholds and use the corresponding data from each
threshold until the next. This supplies both limits, without an estimate
uniform in the graphs. Fixing a graph forever would leave a density loss.
Changing it before its own threshold could leave large gaps. The stated
threshold argument avoids both problems.

**Realization verdict.** **refutation-failed** for every fixed finite
probability vector, with the premises and order above. This covers the written
derivations in `sparse.md`, `lifting.md` and `packing.md` at their stated
strength.

## Problem 819

**Restatement.** For each positive integer $N$ maximize the number of distinct
sums in the closed integer interval $[1,N]$ from a subset of $[1,N]$ of
exactly $k=\lfloor\sqrt N\rfloor$ points. Equal summands are allowed. The
maximum $f(N)$ exists since the class is finite and nonempty. The claim is
$f(N)/N\to1/2$ as $N$ runs through all positive integers.

**Premises.** The only construction needed is the preceding realization with
$L=1,w_0=1$, for which $\lambda=1$ exactly. This uses the cyclic, placement
and lifting steps and prime input checked above. Neither the continuous
constant nor the upper or lower extremal result for 840 is needed. No other
hypothesis or local row is used.

### Weakest steps and strongest attack

1. **Scale and cutoff.** With $M=\lfloor N/2\rfloor$ the all-length result at
   $M$ supplies $a=(\sqrt2+o(1))\sqrt M$ distinct points in $[1,M]$. Thus
   $a/\sqrt N\to1$ and the sumset count divided by $N$ tends to
   $(1/2)\lim a^2/N=1/2$. Every sum lies in $[2,2M]$. The top value is allowed
   when $N$ is even and is at most $N-1$ when $N$ is odd.
2. **Exact size.** The strongest remaining attack is that deleting a small
   number of particularly useful points could destroy a positive fraction of
   the sums, even while the unadjusted family has the right limit. Put
   $r=|a-k|=o(\sqrt N)$. If $a>k$, the number of unordered pairs with
   repetition lost is exactly $r(2a-r+1)/2$, an upper bound on the number of
   distinct sums lost. This is $o(N)$. If $a<k$, then $M\ge k$ for all
   sufficiently large $N$, so one can add $r$ unused points within the half
   interval. Existing sums remain. The argument works whichever sign occurs,
   even if it changes infinitely often.
3. **Sharpness.** Each size-$k$ set supplies at most $k(k+1)/2$ sums before
   the cutoff. Dividing by $N$ gives an upper limit of $1/2$ since
   $k/\sqrt N\to1$. Together with the adjusted sets this determines the
   maximum to the claimed order.

**Verdict for 819.** **refutation-failed** for both bounds and the
exact-cardinality, inclusive-cutoff conclusion through all integer lengths. No
second term follows from this review.

## Problem 840

**Restatement.** For nonnegative Lebesgue densities $\rho$ of mass one
supported on $[0,1]$ and extended by zero, let $C$ be the infimum of the
essential suprema of $\rho*\rho$. For every family of sets
$A_N\subseteq\{1,\ldots,N\}$, $n=|A_N|\to\infty$, with
$|A_N+A_N|/\binom n2\to1$, the upper limit of $n/\sqrt N$ is at most
$\sqrt{2/C}$. Some such family has this ratio converging to $\sqrt{2/C}$
through all sufficiently large integers. Since $n\to\infty$, replacing
$\binom n2$ by $n^2/2$ in the equivalence multiplies the ratio by $1-1/n\to1$.
The sumset itself includes doubles.

**Premises.** The lower bound uses the shared proof for arbitrary fixed
vectors and thus all its inputs. It also needs approximation and the diagonal
argument below. The upper bound uses the standard compactness, product
convergence, regularity and integration facts listed above. Neither bound uses
819. There is no assumed minimizing density, prescribed rate for the
quasi-Sidon error, external value of $C$, conditional theorem or native row.

### Weak step 1. The infimum in precisely the given units

Every convolution square has mass one on $[0,2]$, so its essential peak is at
least $1/2$. The uniform density gives peak 1. In particular $1/2\le C\le1$
and infinite peaks need not be approximated.

Take cells of width $h=1/L$. A pair of their indicators convolves to a
triangle of height $h$ centered at $(i+j+1)h$ with base from $(i+j)h$ to
$(i+j+2)h$. Weighting by $L^2w_iw_j$ gives at knot $(k+1)h$ the value
$L(w*w)_k$. Between knots the sum is linear, and it is zero at 0 and 2.
Continuity makes its maximum the essential supremum as well. Hence
$C\le\inf_{L,w}L\lambda$.

For the other direction take any density with finite convolution peak $D$. Its
own height can be unbounded. Let $\psi_\eta$ be a continuous probability bump
on the real line supported on $[0,\eta]$, $\eta>0$. The convolution
$v=\rho*\psi_\eta$ is continuous by uniform continuity of the bump and has
mass one on $[0,1+\eta]$. Its convolution square is
$(\rho*\rho)*(\psi_\eta*\psi_\eta)$, bounded by $D$ since the averaging kernel
is a probability density. The compressed density $u(x)=(1+\eta)v((1+\eta)x)$
has convolution square $(1+\eta)(v*v)((1+\eta)x)$ by a change of variable.
Only one factor of $1+\eta$ remains.

Using cell masses of $u$ as the vector gives cell averages $u_L$ differing
from $u$ by at most its modulus of continuity at $1/L$. Factoring the
difference of squares bounds its convolution error by
$\|u_L-u\|_\infty\|u_L+u\|_1=2\|u_L-u\|_\infty$.
First let $L$ grow, then $\eta$ decrease and then take the infimum over $D$.
This proves $\inf_{L,w}L\lambda=C$ without uniformly approximating an
unbounded density itself.

### Weak step 2. Attainment as a family

Choose finite vectors indexed by $j$ with $C\le L_j\lambda_j<C+1/j$. For each
vector separately take an integer threshold after which its size ratio differs
from $\sqrt{2/(L_j\lambda_j)}$ by less than $1/j$ and its sumset ratio
$2|A+A|/|A|^2$ differs from one by less than $1/j$. Increase the thresholds
strictly, at least to $j$. At $N$ use the family for the last threshold
reached. Its index tends to infinity. The coefficients converge by positivity
of $C$, sizes tend to infinity, and the errors vanish on all integers. No
compactness of the set of densities, uniformity over $L_j$ or attainment of
$C$ by a density is required.

I checked the ancillary constants too. Rescaling the variable by
$x\mapsto x/2-1/4$ bijects the probability-density classes and doubles the
convolution peak, so $C_1=2C$ and $2/\sqrt{C_1}=\sqrt{2/C}$. The uniform case
gives $\sqrt2$. The density $1/(2\sqrt x)$ on $(0,1]$ integrates to one. At
$0<s\le1$ its convolution is the integral of $1/(4\sqrt{x(s-x)})$ from 0 to
$s$, equal to $\pi/4$ by $x=s\sin^2\theta$. At $1<s<2$ only a subinterval
contributes and outside the support the convolution vanishes. Its peak
therefore gives $\sqrt{8/\pi}$. The same approximation and threshold argument
applies to this fixed peak by choosing the compression and approximation
errors tending to zero. For example, the compressed peaks are at least $\pi/4$
for sufficiently small $\eta$ since the averaged convolution equals $\pi/4$
before compression on $[2\eta,1]$.

### Weak step 3. Upper limit and possible concentration

Write $s=|A_N+A_N|$. Since $s\sim n^2/2$ and $s\le2N-1$, $n/\sqrt N$ is
bounded. A zero upper limit already suffices. For any positive subsequential
limit $c$, take a further subsequence on which the empirical probability
measures $\mu_N$ on $a/N$ tend weakly to $\mu$. Finite sums of products of
continuous one-variable functions approximate continuous tests on the compact
square uniformly, so product measures converge, and testing with $\phi(x+y)$
gives convolution convergence.

Retain a single unordered pair with repetition per sum. At most
$2(\binom{n+1}2-s)=o(n^2)$ ordered pairs are lost. A retained double gives
just one ordered pair. For a fixed continuous nonnegative $\phi$ on $[0,2]$
the discarded contribution after normalization is at most
$o(1)\|\phi\|_\infty$. Consequently

$$
 \int\phi\,d(\mu*\mu)
 \le\lim\frac{2N}{n^2}\left(\frac1N\sum_{j=0}^{2N}\phi(j/N)\right)
 =\frac2{c^2}\int_0^2\phi(x)\,dx .
$$

The two extra grid points at the bottom only enlarge the upper estimate.
Regularity gives domination of measures. Even if $\mu$ is singular,
$(\mu*\psi_\eta)*(\mu*\psi_\eta)$ is obtained by integrating translates of a
continuous probability kernel against $\mu*\mu$. Each value is at most
$2/c^2$. Compression thus gives $C\le(1+\eta)2/c^2$. Sending $\eta$ to zero
proves the bound for every positive cluster point and in particular the upper
limit.

**Strongest attack on 840.** I tried concentrating all repeated
representations on a vanishing set of sums, so a test with shrinking width
could amplify a negligible pair loss. As a separate check, fix $\eta$ and
choose a triangular probability bump. With $K_\eta=\psi_\eta*\psi_\eta$, a
bounded Lipschitz probability density, the smoothed empirical convolution at
any real $y$ is at most

$$
 \frac2{n^2}\sum_{j=0}^{2N}K_\eta(y-j/N)
 +\frac{2(\binom{n+1}2-s)}{n^2}\|K_\eta\|_\infty.
$$

The sum is at most $N+O_\eta(1)$ uniformly in $y$, by the
translation-independent Lipschitz error of a grid sum on $[0,2]$ and total
mass one. Along the chosen subsequence this gives a peak at most
$2/c^2+o_\eta(1)$ before compression. Here the error tends to zero for each
fixed $\eta$. The attack would require shrinking $\eta$ before controlling
this error. Both this independent argument and the written limiting argument
keep the test scale fixed until the large-length limit is taken.

**Verdict for 840.** **refutation-failed** for the universal upper limit and
its attainment as a limit by one family. The little-oh condition on an
isolated finite set would not specify an extremal function at each fixed
length. The family convention in the frozen claim is essential. There is no
numerical determination of $C$ here.

## Checklist verdicts

Each column includes the corresponding use of realization. “Clear” means that
the stated failure did not occur under the checks above. “N/A” identifies a
test without a subject here.

### Problem-specific audit

| Item | 819 | 840 |
| --- | --- | --- |
| Quantifiers and scope | Clear. All large integers, both parities, exact floor, inclusive upper end, doubles. | Clear. Every growing quasi-Sidon family satisfies a limsup bound. One family converges through all lengths. |
| Circularity | Clear. One-cell construction precedes the cutoff count. | Clear. Approximation starts from the definition of the infimum. The upper argument uses only the assumed family property. |
| Model and convention changes | Clear. Integer marks, formal choices, actual sets and the half interval are linked by the counting inequalities. | Clear. Cell triangles, smoothing and compression supply both transfers. The two asymptotic pair normalizations agree. |
| Finite and statistical overreach | Clear. The graph exists by a bound on expected loss with overlap counted. | Clear. The same conditional bound works for each law. No sampled frequencies or finite list of profiles is extrapolated. |
| Uniformity | Clear. A graph is fixed before lifting and varying the length. The adjustment costs at most the changed pairs. | Clear. Dependence on vector and graph is absorbed by thresholds. Test functions and smoothing widths are fixed for the length limit. |
| Extremal conclusions | Clear. A nonempty finite maximum is bounded above and below after division by $N$. | Clear. The positive finite infimum equals the discrete infimum. Both size bounds are in units of $\sqrt N$. Only family attainment is asserted. |
| Consequences and composition | Clear. The one-cell factor, available lengths, exact size and cutoff all survive composition. | Clear. Every finite-vector coefficient, passage to $C$, ancillary examples and upper-limit conclusion were checked separately. |
| Computation | N/A. No numerical certificate, enumeration or executable test. | N/A. The infimum is analytical and no computation of its value is used. |
| Reproduction | N/A. No computational claim or rerun instructions. Independent derivations are given above. | N/A. No computational claim or rerun instructions. A direct finite smoothing check is given above. |
| Source and verdict fidelity | Clear for the frozen text and prime estimate. No earlier verdict was supplied. | Clear for the frozen text, stated normalization and prime estimate. No earlier verdict was supplied. |

### Canonical failure modes

| Mode | 819 | 840 |
| --- | --- | --- |
| Almost all upgraded to all | Clear. Only retained edges need exact recovery. The product ratios give every large length. | Clear. Exceptional inputs are counted. The upper argument addresses every positive cluster point. |
| Induction presupposing termination | Clear. The block traversal is finite and polynomial specialization decreases the variable count. | Clear. The same finite steps apply. Each new threshold is available from a fixed-vector theorem. |
| Averaging as a heuristic | Clear. The prime pigeonhole and finite loss expectations are inequalities. | Clear. Conditioning on the common unit removes dependence between disjoint label pairs. Covariances for overlaps are bounded. |
| Circular equivalent statement | Clear. No near-optimal cutoff example is assumed. | Clear. Neither existence of an extremizing family nor its coefficient is assumed in deriving the infimum identity. |
| Dropped exceptional sets | Clear. Discarded inputs, their retained collisions, graph deletions and changed endpoints all have explicit costs. | Clear. The same input losses apply and the ordered-pair discard is $o(n^2)$ against each bounded test. |
| Finite verification overreach | Clear. Variable parameters give an unbounded construction. | Clear. The argument works for every fixed finite vector and arbitrary admissible finite peak. |
| Relaxed or averaged system replacing objects | Clear. Some actual graph realizes the loss bound. Distinct integer sums force the true set size. | Clear. Graphs yield actual sets, and every limiting measure yields admissible smoothed densities. |

### Named patterns

| Pattern | 819 | 840 |
| --- | --- | --- |
| Model-class transport instead of entailment | N/A as an axiom or certificate classification. Direct entailment from the integer lift is checked. | N/A as a classification. Direct inequalities link the measure and density classes. |
| Uniformity from finitely many instances | Clear. Constants for the lift may depend on the chosen graph. | Clear. No common threshold over all vectors or uniform bound over shrinking test scales is inferred. |
| Extremal claims in their own units | Clear. The lower and upper limits for $f(N)/N$ both equal $1/2$. | Clear. $L\lambda$, the essential peak and the normalized size yield exactly $\sqrt{2/C}$. |
| Consequence sentences | Clear. Adding/removing points and allowing the last sum do preserve the asserted leading term. | Clear. The family interpretation, support rescaling and both example coefficients follow as stated. |
| Inventory hypotheses | Clear. All labels, slots, incident rows and unused points needed for adjustment exist in the required quantities. | Clear. The same finite inventories work with rounded $g$ for any fixed law, including zeros. A near-minimizing sequence suffices. |
| Composition inherits unproved premises | Clear. Every required cyclic, graph and lifting property is established before the count. | Clear. The same chain and the independent continuous steps use only the stated inputs. |
| Reproducibility notes | N/A. No asserted executable results. | N/A. No asserted executable results. |
| Verifier quotations | N/A. No such text in the frozen cut. Any standing quotations remain for a separate grader. | N/A. Same exclusion and boundary. |
| Verdict words in full | Clear. **refutation-failed**. | Clear. **refutation-failed**. |
| Certified brackets and cap exhaustion | N/A. No bracket routine or periodic numerical data. | N/A. No enclosure routine or iteration cap. |
| Harness with no failing input | N/A. No computational harness. | N/A. No computational harness. |
| Gates reading caches | N/A. No gate or cached calculation is used. | N/A. No gate or cached calculation is used. |

## Scope of the findings

The mathematical verdict is **refutation-failed** separately for 819 and 840
and for the shared realization. I checked the written proofs supplied for both
problems, including essential deductions and the stated consequences. The
external prime estimate was checked at statement and application depth, with a
separate elementary proof of the weaker supply actually needed. This report
makes no finding about other versions, public status, formalizations or an
earlier review. Contract grading and any acceptance decision belong to a
separate reviewer acting as grader.
