---
name: problems/additive_combinatorics/E0875/claims/evidence/verify/whole_claim/report
title: "Problem 875 — independent review of the written proof"
desc: |
  Review for Problem 875. The proof covers the joint region and both gap
  conventions. It uses the restricted-sum theorem of Szemerédi and Vu.
created: 2026-12-22T04:47:30Z
updated: 2026-12-22T04:47:30Z
---

# Problem 875 — independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context. I
had no role in constructing this argument, preparing its extracts or grading it.
I tried to disprove the full claim and to invalidate its proof separately.
The freeze was 2026-12-22 at 04:35:35 UTC. I examined it on 2026-12-22 at
04:37 UTC and completed the review at 04:41 UTC.

**Subject.** The frozen `subject.md` supplied the following two sections.

- `wiki/problems/additive_combinatorics/E0875/_index.md`, lines 24–45,
  Statement and Formulation.
- `wiki/problems/additive_combinatorics/E0875/claims/2026_11_18_howe_huffman_kohlmeyer_kruer.md`,
  lines 36–43, Claim.

I checked the joint polynomial region and the additional conclusions below for
strictly increasing infinite sequences of positive integers, with subset sums
of distinct terms. The proof is Howe, Huffman, Kohlmeyer and Kruer,
[*Sharp growth and gap exponents for admissible sequences*](https://hexagonmath.org/pdf/2611.00581v1),
Hexagon 2611.00581v1, 17 November 2026, in the supplied `howe.pdf`. I read
the supplied first page (history and footnotes omitted) and pp. 2–8, including
Theorem 1.1, Lemmas 2.1 and 3.1, §§4–7 and the references. I also read
`sv.pdf`, the supplied pp. 12–13, 16, 31–32 of the exact external edition
identified under Premises, and the complete `verification.md` contract.

That is my entire allowed and actual subject read set. I used the unchanged
extraction throughout. The paths and freeze attribution come from the
extraction. I did not inspect a working tree, search outside the supplied
material, follow links, read other reports or standing text, receive advocacy,
or discuss the mathematics with others. No excluded information reached me.
I have no basis here to attest to other editions, website history, a live
checkout or later changes. All independent reasoning is below. There was no
author code. My exact arithmetic check and its rerun command are included in
this report under Weakest steps, part 3.

## Restatement

Let $A=(a_i)_{i\ge1}$ be strictly increasing in the positive integers. Require
that equal sums of finite subsets of $A$ imply equal sizes. This permits
equal sums within one size. Write $\Delta_n=a_{n+1}-a_n$ and
$A(x)=\#\{i:a_i\le x\}$. Put $c_0=(5+\sqrt{17})/2$,
$p_*=2+2\sqrt2$ and $P(c)=8c/(c-2)^2$ on the relevant range $c>2$.

1. For any real $p,c$, **one** such infinite sequence has both
   $a_n=O(n^p)$ and $\Delta_n=O(n^c)$ precisely on
   $c_0\le c\le p_*,\ p\ge P(c)$ or $c\ge p_*,\ p\ge p_*$.
   For every pair in the region one can require both little-oh bounds
   simultaneously and $\Delta_n\le n^c$ at **each** $n\ge1$.
   Big-O and little-oh are asymptotic in $n$. The all-index coefficient
   one applies to gaps. The individual minima are $p_*$ for terms and
   $c_0$ for gaps, including the eventual and all-index readings of the
   gap inequality.
2. The largest real $\alpha$ for which some such $A$ satisfies
   $A(x)\gg x^\alpha$ for all sufficiently large real $x$ is
   $1/p_*=(\sqrt2-1)/2$. In the opposite direction, for any sequence of
   finite real targets there is such an $A$ exceeding them term by term.
3. For every such $A$, infinitely many $j$ satisfy
   $\Delta_j>\frac14\sum_{i\le j-3}a_i$, and $a_{n+1}/a_n$ cannot
   tend to one. Also $a_n/n^2\to\infty$ and $\Delta_n\to\infty$.
4. The minima over such sequences of $\liminf\log a_n/\log n$ and
   $\liminf\log\Delta_n/\log n$ are respectively 2 and 0. Both can be
   realized by the same sequence. These are subsequential optima.
   For example $a_n=2^n$ rules out interpreting them as equalities for
   every sequence.

## Premises and reading limits

There are no native claim rows consumed, pending dependencies, batch
dependencies, or extra conditional assumptions. I derived this from the
proof, including the consequences. The problem and claim paragraphs supply
the target and convention. The related problem, the historical references
and the comparison to Wang–Yang [10, Corollary 5.2] supply no deduction.
I did not check the accuracy or priority of that historical comparison.
The tail proof stands independently below.

**One external theorem, claims checked.** I used Szemerédi and Vu,
[*Long arithmetic progressions in sumsets: Thresholds and Bounds*](https://arxiv.org/pdf/math/0507539v2),
arXiv math/0507539v2, §3.13 pp. 12–13, §4.1 p. 16 and §7,
Theorem 7.1 p. 31. Page 32 discusses its proof strategy. I checked the
definitions, theorem statement and application, relying on it as a
literature theorem. I did not verify its proof or compare the journal text.
For fixed positive integer $d$ the theorem gives $C,b>0$ depending only
on $d$. For positive integers $M_0,\ell$ and $E\subseteq[1,M_0]$ integral,
$\ell\le|E|/2$ and $\ell^d|E|\ge CM_0$ imply that the sums of exactly
$\ell$ **different** members of $E$ contain a proper generalized arithmetic
progression of some rank $1\le r\le d$ of volume at least $b\ell^r|E|$.
Theorem 3.12 alone would allow repeated summands and would be insufficient.

The box has integer coordinates $0\le x_i\le n_i$. Its volume is
$\prod n_i$, whereas injectivity gives $\prod(n_i+1)$ distinct points.
Here all $n_i\ge1$ by positive volume. I use side sizes $L_i=n_i+1$ for
counting and $L_i-1$ for displacements. In particular, a singleton side
is unnecessary in the supplied application. The ancillary reduction of a
singleton side to lower rank works if only the point count is retained.

To specialize, put $q=\lfloor n/16\rfloor$, $h=\lfloor n/2\rfloor$.
The pairs $(h+i,h+2q+1-i)$, $1\le i\le q$, are disjoint. Their positive
differences strictly decrease as $i$ increases. Hence $|E|=q$ and we may
take $M_0=a_n=O(n^p)$. For large $n$, $\ell=\lfloor q/2\rfloor\ge1$
and $\ell^5q\asymp n^6$ dominates $CM_0$ since $p\le5.562$. The box
has $\gg n^{r+1}$ points uniformly among the five ranks. Translate by
the sum of all lower endpoints. Selecting $\ell$ differences switches
exactly those pairs to upper endpoints. Thus every value has a chosen
$q$-term representation, with common available support of size $2q$.
Uniqueness of this representation is unnecessary. Subtraction cancels
overlap and gives coefficients in $\{-1,0,1\}$ of total zero. This
justifies the transfer to a single layer in §4.

## Proof checks outside the three weakest steps

**Conventions and Lemma 2.1.** Zero, if allowed, would join a positive
singleton without changing its sum. With zero excluded, only the empty set
sums to zero. Cancelling common terms or separating positive and negative
coefficients proves the signed-zero criterion in both directions.

I tested the bounded-gap argument against the possibility that cardinality
jumps vary unboundedly at distant sums. For parity sum sets $X,Y$ including
zero, the cardinalities $f,g$ satisfy the required dependence on $x+y$ by
disjoint supports. If $y-x=y'-x'$, comparing $x+y'$ and $x'+y$ makes
$k(y-x)=g(y)-f(x)$ single valued. Suppose the two sets have bounded gaps
$P_0,Q_0$. For adjacent $x,x'$ choose $y$ between $x$ and $x+Q_0$.
Both differences lie in $[-P_0,Q_0]$. For adjacent $y,y'$ choose $x$
between $y$ and $y+P_0$. Thus jumps are bounded by the range of a finite
set of $k$-values, and integer spacing makes the linear interpolants $F,G$
Lipschitz with a common constant $L$.

For $d\ge0$ the continuous function $G(t+d)-F(t)$ on $t\ge0$ lies in
at most $\lfloor P_0+Q_0\rfloor+1$ intervals of radius $L(P_0+Q_0)$,
by rounding both arguments up into their respective sets. The centers
can be far apart, but connectedness bounds the oscillation by the sum of
the lengths, say $T$. Subtract the changes of this function between $0,u$
and of $G-F$ between $d,u+d$. The result is
$F(u+d)-F(u)-F(d)$, of absolute value at most $2T$. Hence
$|F(md)-mF(d)|\le2T(m-1)$. For the even subsequence $b_i$ one has
$f(x)\le k+x/b_{k+1}$ for every fixed $k$. Taking $x\to\infty$ then
$k\to\infty$ gives sublinearity, preserved by bounded-gap interpolation.
Division by $m$ and passage to infinity for fixed $d>0$ gives
$|F(d)|\le2T$, impossible on sums of arbitrarily many even terms.

If each parity had bounded above $b_j-\sum_{i<j}b_i$, its prefix sum
sets would have a common gap bound by taking each union with its translate.
Overlapping hulls introduce no larger gap, and disjoint hulls have precisely
the indicated separation. Every pair of neighbors in the union occurs in
some prefix. Thus one fixed parity has infinitely many positive deficits.
For $a_\ell=b_j$ there,
$a_\ell-a_{\ell-2}>\sum_{i\le j-2}b_i\ge\frac12\sum_{i\le\ell-4}a_i$,
pairing each term of the other parity through $\ell-4$ with the next one.
The larger gap has left index $j'=\ell-2$ or $\ell-1$, so
$j'-3\le\ell-4$. Strictness and unbounded indices survive. Convergence
of consecutive ratios to one would make each parity's last two terms
before $b_j$ sum to more than $b_j$ eventually, contradicting these
deficits.

**Lemma 3.1.** In §§3–5 write $S_n=\sum_{i\le n}a_i$, $T(x)=\max\{n:S_n\le x\}$
with $S_0=0$, $B=p+1$. Let $Z,F,W$ count distinct values among all sums,
the largest single layer and the middle layer respectively. The bounds
on terms and gaps may absorb a finite initial segment. In (3.1),
$S_n\ll n^B$. Going back up to a sufficiently small constant times
$a_n/n^c$ positions keeps terms at least $a_n/2$, since gaps there are
$\ll n^c$ and $a_n\ll n^{c+1}$. Including $a_n$ itself covers rounding.
Thus $a_n^2\ll S_n n^c$ and $S_{n+1}\ll S_n+(n+1)^c$.

From $W(n)\gg(n+1)^u$, pad the first half's middle layer by one fixed
subset of each possible size from the second half. Distinct total sizes
give disjoint value sets, so $Z(n)\gg(n+1)^U$ with $U=u+1$. Since
$x<S_{T(x)+1}$, one starts with $Z(T(x))\gg x^{U/B}$ for $x\ge1$.
For the positive exponents $w<1$ used in the iteration, suppose this
holds with $w$ instead. At $8\le H\le a_n$ the prefix through $T(H/8)$
lies inside the first $n$ and avoids every term at least $H$. The cumulative
sums of those $k(H)$ large terms give $k(H)+1$ disjoint shifts of the
prefix sums, so $k(H)\ll Z(n)H^{-w}$. Integrating over $[0,a_n]$ costs
at most $8n$ below 8 and gives
$S_n\ll Z(n)a_n^{1-w}$ since $Z(n)\ge n+1$. Substitution yields
$S_n^{1+w}\ll Z(n)^2 n^{c(1-w)}$ for $n\ge1$.

At $n=T(x)$ either $x\ll(n+1)^c$ or $x\ll S_n$ with fixed constants.
The first branch also handles $n=0$. Using $n+1\ll Z(n)^{1/U}$ improves
$w$ to $\min(U/c,(1+w)/(2+c(1-w)/U))$. Below $U/c\le1$ the numerator
of the gain in the fractional branch is $(1-w)(1-cw/U)>0$.
Continuity gives a positive minimum gain up to any fixed smaller target,
so only finitely many steps are needed even at $U=c$. No integration
at $w=1$ is used. For $F(n)$ the first branch gives $\gg x^{u/c}$.
In the second take the maximum of $(n+1)^u$ and
$x^{(1+w)/2}(n+1)^{-1-c(1-w)/2}$ up to constants, by $F\ge W,Z/(n+1)$.
Their intersection gives exponent $u(1+w)/(2U+c(1-w))$, approaching
$u/c$ from below. This proves the needed estimate for every fixed
$0<v<u/c$ without assuming it at equality.

## Weakest steps and independent derivations

### 1. Residues, chain separation and padding (§4)

For an ordinary progression of $L\ge2$ points and positive step $g$
inside the translated box, $gL\le2S_n\ll n^B$. A small fixed multiplier
therefore gives $m\asymp(gL)^{1/B}$, $m\le n/4$ and
$S_m\le g(L-1)$. Bounded spans can be absorbed directly into the length
bound. If two prefix sums differ by a multiple of $g$, that difference
is attained by two progression values. Cross-add the representations on
the disjoint paired support. Equal sums force equal prefix sizes.
This is stronger than ordinary injectivity within a short prefix interval.

Take $t=\min(T(g/4),\lfloor m/4\rfloor)$. A largest layer there is
injective modulo $g$ because its span is at most $g/4$. Padding by one
fixed subset of each size from the remaining prefix preserves injectivity
per size and separates sizes modulo $g$. Hence $g\gg mF(t)$. If $T(g/4)$
wins, $F(t)\gg g^v$ by Lemma 3.1 (use 1 for $g<4$), giving
$L\ll g^{B(1-v)-1}$. Otherwise $F(t)\gg m^u$ gives
$L\ll g^{B/(u+1)-1}$. The former exponent $\mu=p-Bv$ dominates both,
since at $v=u/c$ their difference is $Bu(c-u-1)/(c(u+1))\ge0$.
Also $\mu>0$ even at the limiting $v$, since $u\le c-1$ and $p\ge c$.

In rank one take a subprogression with $L\asymp n^2$. Then
$g\ll n^{p-1}$, so $m\gg g^{1/(p-1)}$ by substituting the lower bound
on $n$ in $(gn^2)^{1/B}$. In the capped case $m^u\gg g^v$ as
$p-1\le c$. Thus $g\gg n^{2/\mu}$ and adding this layer gives
$\gg n^{2+2v/\mu}$ distinct values by residue injectivity. In any rank
the support of the pairs plus at most $n/4$ early indices is at most
$3n/8$, leaving enough unused indices to pad a fixed-size family to
$\lfloor n/2\rfloor$ without collision. This gives the direct powers
3 for rank two and at least 4 above rank two.

**Strongest attack.** I tried to destroy the extra rank-two power with
two near cancellations along different directions, then with one very
long, nearly flat chain consuming the entire supply of padding indices.
A point count alone would not control either issue. Let
$M=L_1L_2\gg n^3$, $V=\sum_i|g_i|(L_i-1)$ and $R=V/M$. Since
$M-1\le V\le S_n$, take $m\asymp V^{1/B}$ with $m\le n/4$ and
$S_m\le V/2$. Translating the entire box by one subset per prefix size
gives $(m+1)M\le V+S_m+1$, so $R\gg m\to\infty$.

At least one $|g_i|/L_{3-i}\ge R/2$. Two independent coordinate
differences of numerical size at most $R/10$ would, by inversion of their
integer matrix with determinant of absolute value at least 1, give both
$|g_i|\le(R/5)(L_{3-i}-1)$. Thus all such differences lie on one line.
If there are none, the layer through $T(R/10)$ adds injectively. Otherwise
the primitive vector $z=(a,b)$ on that line still fits the difference
box. Properness gives $1\le d=|g_1a+g_2b|\le R/10$, and all spacings
are at least $d$ by integrality of the multiples on this line.

Relabel so $\lambda=(L_1-1)/|a|$ is the smaller nonzero-coordinate
constraint. Then $a\ne0$, $|b|\lambda\le L_2-1$, and the corner chosen
according to the signs gives a chain of exactly $L=\lfloor\lambda\rfloor+1$
points. This covers axis directions too. Thus $2\le L\ll d^\mu$ by the
ordinary progression argument. The integer $k=ax_2-bx_1$ separates chains,
since a difference with determinant zero is an integer multiple of $z$.
Up to translation the numerical coordinate is
$(g_2/a)k+((g_1a+g_2b)/a)x_1$. Now
$V\le2|g_2|(L_2-1)+d\lambda$ and $d\lambda\le V/10$ since
$\lambda\le M$. Hence $|g_2/a|\ge0.45R\lambda$ using
$|a|(L_2-1)\le M/\lambda$. The residual variation costs at most
$0.1R\lambda$. Different chains are separated by at least
$0.35R\lambda\ge0.175RL$, including $\lambda=1$.

Take $\delta=3/25$ and $H=R\min(L,R^\delta)/10$. In any representation
of a fixed sum after adding a layer through $T(H)$, the box value lies
in an interval of length $H$, hence has at most $L$ choices. Each
determines the other **value**, regardless of subset multiplicity.
The layer through $T(d/4)$ instead gives disjoint translates. Choosing
the better family yields at least a constant times
$$
 M\max\{d^v,\ R^v\min(L,R^\delta)^v/L\}.
$$
For $0<v<1$ the quotient decreases with $L$. Replacing $L$ by $Cd^\mu$
for fixed $C\ge1$ costs at most a factor $C$ compared with using $d^\mu$.
When $d^\mu\ge R^\delta$, balance $d^v$ against
$R^{(1+\delta)v}d^{-\mu}$ to gain $R^\sigma$, where
$\sigma=(1+\delta)v^2/(\mu+v)$. When $d^\mu<R^\delta$ the second term
alone gains $R^{v-\delta(1-v)}$. For $u\ge2.99$, $v$ close enough below
$u/c$ is at least $0.60$, and
$\sigma/v=1.12v/[p(1-v)]\le1.12(c-1)/p<0.89$ while
$v-\delta(1-v)\ge0.92v$. The no-direction case gains $R^v$.

The support issue is real because $m$ need not have order $n$.
With $U=u+1$, $S_j\gg j^U$ for $j\ge1$ by the count of distinct
values, so the largest early prefix divided by $m$ is
$$
 \ll V^{1.12/U-1/B}M^{-1.12/U}
 \ll n^{(B-3)1.12/U-1}=o(1).
$$
The exponent on $V$ is positive and $3.562\cdot1.12=3.98944<3.99\le U$.
Thus each addition above uses disjoint supports eventually, and still
leaves $\gg m$ different padding sizes through $m$. Those translates
have combined span at most $V+S_m$ and distinct total sizes across
translations. Hence $V\gg mMR^\sigma$, or $R^{p-B\sigma}\gg M$,
with $p-B\sigma>\mu>0$. Padding the original single family separately
to the middle layer gives $W(n)\gg n^{3+3\sigma/(p-B\sigma)}$.
Neither attempted loss survives.

### 2. Construction at equality (§6)

Here $B$ is the stage reference. Fix $c\in[c_0,p_*]$, $p=P(c)$.
Writing $s=c(c-2)/(c+2)$ makes $1<s\le2$ (the upper endpoint solves
$c^2-4c-4=0$). With $\rho=4c/(c+2)>2$ and $t=2c/(c-2)>3$,
$s+\rho=c$, $t(\rho-2)=\rho$ and $sp=8c^2/(c^2-4)=\rho+2t$.
Also $c\le p\le c+1$ by the endpoint equations below.

I tried to get a nonzero signed cardinality by carrying across one
modulus, allowing arbitrary signed relations and arbitrary integers $q$.
At size $N$, set $r=\lceil N^s\rceil$, $d=h/\gcd(B,h)$ and
$D=\sum_{a\in A}(B-a)$. Initially $B=12N^2$, $A=[B-N,B-1]\cap\mathbb Z$,
$h=d=1$, so $D=N(N+1)/2$ leaves the required strict margin above
$10N^2$. Under (6.2)–(6.3) any signed zero has $d\mid J_A$ and
$B|J_A|\le D<Bd$, hence $J_A=0$.

For $K=d\lceil16r/d\rceil$ we have $16r\le K<17r$ and
$h\mid Bd\mid g=BK$. Fix $C\ge100$ depending only on $c$ with
$65C^{2-\rho}<1/2$. Then $k=\lceil CN^t\rceil\ge2K$ since
$r\le N^2$. With $R=\lceil64k^2/K\rceil$,
$64Bk^2\le B'=B+gR\le65Bk^2$ since $1+K\le k^2$.
Also $R\ge128k$ and $R/2\ge(32/17)C^2N^{2t-2}>N^3\ge(r/N)^3$.
Thus $H=R-k-(r/N)^3>0$.

The unfloored function $(i/N)^3+H(i/r)^7$ increases strictly from
0 to the integer $R-k$ at $i=r$. Consequently $j_{r-1}<j_r$ after
flooring. Two indices $N$ or more apart differ by at least 1 in
their cubic part alone. Hence $\ell_i<N$ and $h\ell_i<hN<g$ by
(6.2). The fillers increase within rows and strictly across rows,
ending below the first dense term. To test the **total** offset,
group $0\le i<r$ by the floor of their cubic part. Equal-row pairs
are within one bin or adjacent bins. A bin of real width
$w_j=N((j+1)^{1/3}-j^{1/3})$ contains $b_j\le\lceil w_j\rceil$
integers, so $\binom{b_j}{2}\le2w_j^2$ even for $w_j<1$.
Since $\sum_{j\ge1}j^{-4/3}\le4$ and $w_j\le Nj^{-2/3}/3$ for $j\ge1$,
the within-bin count $Q\le26N^2/9$. Adjacent-bin pairs number at most
$\sum b_j^2=2Q+r$. Thus $\sum\ell_i\le3Q+r\le(29/3)N^2<10N^2$.

For any signed old-plus-filler sum $u$ with $g\mid u+Bq$, reduce modulo
$h$ and absorb the filler cardinality into $q$ to obtain $d\mid J+q$
by (6.3). Subtract $B(J+q)$ and the signed row multiples of $g$.
The remainder is divisible by $Bd$ and has magnitude at most
$D+h\sum\ell_i<Bd$. It vanishes, so $K\mid J+q$. Every dense term
$B'-gj$ ($1\le j\le k$) and $B'$ itself reduce to $B$ modulo $g$.
The same deduction absorbs their signed cardinality for every new $q$.
Indeed $\gcd(B',g)=B$, so $h'=g$ gives $d'=K$. For $N'=N+r+k$
we have $N+r\le K/8$, $k\le N'\le2k$ and $K\le\lceil(N')^s\rceil$.
The first $N+r$ deficits are bounded by $B'(N+r)$, and the dense
deficits sum to $gk(k+1)/2\le gk^2$. Thus
$D'+10g(N')^2\le B'K(1/8+41/64)<B'K$.
This proves all invariants at the next stage. Every finite relation
is included at a completed stage, and $N$ grows without bound.

**Normalization and bridges.** $B'/(N')^\rho\le65Bk^{2-\rho}
< B/(2N^\rho)$. The filler at $n=N+i+1$ is bounded by
$B+g+g(i/N)^3+B'(i/r)^7$. Divide by $n^p$ and use
$3<p<7$ to bound it by a constant times $g/N^p+B'/r^p$.
The dense terms have $n>r$ and value below $B'$. For a gap with
left filler index $n$, the within-row cost is $h\le g$. Otherwise
the new offset is zero and the difference of floors costs at most
$$
 g\left(1+3(i+1)^2/N^3+7H(i+1)^6/r^7\right),
