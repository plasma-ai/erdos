---
name: problems/additive_combinatorics/E0819/claims/evidence/verify/whole_claim/grade
title: "Grade of the written review of Problems 819 and 840"
desc: |
  PASS for the three refutation-failed verdicts on Davis's written argument
  for Problems 819 and 840. No repair required.
created: 2026-12-22T04:51:02Z
updated: 2026-12-22T04:51:02Z
---

# Grade of the written review of Problems 819 and 840

***

Graded 2026-12-22 04:45:28 UTC. The subject was frozen 2026-12-22 04:35:35
UTC. The reviewed report is `review.md`, examined by the reviewer as of
2026-12-22 04:42:03 UTC. All short file names below are relative to this
packet.

| Result | Contract grade | Mathematical verdict | Coverage |
| --- | --- | --- | --- |
| Shared realization | **PASS** | **refutation-failed** | Every fixed finite probability vector, nonnegative real weights including zeros, actual integer sets at every sufficiently large length |
| Problem 819 | **PASS** | **refutation-failed** | Both bounds for the leading term with the exact floor, repeated summands and inclusive cutoff |
| Problem 840 | **PASS** | **refutation-failed** | Universal family upper limit and a matching limit attained through every large integer length |

## Subject, independence and contract

I am the independent grader, GPT-6, in a fresh context distinct from the
author and the independent adversarial reviewer, also GPT-6. I took no part in
developing the proof or the report. The reviewer's separation rests on the
explicit fresh-context account in `review.md`, which records the refutation
charge, unchanged read set, no prior use or authorship and no excluded
exposure. The supplied extraction matches those boundaries. I read only
`verification.md`, `subject.md`, `review.md`, `README.md`, `sparse.md`,
`packing.md`, `lifting.md` and the three supplied pages of `jy.pdf`. No
outside assessment, advocacy or contact informed this grade. I rely on the
supplied freeze for provenance.

I compared the following sections as extracted in `subject.md`.

- `wiki/problems/additive_combinatorics/E0819/_index.md` lines 24–26 and
  `wiki/problems/additive_combinatorics/E0819/claims/2026_12_11_davis.md`
  lines 31–35.
- `wiki/problems/additive_bases/E0840/_index.md` lines 25–32 and
  `wiki/problems/additive_bases/E0840/claims/2026_12_11_davis.md` lines 35–41.

The proof is the specified 11 December 2026 version of *Sharp asymptotics for
the Erdős–Freud sumset problems* under
`research/erdos-819-quasi-sidon/sharp/`, all four named Markdown files in the
supplied cut. The omitted editorial paragraph and historical digit link supply
no inference.

The two claims have separate restatements, premises, weak steps, serious
attempted refutations and verdicts. The report answers all ten
problem-specific items, seven canonical modes and twelve named patterns for
each claim, with reasons for inapplicability. The shared lemma is audited
within both applications, at full vector generality in the 840 column. Its
separate derivation and multiplicity attack cover the common foundation. There
is no numerical certificate, statistical sample, independent program or rerun
claim. The proof and its checks are mathematical. No standing quotation
appears in the supplied subject. I found no consumed native L-claim, pending
ledger premise or cycle. I grade prime supply and the shared construction
first, then the two independent applications. No finding depends on the other
application's verdict.

## Outside premises

I checked the statement and application of Johnston and Yang, arXiv
2204.01980v2, `jy.pdf` p. 2, Corollary 1.3 (1.6), including the typeset
radical. For $x\ge2$ $|\pi(x)-\operatorname{li}(x)|$ is bounded by
$9.59x(\log x)^{0.515}\exp(-0.8274\sqrt{\log x})$. After division by
$x/\log x$ the bound tends to zero. The logarithmic integral has derivative
$1/\log x$ above 2, giving the asymptotic used. Subtract at $H,2H$ to get
$(1+o(1))H/\log H$ primes up to endpoint choices. The incompatible $\pi(x)-x$
in (1.9) is unused. The full proof of (1.6) lies outside the packet.

