---
name: problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/report
title: "Adversarial review of the spanning hypercube argument"
desc: |
  Review for Problem 1035. The dimension is arbitrary. The host is a simple
  undirected graph and the copy may have extra edges in the host.
created: 2026-12-22T04:31:40Z
updated: 2026-12-22T04:31:40Z
---

# Adversarial review of the spanning hypercube argument

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), working in a fresh
context. I took no part in the construction, authorship or prior use of this
argument. I was asked to refute the entire written proof and its application.

**Subject.** Frozen 2026-12-22 04:22:45 UTC, examined 2026-12-22, 04:23–04:28 UTC.
The supplied `subject.md` extracts the Statement of
`wiki/problems/extremal_graph_theory/E1035/_index.md` and the Claim of
`wiki/problems/extremal_graph_theory/E1035/claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md`.
The proof is Howe, Huffman, Kohlmeyer and Kruer, *Spanning hypercubes in
graphs of high minimum degree*, 12 December 2026, `paper/Spanning_Hypercubes.tex`
at the source version specified in `subject.md`, supplied without
acknowledgments as `Spanning_Hypercubes.tex.txt`. Line references below
use that copy. My scope is the whole mathematical argument for Theorems 1
and 2, including the fixed constant, the full dimension range, the prescribed
equal parts in the large range and the implication for the extracted problem.
The graph convention is finite, simple, undirected, with containment as a
subgraph. The independent derivations and attacks are in this report. There
is no computational input or mathematical code.

**Isolation and actual reading.** The permitted material was confined to
the supplied directory. I read `subject.md`, `verification.md`, the full
503-line TeX copy, and the text of pp. 26–27 of `hall.pdf` for the
definitions and Theorem 1. These four names are relative to this report
in the supplied review materials. I used the supplied frozen files throughout.
Their modification times agreed with the stated freeze and I detected no
change. I did not independently compare them to a repository or online
edition. I had no author's working material, other verdicts, substantive
communications or outside search exposure. I consulted no linked papers,
formalizations, live ledger or other research context.

## Restatement

For every integer $r\ge0$, if a simple graph $G$ has $N=2^r$ vertices
and every degree is strictly greater than $(1-1/(2\cdot10^{250}))N$,
there is a bijection from the binary words of length $r$ to its vertices
taking every pair at Hamming distance one to an edge. Extra edges are
allowed. For $r\ge10^{130}+1$, any given equal partition of the host can
be the images of the even and odd words in the prescribed order.

The auxiliary assertion is stronger in its own setting. For every integer
$n\ge10^{130}$, put $W=\{0,1\}^n$, $m=2^n$ and $\eta=10^{-250}$.
For every relation on two copies of $W$ with at most $\eta m$ omissions
per row and per column, there are permutations $f,g$ of $W$ such that
$(f(x),g(y))$ belongs to the relation whenever
$x\in A_y=\{x:\partial(x,y)\le1\}$. This includes $x=y$, with no
symmetry or diagonal assumption on the relation. For subsets of either side,
$\mu$ denotes the count divided by $m$.

I use the paper's notation. Here $b=10^{-6}$, $\varepsilon=10^{-9}$,
$d=e^{-bn}$, $q=d^{10}$, $Q=\lceil1/q\rceil$,
$K=\lceil e^{30bn}\rceil$, $\Delta=d^3$, $E=e^{-\Delta K}$.
Also $D=10^{24}$, $T=10^{60}$, $B=10^{70}$, $C=10^{122}$
and $P_0=10^{180}$. For $0\le i\le L_*=\lfloor\log_D n\rfloor$
write $t_i=D^i$, $M_i=Ct_i$, $\tau_i=e^{-100t_i}$ and
$\xi_i=e^{-10^{30}t_i}$. The overlap bound is $\lambda=(25/26)^n$.

## Strongest attack