$$
including $i=r-1$. Dividing by $n^c$ gives
$\ll g/N^c+B'/r^{c+1}$ since $2<c<6$ and $gH<B'$.
Dense gaps and the bridge from $B'-g$ to the next $B'$ equal $g$.
Both normalized estimates are $\ll_c B/N^\rho$ by $g\ll BN^s$,
$B'\ll_c BN^{2t}$, $sp=\rho+2t$ and $c\le p\le c+1$.
The geometric contraction proves both little-oh conclusions. Taking
the initial $N$ sufficiently large makes the bound for every later
normalized gap at most one, since $12N^{2-\rho}\to0$. The seed
gaps and the bridge from $B-1$ to $B$ equal one, including
$\Delta_1=1$. No analogous all-index unit bound on terms is needed.

### 3. Strict gain, including the entire rank-two range (§5)

I tested the iteration at nonattained limiting exponents and close to
the narrowest margin in the table. At $v=u/c$ the rank-one gain over
$u$ has the sign of $Bu^2-(cp+2B-2)u+2cp$, whose discriminant is
$p[p(c-2)^2-8c]<0$ for $p<P(c)$. The denominator is positive as
checked above. For $u\le2.99$ rank two already gives 3. For
$2.99\le u<3$ the refined exponent exceeds 3. For $u=3+s\ge3$
one needs $F_2>u$, stronger than just $F_2>3$. From
$\mu+v=p(1-v)$ one gets
$\sigma=1.12u^2/[cp(c-u)]$. Substitution in
$(3+Bs)\sigma>ps$ gives exactly
$$
 E=1.12(s+3)^2(3+(p+1)s)-cp^2(c-3-s)s>0.