I also checked the report's elementary replacement. Iterating the
central-binomial bound for primes above $\lceil m/2\rceil$ gives
$\theta(m)\le(2m+O(\log m))\log 2$. Each prime power contributes at most one
logarithm of its prime in $\binom{2H}H$. The total for primes up to
$\sqrt{2H}$ is at most $\sqrt{2H}\log(2H)$. Larger primes through $2H/3$ cost
at most $\theta(\lfloor2H/3\rfloor)$, and those from just above $2H/3$ through
$H$ have zero valuation. Comparison with $4^H/(2H+1)$ leaves at least
$(2/3)H\log 2-O(\sqrt H\log H)$ in log weight above $H$. This proves the
necessary lower bound independently of (1.6).

The remaining standard facts are used within the permissions of `subject.md`.
The field groups are multiplicative groups at primes. Both Chinese remainder
applications have pairwise coprime moduli as checked below. The lattice index
argument is independently replaceable by the integral calculation below.
Compactness, product convergence and regularity apply to probability measures
on compact intervals or their square. The direct smoothing check also avoids
needing subsequential measure convergence. I found no unsupported essential
premise.

## Shared realization

For fixed $L\ge1$, $w_i\ge0$ of sum one on $0,\ldots,L-1$, zero elsewhere, put
$\lambda=\|w*w\|_\infty$ on the integers. The convolution has mass one on at
most $2L-1$ indices, so $\lambda\ge1/(2L-1)$. I verified both limits
$|A_N|/\sqrt N\to\sqrt{2/(L\lambda)}$ and $2|A_N+A_N|/|A_N|^2\to1$.

**Digits and differences.** With $t$ fixed, one of $u^3$ pieces supplies
$\gg u^5/\log u$ primes, enough for $2(t-2)u\binom t2$ positions. Each radix
$p_j-1$ is even and below twice any chosen odd prime. Thus none is divisible
by any chosen prime, and the mixed coordinate and prime coordinates specify a
unique residue by the Chinese remainder theorem. The mixed coordinate
distinguishes all digit tuples. In particular $n^2/Q=\prod_j(1-1/p_j)\le1$
tends to one.

I checked the carry order against competing retained inputs. Two special
labels have a nonzero multiplier except at residue $r_j-1$. With one special
label the two zero rows expose both special digits, and excluding the top
ordinary digit at the first zero makes the comparison $z_a<x_a$ exact even
before the incoming carry is known. The tail then determines the last ordinary
digit for any remaining prefix. Only predecessor references wrap. With two
ordinary labels, adjoining zero and translating by a common multiple preserves
the required divisibility. Thus $c=B/(A-B)$ is integral, including either
possible zero coefficient. For differences $v+w=hr$ the successor observation
forces $v\equiv-ch(r-p)\bmod p$. With margin $E=(K+2)(1+|p-r|)$, $K>|c|$, any
other representative exceeds $r-2E$ in magnitude. The small representative
forces $h=0$ by the bound on $w$, hence both changes vanish. The $O_t(u)$
exclusions of fraction at most $O_t(u^{-3})$ each, plus one spoiled retained
pair per excluded input at worst, cost $o(Q)$.

Swapping $x_j$ and $r_j-1-y_j$ at a private position preserves the integer
digit difference and prime difference and cannot affect other blocks. This
gives the factor $(r_j+1)/(2r_j)\le3/4$ at each private position. A zero
coordinate gives the repeated-label bound $Q/u^8$. Since
$Q/\varphi(Q)\le1+\log_2 Q$ and $\log Q=O_t(u\log u)$, both are
$o(\varphi(Q))$. The reviewer's second-moment challenge is genuine. The
exceptional complementary digits support multiplicities multiplying by $r_j$
at a cost of probability $1/r_j$ each. A diverging mean multiplicity seen by
an input pair coexists with vanishing exceptional fraction.