I tried to make the selected rows depend on unusually bad samples. A
concentration estimate for a fixed set cannot simply be applied to a set
chosen using those samples. Worse, even a height tail bounded by a tiny
constant can be larger than $d=e^{-bn}$ as $n$ grows. At
$\alpha=1-d$, bounding the contribution at zero by $\alpha^2$ and the
rest by $1-w$ would lose whenever $1-w>d(1-d)$. At $\alpha=d$, an
unweighted tail allowance could likewise exceed the entire target.

The proof avoids both losses. Failure windows have center level at least
two, hence only read levels at least one. After the heights are fixed,
fresh level-zero draws can be used on the exact set of mass $w$. For
positive levels, the proof charges nonnegative scores to a larger set
determined before sampling, then also bounds each selected contribution by
its height tail. The details below show why both bounds are uniform. The
original level-zero small-support event is lost on resampling and is
explicitly imposed again. No conditional concentration estimate on a
sample-dependent positive-level set is required.

I also tested relations for which the unpermuted balls fail as severely as
possible. Take $n=2^k-1$ with $2^k\ge10^{250}$, index coordinates by
the nonzero binary $k$-vectors, and let $\sigma(x)$ be the sum modulo
two of the vectors at coordinates where $x$ has bit one. Call this
value the syndrome. This linear map is onto
(the basis vectors occur), so every fiber has mass $2^{-k}$. Each
closed ball visits every fiber once. If a pair is forbidden exactly for
equal syndromes, both omission bounds hold but the identity first map
leaves every support empty. If just the labels of syndrome zero miss a
single common column and all other pairs are allowed, every identity
support has size $m-1$ and Hall still fails. These challenge the two
naive shortcuts independently. Neither excludes a different first map.
The proof controls the small supports and missing columns separately and
uses additional tests for intermediate obstructions.

## Weakest steps and independent derivations

### 1. Obtaining sufficiently many samples with bounded overlap (lines 179–234)

The ceiling of half the Hamming distance is a metric by subadditivity of
the ceiling, and intersecting closed balls give distance at most one in it.
For a row, suppress its subscript and write $a_u=16^{n-\partial(y,u)}$.
The binomial expansion gives $\sum a_u=17^n$. With $t=Tt_i$,
$A=t a_u$ is an integer in $[1,17^n]$ by (5). Thus
$X_u=(A/U_u)^2$ has probability $A/17^n$ of reaching one. The clipped
mean is at most $2A/17^n$ since
$A^2\sum_{k>A}k^{-2}\le A$. Write $I$ for the count reaching one and
$Y$ for the clipped sum. The independent clocks and the chord bounds
for the exponentials on $[0,1]$ give
$$
 \mathbb E e^{-I/2}\le e^{-t/3},\qquad
 \mathbb E e^{Y/2}\le e^{2t}.
$$
The chord bounds use $e^{-1/2}<2/3$ and $e^{1/2}<2$. Markov at
$I<t/2$ and $Y>16t$ gives total error at most
$e^{-t/12}+e^{-6t}\le2e^{-t/16}$.

Otherwise $V=\sum X_u^2\ge t/2$. At most $16t$ large entries have
sum at most $\sqrt{16tV}$, and the rest sum to at most $16t$. Hence
$(\sum X_u)^2\le32tV+512t^2\le1056tV$.
It follows that $Z_y=V/t^4\ge1/(2(Tn)^3)$ and
$L_y=(\sum X_u)^2/V\le2000Tt_i\le Bt_i$.
Since $T/16>10^{30}+101$, the expected bad fraction is at most
$\xi_i\tau_i$, regardless of dependence across rows. Markov and the
summable $\tau_i$ let us require bad mass at most $\xi_i$ for all
levels while avoiding every $U_u\le8^n$, whose union costs at most
$(16/17)^n$. At the last level $t_{L_*}>n/D$, so
$m\xi_{L_*}<\exp((\log 2-10^6)n)<1$. This gives the $Z$ bound
everywhere and makes the minimum defining $\ell$ exist.