$$
For $0<s\le c-4$, $\partial E/\partial p<0$ since
$1.12(s+3)^2\le1.12(3.829)^2<2(4.55)^2\le2cp(c-3-s)$.
At $s=0$ the result is immediate.

**Independent continuous bound.** Increase $p$ all the way to $P(c)$
in this polynomial alone. The derivative remains negative. Write
$y=c/(c-2)$, so $1.70<y<1.79$,
$P(c)=4y(y-1)$ and $cP(c)^2=32y^3(y-1)$. Dropping the positive
cubic gives $E\ge30.24-Qs+As^2$, where
$$
 Q=32y^3(3-y)-10.08(3+4y(y-1)),\qquad
 A=1.12(9+24y(y-1))+32y^3(y-1).
$$
Here $A$ increases and $A(1.70)=152.1184$. Also
$Q'=32y^2(9-4y)-40.32(2y-1)>0$ by bounding $y^2$ below by $1.7^2$
and both remaining linear factors at $1.79$. Thus
$126.16=Q(1.70)<Q<Q(1.79)=134.81581408<135$.
The discriminant is less than $135^2-4(152)(30.24)=-160.92$.
This proves the crucial gain without interval subdivision or numerical
assumptions.

**Check of the written table.** $P$ decreases here. After increasing
$p$ to $\min(5.562,P(c))$ on $[l,h]$, $P(h)<5.562$ makes
$1+P(h)$ a valid lower bound for $B$. For the negative term,
$c-3-s\ge1$ ensures that replacing both $cp^2$ and $c-3-s$ by
upper bounds gives a lower estimate. Dropping the nonnegative cubic
leaves the printed quadratic. I independently recovered its coefficients
from values at $0,\pm1$ and tested all eight bounds by exact rationals.
The discriminant floors in increasing interval order were
$-4812,-3176,-2811,-1988,-1713,-921,-668,-1470$.
The following self-contained command reproduces this additional check.
It exits nonzero on a failed endpoint, leading coefficient or strict
discriminant test. For example tightening the seventh bound to $-668$
would fail.