**Placement and deletion.** A label pair contributes at most one edge per
exact sum. Conditional on the common unit, the two possible low sums at
residue $r$ have counts $r+1,Q-1-r$, totaling $Q$. Thus the individual
probability is at most $\lambda/Q$ and the mean count at most
$g=\lceil\binom t2\lambda\rceil$. Only $O(t^3)$ overlapping label-pair
covariances remain. Mean absolute deviation bounds the expected excess by
$O(t^{3/2})$ per sum, with absolute constant.

I checked adaptive witnesses before deletion. For a base edge with entries
$x,y$ the necessary congruence is membership of
$U(x-y)+b_i-b_j-b_{i'}+b_{j'}-\delta$ in $U(A_{i'}-A_{j'})$. This single event
covers every choice of the other entries. Changed ordered labels leave a
coefficient of absolute value one or two, giving at most two preimages per
residue. For unchanged labels and $0<|\delta|<B$ the unit equation has at most
$\gcd(\delta,Q)\le B$ preimages. For unchanged labels and zero shift, modular
uniqueness of the witness edges forces both to equal the base edge. Hence
nontrivial witnesses cost $o_{t,B}(Q)$ in expectation. Allowing the base edge
as one witness ensures matching within buckets as well as the sole common
bucket property. Randomizing the origin costs a fraction $1/B$ for last
positions. The union of losses has some realization at most their summed
expectation. Relative to $(tn)^2/2$, the retained fraction is at least
$(1-1/B)(1-1/t)-O(LQ/(n^2\sqrt t))-o_{t,B}(1)$.

**Lift and recovery.** Once the slot row is deleted, the summed row and
position row isolate the two $T$ columns. No other bucket is incident to both
ends. For each side at most $2(|V|-1)$ rows must use that side, within its
$b-1$ available columns. The resulting permutation specialization proves each
determinant polynomial nonzero. Their product admits an integer nonzero
evaluation by successive univariate root bounds.

Take $d=2b+1$, $D$ divisible by $d!$ and every nonzero absolute edge
determinant. Any common prime divisor of two $p+jD$ divides $D$ since
$d!\mid D$, impossible for $p\equiv1\bmod D$. For retained rows $Wu=\Lambda z$
gives $z-Wu\in D\mathbb Z^{2b}\subseteq W\mathbb Z^{2b}$ by the adjugate. Thus
$z=Wy$ integrally and the kernel is exactly $(pI+J)\mathbb Z^{2b}$ with
$J=W^{-1}\operatorname{diag}(jD)W$ integral. Nonzero kernel differences have
sup norm at least $p-H$ for the fixed row-sum bound $H$.

Unreduced signed rows total $T_v$ and are $O(p)$ for the fixed graph. The
normalized point differs from $h_v+T_v/p$ by at most $K/p$. The chosen margin
exceeds both $2K$ and $H$. It confines points to their intervals, rules out
kernel differences and resolves a possible adjacent exact sum. The integer
part of $S/P$ identifies the bucket even with a carry. Its slot value is below
$gq^2\le p$ and recovers the oriented scalars and slot. The position row
reveals the left $T_v$ before edge identification. Then
$\lfloor S/P-T_v/p\rfloor$ is exact because the right variable is interior by
more than the combined error. Sum and slot determine the edge, allowing all
offsets to be subtracted and both linear inputs decoded.

**Set size and all lengths.** With $P=\prod_{j=0}^{2b}(p+jD)$ and fixed margin
$C_0$, each vertex has $F=\lfloor\sqrt{p/g}\rfloor(p-2C_0)^b\sim\sqrt{P/g}$
choices. For $m=tnF$, $a=|A|$, the recovered edge sums give
$$
 2|E|/(tn)^2\le 2|A+A|/m^2\le (a/m)^2+a/m^2\le1+1/m .
$$
This forces $a/m\to1$ even with repeated formal images. Translation by one
puts the set in $[1,LQP]$. In $a/\sqrt N$ the remaining factors are
$n/\sqrt Q$, $t/\sqrt{Lg}$, $F/\sqrt{P/g}$ and $\sqrt{LQP/N}$. The second
tends to $\sqrt{2/(L\lambda)}$ since $g/t^2\to\lambda/2$. For a fixed graph
the product ratio $P(p+D)/P(p)=(p+dD)/p$ tends to one. The largest fitting
product therefore controls every sufficiently large $N$. Choose $t,B$, then
$Q$ and graph, then a threshold controlling all larger lengths for that graph.
Increasing the thresholds for decreasing errors makes the other factors tend
to one without uniformity across graphs.