Moving distance $s$ in the metric changes each $a$ by a factor at
most $256^s$ in either direction. Both $p$ and $L$ are ratios with
numerator and denominator changing by at most $256^{4s}$ each. Since
$256^8=2^{64}<D$, the least eligible level shifts by at most $s$
(with the last level always eligible). Also $\ell>i$ implies failure
of the $L$ bound there. Rounding the initial intervals loses at most
$4\sqrt{Bt_i}\sum_u\sqrt{p_{yu}}=4\sqrt{Bt_iL_y}$, using
$x-\lfloor x\rfloor\le\sqrt x$ below and above one. Thus the size is
at least $12Bt_i$ at eligible levels. Every interval fits the declared
$16Bn$ slots.

For the windows at metric distance at most $s$, each contributing row
is within $s+1$ and each level $j$ has $t_j\le Dt_i$, also at
the endpoints. At a fixed center and level the union of initial intervals
uses their maximum. Summing the resulting bounds gives
$48Bt_iD^{s+2}\le Ct_iD^s$. Conversely, use of a particular index in
a window implies $16Bn p_{xu}\ge1$ somewhere within distance one. If
$a_{yu}<7^n$, the uniform $Z$ bound and $U_u>8^n$ make this
quantity less than $32BT^3 n^4 256^4(7/8)^{4n}<1$.
Consequently $4^{n-\partial(y,u)}\ge(13/5)^n$, since
$(13/5)^2\le7$. These weights sum to $5^n$, so the fraction of
rows using the index is at most $5^n/[2^n(13/5)^n]=(25/26)^n$.
This checks both the local union estimate and the different global
overlap estimate needed later.

### 2. Protecting against failed windows and selection bias (lines 237–301, 382–452)

For a specified prefix of $P_0i$ labels, its likelihood relative to
independent uniform labels conditional on the hidden column $v$ is
zero unless $v\in S_i$, and otherwise at most
$(1-\eta)^{-P_0i}\le e^{2\eta P_0i}\le e^i$.
Averaging over $v$ leaves the factor $\mu(S_i)$. Thus the chance of
$\mu(S_i)<e^{-10i}$ is at most $e^{-9i}$, summing to less than
$1/9$ for $i\ge1$. For fixed columns having common label fraction
below $e^{-t_i}$, membership in $S_{i-1}$ forces the whole shorter
prefix into that common label set. Integrating the bound
$e^{i-1-P_0(i-1)t_i}$ over uniform independent columns proves the
stated expectation of $r_{i,s}$ as an upper bound. For $i\ge2$,
$$
 \log(1+M_it_i)\le\log2+(122+48i)\log10<1000i.
$$
The log of the union cost over $0\le s\le M_i$ after Markov is at most
$1001i-(10^{180}/2-10^{160})i t_i<-100t_i$.
For zero draws the common set is the full side. We can therefore fix
one sequence satisfying all bounds. On $S_i$ the uniform law has
point mass at most $e^{10i}/m\le t_i/m$, and $S_0=W$.
For any independent draws at the specified neighboring levels, all
belong to $S_{i-1}$ by nesting. Relative to uniform columns the density
cost is at most $e^{10(i+1)M_i}$, whose log is at most
$15\cdot10^{122}i t_i$. Subtracting $10^{160}i t_i$ proves (7).
This is a pointwise comparison for each level assignment. It needs no
union bound over level assignments.