Save the following block as `report.py` and run
`nice -n 19 python3 -I -S -B report.py`.

```python
from fractions import Fraction as Q
ends = [4550, 4562, 4590, 4620, 4660, 4700, 4750, 4800, 4829]
bounds = [-4811, -3175, -2810, -1987, -1712, -920, -667, -1469]
P = lambda c: 8*c/(c-2)**2
cap = Q(5562,1000)
for j in range(8):
    l,h = (Q(x,1000) for x in ends[j:j+2])
    b = 1 + P(h)
    k = h*min(cap,P(l))**2
    q = lambda s: Q(28,25)*((s+3)**2*(3+b*s)-b*s**3)-k*(h-3-s)*s
    C = q(0)
    A = (q(1)+q(-1))/2-C
    B = (q(1)-q(-1))/2
    D = B**2-4*A*C
    if not (P(h) < cap and A > 0 and D < bounds[j]):
        raise SystemExit(j+1)
    print(ends[j], ends[j+1], D, D//1)
```

**Iteration and coverage.** For fixed $c,p$ as in (3.1) with $p<P(c)$,
use the closed ranges $[2,2.99]$ and $[2.99,c-1]$ separately.
The strict gains at $v=u/c$ have a positive minimum on each for the
applicable ranks, including $4>c-1$. Continuity with positive denominators
allows a common small subtraction $\varepsilon>0$ from $u/c$, preserving
a fixed positive gain and $v\ge0.60$ where used. Thus Lemma 3.1 is
applied strictly below its limiting exponent. These gains need not be
uniform as $(p,c)$ approaches the boundary. On $n$ terms one can move
the rightmost chosen index to its final position, then the next, and so
on. The strictly increasing path in layer $j$ gives $1+j(n-j)$ values.
Starting at $u=2$ in the middle, a fixed positive increment reaches
$u>c-1$ in finitely many applications. Constants may change at each
application and the rank may change with $n$. The final padding count
alone works beyond $c-1$, giving $S_n\gg n^{c+\eta}$ for some
$\eta>0$. Lemma 2.1 at unbounded actual indices contradicts the gap cap.

