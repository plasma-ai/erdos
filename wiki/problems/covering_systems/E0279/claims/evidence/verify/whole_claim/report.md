---
name: problems/covering_systems/E0279/claims/evidence/verify/whole_claim/report
title: "Problem 279 | Written proof review"
desc: |
  Review of Wanfang Chen's written proof that one
  least residue per prime covers a whole tail for each fixed level.
created: 2026-12-22T05:33:45Z
updated: 2026-12-22T05:33:45Z
---

# Problem 279 | Written proof review

***

## Subject

Independent adversarial reviewer (GPT-6), in a fresh context with no role in
authorship, construction or prior use of the argument. Frozen 2026-12-22
04:56:43 UTC. Examined 2026-12-22 from 04:59 to 05:03 UTC.

- `wiki/problems/covering_systems/E0279/_index.md`, Statement and Formulation,
  lines 26–39, and `wiki/problems/covering_systems/E0279/claims/2026_07_28_chen.md`,
  Claim, lines 31–35. The question is eventual coverage by one fixed choice of
  least nonnegative representatives for each integer level $k\ge3$.
- Wanfang Chen, [One residue class modulo each prime can cover every sufficiently large integer](https://github.com/WanfangChen/Erdos/blob/97cf619ff3621df225fce2918ff0adaa0d208275/paper.pdf),
  undated pinned manuscript. The written argument reviewed is Theorem 1.1,
  Lemma 1.2, Proposition 2.1 and its proof including Lemma 2.2, Lemma 2.3,
  Section 3 including both lemmas, Proposition 4.1 and the proof of Theorem 1.1
  (pp. 1–10). The literature inputs are identified below. All independent
  reasoning is in this report. There is no mathematical computation, code or
  rerun requirement.

## Independence and reading limits

I received the two frozen extracts, review rules and frozen reading copies
only as mathematical context. I used the assigned extracts unchanged throughout.
I read both extracts and the review contract, Chen's supplied text including
the references and the separate finite-window discussion, Fouvry–Tenenbaum
pp. 1–9, de la Bretèche–Tenenbaum pp. 1–5, Kurlberg–Lester–Rosenzweig
pp. 1 and 7–10, and the preliminary book's title, theorem search hits and
printed pp. 40 and 118. These were the allowed sources. I saw no private
rationale, standing, other reviews, excluded communications or outside search
results. I made no comparison with a live checkout or online copy.

This assesses the whole written route through p. 10 and its fit to the
extracted question. It does not assess Section 5, a formalization, historical
attribution of the formulation or equivalence to any unsupplied text.

## Restatement

For each integer $k\ge3$ there is a function on **all** primes with integer
values $r_p\in[0,p-1]$ and a single integer $N$ such that for each integer
$n\ge N$ there is a prime $p$ and an integer $t\ge k$ with $n=r_p+tp$.
Only the witnesses $p,t$ may vary with $n$. The function and threshold may
depend on $k$. No density exception, simultaneous choice for all $k$, or
effective threshold is claimed.

If one allows arbitrary nonnegative representatives, reducing the chosen one
by $sp$ adds $s\ge0$ to $t$. The canonical choice is itself allowed in that
formulation, giving equivalence. Unrestricted signs would allow $-kp$ and a
prime divisor of $n\ge2$, with $t=k+n/p$. This would bypass the indispensable
size condition in the canonical formulation.

## Premises and source interfaces

I found no native claim used as a premise in the statements, proof or
consequences, consistent with the supplied empty list. There is no standing
or pending dependency to resolve and no batch order. The problem supplies
definitions and a question. The only hypothesis on the level is integral
$k\ge3$. I use the following external theorems as literature results.
Reading depth is **claims checked** for each, including their hypotheses and
specializations. I did not independently verify their proofs. The proof of
Chen's application is assessed below.

1. D. Koukoulopoulos, [The Distribution of Prime Numbers](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf),
   supplied author's preliminary version of the 2019 book, Theorem 3.4(c),
   p. 40, gives
   $\prod_{p\le x}(1-1/p)=e^{-\gamma}(1+O(1/\log x))/\log x$ for $x\ge2$.
   Theorem 12.1, p. 118, gives
   $\pi(x;q,a)=\operatorname{li}(x)/\varphi(q)+O_A(xe^{-c\sqrt{\log x}})$
   for $A>0$, $1\le q\le(\log x)^A$, $(a,q)=1$, with absolute $c>0$.
   Every modulus here is fixed before taking its limit, so $A=1$ eventually
   suffices. For each such class, multiply the count by $\log x$ and
   subtract its integral against $dt/t$ from 2 to $x$. The main term is
   $x/\varphi(q)+O_q(1)$ by differentiation of $\operatorname{li}$.
   The weighted endpoint error and integrated error are $O_q(x/\log^2 x)$,
   splitting the integral at $\sqrt x$. This includes $q=1$ and $q=h$.

2. É. Fouvry and G. Tenenbaum, [Multiplicative functions in large arithmetic progressions and applications](https://arxiv.org/pdf/2004.04766v4),
   v4, Definition 1.1 p. 5, (1.1), (1.14)–(1.16) and Theorem 1.8 p. 8.
   For $A,K>0$ there are $B,C$ depending on $A,K$ and an absolute $C_0$
   such that for $D\ge1$, $f\in\mathcal F(D,K)$, $x\ge1$ and
   $Q\le\sqrt x/\log^B(3x)$,
   $$
   \sum_{q\le Q}\max_{(a,qD)=1}|\Delta_f(x;q,D,a)|
   \le C D^{C_0}x/\log^A(3x).
   $$
   The main term averages over units modulo the part of $q$ coprime to
   $D$, holding the complementary residue fixed. For $(q,D)=1$ this is
   the entire coprime sum divided by $\varphi(q)$. Take $D=h,K=1$.
   With $G=\{p:p\equiv1\bmod h\}$, the indicator $f$ of integers generated
   by $G$ (including 1) is completely multiplicative. Its prime values
   agree on each congruence class in each required interval, and
   $|f|\le1=\tau_1$. The sequence $\Upsilon_j=2^j$, $j\ge1$, has ratio
   $2\ge1+1/\log(2\Upsilon_j)$, meeting the spacing condition.

3. R. de la Bretèche and G. Tenenbaum, [Remarks on the Selberg–Delange method](https://arxiv.org/pdf/2010.12929v8),
   v8, Theorem 2.1 p. 4. For $A,r>0$, $0<\sigma_0<1$, nonnegative
   multiplicative $f$, prime log sum $rx+O(x/\log^A x)$ and finite
   $\sum_p(f(p)^2/p^{2\sigma_0}+\sum_{\nu\ge2}f(p^\nu)/p^{\nu\sigma_0})$,
   the mean sum is
   $$
   \frac{x(\log x)^{r-1}}{\Gamma(r)}
   \prod_p\left[(1-1/p)^r\sum_{\nu\ge0}f(p^\nu)p^{-\nu}\right]
   \left(1+O\left(\frac{(\log\log x)^{\delta_{1,A}}}
                            {(\log x)^{\min(1,A)}}\right)\right).
   $$
   Use $A=2$, $r=\delta=1/(h-1)$ by item 1, and $\sigma_0=3/4$,
   since the summand is $O(p^{-3/2})$. The Kronecker exponent is zero.
   The inner series is $(1-1/p)^{-1}$ on $G$ and 1 otherwise.
   Thus the product truncated at $z$ is precisely Chen's $K_h(z)$.
   Its logarithm is $\sum_{p\le z}(f(p)-\delta)/p$ plus a convergent
   remainder bounded termwise by $O(p^{-2})$. Partial summation of the
   difference of the weighted prime sums against $1/(t\log t)$ gives
   convergence, since the resulting integral at infinity is bounded by
   a constant times $\int^\infty dt/(t\log^3 t)$. Hence $0<K_h<\infty$.
   This is a fixed-$h$, fixed-function estimate only.

4. P. Kurlberg, S. Lester and L. Rosenzweig, [Superscars for Arithmetic Point Scatterers II](https://arxiv.org/pdf/1910.04262v3),
   v3, Section 2.1 pp. 8–9, (2.4)–(2.7), paragraph preceding Theorem 2.2 and
   that theorem. I rely on this formulation of Friedlander–Iwaniec,
   *Opera de Cribro*, Lemma 6.11. The book is **unread** and supplies no
   separate premise. For the strict prime cutoff $p<Z$ in a prime set,
   $P$ their product and $V(Z)=\prod_{p\mid P}(1-g(p))$, the dimension
   condition for multiplicative $g$ with $0\le g(p)<1$ is
   $V(w)/V(Z)\le(\log Z/\log w)^\kappa(1+O(1/\log w))$ for $2\le w<Z$.
   The upper beta-sieve weights at level $D$ are on squarefree $d\le D$,
   $|\lambda_d|\le1$, with $\sum_{d\mid n}\lambda_d\ge1_{n=1}$.
   For $\beta\ge4\kappa+1$, $s=\log D/\log Z\ge\beta+1$, the sum of
   $\lambda_d g(d)$ over $d\mid P$ is $V(Z)(1+O(s^{-s/2}))$.
   Only the upper sign is consumed. I check the absolute bound and
   cutoff transfer separately below.

5. For positive real $z$ the supplied gamma identities suffice. As an
   independent check, integration by parts gives the recurrence and
   $\int_0^n t^z(1-t/n)^n\,dt=n^{z+1}n!/\prod_{j=1}^{n+1}(z+j)$.
   Dominating by $t^ze^{-t}$ yields $\Gamma(1+z)$ as the limit. Taking
   reciprocals and using $\sum_{j\le n}1/j-\log n\to\gamma$ gives
   $1/\Gamma(1+z)=e^{\gamma z}\prod_{j\ge1}(1+z/j)e^{-z/j}$.
   Thus $A_\delta/\delta=e^{-\gamma\delta}/\Gamma(1+\delta)<1$,
   since all factors are positive and strictly below one, already the
   first bounding the product away from one. This verifies Lemma 2.3.

## Weakest steps and independent derivations

### 1. Translated progressions and the uniform coprime mean

For fixed $h\ge5$ prime, $\rho>1$ fixed and $m=h^e u$, a nonzero forbidden
class $a_p$ on $m$ excludes exactly $u\equiv a_p h^{-e}\pmod p$. For each
squarefree $G$-supported $d$, simultaneous hits give one unit class by the
Chinese remainder theorem. Lift it to an integer $b\equiv1\bmod h$ to ensure
$(b,dh)=1$, also for $d=1$. There is no upper bound on $|b|$ in Theorem 1.8.
For $I=(Y,\rho Y]$ let $F$ count $f$ on $I$, $F_d$ impose coprimality to
$d$, and $A_d(b)$ impose the class $b$ instead. With $B>0$ enlarged if needed,
$$
D_Y=\sqrt Y/\log^B(3\rho Y)
\le \min_{x\in\{Y,\rho Y\}}\sqrt x/\log^B(3x).
$$
For every such $d$ the two discrepancies subtract to $A_d(b)-F_d/\varphi(d)$.
Take absolute values, bound the maximum by the sum of the two maxima, and
sum on these $d\le D_Y$. The cost is $O_{h,A,\rho}(Y/\log^A Y)$.
Even correlated choices depending on the stage and on $e$ are allowed.
The squarefree $G$ restriction in the sentence before (2.6) matters. For
example, admitting $d=h,b=1$ in the ordinary discrepancy would cost
$(1-1/(h-1))F$, since $f(u)=1$ forces $u\equiv1\bmod h$. Such a modulus
never enters the sum used here.

Write $M(x)=\sum_{u\le x}f(u)$. For $r\mid d\le\sqrt Y$ at either endpoint
$x$, the fixed-function estimate applies at $x/r\ge\sqrt Y$ and $x$.
Since $(1-t)^{\delta-1}$ has bounded derivative for $0\le t\le1/2$,
$$
M(x/r)=\frac{M(x)}r\left(1+O_h((1+\log r)/\log x)\right).
$$
Inclusion-exclusion is exact because $f(ru)=f(u)$. The signed leading
coefficient is $\varphi(d)/d$. Relative to it, the sum of absolute error
coefficients before division by $\log x$ is
$$
\frac{d}{\varphi(d)}\sum_{r\mid d}\frac{1+\log r}{r}
=\prod_{p\mid d}\frac{p+1}{p-1}
  \left(1+\sum_{p\mid d}\frac{\log p}{p+1}\right).
$$
To test many small prime factors, split at $T=\max(2,\log(3d))$. Above
$T$, $\sum_{p\mid d,p>T}\log p/p\le\log d/T$ also controls the logarithm
of the corresponding reciprocal Mertens factors up to an absolute constant.
Below $T$, the full reciprocal product is $O(\log T)$ by Mertens and the
logarithmic sum is $O(\log T)$ by partial summation of the weighted prime
estimate. Thus $d/\varphi(d)\ll\log T$ and the displayed product, with
first factor at most $(d/\varphi(d))^2$, is $O((\log\log(3Y))^3)$.
This also covers $d=1$. The endpoint difference is
$F\sim (K_h/\Gamma(\delta))(\rho-1)Y(\log Y)^{\delta-1}$, comparable to
either endpoint sum for fixed $\rho>1$. Consequently
$$
F_d/\varphi(d)=\frac Fd(1+O_{h,\rho}(\eta_Y)),\qquad
\eta_Y=(\log\log(3Y))^3/\log Y .
$$
This uses the fixed-function mean and bounds each error absolutely.

### 2. Sieve loss, absolute constants and all powers of the hub

The all-prime product over $w\le p<Z$ of $(1-1/p)^{-1}$ is at most
$(\log Z/\log w)(1+O(1/\log w))$ by the ratio of Mertens products.
Changing inclusive to strict endpoints costs at most $1+O(1/w)$ and
bounded $w$ is covered by enlarging the absolute constant. Subsets only
decrease the product. This verifies dimension one with $g(d)=1/d$.
Fix $\beta=5$ and require $s\ge6$ for the strict cutoff theorem.

**Strongest attempted refutation.** An implicit constant growing with $h$
in (2.15) could destroy (3.1), even if the sieve worked for each fixed $h$.
Also the source uses $p<Z$ while Chen includes $p=z$. I tested both
issues by deriving the needed bound using just one all-prime sieve.
For any squarefree prime product $P$ define $W(L)=\sum_{d\mid L}\lambda_d$
using those upper weights. Expanding $W$ and summing over multiples of each
$d$ gives the exact identity
$$
\frac{\sum_{d\mid P}\lambda_d/d}{\prod_{p\mid P}(1-1/p)}
=\sum_{L\mid P}W(L)\prod_{p\mid L}\frac1{p-1}.
$$
Indeed the coefficient of $\lambda_d$ on the right is
$\prod_{p\mid d}(p-1)^{-1}\prod_{p\mid P/d}p/(p-1)$.
Every $W(L)\ge0$, so the ratio can only decrease upon removing primes,
and $W(1)=1$ by the upper and absolute bounds. Hence the fixed all-prime
estimate supplies an absolute $C_{\rm sv}$ for every $G$. Restrict the
weights to divisors of $P_G(z)=\prod_{p\in G,p\le z}p$. Every divisor
sum on $L\mid P_G(z)$ is unchanged. This proves exactly the support,
majorization and bound needed, even if the error constant were to depend
on the prime set in the literature formulation.

For the inclusive endpoint, take $Z=\lfloor z\rfloor+1$.
For example, $D_Y\ge z^7$ and large $z$ imply $\log D_Y/\log Z\ge6$.
Even the finer relative error in terms of $s=\log D_Y/\log z$ follows
by taking $Z\downarrow z$ from above and level $Z^s\downarrow D_Y$.
The sets of allowed primes and integer indices $d\le Z^s$ stabilize
to the inclusive sets. A subsequence of the finitely many bounded weight
coordinates converges, preserving the inequalities and the error bound.
Only the absolute upper bound is needed. The attack therefore fails.

For each $u$ let $L$ be the product of primes hit among the excluded
classes. Survival means $L=1$ and $d\mid L$ means the single translated
progression checked above. Multiply the pointwise majorant by $f(u)\ge0$
and sum. By $|\lambda_d|\le1$ and the first derivation the survivor count
in this layer is at most
$$
C_{\rm sv} F V_h(z)
+O_{h,\rho}\left(F\eta_Y\prod_{p\mid P_G(z)}(1+1/p)\right)
+O_{h,\rho,A}(Y/\log^A Y),\qquad
V_h(z)=\prod_{p\mid P_G(z)}(1-1/p).
$$
The exact identity $V_h(z)=\prod_{p\le z}(1-1/p)^\delta/K_h(z)$ yields
$$
FV_h(z)\sim A_\delta(\rho-1)\frac{Y}{\log Y}
 (\log Y/\log z)^\delta,\qquad
 A_\delta=e^{-\gamma\delta}/\Gamma(\delta).
$$
This cancels the entire unknown $K_h$. The plus product is at most
$1/V_h(z)$, so the first relative error is
$O_{h,\rho}(\eta_Y(\log z)^{2\delta})$.

Take $A=3$, any fixed integer $v>28$, $z=X^{1/v}$ and $Y=X/h^e$
for $e\ge1$. For $\sqrt X\le Y\le X$ the level ratio is at least
$v/4-vB\log\log(3\rho X)/\log X>7$ eventually. The log ratio in the
main term lies in $[v/2,v]$. Both relative errors vanish uniformly on
this range since $2\delta\le1/2$. The outer constants in the errors may
depend on $h,\rho,v$, never on the choices of classes or the layer.
After normalization by $X/\log X$ the summands $Y/\log Y$ with this
cutoff are bounded by $2h^{-e}$ and tend to $h^{-e}$ for each fixed $e$.
Their sum tends to $\delta$. For $Y<\sqrt X$ there are only $O_{h,\rho}(\log X)$
layers with $\rho Y\ge1$ and the sum of their lengths is $O_{h,\rho}(\sqrt X)$
by geometric decay. The rest are empty. This proves (2.1) asymptotically,
uniformly in the whole assignment. In full, the survivor bound is
$$
(C_{\rm sv}+o_{h,\rho,v}(1))\delta A_\delta v^\delta(\rho-1)X/\log X .
$$
The absolute choices of $v$ and $C_{\rm sv}$ precede the selection of $h$.

### 3. From the two prime supplies to a single assignment

Fix $k\ge3$. Since $A_\delta<\delta$, the quantity
$2C_{\rm sv}v^\delta\sqrt{kh}A_\delta$ tends to zero through primes
$h\to\infty$ for this fixed $k$. Choose $h>k$ with that quantity below
one. Now fix $\rho=\sqrt{h/k}>1$. All subsequent limits use fixed moduli.
In the shifted variable $m=n-1$ set $a_h=1$ and $a_p=0$ outside
$\{h\}\cup G$. In what follows, a shifted witness requires both
$m\equiv a_p\bmod p$ and $kp\le m+1$.

First take finitely many primes $H\subset G$ with $a_\ell=1$.
Except for prime divisors of $h\prod_{\ell\in H}\ell$, prime targets
missing the class 1 at every one of these moduli, including $h$, occupy
a fraction
$$
\Delta_H=(1-1/(h-1))\prod_{\ell\in H}(1-1/(\ell-1))
$$
of the reduced classes. This follows by counting the $\ell-2$ choices
at each prime and applying the Chinese remainder theorem. The prime
number theorem for those fixed classes gives the same relative prime
density. Since $V_h(z)\to0$ and $\sum_p1/p^2<\infty$, $\sum_{p\in G}1/p$
diverges. Thus finite $H$ can make $\Delta_H$ positive and so small that
$k\Delta_H<\min(h\Delta_H,\delta/2)$. Choose a prime $L$ outside the
moduli with $\delta/(L-1)$ smaller than this open interval's width.
Taking an appropriate number of distinct units modulo $L$ together with
$1\bmod h$ realizes an interior density $\tau$. Removing $H$ leaves a
set $T$ of that density. Then $S=G\setminus(H\cup T)$ has prime density
$\sigma=\delta-\tau>\delta/2$.

For a prime set of relative density $a>0$ with count $\sim ax/\log x$,
its $i$th member is $\sim i\log i/a$ by bracketing at
$(1\pm\epsilon)i\log i/a$ for fixed $0<\epsilon<1$. Therefore the $i$th
prime $p_i$ of $T$ and $i$th missed prime $q_i$ satisfy
$p_i/q_i\to\Delta_H/\tau\in(1/h,1/k)$. Eventually $kp_i<q_i$ and
$p_i<q_i$ so the prime $q_i$ is nonzero modulo $p_i$. Assign
$a_{p_i}=q_i\bmod p_i$ then, and 1 on the finite unused prefix. The
other prime targets only require the fixed thresholds for $h$ and $H$.
This settles all large prime targets permanently, without using $S$.

Put $X_j=X_0\rho^j$. The blocks $(X_j,X_{j+1}]$ partition the shifted
tail and $R_j=S\cap(X_{j+1}/h,X_j/k]$ partition $S$ above $X_1/h$
because $X_{j+2}/h=X_j/k$. The common boundary belongs to the earlier
interval. Assign 1 to the remaining initial $S$ segment. Before stage $j$,
all of $S$ up to $X_{j+1}/h$ is fixed. Choose $X_0$ so
$hX_j^{1/v}<X_j$ for all $j$. Thus every $G$ prime up to $X_j^{1/v}$
is permanently nonzero and mature throughout this block, since $k<h$.
The sieve bounds all hard targets $h^e u$ missed by these primes, even
if every newer prime is ignored.

The fixed-class counts at the two endpoints give
$|R_j|\sim\sigma(1/k-\rho/h)X_j/\log X_j$ with positive coefficient.
The ratio of the survivor bound's leading coefficient to this one is
$$
\frac{\delta}{\sigma} C_{\rm sv} A_\delta v^\delta
\frac{\rho-1}{1/k-\rho/h}
<2C_{\rm sv} A_\delta v^\delta\sqrt{kh}<1,
$$
since $1/k-\rho/h=(\rho-1)/(k\rho)$. A single large $X_0$ absorbs both
errors at all later scales, independently of prior pairings, and gives
$X_1/h>kh$. Pairing in increasing order therefore works at every finite
stage. If $p\in R_j$ is paired to $m$, then $p>m/h$. If $p\mid m$,
$h\mid m/p$ since $p\ne h$, a contradiction. Thus $a_p=m\bmod p$
is nonzero and $kp\le X_j<m$. Give all unused primes there class 1.

I tested a possible loss at exactly $m=hp$, where a provisional zero
class could lack a small outside backup. This cannot be at or below
the reassignment frontier because $hp>X_{j+1}$. For any positive
$x=cp\le X_{j+1}$ one has $c<h$. If $c=1$, $p\equiv1\bmod h$
and $kh<p+1$. Otherwise a prime $d\mid c$ is below $h$, permanently
outside and $kd<kh<p<cp+1$. This proves the backup lemma with strict
endpoints. More directly, a hard target uses either an old permanent
prime or a permanent prime of its own block. Neither can be reassigned.
Each $S$ prime is fixed at a finite stage, so no limit of varying
assignments or induction assuming termination is needed.

### Exhaustion of targets and return to the stated question

Call a target smooth if all its prime factors lie in $\{h\}\cup G$.
For $m>\max(X_0,k^2)$ the smooth targets without $h$ are $1\bmod h$,
covered once $kh\le m+1$. Smooth targets with $h$ have the unique hard
decomposition by removing the exact $h$ power. Any outside divisor prime
$q\le m/k$ covers by class zero. Otherwise, if an outside prime $q$
exists, $m/q<k$. A nonunit cofactor would have a prime below $k$, which
is outside and below $m/k$, a contradiction. This also excludes repeated
outside factors. Hence $m=q$ is among the prime targets. Increase a single
integer $M_0$ beyond the stated bounds, the fixed hub thresholds and the
finite exceptional primes. Every $m\ge M_0$ has the required shifted
witness.

Take $N=M_0+1$ and let $r_p$ be the unique least residue of $a_p+1$,
including the possibility $r_p=0$. For $n=m+1$ the witness gives
$n\equiv r_p\bmod p$ and $n\ge kp$. Then $(n-r_p)/p=\lfloor n/p\rfloor$
is an integer at least $k$, with equality allowed. Conversely any such
representation implies the congruence and size bound. This proves Lemma
1.2 and the precise conclusion. Coverage at a larger level implies coverage
at a smaller one by the same witnesses. The proof treats arbitrary $k$
directly.

## Checklist verdicts

### Whole-claim audit

- **Quantifiers and scope — satisfied.** The assignment and $N$ are fixed
  before $n$ varies. The half-open blocks cover every point of one tail.
  No uniform threshold in $k$ or assertion about small $n$ is needed.
- **Circularity — absent.** The counts apply to every earlier choice.
  Finite stage recursion fixes the next block without assuming a tail cover.
- **Model and convention changes — justified.** The shifted congruence and
  maturity transfer is exact, including the wrap to residue zero.
- **Finite and statistical overreach — absent.** Prime densities enter via
  deterministic counts and a strict surplus. No sample or independence of
  selected classes is invoked.
- **Uniformity — satisfied.** The maxima precede the modulus sum, the local
  density error survives absolute summation, and geometric domination
  justifies the layer limit. Only the main sieve constant and choice of
  $v$ must be absolute before choosing $h$.
- **Extremal conclusions — inapplicable.** No optimal threshold, density or
  largest level is claimed. The actual integer capacity and maturity
  inequalities were checked directly.
- **Consequences and composition — satisfied.** The progression, mean,
  upper sieve, layer bound, two disjoint supplies, permanence, exhaustion
  and shift back each supply the next assertion at its needed strength.
- **Computation — inapplicable.** There is no algorithmic certificate,
  numerical cutoff, sampled range or certified enclosure.
- **Reproduction — inapplicable.** No mathematical run or stored output
  supports the proof. The derivations above can be checked directly.
- **Source and verdict fidelity — satisfied for the mathematical subject.**
  The extracted statement matches Chen's theorem. The external inputs were
  compared to their supplied editions, with the cutoff convention and
  residue restriction made explicit. No prior ruling is evidence here.

### Canonical failure modes

- **Almost all upgraded to all — absent.** All survivors are paired.
- **Induction presupposing termination — absent.** Each individual block
  is finite, and every target occurs at a finite index.
- **Probabilistic or averaging heuristic — absent.** The pointwise divisor
  majorant is summed with a nonnegative indicator and bounded errors.
- **Circular equivalent statement — absent.** No compactness equivalence
  or assumed satisfiability is used.
- **Exceptional sets dropped — absent.** The finite prime exceptions and
  maturity bounds enter $M_0$. Small layers are counted in the error,
  so their actual survivors still receive primes.
- **Finite verification overreach — absent.** No finite window is used to
  infer an infinite cover.
- **Relaxed or averaged convergence — absent.** The classes fixed at each
  stage give actual witnesses in the final assignment.

### Named patterns

- **Model-class transport instead of entailment — inapplicable.** There is
  no classification of extensions. Direct implication to the requested
  objects was proved.
- **Uniformity from finitely many instances — absent.** The estimate holds
  over all residue vectors and all sufficiently large real scales.
- **Extrema in the claim's own units — inapplicable.** No sharpness claim.
  The operative ratio compares survivors to available primes per block.
- **Consequence sentences — satisfied.** In particular the finite $H$,
  realizable $\tau$, permanent coverage and one global threshold were
  separately checked.
- **Carrying quantified hypotheses — satisfied.** The finite fixed moduli,
  nonzero old classes, exact layer ranges and disjoint available prime sets
  are established before use.
- **Composition inheriting unproved premises — no missing link found.**
  The identified literature supplies the quoted interfaces. The
  modulus-uniform inversion and absolute sieve comparison are derived here.
- **Reproducibility notes — inapplicable.** No rerun or coverage counts.
- **Verifier quotations — inapplicable.** No verifier ruling was in scope.
- **Verdict words in full — satisfied.** The verdict is written out below.
- **Certified brackets — inapplicable.** There are no numerical routines.
- **Harness leg with no failing input — inapplicable.** No test harness.
- **Cached gate — inapplicable.** No gate or cached result.
- **Correlated samples — inapplicable.** No statistical inference.
- **Evidence coverage — satisfied within the stated reading limits.** This
  is a written proof review using the specified literature interfaces.

## Verdict and grading

**refutation-failed** for Chen's written proof of Theorem 1.1 and its
application to the whole least-residue claim for Problem 279. I found no
counterexample or unsupported essential step. The verdict relies on the
literature statements at the reading depths specified above. It covers no
separate proof of those theorems or finite-window claim. Independent grading
remains separate.