For $D_i$, all candidate sets in a radius $i$ neighborhood live on
at most $M_it_i$ indices. Listing a set of at most $M_i$ indices
in fixed order and padding makes its description unique. Counting these
lists costs at most $1000iM_i$ in the logarithm. Equation (7) then
leaves failure at most
$\exp(-(10^{150}-10^{125})i t_i)\le\xi_i\tau_i$.
Markov on the row fraction and the sum of $\tau_i$ give event
$\mathcal C$, ruling out failures at the last level by the same
integer count as for the clocks. Levels zero and one never fail by
definition. The maximum defining $h$ is an integer between $\ell$
and $L_*$, is 1-Lipschitz as a maximum of such functions, and a
failure at $(y,h(y))$ would raise its own value by at least one.
For $1\le j\le L_*$, a height at least $j$ comes from $\ell>j-1$
or a failed level $i\ge j-1$ at distance at most $i+1-j\le i$.
Thus the mass is at most $2\sum_{i\ge j-1}\xi_i\le\tau_j$, with
the sum restricted to levels present. Indeed $t_j\le Dt_i$ there
and $100(D+1)+\log2<10^{30}$, so $2\xi_i\le\tau_j\tau_i$.
Larger $j$ give the empty set.

For the scores in (13), first fix the independent comparison labels.
When their support has mass below $d$, each of the at least $4Bt_i$
independent samples on an eligible row hits it with probability at most
$t_i d\le e^{-bn/2}$. Thus the cost is at most $e^{-2bBnt_i}$,
at most $e^{-10nt_i}$. Even after the comparison factor
$\Gamma_i\le e^{4nt_i}$ the mean is at most $e^{-6n}$.
Markov at $e^{-3n}$ costs at most $m(n+1)e^{-3n}$ over eligible
pairs.

For a test $U$ let $\alpha=\mu(W\setminus U)$. With $k$ disjoint
blocks of size $s$, all blocks meeting the complement costs at most
$(s t_i\alpha)^k$ by independence between blocks. Here the score
is capped at one. In the other case at least one whole block lies in
$U$. For a fixed comparison support with intersection mass below $q$,
success of the sample constraints then requires some block entirely in
that intersection. This costs at most $k(t_iq)^s$. Only this term
is multiplied by $\Gamma_i$. The choices $(k,s)=(2,1)$ at zero
and $(4,Bt_i)$ elsewhere fit the available distinct indices. The
remainder at zero is $2e^{-9bn}\le\Delta$, and at positive levels
its log is at most $\log4+4nt_i-(19/2)b n Bt_i\le-3bn$.
This proves the means in (17).

A score integrates out the comparison labels and reads only its own
sample indices. For any fixed eligible subset use zero off the subset
and normalize by all $m$ rows. The concentration and union estimates
below permit the positive levels to meet (18) on the fixed sets
$\{\ell\le i\}$, simultaneously with $\mathcal C$, (9) at level
one, and the small-support bounds. Each of these four costs at most
$1/100$. Now $h$ uses only positive-level samples and the clocks.
Keep those samples and redraw zero independently. This permits (19)
on precisely $\{h=0\}\subseteq\{\ell=0\}$, together with (9) and
the small-support bounds at zero, three costs each at most $1/100$.
The score at a fixed positive level does not use the new lists or
the zero samples. This justifies the two separate selections.

For $\alpha\ge1/4$ in range, the slack before the $3\Delta$ and
$2\Delta$ errors is $(1-\alpha)(w(1+\alpha)-1)\ge19d/80>5d^3$,
since $w\ge99/100$. For $\alpha\le1/4$, the contribution at a
positive height $i$ is at most the lesser of $\tau_i$ and the
bound for the full eligible set in (18). Pull out $3\Delta$ and
take the geometric mean of the remaining two bounds. This gives
$\tau_{i-1}\alpha^2$ as an upper bound since
$4\log B+8\log t_i\le9t_i\le100t_i-200t_{i-1}$ for $t_i\ge10^{24}$.
Adding (19) and the final $2\Delta$ yields at most
$1.01\alpha^2+5(n+1)d^3\le1.06\alpha^2\le\alpha$.
This includes both endpoints $d,1-d$.

### 3. From the allowed lists to joint probabilities (lines 303–380, 455–469)