For a gap exponent below $c_0$, enlarge it if necessary into $[4.55,c_0)$.
Summation gives $p=c+1<5.562$, and
$(c+1)(c-2)^2-8c=(c+2)(c^2-5c+2)<0$.
For a term exponent below $p_*$ enlarge it into $[4.8,p_*)$ and
take $c=p$, since $\Delta_n\le a_{n+1}$. Then $(p-2)^2<8$.
The remaining joint exclusion has $c_0\le c\le p_*$ and
$p_*\le p<P(c)\le P(c_0)=c_0+1<5.562$ and hence $c\le p\le c+1$.
All three reductions therefore satisfy (3.1). Conversely the
construction covers the entire boundary up to $P(p_*)=p_*$. Enlarging
either exponent preserves the little-oh bounds and enlarging $c$ also
preserves the gap cap for $n\ge1$. This uses the sequence at $p_*$
for all $c\ge p_*$ and imposes no simultaneous attainment of the two
different individual minima.

## Further consequences and transfer

**Problem wording.** Every eventual unit gap cap implies the big-O cap.
At each feasible $c$ the construction gives the unit cap already at
$n=1$ and thereafter. This answers both readings. A counting bound
$A(x)\gg x^\alpha$ with $\alpha>0$ gives $a_n\ll n^{1/\alpha}$
at $x=a_n$. Conversely $a_n\ll n^p$ with $p>0$ gives
$x<a_{n+1}\ll(n+1)^p$ whenever $A(x)=n$ is large. Hence the largest
exponent valid for all sufficiently large $x$ is exactly the reciprocal
of the attained term minimum. To exceed arbitrary prescribed targets,
choose each positive integer larger than its target and the sum of all
previous terms. The largest element of a nonempty symmetric difference
outweighs all smaller elements, so all subset sums are distinct.