## Problem 819

The one-cell law gives $\lambda=1$. At $M=\lfloor N/2\rfloor$ the set has
$a\sim\sqrt{2M}\sim\sqrt N$ and $(1/2+o(1))N$ sums, all in $[2,2M]$. The upper
endpoint equals $N$ for even $N$ and $N-1$ for odd $N$. With
$k=\lfloor\sqrt N\rfloor$, even the worst deletion of $r=a-k>0$ points removes
at most $r(2a-r+1)/2=o(N)$ sums by counting affected pairs. A deficit can be
filled within $[1,M]$ eventually. The finite maximum is at most $k(k+1)/2$,
giving the matching limit $f(N)/N\to1/2$. No second term is covered.

## Problem 840

The claim concerns families $A_N\subseteq\{1,\ldots,N\}$ with
$n=|A_N|\to\infty$ and $|A_N+A_N|\sim\binom n2$. In this limit both
normalizations $\binom n2$ and $n^2/2$ are equivalent. Doubles stay in the
sumset. The infimum $C$ over nonnegative mass-one densities supported on
$[0,1]$ uses the essential peak of their zero-extended convolution squares.
Mass on $[0,2]$ and the uniform example give $1/2\le C\le1$.

The triangles for cells of width $1/L$ have height $1/L$ before weighting. At
knot $(k+1)/L$ the weighted sum equals $L(w*w)_k$. Linear interpolation gives
peak $L\lambda$. Conversely smoothing any density of finite peak $D$ by a
continuous probability bump on $[0,\eta]$ averages its convolution square
against the bump's convolution square. Compression multiplies the peak by at
most $1+\eta$. For the resulting continuous density, cell averages converge
uniformly up to endpoint conventions and the peak error is at most twice the
uniform error by factoring the convolution difference. Thus $C=\inf L\lambda$.
Choose vectors within $1/j$ of the infimum and separate increasing thresholds
controlling both family ratios to $1/j$ for all later lengths. The last
eligible index tends to infinity, giving $n/\sqrt N\to\sqrt{2/C}$ for one
quasi-Sidon family through all large integers. Halving and shifting the
support gives $C_1=2C$. The substitution $x=s\sin^2\theta$ gives peak $\pi/4$
for $1/(2\sqrt x)$, with a truncated integral above $s=1$. The plateau
persists before compression on $[2\eta,1]$ for small $\eta$, justifying
approximation to that peak and coefficient $\sqrt{8/\pi}$.

For any such family the sum count bounds $n/\sqrt N$ since there are at most
$2N-1$ sums. At any positive cluster value $c$, pass to weakly converging
empirical measures. Product convergence follows by uniform approximation by
sums of products. Keeping one unordered pair per sum discards at most
$2(\binom{n+1}2-|A+A|)=o(n^2)$ ordered pairs. For each fixed continuous
nonnegative test the retained mass is bounded by the grid sum with weight
$2/n^2$. Its limit is $2/c^2$ times the Lebesgue integral. Regularity gives
domination of the limit convolution, including for a singular original limit
measure. Smoothing and compression give $C\le(1+\eta)2/c^2$, hence
$\limsup n/\sqrt N\le\sqrt{2/C}$. Concentrated repetitions do not evade this
bound. For the report's fixed Lipschitz smoothing kernel the grid error in the
unnormalized sum is uniformly $O_\eta(1)$ by integrating over each mesh cell,
and discarded mass costs $o(1)$ at that fixed width. Only then does the width
decrease.

This grade covers the family formulation. It gives no finite-length
extremizer, minimizing density or numerical evaluation of $C$. It concerns
only the frozen written proofs and review. It makes no assertion about
formalization, other versions, public status or subsequent filing.