For (9) a window $J_0(x)$ has at most $C$ indices. Each at level
zero or one has probability at most $D\eta$ of missing a given label.
Hence the mean is at most $CD\eta=10^{-104}\le\varepsilon/4$,
and $2\Delta\le\varepsilon/4$ suffices after concentration. For any
$x\in A_y$, all $z\in A_x$ have $\rho(y,z)\le1$, so every
chosen constraint at $x$ lies in $J_{h(y)}(y)$. Nonfailure gives
the list size at heights at least two. At either lower height the
union of at most $CD$ forbidden label sets covers at most
$CD\eta$ in fraction, leaving at least $1-\varepsilon\ge e^{-t_{h(y)}}$.

The exceptional set $S$ lies in $\{h\ge1\}$, since $x\in A_x$.
At an ordinary $x$ there is a height-zero $y\in A_x$. Then all
$z\in A_x$ have height zero or one and are within metric distance
one of $x$. Thus their constraints lie in $J_0(x)$, and the two
bounds (9) leave any given label absent from at most $\varepsilon m$
ordinary lists. This last bound is needed only among ordinary positions.

For $x\in S$, among exceptional lists no larger than its list choose
$z$ of minimum height $i\ge1$. All these positions have height at
least $i$, and (10) with the row $z$ itself gives
$$
 2|S_x|\le 2m\tau_i\le m e^{-t_i}\le|\mathcal L(z)|\le|\mathcal L(x)|.
$$
Even the last position in a tie has at least half its list available.
For any subset of specified choices, conditioning in the fixed greedy
order and averaging over unspecified steps therefore bounds the
probability by the product of $2/|\mathcal L(x)|$. Every outcome
admits completion. On the two remaining sides of size
$m'\ge(1-\varepsilon)m$ the minimum degree is at least
$m'-\varepsilon m\ge m'/2$. Nonempty sets of size at most $m'/2$
see at least their size, and larger sets see every vertex, giving Hall.

I tried to break (11) by conditioning on earlier exceptional choices
that skew the number of available completions. Fix all assignments on
$S$ first. The completions then have equal weights. Given $f(x)=a$
and event $A$, exclude $S,T'$, positions whose labels miss
$\mathcal L(x)$, and remaining ordinary positions whose lists lack
$a$. Each exclusion costs at most $\varepsilon m$. In particular
the last count need not include $S$ again. Swapping with any survivor,
including $x$, preserves $A$ and all lists. The output locates
the partner at the unique occurrence of $a$, so reversing the swap
recovers the input. The count proves (11) within each fixed exceptional
assignment. Averaging uses its actual probability and requires no
uniformity across these assignments.

Peeling ordinary positions with (11), then using the greedy product,
gives the stated assignment bound for at most $\varepsilon m$ positions.
At height zero all ball positions are ordinary and
$-\log(1-4\varepsilon)\le8\varepsilon\le b/2$.
At positive height $i$, $mr_x\le2e^{t_i}\le e^{2t_i}$ also
bounds the ordinary case. Thus (12) follows from $n+1\le2n$.
For at most $K$ disjoint balls the union has fraction at most
$\Delta\le\varepsilon$. Every legal assignment puts the chosen samples
inside each actual support by symmetry of ball membership. Sum the
assignment bounds only over events with those constraints and enlarge
to independent uniform labels with replacement. Each assignment on
$p$ positions then has mass $m^{-p}$. The factors split over
disjoint balls even if sample indices overlap, because samples are now
fixed. Discard events with raw factor at least one **before** this
argument, applying it to the remaining subfamily. This justifies each
individual cap in (14), which a cap on the whole product would not imply.

The column calculation needs a lower bound, so it uses (11) directly.
Given earlier misses on disjoint balls and successes so far in a fresh
height-zero ball, the conditioning event is determined by at most
$\varepsilon m$ other positions. Summing (11) over the at most
$\eta m$ forbidden labels gives next miss probability at most
$\eta/(1-4\varepsilon)\le2\eta$ on any positive-probability history.
The new ball succeeds with conditional probability at least
$(1-2\eta)^{n+1}\ge e^{-8\eta n}\ge\sqrt d$.
Zero-probability histories already give a zero joint term. Thus in any
compatible set of at most $K$ rows the joint miss probability is at
most $(1-\sqrt d)$ to the number of height-zero rows. The mean bound
plus the error is $1-w\sqrt d+2d^3\le1-d$, since
$\sqrt d+2d^{5/2}<0.99$. No lower comparison using (14) is assumed.