**Pointwise conclusions (§7).** Suppose some positive integer $d$ has
signed representations supported after every cutoff. Take $d$ terms
above $d^2$. Two of the $d+1$ partial sums including zero agree modulo
$d$, yielding $r\in[1,d]$ terms summing to $kd$ with $k>d$. Choose
$k$ successive disjoint representations of $d$ beyond those terms.
Subtracting any two shows they have one signed cardinality $h$, since
there is no overlap to produce a coefficient of magnitude 2. Subtracting
all from the positive block forces $r=kh$, impossible also for $h\le0$.
For fixed $H>0$ exclude the finitely many $1\le d\le H$ on one common
tail. Distinct tail subset-sum values then differ by more than $H$,
including consecutive singletons. On the $m$ remaining terms through
$n$, the layer path counts yield at least
$m+(m^3-m)/6\ge m^3/6$ spacings. Their span is at most $ma_n$.
Thus $a_n\ge Hm^2/6$. Send $n\to\infty$ with $m=n-O_H(1)$ first,
then take $H$ arbitrarily large.

For sharpness in lower logarithmic order take any finite admissible
prefix of length $N$ and put $M=1+\sum A$. The appended block
$M(k^2+i)$, $0\le i<k$, lies strictly above the prefix. In a signed
zero the old contribution is divisible by $M$ and has absolute value
below $M$, hence vanishes. Its signed cardinality vanishes too.
Dividing the new contribution by $M$ gives $k^2J+I$ with
$|I|\le k(k-1)/2<k^2$, forcing $J=0$. Each finite relation is covered.
At stage $j\ge1$ take an integer $k\ge\max(N^2,(2M)^j)$, so $k\ge2$
and $2M\le k^{1/j}$. Starting with a nonempty prefix, at
$n=N+k-1\ge k$ we have $a_n\le a_{n+1}\le k^{2+1/j}$
and $\Delta_n=M\le k^{1/j}$. This gives both upper liminf bounds
at the same indices, and the universal divergences give the reverse
inequalities. These subsequences do not supply eventual polynomial caps.

