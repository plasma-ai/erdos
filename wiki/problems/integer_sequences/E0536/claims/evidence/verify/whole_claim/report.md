---
name: problems/integer_sequences/E0536/claims/evidence/verify/whole_claim/report
title: "Independent written review of Problem 536"
desc: |
  Review of Wang's written proof of the density assertion in Problem 536.
created: 2026-12-22T05:01:40Z
updated: 2026-12-22T05:01:40Z
---

# Independent written review of Problem 536

***

## Subject

- **Reviewer** — Independent mathematical reviewer (GPT-6), in a fresh context,
  with no part in producing the claim, the proof or its supporting material.
  The charge was to refute the entire density claim.
- **Freeze** — 2026-12-22 04:33:26 UTC. Examined on 2026-12-22 at 04:37–04:41
  UTC. The supplied `subject.md` fixes the Statement of
  `wiki/problems/integer_sequences/E0536/_index.md` and the Claim
  of `wiki/problems/integer_sequences/E0536/claims/2026_07_14_wang.md`.
- **Written proof** — Shouqiao Wang, *A Proposed Complete Solution to Erdős
  Problem 536*, July 22 manuscript at the August 2, 2026 revision,
  [536/paper.pdf](https://github.com/ShouqiaoW/erdos/blob/d28713ac8245ca86a686b8c67370a8d19d81b242/536/paper.pdf),
  supplied as `wang.pdf`, pp. 1–33. The target is Theorem 1.1, including the
  upper-density consequence in the claim. The scope excludes a finer estimate
  and any claim about execution of the companion program.
- **Inputs and method** — The three literature inputs are identified below. The
  independent checks, including all necessary finite arithmetic, are
  mathematical derivations in this report. They require no program, data output
  or rerun.

### Independence and read set

I read only the supplied extraction and its frozen materials. The allowed and
actual reading was `subject.md`, `verification.md`, the complete `wang.pdf`,
`wang.py.txt` as inert text (`536/numerical_verifier.py` at the same revision),
`pnt.pdf` pp. 1–2, `bt.pdf` p. 1 and `cap.pdf` pp. 1–3. The reviewed text was
the supplied freeze throughout. I used no repository checkout, network, author
discussion, prior verdict, sibling assessment, private advocacy or outside
search. I saw no excluded material. No supplied code was run. The dates of the
external manuscript and its repository provenance come from the freeze, without
a separate repository-history check.

## Restatement

For every real $\epsilon>0$ there exists $N_0$ such that for every integer
$N\ge N_0$, each subset of the positive integers through $N$ with no **three
distinct** members whose three pairwise least common multiples coincide has
fewer than $\epsilon N$ members. Equivalently the maximum $f(N)$ over those
subsets has $f(N)/N\to0$. The maximum exists because there are finitely many
subsets and the empty set qualifies. Consequently every
$A\subseteq\mathbb N_{>0}$ with $\limsup_N |A\cap[1,N]|/N>0$ contains such a
triple. This is the definite little-oh question. No assertion about the optimal
rate, a uniform bound in translated intervals or upper Banach density is
needed.

## Premises and source interfaces

I found no native claim used, including in the last implication. There is no
standing row to consult, pending dependency, batch order or additional
conjectural hypothesis. Definitions of the monoids, extremal families and
probability spaces require no existence theorem beyond finite selection,
elementary series, ordinary integration and standard elementary probability. I
checked the external interfaces as follows.

**1. Johnston and Yang, arXiv:2204.01980v2**, `pnt.pdf` pp. 1–2, Corollary 1.3,
(1.6). **Claims checked**. I use the preprint’s estimate without reconstructing
its analytic proof. For real $x\ge2$, counting primes $\le x$, it gives
$$
|\pi(x)-\operatorname{li}(x)|\le 9.59x(\log x)^{0.515}
\exp(-0.8274\sqrt{\log x}).
$$
I use only (1.6). The unrelated (1.9) in this version prints $\pi(x)-x$, which
would be incompatible with (1.6) for large $x$.

Write $R(t)=\pi(t)-\operatorname{li}(t)$. For $t\ge 3$ absorb the log power
into the exponential to get $R(t)=O(t e^{-c_0\sqrt{\log t}})$ for some
$0<c_0<0.8274$. Summing a weight $g$ over $(3,x]$ gives
$$
\int_3^x \frac{g(t)}{\log t}\,dt+
g(x)R(x)-g(3)R(3)-\int_3^x g'(t)R(t)\,dt .
$$
Primes through 3 contribute a constant. For $g(t)=1/t$ the main term is
$\log\log x$ up to a constant. The remaining integral has an absolutely
convergent tail bounded by a constant times
$\int_{\sqrt{\log x}}^\infty 2u e^{-c_0u}\,du$, hence $O(e^{-c\sqrt{\log x}})$
with a smaller $c>0$. The terminal term satisfies the same estimate.
Subtracting $\sum_{p\le x}1/[p(p+1)]$ changes the constant and costs $O(1/x)$
in the tail. This proves (2.2)–(2.3). For $g(t)=\log t/t$ the main term is
$\log x$ up to a constant. The tail now has an extra factor at most $1+u^2$,
still integrable, and the terminal error is bounded. Changing the denominator
from $p$ to $p-1$ adds a bounded sum dominated by $2\sum_{n\ge2}\log n/n^2$.
Thus (2.4) holds even with additive error $O(1)$.

**2. Yamada, arXiv:2312.16090v1**, `bt.pdf` p. 1, (1) and attribution below
(2). **Claims checked**. This is a secondary statement of the
Montgomery–Vaughan result, with no proof inspection of their original. For
coprime positive integers $k,a$, positive real $x,y$ with $y>k$, the count in
$(x,x+y]$ in residue $a\bmod k$ is less than $2y/(\varphi(k)\log(y/k))$. Take
$k=a=1$, $\varphi(1)=1$, $y=h$. This covers all primes and every $2\le h\le x$
in (2.5). I also checked the upper bound needed in Lemma 5.1 directly from
(2.2) below. No estimate in the regime $h>x$ is needed.

**3. Ellenberg and Gijswijt, arXiv:1605.09223v1**, `cap.pdf` pp. 1–3, Theorem
4. **Proof verified for the consumed specialization**. Over $\mathbb F_q$, with
coefficients summing to zero and last coefficient nonzero, if the only
solutions in $A^3$ of $\alpha a_1+\beta a_2+\gamma a_3=0$ are diagonal, the
bound is $3m_{(q-1)n/3}$, where exponents in each variable are at most $q-1$
and total degree is bounded by the subscript. Here $q=3$, $n=H\ge1$ and all
coefficients are 1. Equality of any two variables forces all three equal.
Otherwise $a,b,-a-b$ are exactly the line with initial point $a$ and direction
$b-a\ne0$.

To check the degree cut when $3\nmid H$, take $d=\lfloor4H/3\rfloor$. The
reduced monomials span all functions by the point indicators
$\prod_i(1-(x_i-a_i)^2)$ and dimension $3^H$. The degree-$\le d$ space
supported on $-A$ has dimension at least $m_d-3^H+|A|$. A member of maximal
support has support at least this dimension, since a nonzero member vanishing
there could otherwise enlarge it by addition. Its matrix $P(a+b)$ on $A^2$ is
diagonal and has rank equal to that support size, since $2a=-a$. Expansion
assigns each term to a monomial of degree $\le d/2$ on one side, giving rank at
most $2m_{d/2}$. Reversing exponents $e_i\mapsto2-e_i$ sends degrees $>d$ to
degrees $\le2H-d-1<2H/3$. These inequalities prove the specialized theorem with
all rounding accounted for. For $0<t<1$ each counted monomial contributes at
least $t^{2H/3}$ to $(1+t+t^2)^H$. At $t=1/2$ the resulting base is
$(7/4)2^{2/3}=3\kappa$, with $\kappa^3=4(7/12)^3=343/432<1$. The minimum
notation in Proposition 2.3 is harmless since the base diverges at zero and is
3 at one. The argument needs only the exhibited value.

The historical references and the manuscript's original textbook citations are
not additional mathematical premises. The three supplied sources cover the
analytic and cap-set inputs at the strength actually used.

## Checks on the reductions

**Integers and cutoffs (pp. 2–6).** At each prime the three pairwise maxima
coincide exactly when the largest exponent occurs at least twice. With common
lcm $L$ this makes the deficiencies in $L/c,L/b,L/a$ pairwise disjoint, and
$abc/L^2$ has the smallest exponent at each prime. Multiplying gives (2.1).
Conversely multiplication by a common positive integer scales every lcm,
whether or not it shares primes with the factors. Pairwise coprime petals give
common lcm $txyz$. Distinctness is a separate hypothesis and is supplied by
injectivity when cubes are used.

For finite $P$ write an integer uniquely as a $P$-free cofactor times a
$P$-monoid element. Each fixed cofactor preserves distinctness and equal lcms
on lifting, so summing individual maxima gives an upper bound. I tested
simultaneous jumps of the two functions in (3.5) by avoiding Stieltjes endpoint
conventions. Put $b_P(0)=0$ and $\Delta_n=b_P(n)-b_P(n-1)$ for positive
integers. The exact sum in (3.4) is $\sum_{n\le N}\Delta_n A_P(N/n)$ and the
corresponding integral without $\delta_P$ is $\sum_{n\le N}\Delta_n(N/n-1)$.
Inclusion–exclusion gives $A_P(t)=\delta_Pt+O_P(1)$ including integer $t$. The
error is $O_P(\sum\Delta_n)=O_P(b_P(N))$. Bounded exponent choices give
$b_P(T)\le (1+\log T/\log2)^{|P|}$, hence both convergence of the weighted
integral and negligible error after division by $N$. Substituting $T=N/t$
proves (3.3) with $P$ held fixed.

**Unit exponents.** In each $q$ remove only primes of $E$ of valuation exactly
one. The remaining $m$ has valuations zero or at least two there, so the
removed support is in $R=E\setminus\operatorname{supp}(m)$, and the description
is reversible. For fixed $m$, pairwise lcms are $m$ times the products over
pairwise unions. Integrating the upper bound by section maxima is legitimate by
nonnegativity. Changing variables $T=mx$ gives $I_R^{\rm sf}/m$ because no
support product is below 1. The empty support has product 1. Expanding
$Z_R=\prod_{p\in R}(1+1/p)=\sum_S1/d(S)$ shows $0\le I_R^{\rm sf}/Z_R\le1$ by
integrating the full prefix. It also gives independent inclusion probabilities
$1/(p+1)$ in $\mu_R$.

For $W(m)=\delta_P Z_R/m$ the factors outside $E$ sum geometrically to 1. At
$p\in E$ the zero mass is $(1-1/p)(1+1/p)=1-p^{-2}$, and the remaining mass is
$(1-1/p)\sum_{k\ge2}p^{-k}=p^{-2}$. Thus the integral bound is the expectation
of the normalized capacity, at most $I_E^{\rm sf}/Z_E+\sum_{p\in E}p^{-2}$.
There is no need for a maximizing family that works at several cutoffs.

**Words.** Nonempty, pairwise disjoint petals disjoint from the common support
make two words differing in a coordinate distinct. In any line a coordinate is
constant or traverses all three symbols, so every pair in the line has the same
union there. Taking unions over coordinates proves the cap-set implication in
Lemma 4.1 for every cube, including lines with some zero direction coordinates.

## Weakest steps and independent derivations

### 1. A cutoff chosen jointly with the cube (Proposition 4.2)

I tried allowing the maximizing family to change adversarially at every support
product. Write $d=d(S_\omega)$, $D=\max_\tau d(S_\tau)$ and $G$ for the
geometric mean. Then $d\le D\le e^{2\zeta}d$. Independently sample $U$ uniform
in $(0,1)$ and use $x=D/U$ for **every** word. For one word conditional on the
cube, this law has density $D1_{x\ge D}/x^2$. Replacing $D$ with $d$ costs
precisely $1-d/D$ in total variation distance, by integrating the smaller
density on $[D,\infty)$. The cost is at most $2\zeta$. Now replacing the word
support distribution by $\mu_R$ costs at most $\epsilon/2$ since the kernel
$d/U$ is identical given the support. This gives exactly $\Pi$, with mass
element $1_{x\ge d}\,dx/(Z_Rx^2)$ on each support. Thus one common cutoff works
even for the worst measurable choice of extremizer.

The manuscript uses a different tilt. I checked its constants too. The
cube–cutoff measure has mass $E(G/D)\in[e^{-\zeta},1]$. On a given word fibre,
its unrestricted weighted mass is $\theta G_\omega(S)/Z_R$ with
$\theta\in[e^{-\zeta},e^\zeta]$, including empty fibres by assigning
$\theta=1$. For $0\le\zeta\le1$, convexity gives
$e^\zeta-1\le(e-1)\zeta\le2\zeta$ (the exponential series gives $e<3$). Above
$e^{2\zeta}d$ the integrated absolute error is at most $\epsilon+2\zeta$ since
$E_{\mu_R}G_\omega=1$. In the strip from $d$ to $e^{2\zeta}d$ the two masses
are at most $1-e^{-2\zeta}\le2\zeta$ and $e^\zeta(1-e^{-2\zeta})\le6\zeta$.
Below $d$ both vanish. Normalization adds at most $1-e^{-\zeta}\le\zeta$ to the
variation norm. Halving the final norm gives (4.14).

There are finitely many prefixes, so a fixed tie order gives measurable $F_x$
with $|F_x|=A_R^{\rm sf}(x)$. Integrating the event $S\in F_x$ against $\Pi$
yields $I_R^{\rm sf}/Z_R$ exactly. Its word average under the common cutoff is
bounded pointwise by $3\kappa^H$. The word-by-word error is averaged, with no
factor $3^H$. This proves the transition even though $F_x$ need never be
nested.

### 2. A lower bound on the probability of the profiled event (Section 5)

**Scale and atoms.** Put $\vartheta=1/200$, $u_p=\log p/T$, $s_p=-\log u_p$,
$\lambda=(1-\vartheta)\log T$. In the band $e^{T^\vartheta}<p\le e^T$ the
weights are in $(T^{\vartheta-1},1]$ and depths in $[0,\lambda)$. Take $\eta>0$
tending to zero with $\log(1/\eta)=o(\log T)$ and $w=\eta/T$. In particular
$w/T^{\vartheta-1}\to0$ and $e^{-cT^{\vartheta/2}}=o(w^A)$ for every fixed
$A>0$. I use both conditions in (5.5). The abbreviated $T^{-o(1)}$ alone would
also allow $\eta=1$.

For any interval of length $\le C_0w$ in the closed weight band, enlarging it
to length at least $w$ if necessary is possible with left endpoint
$r\ge\inf I/2$, still within the band. With right endpoint $s$, put $x=e^{Tr}$
and $h=x(e^{T(s-r)}-1)$. Then $h\asymp_{C_0} x\eta$, $h\le x$ eventually and
$\log h=Tr+\log\eta+O_{C_0}(1)\ge T\inf I/4$ eventually, hence $h\ge2$.
Counting $(x,x+h]$ and perhaps one left atom, and dividing by $x$, gives
$O_{C_0}(w/\inf I)$ by (2.5). Independently, (2.2) at the original endpoints
gives an upper bound
$\log(\sup I/\inf I)+O(e^{-cT^{\vartheta/2}}+e^{-T^\vartheta})$. This handles a
singleton too. The change to $1/(p+1)$ costs $O(e^{-T^\vartheta})$ on the whole
band. For $0<r_0\le t\le r_1<1$ and fixed $c_0>0$ the endpoints $t,t+c_0w$
eventually lie inside the band. Subtraction yields
$\log(1+c_0w/t)+o(w)=c_0w/t+o(w)$ uniformly, including closed endpoints. The
lower estimate would fail for arbitrary intervals of length *at most* $c_0w$.
It is used only for fixed length $w/4$.

**Parameters.** For $a=23/25$, $a_0=24/25$, $\alpha=8/25$, $q=3\alpha=a_0$,
$R_0=75$, one has $\alpha R_0=24$ and $(a_0-a)R_0=3$. Thus
$3\lfloor\alpha s\rfloor\ge as$ for every real $s\ge R_0$. Integrating the
geometric expansion of $2/(1-z^2)$ from 0 to $1/2$ shows
$$
\log 3>1+1/12+1/80+1/448+1/2304
=88583/80640>549/500.
$$
The last cross-product gap is $20140$. Therefore
$a(1-\vartheta)\log3>2512773/2500000>1$ and $1/\log3<a<a_0<1$. Both strict
bounds matter for the second moment.

**Poisson comparison.** Each active label has probability $h_p=1/[3(p+1)]$.
Even at $p=2$ the four together have probability at most $4/9$. The three
labels visible in a given state give probability $3h_p=1/(p+1)$, independently
across primes. Independent Poisson counts of mean $h_p$ for each label differ
from the categorical law at one prime by at most $16h_p^2$ in total variation
distance. Indeed, writing $v=4h_p$, the empty-atom absolute error is at most
$v^2/2$, the sum over singletons is at most $v^2$, and the remaining mass is at
most $v^2/2$ by the second factorial moment. Halve the sum. A product coupling
then costs $O(\sum_{n>e^{T^\vartheta}}n^{-2})=o(w^2)$. Counts with
multiplicities define the Poisson version of the same event. On configurations
with at most one point per prime the two event definitions agree exactly. In
particular the comparison need only be unconditional.

**Depth and tails.** Applying (2.3) to the cutoffs $e^{Te^{-s}}$ yields
intensity $(s_2-s_1)/3+o(1)$ on $(s_1,s_2]\subseteq[0,\lambda]$ uniformly in
the two endpoints, since the smallest cutoff logarithm is $T^\vartheta$.
Endpoint errors are at most two atoms. For the remaining depth after $R_0$, the
weight expectation per label is at most
$$
\frac1{3T}\sum_{p\le \exp(Te^{-R_0})}\frac{\log p}{p-1}
=(1/3+o(1))e^{-R_0}\le e^{-R_0}
$$
eventually by (2.4). The depth count from $R_0$ to $R_0+t$ is a Poisson process
evaluated at cumulative intensity $v=t/3+o(1)$, simultaneously for
$0\le t\le\lambda-R_0$. Independent increments at the finitely many prime
depths justify this representation even at jumps.

For $\gamma=1/50$ the log drift per unit time of $\exp(\gamma(qv-\Pi(v)))$ is
$q\gamma+e^{-\gamma}-1\le(q-1)\gamma+\gamma^2/2=-3/5000$. Conditioning on
increments thus gives a nonnegative supermartingale starting at 1. On a finite
grid the expectation stopped at first crossing of $e^{\gamma b}$ is at most 1.
Nested grids including the terminal time detect any strict crossing by right
continuity. Increasing the horizon gives failure probability at most
$e^{-\gamma b}$ for the non-strict lower profile. This avoids assessing only a
fixed depth or charging an error at every prime.

With $\delta=1/100$, $B=350$ and $m=24+B=374$, the degree-seven positive
exponential sum at $7/2$ is $20792205/645120=66007/2048>32$. Hence
$4e^{-\gamma B/2}<1/8$. Also
$$
374 e^{-74}<374\cdot24/74^4=561/1874161<1/200,
\qquad
800 e^{-75}<800\cdot6/75^3=64/5625<1/8.
$$
For all large $T$, $q\sup|v-t/3|\le B/2$. Survival of each label with buffer
$B/2$ implies $m+\Pi(v)\ge\alpha(R_0+t)$ throughout. Four failure probabilities
sum to less than $1/8$. Markov's inequality makes the probability that any of
four tails exceeds $\delta/2$ at most $8e^{-75}/\delta<1/8$. Thus joint success
costs at most $1/4$ in failure probability, without assuming independence
between survival and tail weight.

**Conditioning attack.** The four intervals near depth 75 have length $1/8$,
start at $74,74+1/4,74+1/2,74+3/4$, and are disjoint with the indicated open
left endpoints. Each intensity tends to $1/24$. The anchor regions for weights
$K=[.45,.55)$ and $A=[.48,.52)$ lie at depths strictly between 0 and 1 since
$e>1+1+1/2$. Prescribe the four counts $m$, one $z$ point in $A$, and the
stated zero counts up through depth 75 outside these regions, leaving $x,y$ in
$K$ entirely free. Every positive prescribed count has limiting mean strictly
positive, all means are bounded, and disjoint Poisson pieces give a finite
product of positive limiting probabilities. The tiny resulting constant is
fixed. Greater depths are independent of the prescriptions and still have joint
success probability at least $3/4$.

Expose everything except the two free restrictions. The two earlier success
events are measurable there. The hidden restrictions are independent under this
conditioning, even though $A\subset K$, since the exposed anchor uses the $z$
array. For each petal the buffer and tail together contribute
$E_\ell\in[0,.01]$. Thus $Z=U_z+E_z$ lies in $[.48,.53]$ and $Z-E_x,Z-E_y$ in
$[.47,.53]$. For example $0<w\le 1/20$ puts each interval of radius $w/8$
inside $K$ with left endpoint in $[.46,.54]$. Its intensity is uniformly
$\gg w$ by the fixed-length estimate, while all of $K$ has intensity tending to
$\log(11/9)/3$. Exactly one point in that interval and none elsewhere in $K$
therefore has probability $\gg w$ per free label. The two successes multiply.
This remains true for coincident intervals since these are distinct Poisson
arrays. The totals differ from $Z$ by at most $w/8$ each, stay in
$J=[.45,.55]$, and have range at most $w/4$. Every label has its required
profile. The event probability is at least a fixed positive multiple of $w^2$
before removing collisions. The unconditional $o(w^2)$ coupling error preserves
$\beta_T\gg w^2$ even with that very small fixed multiple.

### 3. Second moment with discrete pivots (Section 6)

**Root law.** For $S=c\cup y\cup z$, the odds of inclusion are $1/p$.
Conditional on $S$, colours on it are independent with probabilities
$h_p/(3h_p)=1/3$. On its complement the missing label $x$ has probability
$h_p/(1-3h_p)=1/(3p)$ independently of all colours on $S$. Two independent
completions given $S$ therefore produce independent marks uniform on
$\{-1,0,1\}^2$ on the root, with coordinates 0 for $c$, 1 for $y$, $-1$ for
$z$. Their weighted sum has coordinates $D_h=Y_h-Z_h$.

If both completions succeed, the shared root count through depth $s$ is at
least $3\lfloor\alpha s\rfloor\ge as$ throughout $[R_0,\lambda]$, and
$D\in[-w,w]^2$. Order the root by decreasing $u$. There are no ties. The
profile forces $K=|S|\ge a\lambda$. Immediately before a depth $s_{(k)}>R_0$
there are $k-1$ points, so $s_{(k)}\le(k-1)/a$ by a left limit. If
$s_{(k)}\le R_0$ the direct bound suffices. In particular
$$
u_{(k)}\ge\ell_k=\exp[-\max(R_0,(k+1)/a)].
$$
Beyond a finite initial segment $\sum_k 3^{-k}/\ell_k$ has ratio $e^{1/a}/3<1$.
Also
$$
3^{-a\lambda}/w=T^{1-a(1-\vartheta)\log3}/\eta=o(1),
$$
using the strict exponent margin above. A bound by a fixed constant here
without decay would not establish the asserted little-oh estimates for the low
ranks.

**Deletion and mark counts.** For independent Bernoulli selections with
probabilities $r_p\in(0,1)$, a selection containing a specified ordered tuple
of distinct points has mass equal to that of the selection after deletion times
$\prod r_p/(1-r_p)$ over that tuple. All other factors cancel. The inverse map
takes a residual selection and an ordered tuple absent from it to their union
with that tuple distinguished. This proves Lemma 6.1 for any tuple length,
including the case of no possible tuple. Marks on a string of length $K$ carry
the full factor $9^{-K}$ even after deletion.

For every nonzero grid vector $v$ one coordinate has absolute value one, so
grid points in its real span are precisely $0,v,-v$. Thus there are
$8\cdot6=48$ ordered independent pairs, each with determinant of absolute value
1 or 2 (attained by the two axes and by the pair $(1,1),(1,-1)$ respectively).
The inverse row sums in absolute value are at most 2 by the adjugate formula,
attaining 2 for columns $(1,0),(1,1)$. Before the first nonzero rank $i$ all
marks are zero. After choosing it, a second independent mark first appears at
$j$ with total string probability
$$
(1/9)^{i-1}(8/9)(1/3)^{j-i-1}(6/9)=16\,3^{-i-j}.
$$
If no such $j$ exists the corresponding probability is
$(1/9)^{i-1}(8/9)(1/3)^{K-i}=8\,3^{-K-i}$. All-zero probability is $9^{-K}$.
These exhaust all strings by partition on the two first occurrences, for every
$K$, including the empty string.

**Two independent directions.** Fix the length and a mark string first, sum
over all root supports of that length with their original product masses, then
delete the primes of ranks $i,j$. For each residual $A$ the other marks occupy
the ordered slots with $i,j$ omitted. Hence their displacement $D_A$ is fixed
as the inserted primes vary. In particular $|A|=K-2$ determines the original
length without conditioning the product law on that length. In decreasing
residual weights $b_k$, using sentinels $\infty,0$, adjacent ranks force
$b_{i-1}>u_p>u_q>b_i$. Otherwise the two gaps are $(b_i,b_{i-1})$ and
$(b_{j-1},b_{j-2})$. This works for $K=2$, for the last gap and for $j=i+2$
where exactly one residual point separates the pivots. The residual marks
before index $i$ vanish, those at $i$ through $j-2$ lie on the first line, and
the rest are free. Insertion with these restrictions recovers the unique
pivots. Neither a permutation factor nor another choice of pivot is allowed.

The remaining sum over inserted pairs has weight $1/(pq)$ relative to $\mu(A)$.
For any fixed axis-parallel square of side at most $C_Qw$, inverting the two
columns against the square translated by $-D_A$ projects into two intervals of
lengths at most $2C_Qw$. Intersect with the band and the respective lower
weight bounds $\ell_i,\ell_j$ before discarding the rest of the profile. Empty
intersections cost zero. On the others Lemma 5.1 bounds the sum by
$O_{C_Q}(w^2/(\ell_i\ell_j))$ even if both intervals are singletons. Enlarging
to a product can add diagonals or points in $A$ and remove the ordering. All
terms are nonnegative, so this is safe for an upper bound. Summing the
**probabilities** of strings with those slots now gives at most a constant
times
$$
w^2\sum_A\mu(A)\left(\sum_{i\ge1}3^{-i}/\ell_i\right)^2=O(w^2).
$$
Each residual $A$ occurs at only one length in this sum. This last fact
prevents a spurious factor proportional to the number of primes.

**One or zero directions.** With only the first pivot, $K=|A|+1$ and the single
gap is $(b_i,b_{i-1})$. A unit coordinate forces $u_p$ into a translated or
reflected interval of length at most $C_Qw$. The insertion odds are $1/p$, so
the analogous cost is $O_{C_Q}(w/\ell_i)$. Keep the condition
$|A|+1\ge a\lambda$ while summing the mark weight $8\,3^{-K-i}$. This gives
$O(w\,3^{-a\lambda}\sum_i3^{-i}/\ell_i)=o(w^2)$. With all marks zero, even a
square containing the origin receives at most $9^{-a\lambda}=o(w^2)$ on the
profile. These bounds establish (6.11) without a uniform assertion at each
fixed support.

**The two remaining scalar conditions.** Expose $S$ and both colourings on it.
For clarity let $P_h$ be the selected missing primes and
$X_h=\sum_{p\in P_h}u_p$. The paper uses $X_h$ both for the set on p. 27 and
for its weight on p. 28. The interval event has the scalar meaning of Lemma
6.4. On the root event above, each needed interval
$$
[\max(Y_h,Z_h)-w,\min(Y_h,Z_h)+w]
$$
is fixed, nonempty and has length $2w-|Y_h-Z_h|\le2w$. The missing profile
forces at least 24 primes by depth $R_0$. For the weaker requirement of one,
delete the unique largest eligible weight. Its odds are $1/(3p-1)\le1/p$. Given
the residual selection, its weight must lie in a fixed translate of the
interval intersected with $[e^{-R_0},1]$ and the band. Lemma 5.1 gives
$O(w e^{R_0})=O(w)$ independently of the residual and $S$. Summing the residual
probabilities costs at most one. Conditional independence of the two missing
processes survives exposure of both root colourings. It allows repeated primes
across copies and gives $O(w^2)$ for both scalar events. Multiplying this
conditional bound by the $O(w^2)$ root probability proves
$$
E g_T(S)^2=\Pr(B_T^{(1)}\cap B_T^{(2)})=O(w^4).
$$
The equality uses independent completions given $S$, before the colourings are
exposed. With $\beta_T\gg w^2$, the second moment of $g_T/\beta_T$ is bounded
by an absolute $K$ independent of the band, $H,M$ and the choice of admissible
function $\eta$. Only the threshold for sufficiently large $T$ may depend on
the function.

## Strongest attempted refutation

I targeted the diagonal where the two root colourings force the same value of
$Y-Z$. This can remove an entire small-interval factor. For instance all marks
on the line through $(1,1)$ give $D_1=D_2$, and for a root of size $K$ that
line has probability $3^{-K}$ including the zero string. No two-column inverse
exists on that part. Worse, suppressing the profile would allow the empty root,
with $D=0$ and probability $\prod_p p/(p+1)=\exp(-\lambda+o(1))$ by (2.2) and
the square-sum tail. This is much larger than $w^2$. The actual argument
excludes that atom and keeps the length restriction even after deleting the
rank-one pivot. The penalty $3^{-a\lambda}=o(w)$ then supplies exactly the
missing decay, while the first pivot recovers the other interval factor. The
separate zero-string penalty is its square. I also tried forcing the two
missing selections to use the same prime. The product estimate is on
independent conditional selections, so such outcomes are already included. The
attack fails without any assumption that the two completions have disjoint
supports.

## Composition, interpretation and limits (Sections 7–8)

All $HM$ bands used in the application must be disjoint across groups as well
as within them. Section 8 supplies exactly that. Conditional on the active
index in each group, the band samplings are independent. Unconditionally, for
$M>1$, different candidates in a group cannot both be active. Thus the
independence sentence on p. 29 must be read conditionally for those samplings.
The independence actually used in (7.6) is under the reference product law.

In each active band the disjoint labels yield three nonempty petals by the
depth-75 condition. Inactive bands and primes outside the candidates contribute
only to the common support. Permuting the petal labels preserves the event, so
for any fixed word and candidate $j$ in group $i$, Bayes gives the same density
$L_{ij}=g_{ij}/\beta_{ij}$ for whichever petal is omitted. With active
candidate $j$ fixed, every inactive factor has density 1. Averaging over the
uniform index gives $G_i=M^{-1}\sum_j L_{ij}$. Under the reference law these
functions use disjoint coordinates, have mean one and second moments at most
$K$. The variance of $G_i$ is at most $(K-1)/M\le K/M$. Groups are independent
and the full density is $\prod_iG_i$. Subtracting 1 by successive partial
products yields terms $(G_i-1)\prod_{k<i}G_k$. Nonnegativity, independence,
unit means and Cauchy–Schwarz bound the expected absolute error by
$H\sqrt{K/M}$. No independence between words is invoked. In particular the
“ambient word law” on p. 31 is the reference $\mu_{E_y}$. Exact equality of a
sampled word's law to that reference would be false, since the latter charges
the empty support and every sampled word is nonempty.

The three active log contributions differ by $T$ times the differences among
$X,Y,Z$, up to sign, since each is the total minus the omitted petal. Thus
their range is at most $Tw=\eta$. Adding the common part changes no
differences. All words have logs within $H\eta_*$ of their mean.

Let $L=\log y$, $E_y=\{p:L<p\le y\}$. With $H,M$ fixed positive integers,
$b_j=\vartheta^{2(j-1)}/2$ is positive for $1\le j\le HM$ and
$b_{j+1}=\vartheta^2b_j<\vartheta b_j$. Hence the intervals
$(\exp(L^{\vartheta b_j}),\exp(L^{b_j})]$ are disjoint for $L>1$. Each upper
endpoint is below $y$, and $L^{\vartheta b_{HM}}/\log L\to\infty$ ensures every
lower endpoint eventually exceeds $L$. Every $T_j=L^{b_j}$ tends to infinity.
Taking $\eta_y=1/\log L=b_j/\log T_j$ gives
$\log(1/\eta_y)/\log T_j=\log\log L/(b_j\log L)\to0$. The finitely many
thresholds can all be met and $H\eta_y\le1$ eventually. Positive event
probability then also proves nonemptiness of the bands and $E_y$.

Consequently
$$
\frac{I_{E_y}^{\rm sf}}{Z_{E_y}}
\le 3\kappa^H+\frac12 H\sqrt{K/M}+\frac{11}{2}H\eta_y .
$$
Choose $H$ to make the first term less than a third of any given tolerance,
then $M$ for the second, then all sufficiently large $y$ for the third. This
proves convergence of the ratio. For each such fixed $y$ the earlier limsup in
$N$ is bounded by this ratio plus $\sum_{n>\log y}n^{-2}$, which tends to zero
with $y$. Nonnegativity gives the full limit. If $A$ were safe then every
initial segment count would be at most $f(N)$, contradicting positive upper
natural density. Thus both the theorem and the claim's stated consequence
follow. No converse from infinite sets to finite maxima was assumed.

## Audit checklist

| Item | Verdict and basis |
| --- | --- |
| Quantifiers and scope, almost all versus all | **Pass.** The bound controls the maximum for every sufficiently large integer $N$. A nonnegative limsup bound approaching zero suffices. |
| Exceptional sets and endpoints | **Pass.** The lost valuation mass is bounded by the explicit square-sum tail. Endpoint atoms, singleton intervals, zero fibres, empty residuals and equality at depth thresholds are included above. |
| Circularity and induction | **Pass.** No density theorem is assumed. Termination by induction is **inapplicable**. The finite-grid stopping argument uses bounded grids followed by monotone limits. |
| Averaging, probability and statistical inference | **Pass.** The proof uses exact finite mixtures, conditional product laws and inequalities. No sample-based inference is used. Dependence between words, between survival and tail mass, and between activity indicators within a group is allowed. |
| Model or convention changes and relaxed systems | **Pass.** Each reduction has an inequality in the required direction. The Poisson comparison is at the event scale, and the cap bound uses actual disjoint supports and a common cutoff. |
| Model-class transport instead of entailment | **Inapplicable** to axiom-system classification. The relevant entailment from a nonconstant line to three distinct equal-union supports is proved coordinate by coordinate. |
| Finite and statistical overreach | **Pass.** All rank counts, insertion formulas and band separation hold for arbitrary finite lengths by derivation. No finite test range stands for an infinite family. |
| Uniformity over infinite families | **Pass.** Interval bounds hold uniformly in location including adaptive centers. The rank series converges with a fixed ratio. Constants precede $H,M$, thresholds may depend on the functions, and the finite-prime error depends on fixed $P$. No limit is interchanged across a growing family of bands. |
| Extremal claims in their own units | **Pass.** Both maxima exist by finiteness. The normalized integral is computed as a probability and the final bound is on the original ratio $f(N)/N$. A sharp exponent or attained asymptotic optimum is **inapplicable**. |
| Hypotheses actually used | **Pass.** Positive widths with both slow decay conditions, the full depth profile, global disjointness, positive conditioning probabilities and the eventual bound on log imbalance are all supplied in the application. |
| Consequences and composition | **Pass.** The first and second moments bound the same conditional density. The resulting word estimates enter the joint cutoff argument. The capacity and discarded mass both vanish, and the initial-segment consequence follows separately. |
| Computation, exact ranges and arithmetic | **Pass by direct proof.** All necessary finite comparisons are above, including the strict exponential margins and all 48 inverse cases by a uniform argument. No numerical certification or program output is a premise. |
| Certified brackets and caps | **Inapplicable.** Only strict one-sided analytic series bounds are needed. No iterated enclosure, truncation acceptance rule or periodic window is used. |
| Harness failure modes and nonzero exits | **Inapplicable to this written verdict.** There is no executable leg. The failed unprofiled bound above gives a concrete mathematical failure case. |
| Reproduction, rerun claims and cached gates | **Inapplicable to the theorem.** No rerun, exit status or success count is asserted or relied upon. Appendix A's executable claims are outside the authorized written check, with the limits below. No cached summary was used. |
| Source and verdict fidelity | **Pass for the mathematical claim.** Theorem 1.1 states precisely the displayed little-oh target. Literature versions, hypotheses and uses are detailed above. Prior-verdict quotations are **inapplicable** as none was supplied. |
| Verdict wording | **Pass.** The mathematical verdict is written in full. |

### Companion and reading limits

The companion was read as text only. Its `verify_pivots` enumerates strings
through length 5, checks the two symbolic count expressions on lengths through
8 and considers all ordered independent grid pairs. The phrase “all nine-mark
rank counts” in Appendix A cannot mean exhaustive enumeration for arbitrary
lengths. The candidate-band loop samples 12 exponents. The optional squarefree
check defines its lcm by taking a union, so it cannot independently justify the
lcm-to-union step. The direct valuation, counting and separation arguments
above cover every required size. I do not certify the companion command,
runtime behaviour, optional regressions, or any assertion of successful
execution. The external analytic proofs and the original sources behind the
supplied secondary interval quotation were outside the read set.

## Verdict and grading

**refutation-failed** for the frozen written proof of Theorem 1.1 and the
claim's positive-upper-density consequence. The wording and coverage
limitations above do not leave an essential mathematical step unsupported. This
answers the definite density question only. A distinct grader must assess the
review record and independence separately.