## Other essential deductions

### Numerical and concentration checks (lines 99–104, 125–177)

Take $z=e^{bn/2}$. Since $n\ge10^{130}$, $(bn/4)^2\ge n$
and $n+1\le(1+bn/4)^2\le z$. In particular $C,T\le z$.
We have $\log(101/100)\ge1/101>100b$, so $z^{200}$ is at
most each of $(101/100)^n,2^n,(26/25)^n,(17/16)^n,(8/7)^{4n}$.
Also $d=z^{-2}$, $q=z^{-20}$, $\Delta=z^{-6}$, and rounding
up gives $Q\le z^{21}$ and $z^{60}\le K\le z^{61}$.
Thus $d\le\varepsilon/100$, $(n+1)d\le1/z<1/100$, and
$m(n+1)e^{-3n}\le e^{(\log2+b/2-3)n}<1/100$. Each conflict
expression on the second line of (4) is at most
$z^{61}(z^2+1)z^{-200}<\Delta$. Finally
$(n+1)Q\log m\le z^{23}$ and $\Delta K\ge z^{54}$,
so the log of the final union cost is at most
$\log2+\log z+z^{23}-z^{54}<-\log100$.
For (5), $Tn\le z^2$, $(16/17)^n\le z^{-200}$, and
$32BT^3 256^4<10^{262}\le z^3$, leaving at most $z^{7-200}$
in the last expression. The level facts follow from
$D^i\ge e^{10i}\ge i+1$, so $L_*<n$ and
$\sum_{i\ge0}\tau_i\le e^{-100}/(1-e^{-100})<1/100$.
All estimates improve or remain valid throughout the unbounded range.

For Lemma 4, form the sum of products on ordered compatible $K$-tuples.
On the stated tail event the available $X$-mass after each proper
prefix is at least $P+\Delta m=L$, since each selection deletes
at most $\Delta m/K$ mass. The reflexive conflicts exclude repetition.
Iterating this lower bound gives at least $L^K$. The expectation is
at most $P^K$ by the joint hypothesis on distinct indices and extension
to all ordered tuples of $p$'s. If $L>m$ the event is empty.
Otherwise $L>0$ and $P/L=1-\Delta m/L\le1-\Delta$, giving
$e^{-\Delta K}=E$, including $P=0$.

For fixed-level sample functions (also multiplied by fixed row indicators),
each row reads at most $Cn$ indices, each used at most $\lambda m$
times. With equality the conflict count is at most $1+Cn\lambda m$.
Disjoint coordinate sets give joint independence there. For the final
permutation, a ball meets at most $(n+1)^2$ balls including itself,
by choosing an intersection position then its center. Both counts are
within $\Delta m/K$ by (4). The permutation applications use the
joint bounds proved above. They do not assume independence.

### Matching and the graph conclusion (lines 49–123, 455–470)

The tests are fixed by $R$ before $f$, since the at most $Q$
supports after padding are each specified by $n+1$ labels. Thus
$|\mathcal U|\le m^{(n+1)Q}$. In the final experiment (14) on a
singleton and (15) bound the probability of any small row by
$m e^{-3n}$. For a given in-range test, (14) bounds compatible joint
indicators by products of the corresponding $b_{h(y)}(y,U)$.
Their mean plus $2\Delta$ is at most $\alpha$, so a violation
of (2) is in the tail from Lemma 4. The column bound above gives
the corresponding tail for a miss fraction greater than $1-d$.
The three costs $m e^{-3n},|\mathcal U|E,mE$ are each below
$1/100$. Thus one permutation satisfies all three conditions.