## Checklist verdicts

1. **Quantifiers and scope — clear.** No “almost all” upgrade or dropped
   exceptional set. The frequency in Lemma 2.1 is infinitely often.
   Section 7 uses an eventual tail for each fixed threshold, then a
   separate construction for the liminf optima. The unit gap bound
   includes the seed. Density exceptions are inapplicable because the
   counting estimate is for every sufficiently large $x$.
2. **Circularity and presupposed termination — clear.** The bounded-gap
   contradiction uses only admissibility. The count iteration starts
   with a finite path and has a proved positive gain. Construction
   advances by a finite explicit step and covers every finite relation.
3. **Model and convention changes — clear.** Signed cancellation,
   distinct restricted sums, box injectivity, disjoint supports and
   cardinality padding give direct entailments. No convergence in a
   relaxed or averaged system substitutes for the sequence. Classification
   of axiom or certificate extensions is inapplicable.
4. **Finite and statistical overreach — clear.** No probability,
   heuristic averaging or sample inference, hence no correlated samples.
   The eight intervals cover the full parameter range by inequalities.
   A separate continuous bound proves the sign.
5. **Uniformity and inventory hypotheses — clear.** The theorem constants
   depend on fixed dimension 5. Lower-bound constants may depend on the
   sequence, caps and fixed exponents. The rank choices are finite,
   and iteration uses finitely many exponents for fixed $p,c$.
   The prefix and padding capacities were checked above. Construction
   estimates are uniform in stage for fixed $c$ and its chosen $C$.
6. **Extremal conclusions — clear.** The forbidden region and attained
   boundary meet in the claimed power coordinates. The counting exponent
   is checked at terms and throughout intervening intervals. Lower orders
   use actual logarithmic ratios. No sharp constant in a general
   asymptotic equivalent is asserted.
7. **Consequences and composition — clear.** The modulus argument,
   two separate padding uses, exponent reduction, bridges, endpoint
   extensions, both gap readings, ratio, counting, fast growth and
   pointwise conclusions have each been checked. No missing local
   premise or inventory clause was found.
8. **Computation — clear for the auxiliary table.** Exact fractions,
   explicit intervals, strict failure tests and a nonzero exit cover
   that check. Certified brackets, iteration caps, periodic windows
   and author test harnesses are inapplicable. A failing input for
   the independent arithmetic check is specified above.
9. **Reproduction — clear.** No source rerun, coverage assertion or
   cached gate is required. I ran the displayed arithmetic directly.
   Its only numeric inputs are in the command. The separate algebraic
   derivation does not rely on its results.
10. **Source and verdict fidelity — clear within the extraction.**
    The theorem and claim match at the stated scope. The external
    premise supplies precisely the restricted box used here. No verifier
    quotation or prior ruling was supplied. Any assessment of excluded
    standing prose belongs to a separate grader. The mathematical
    verdict is written in full below.

## Verdict and grading

**refutation-failed** for Theorem 1.1 in both directions, the little-oh
and all-index construction, Lemma 2.1, the stated counting and arbitrary
growth consequences, §7 and the transfer to the frozen Problem 875
formulation. I found no counterexample or unproved essential inference
in the supplied written argument under ordinary reliance on the stated
external theorem. This covers polynomial thresholds and the precise
pointwise and subsequential statements above. It does not determine a
finest possible nonpolynomial envelope. This is a mathematical review
of the supplied text. It establishes neither formal verification nor an
independent proof of the external theorem. A distinct grader must assess
the report contract and independence.