To challenge Lemma 3, suppose a nonempty row set $S'$ has union
mass strictly smaller than $\mu(S')$. Some column is absent, and its
at least $dm$ supporting rows are outside $S'$, giving
$\mu(S')\le1-d$. In a greedy subunion of its supports gaining at
least $q$ per step, the first gain is available since $d\ge q$.
The total mass is less than one, so $Qq\ge1$ precludes $Q$
steps. Pad with repetitions. The complement $U$ is a prescribed test
with $d\le\alpha<\mu(S')\le1-d$. At stopping, every row in $S'$
gains **strictly** less than $q$ in $U$, contradicting (2).
This checks possible equality at the gain threshold as well. Hall gives
distinct representatives and equal cardinalities make $g$ onto,
proving Theorem 2.

For $r=n+1$ in the large range, a vertex has $2m-\deg(v)<2cm=\eta m$
nonneighbors including itself. Each cross-side omission count is
bounded by this, in either part of any fixed equal split. Within a parity
class the deleted bit is uniquely recovered. For opposite parities,
equal suffixes require different first bits, and suffixes at distance
one require equal first bits. At larger suffix distance adjacency is
impossible. Hence exactly the required cube edges are specified by
closed balls. The two bijections in Theorem 2 give the prescribed
images of the parts.

For $0\le r\le10^{130}$, a minimizing bijection exists among finitely
many. The symmetric nonneighbor relation in cube coordinates includes
the diagonal and each $M(z)$ has size below $cN$.
If $uv$ is bad, the displayed two forbidden unions have total size
at most $2(r+1)cN<N$ since $rc\le5\cdot10^{-121}$ and
$c\le1/100$. The first union includes the whole closed ball of $u$.
A remaining $w$ is therefore distinct and nonadjacent to $u$.
Its old label is good against every neighbor of $u$ by the first
exclusion. No neighbor of $w$ lies in $M(u)$ by the second.
Swapping the labels makes all edges at $u,w$ good even if they have
common neighbors. At least the two ordered versions of $uv$ are
removed from the bad count. This contradicts minimality. At $r=0$
there is no cube edge and the degree hypothesis is impossible, as it
is whenever $cN\le1$. The two dimension ranges meet without a gap.
This proves the precise Theorem 1 and its affirmative implication with a
single positive constant.

## Premises and source boundaries

- **Local premises.** I found no consumed native claim, ledger row,
  standing-dependent conclusion or batch dependence. The statement and
  question are targets. Theorem 2, Lemmas 3 and 4, and all intervening
  constructions were checked here before use. No external assumption
  about a formalization or a prior verdict enters the proof.
- **Matching criterion, claims checked.** P. Hall, *On Representatives
  of Subsets*, J. London Math. Soc. 10 (1935), 26–30, supplied edition
  `hall.pdf`, §2 on pp. 26–27 and Theorem 1 on p. 27. For a finite
  indexed family of subsets, repetitions allowed, if every choice of
  $k$ indices has union of size at least $k$ for each
  $1\le k\le m$, one can choose one distinct representative per
  index. This applies to remaining allowed lists on the unused labels
  and to the final $H_y$ on the columns. I checked the source statement,
  without reviewing the paper's full proof. Independently, the finite
  version follows by induction. Match any proper nonempty tight subfamily
  first. Its union can be removed from the rest because applying the
  criterion with that subfamily adjoined leaves the necessary sizes.
  If no such tight family exists, fixing any representative and deleting
  it elsewhere costs at most the unit of slack for every remaining
  nonempty subfamily. Empty and singleton families are immediate.
- **Elementary estimates.** Markov's inequality and the finite union bound
  are given in `subject.md`, lines 32–35. They follow by taking expectations
  in $t1_{\{X\ge t\}}\le X$ for $X\ge0$ and $t>0$, and in
  $1_{\cup A_j}\le\sum_j1_{A_j}$. The uses here have
  positive thresholds, finite spaces and no independence requirement
  for a union. The square-sum estimate is the elementary Cauchy–Schwarz
  inequality. Exponential and logarithmic bounds above follow by convexity
  or by integrating $1/x$.
- **Reading limits.** The original problem publication and website, the
  cited bipartite packing comparison, the Ramsey paper, the switching
  paper, the research note and the other manuscript were unread. Their
  priority, historical, comparison and method-attribution statements
  remain unchecked. No theorem from them is needed for the argument
  given here. In particular the moments and switching estimates have
  direct proofs. Formulation fidelity is to the supplied Statement and
  Claim. The conventions matter. A complete graph with $2^r>1/c$
  meets the degree bound but cannot contain an induced spanning cube
  for $r\ge3$. If degree counted parallel edges with multiplicity,
  two disjoint pairs with enough parallel edges would have arbitrarily
  high degree on four vertices and no spanning square.

## Checklist verdicts

1. **Quantifiers and scope — passes.** Every integer dimension is covered
   with the given strict degree bound. No almost-all substitution or omitted
   exceptional set remains. The top integer count, height tails, treatment
   of $S$, and the two endpoints for $\alpha$ were checked above.
   No liminf or limsup claim is used.
2. **Circularity and termination — passes.** The clocks, hidden sequence,
   positive samples, zero samples, first permutation and final matching
   occur in that order. The supports used to define the tests range over
   all tuples in advance. Greedy steps use a finite order or a positive
   mass increment. The minimum bad-edge count is attained. No induction
   assumes its conclusion or its own termination.
3. **Model and convention changes — passes.** The independent experiment
   supplies an upper comparison by assignment counting on disjoint balls.
   No convergence of a relaxed system is invoked. The parity mapping
   transfers actual edges and bijections. Classification of axiom-system
   extensions by model class is inapplicable.
4. **Finite and statistical overreach — passes.** No tests on finitely
   many examples or heuristic averages establish a universal assertion.
   Overlapping samples are handled by conflict counts. Permutation
   dependence is handled by switching and joint bounds. Each probabilistic
   selection has total failure probability strictly below one.
5. **Uniformity — passes.** Bounds (4)–(5), the level sums and test counts
   were checked for arbitrary $n\ge10^{130}$. All constants are absolute.
   All probability sums and exchanges are finite apart from domination
   by an explicit convergent geometric series.
6. **Extremal conclusions — passes.** The finite minimum, maxima, least
   level and greedy choices exist in their stated domains. Degree and
   support thresholds were checked in their original counts or fractions.
   Optimality of $c$ and any limiting extremum are inapplicable.
7. **Consequences and composition — passes.** Both omission directions,
   inventory sizes, sample laws, realizability of every greedy completion,
   prescribed parts in the large range and the existence of a spanning
   subgraph for all dimensions are accounted for. No essential clause
   remains conditional on an unchecked component.
8. **Computation — inapplicable.** No numerical enclosure, exhausted cap,
   periodic window, executable test leg, failure exit or certificate is
   used. Parameter inequalities were checked analytically.
9. **Reproduction — inapplicable to code.** There are no rerun claims,
   generated tables or cache-based gates. The independent mathematical
   checks and explicit adverse examples are retained above.
10. **Source and verdict fidelity — passes for consumed statements.**
    The theorem statements match the supplied extraction and the two Hall
    applications match the source. The unverified background claims are
    separated above. No earlier verifier ruling is quoted in the subject.
    Verdict words are written in full.

## Verdict and grading

**Mathematical verdict.** The outcome is **refutation-failed** for the
full written proof of Theorem 2, its use
in Theorem 1 together with the small-dimension argument, and the affirmative
answer to the extracted Problem 1035 under the simple graph convention.
I found no counterexample, unsupported essential deduction or numerical
exception. The reading limits above apply. This is a mathematical review
only. An independent grader must assess the report and independence.
