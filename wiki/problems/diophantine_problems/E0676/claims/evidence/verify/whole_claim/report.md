---
name: problems/diophantine_problems/E0676/claims/evidence/verify/whole_claim/report
title: "Problem 676 — the GRH argument in Zeraoulia v1"
desc: |
  Review for Problem 676. The GRH argument fails at the residue energy
  estimate and the inference of finiteness.
created: 2026-12-22T05:37:09Z
updated: 2026-12-22T05:37:09Z
---

# Problem 676 — the GRH argument in Zeraoulia v1

***

**Filing note.** Both readers missed Theorem 1.2 on the second page
of `dgm.pdf`. The [source check](_index.md) records what was supplied
and why the omission does not affect the mathematical finding.

## Subject and independence

- **Reviewer.** Independent adversarial written-proof reviewer (GPT-6). Fresh
  context separate from the author and construction of the argument. No prior
  use of the claim in this context and no grading role.
- **Freeze.** 2026-12-22 05:03:01 UTC. Examination on 2026-12-22 UTC,
  starting at 05:21 UTC. I used the unchanged frozen extracts of the
  Statement in `wiki/problems/diophantine_problems/E0676/_index.md` and
  the Claim in
  `wiki/problems/diophantine_problems/E0676/claims/2025_09_19_zeraoulia.md`.
- **Proof.** R. Zeraoulia, *Entropy-Sieve Methods and Energy Functionals in
  the Erdős Problem [Er79] on Quadratic Prime Representations*, Preprints.org
  v1, 22 September 2025, DOI 10.20944/preprints202509.1804.v1. The subject
  is the GRH deduction of finiteness in Theorems 9.14 and 12.2 (printed pp.
  29 and 35), including the claimed strong uniformity and intermediate routes.
  I use the positive-integer and remainder conventions of Table 1, including
  in the shortened last formulation in Theorem 12.2.
- **Evidence.** All checks are mathematical. The derivations and witness
  inputs are below. There is no computational proof, test program or rerun
  requirement.

### Independence and reading boundary

The allowed and actual read set was `subject.md`, `verification.md`,
`dirichlet.md`, `zeraoulia.pdf` (all 28 supplied pages), `pwg.pdf`,
`tz.pdf` and `dgm.pdf` (all supplied extracts). These are reading-copy
labels. The source identifiers and sections locate the reviewed text.
The proof extract covers §1, the §5 setup and Lemma 5.1, §6.5 through
§10.3 except Remark 9.5 and §§9.3–9.4, §12 through Theorem 12.2 and the
references. I saw no other mathematical communications, working notes,
acceptance history, sibling verdicts or search results. No live checkout
or other version was used. The omitted material was not inspected.
I do not assess the Elliott–Halberstam alternative, numerical evidence,
unrelated unconditional estimates or other works of the author. One advertised
source item was missing from the supplied pages of [16], detailed below.

## Restatement

Assume that for every integer modulus $N\ge1$, every complex Dirichlet
character $\chi$ modulo $N$ and every complex zero $s$ of its continued
$L$-function in $0<\Re s<1$, one has $\Re s=1/2$. The claimed implication
is that there exists $n_0$ such that for every integer $n\ge n_0$ some
prime $p$ and integers $a\ge1$, $0\le b<p$ satisfy $n=ap^2+b$. Equivalently,
the set $E$ of positive integers with no such representation is finite.
No density qualification is allowed. The two theorems name this GRH as a
sufficient hypothesis by itself.

Write $x$ for an integer sample size, $X$ for the indicator cutoff (called
$Y$ in parts of the paper), $P$ for the law of the hit indicators of a
uniform $n\in[1,x]$, $Q$ for the product of their actual marginals, and
$S$ for their sum. A hit at $p$ means $n\bmod p^2\in\{0,\ldots,p-1\}$.
Use natural logs, zero summands at zero mass, and
$D=D(P\|Q)$. Positive $P$-mass implies positive $Q$-mass. Theorem 9.14
also claims sUH, $D=o(\log\log X)$ as $X\to\infty$ (Hypothesis 6.8,
with $\log\log x$ in Table 1). I test the growing cutoffs used in the proof
up to $\sqrt x$. The scales agree to leading order at
$X=\sqrt x/(\log x)^A$ for fixed $A$, but differ at $X\asymp\log x$.
Bounded $D$ (UH) implies the displayed sUH for growing $X$. The name
“strong” does not make sUH imply boundedness or $D=o(1)$.

**Verdict for the GRH route of each of Theorems 9.14 and 12.2 —
proof defective; statement unresolved.** There are exact contradictions
to the intermediate estimates, and the final argument would fail even
if the asserted probability bounds were granted. No unbounded sequence
of actual exceptions is established here.

## Strongest attack — exact energy at the claimed cutoff

Let $M=\prod_{p\le Y}p^2$ and let $R_r=N_r/x$ denote the residue law.
Write $x=uM+r_0$ with $0\le r_0<M$. Exactly $r_0$ counts equal $u+1$,
the rest equal $u$. Orthogonality over **all** additive characters gives
$M\sum N_r^2=x^2+V$, including the diagonal. Hence in the units of
Definition 8.1, Lemma 9.1 and Hypothesis 9.8,

$$
V=r_0(M-r_0),\qquad
\sum_r(N_r-x/M)^2=V/M,\qquad
M\mathcal E_2(R)=1+V/x^2 .
$$

In particular the target for the variance is $o(x^2/M)$ and the
corresponding target for $V$ is $o(x^2)$. At $M>x$ the minimum possible
energy for any empirical law of $x$ observations is $1/x$ by support
size or by $N_r^2\ge N_r$. Here it is attained **exactly**.

For completeness put $\vartheta(y)=\sum_{p\le y}\log p$. For all
sufficiently large $y$, $0.6y\le\vartheta(y)\le 3y$. Indeed
$\binom{2m}m\ge 4^m/(2m+1)$ and each prime power $\le 2m$ contributes
at most one copy of $\log p$ to its log by the factorial floor formula.
Powers beyond the first contribute at most $\sqrt{2m}\log(2m)$ in total.
Take $m=\lfloor y/2\rfloor$. Conversely all primes in $(m,2m]$ divide
that binomial coefficient, which is at most $4^m$. Summing over dyadic
endpoints through the first power of two at least $y$ gives
$\vartheta(y)\le 4y\log 2$.

Thus $\log M=2\vartheta(Y)\asymp Y$. At the upper cutoff
$Y=\lfloor\sqrt x/(\log x)^A\rfloor$ for **each** fixed $A>0$, including
$A=2$ in Theorem 9.11, $M$ exceeds every fixed power of $x$ eventually.
This also corrects the size comparison in §9.7. Consequently

$$
M\mathcal E_2(R)=M/x\longrightarrow\infty
$$

where Theorem 9.9 requires convergence to 1. No estimate for primes in
progressions can change these counts of all integers. This contradicts
the proposed arithmetic conclusion in the very range used by §9.9 and
the dependency diagram. It does not decide the truth of GRH or finiteness.

### Audit of the variance reduction and the smaller moduli

**1. Lemma 9.1 and Proposition 9.2.** The split by the gcd of a frequency
and $M$ is valid. Summing over units modulo $p^2$ at difference $p$
gives $-p$ by subtracting the $p$ multiples of $p$ from the full sum
zero. The congruence term in (3) vanishes there. Thus the primitive sum
cannot isolate that congruence with uniformly bounded error. Even a
constant pointwise bound would cost $O(x^2)$ per divisor, without a
$1/q$ saving. Centering the counts introduces $x^2\sum w(q,M)/q$,
which is also unaccounted for.

In fact **no** weights in the printed range can give (2) with the
claimed remainder in the large-modulus application. Write
$F_q=\sum_b(N(x;q,b)-x/q)^2$. The same exact count gives
$F_q=s(1-s/q)\le x$ for $s=x\bmod q$, and $F_q=x-x^2/q$ for $q>x$.
Since $\sum_{q\mid M}\varphi(q)=M$ by grouping residues by gcd,
$0\le w\le\varphi$ gives, at $M>x$,

$$
V-\sum_{q\mid M}w(q,M)F_q
\ \ge\ x^2\left(\sum_{q\mid M,\ q>x}\frac{\varphi(q)}q-1\right).
$$

At the above cutoff all $q=M/p$ for $p\le Y$ exceed $x$ and are
distinct. Each has $\varphi(q)/q=\prod_{\ell\le Y}(1-1/\ell)
\asymp 1/\log Y$ by Mertens and summability of $\ell^{-2}$,
with products over primes. There are at least $0.6Y/\log Y$ of them.
This forces an error larger than $O(x^2\log Y)$. The correct divisor
sum including 1 is $\prod_{p\le Y}(1+1/p+1/p^2)\asymp\log Y$
without subtracting 1. Its size cannot rescue the remainder. Even the
claimed upper bound would not give $o(x^2)$. The product in Remark
9.3 differs from the usual Mertens product by
$\prod_{p\le Y}(1-p^{-3})$, with a limit strictly between zero and one.
Sharpness of a divisor sum alone would not imply sharpness of an
error estimate.

**2. Corollary 9.4 and Lemma 9.12(b).** For $M\le x^{1-\varepsilon}$
the required near-minimal energy follows directly from $V\le M^2/4$.
The paper's stronger bounds $V\ll_\varepsilon x^2\log^4 x/M$ and
$V=o(x^2/M)$ fail in the claimed range. Take canonical $M$ growing
through the above prime products and set
$x=M\lceil M^{\alpha-1}\rceil+M/2$.
For fixed $0<\varepsilon<1/3$ choose
$1/(1-\varepsilon)<\alpha<3/2$. Then $M\le x^{1-\varepsilon}$,
$V=M^2/4$ and $V/(x^2/M)\sim M^{3-2\alpha}/4$, beating even
$\log^4 x$. This includes the entire $\varepsilon$ range of Theorem
9.13. At $\varepsilon=1/3$ take $\alpha=3/2$ to defeat little-oh.
For $\varepsilon>1/3$ the trivial upper bound gives that little-oh
uniformly. The log-loss bound holds already for $\varepsilon\ge1/3$.
Corollary 9.4's $D$ bound with an unspecified $o(1)$ multiplying
$\log^4 x$ would not by itself imply $D=o(1)$.

**3. What fails in the analytic reasoning.** Lemma 9.12 drops
$(M-1)x$ from the diagonal. In its proposed equivalence the choice
$q=\gcd(n-m,M)$ satisfies the existence condition for *every*
difference. The indicator expansion by divisors alone is trivial
with coefficient 1 at $M$ and 0 elsewhere (test each possible gcd
in increasing order). It does not remove the factor $M$ in $V$.
The $O(x^2)$ in (*) does not suffice. Section 9.5 and Lemmas 9.1,
9.12 move between prime discrepancies in reduced classes and $F_q$
over **all** classes. Those are different inputs. Even with a
hypothetical uniform $O(\sqrt x\log(qx))$ error for each class,
$\sum_{q\le Q} qx\log^2(qx)$ is of order
$Q^2x\log^2(Qx)$, losing a factor $Q$ in the paper. There is no
extra division by $M$ in a bound for $V$. In Theorem 9.9 the weights
can cost another $q$ and divisors include $M>x$. Even granting
$\tau(M)=M^{o(1)}$ does not remove those factors or put $q$ in range.
Indeed here $\tau(M)=3^{\pi(Y)}$ and the elementary bounds above
give $\pi(Y)\ll Y/\log Y$ by splitting at $\sqrt Y$.

## Weakest steps — three independent checks

### 1. From residue energy and separate blocks to joint information

In §8.1 the Chinese remainder theorem identifies a residue with the
tuple of local **residues**. The subsequent map $T$ to indicators has
fibres of size $A(z)=\prod_{p:z_p=1}p\prod_{p:z_p=0}(p^2-p)$.
Thus $P(z)=\sum_{T(r)=z}R_r$, and the sum in (1) is
$D(P\|Q)-H(R\mid T)$, where the last entropy is the mean entropy within
the fibres. Already at $Y=2,x=4$, $P=Q$ on the bit, but (1) gives
$-\log 2$. $Q(T(r))$ lacks normalization on residues. Hit probabilities
are also not bounded away from zero uniformly in $p$. With $x$ a full
multiple of $M$ they equal $1/p$.

On a common finite space the first bound in Lemma 8.2 holds. Grouping
where $P\ge Q$ and its complement by log-sum reduces it to binary
relative entropy, whose second derivative in the first probability is
at least 4, with minimum zero at equality. The second bound fails for
$P=(1,0)$, $Q=(1/2,1/2)$, giving $\log 2>1/2$ with $\chi^2=1$.
Jensen gives $D\le\log(1+\chi^2)\le\chi^2$.
This suffices for the first comparison of Proposition 8.3 **if**
$Q_r\ge c/M$ on that same space, with constant $1/c$. Its simplification
from $\mathcal E_2(Q)\asymp1/M$ fails even with this lower bound. Take
$P$ uniform and $Q$ equal to $3/(2M)$ on half the cells, $1/(2M)$ on
the others. Then $D=\frac12\log(4/3)>0$ and the proposed right side is
zero. One can even replace $1/2$ in $(1\pm1/2)/M$ by a positive number
tending to zero.

There is a valid one-way result. Let $U$ be uniform on residues and $Q_0$
its image, the product with success probabilities $1/p$. By direct
expansion and grouping,

$$
D(P\|Q)+\sum_p D(P_p\|(Q_0)_p)
=D(P\|Q_0)\le D(R\|U)
\le\log(M\mathcal E_2(R))\le V/x^2.
$$

The first identity follows by averaging each marginal log ratio under
$P$ and the grouping inequality by convexity of $t\log t$. Thus Lemma
9.10's forward implication survives, and Proposition 9.7 holds for
any one block with bound $M^2/(4x^2)$. This bypasses its invalid
uniform use of Lemma 5.1 and the factor $1/2$ in Lemma 8.2. In its
product approximation, a correct $O(p/x)$ marginal error costs relative
$O(p^2/x)$ per hit. Even the sum of $p^2$ over a nonempty block is at
most the product of those squares (induct on factors $\ge4$), so relative
$O(M/x)$ is available when $M\le x^{1-\varepsilon}$.

The converse in Hypothesis 9.8 and the necessity asserted in §9.7 fail.
Take $Y$ a prime $l$ tending to infinity, $M'=M/l^2$ and $x=(l-1)M'$.
The lower indicators are exactly independent over complete periods.
Adding one bit costs at most its entropy in total correlation, tending
to zero because its hit probability is $1/l+O(l/x)$. Yet
$M\mathcal E_2(R)=M/x=l^2/(l-1)$. Even the residue divergence from $U$
is finite, $\log(M/x)$, when $M>x$. Missing cells under the first law
do not produce infinity in that direction.

**Lemma 12.1.** Write $P_j$ for block laws, $Q_j$ for their products
of marginals. Expanding the log ratio gives

$$
D(P\|Q)=\sum_j D(P_j\|Q_j)+D(P\|\textstyle\bigotimes_j P_j).
$$

Equation (3) by conditioning is sound on histories of positive mass.
The lower comparison holds in expectation. For an individual history
it can fail even for binary variables. Let a fair bit select either
two independent fair bits or two copies of one fair bit. The second
block has dependent bits overall, but divergence zero conditional on
the first choice. The maximum in (4) is a valid upper bound over
possible histories, yet no bound on it follows from the unconditional
block divergences. Two singleton copies of the *same* fair bit already
give total divergence $\log 2$ with zero block divergences. Even summing
uniform $o(1)$ over $O(\log x)$ blocks requires a rate.

**Witness using only the paper's indicators.** Take $Y=x^{1/5}$ and
singleton blocks, so each block divergence is identically zero and each
modulus is at most $x^{2/5}$. I show the full divergence stays bounded
away from zero. Write $\pi_p=P(X_p=1)$. Choose fixed $0<\beta<1/5$
so small that $\sum_{x^\beta<p\le Y}1/p>3$ for large $x$. This follows
even from the stated bounded remainder in Mertens, since the difference
of main terms is $\log((1/5)/\beta)$. The corrected error below gives
$\sum_{x^\beta<p\le Y}\pi_p>2$ and each $\pi_p\le 2x^{-\beta}$.
Fix an integer $m>1/\beta$. Greedily make $m$ disjoint groups from
this interval, stopping each as its mass reaches $1/m$. The total
overshoot is $o(1)$. Under $Q$, the event of a hit in each group has
probability at least $\delta=(1-e^{-1/m})^m>0$. Each pattern there has
$Q$-mass at most $(2x^{-\beta})^m$. At most $x$ patterns occur under
$P$, so their share of this event under $Q$ is $o(1)$. Grouping by
the support of $P$ now gives

$$
D(P\|Q)\ \ge\ -\log Q(\operatorname{supp}P)
\ \ge\ -\log(1-\delta+o(1)).
$$

Projection onto these indicators gives the same obstruction for any
larger cutoff, in particular Theorem 9.11's. This defeats the full
$o(1)$ conclusion, **without** disproving $o(\log\log X)$.

The lemma states no bound on the number of blocks. For this $Y$ even
an optimal partition with $M_j\le x^{1-\varepsilon}$ requires
$k\ge 2\vartheta(Y)/((1-\varepsilon)\log x)\gg Y/\log x$, exceeding
the suggested $O(\log x)$. For example with $\varepsilon=1/20$ one
can greedily pack in increasing order up to the cap. Every block before
the last has $M_j>x^{1-1/20-2/5}$ since each factor is at most $x^{2/5}$.
The last contains a prime above $Y/10$ by the bounds on $\vartheta$,
so it too exceeds $x^{1/20}$ in modulus. Each block has divergence
$O(x^{-2\varepsilon})$ and the total law still has the above lower
bound. Theorem 12.2 also invokes sUH from Theorem 9.14 where Lemma
12.1 requires $o(1)$. If the cutoff $x^{1-\varepsilon}$ there is read
literally for primes rather than block moduli, it exceeds $\sqrt x$
for the small $\varepsilon$ used, and a single square above the
modulus cap cannot be packed. Reading it as a modulus cap permits
the one-block estimate, with no valid joint conclusion.

### 2. From information to a probability of no hits

For $x=Bp^2+r$, $0\le r<p^2$, the last block in Lemma 5.1 contains
$\min(r,p-1)$ hits, since its residues begin at 1. Thus

$$
\pi_p=\frac1p+\frac{\min(r,p-1)-r/p}{x}.
$$

At $x=p^2+p-1$ the error times $x$ is $(p-1)^2/p$, unbounded with
$p\le\sqrt x$. The $O(p/x)$ error does sum to $O(1)$ over that range.
The error in the individual log factor need not be $O(1/p^2)$.

Lemma 6.3 would bound every likelihood ratio by the exponential of
its **mean log**. For positive $f$, [14] instead gives
$E_P\log f\le D+\log E_Q f$, and Jensen gives
$E_P\log f\le\log E_P f$ in the wrong direction for the proposed
deduction. A two-point witness is $P=(3/4,1/4)$, $Q=(1/2,1/2)$
and $f$ the first indicator. The expectation ratio $3/2$ exceeds
$e^D=(3/2)^{3/4}(1/2)^{1/4}$.

**Proposition 6.4 itself fails.** Take $x=9$, $X=Y=3=\sqrt x$, $t=1$.
The two hit sets are $\{1,4,5,8,9\}$ and $\{1,2,9\}$. The marginal
parameters are $5/9,1/3$, covariance $d=1/27$. The four joint cells
differ from their product by $\pm d$, hence
$\chi^2=d^2/[(20/81)(2/9)]=1/40$. With $c=1-e^{-1}>3/5$,

$$
E_P e^{-S}-E_Q e^{-S}=c^2 d>1/75,\qquad
(e^D-1)E_Q e^{-S}\le (1-5c/9)(1-c/3)/40<1/75.
$$

The failure persists with **growing cutoffs** in Theorem 9.13's
one-block regime. Take $X=Y\to\infty$, $x=M^2+1$, $h=1/x$. Thus
$Y\le\log x$ eventually and $x^{1/20}\le M\le x^{19/20}$.
There are complete periods followed by a single all-hit observation.
Consequently $P=(1-h)Q_0+h\delta_{\mathbf1}$ where
$Q_0(\mathbf1)=M^{-1/2}$. For $f=e^{-S}$,

$$
\frac{E_P f}{E_{Q_0} f}\ge 1-h,\qquad
\frac{E_Q f}{E_{Q_0} f}
=\prod_{p\le Y}\left(1-\frac{hc(1-1/p)}{1-c/p}\right)
\le (1-3h/10)^{\pi(Y)}\le\frac1{1+3h}
$$

once $\pi(Y)\ge10$, using $1-u\le e^{-u}$.
But $e^D\le e^{D(P\|Q_0)}\le1+\chi^2(P\|Q_0)
=1+h^2(\sqrt M-1)<1+h$. Thus $e^D E_Q f<E_P f$
since $(1+h)/(1+3h)<1-h$ for $0<h<1/3$. The same argument with
$c=1$ works for $f=\mathbf1_{\{S=0\}}$ against the exact marginal
product. These witnesses concern the exact comparison, before any
big-oh replacements. The elementary bound $P(S=0)\le E_P e^{-tS}$
and factorization under $Q$ survive.

### 3. From probability to eventual coverage

Even granting the proposed comparison, for $2\le X\le\sqrt x$ and any
$t>0$ put $c_t=1-e^{-t}$. Uniformly,

$$
\log E_Q e^{-tS}
=\sum_{p\le X}\log(1-c_t\pi_p)
=-c_t\log\log X+O(1).
$$

Indeed the marginal errors have bounded sum, $\pi_p\le2/p$, the few
small primes stay away from probability 1 for large $x$, and the
squares have bounded sum. The proposed upper bound $e^D E_Q e^{-tS}$
is thus **at least** a constant times $1/\log X$, even if $t$ varies
and $D=0$. With $D=o(\log\log X)$ the formal fixed-$t$ upper estimate
is at best $(\log X)^{-c_t+o(1)}$ by this calculation. No choice
reaches the exponent $1+\eta$ of Theorem 6.9 or the $>1$ needed in
Theorem 9.11 step 7. Neither [15] nor [16] changes the product.
At $x=2^k$ the bound cannot be summable even with $X=\sqrt x$.
Slowing $X$ to $O(\log x)$ gives at best $\log X=O(\log k)$, and
$\sum_k(\log k)^{-c}$ diverges for every fixed $c>0$.

**Theorem 9.13.** For $0<\varepsilon<1/10$, fixed $C>0$ and
$Y\le C\log x$, the lower requirement $M_j\ge x^\varepsilon$ need
not be feasible. For instance $Y=\sqrt{\log x}$ has total product
$x^{o(1)}$. Even $Y=c\log x$ fails if $6c<\varepsilon$. When the total
reaches the minimum, every prime square is $x^{o(1)}$ and one can
pack to just over the lower threshold and merge a small leftover with
the preceding block, staying below the upper cap. Simply filling to
the upper cap does not by itself check the final lower bound. For a
feasible partition,
$r\le2\vartheta(Y)/(\varepsilon\log x)=O_\varepsilon(Y/\log x)$,
bounded for fixed $C,\varepsilon$. Proposition 9.7 as corrected gives
the individual estimate attributed to Lemma 12.1. Neither Lemma 9.10
nor Lemma 12.1 justifies summing those estimates as an upper bound
on $D$.

In fact for every $2\le X\le C\log x$ the **actual** no-hit probability
is $\asymp_C 1/\log X$. To see this, use $Z=\min(X,(\log x)/10)$.
The product $M_Z$ through $Z$ satisfies $M_Z\le x^{0.6}$ for large
$x$. The no-hit event through $Z$ has probability
$\prod_{p\le Z}(1-1/p)(1+O(M_Z/x))$ by counting complete periods
and the possible final partial period. For any $Z<p\le X$, the
intersection with a hit at $p$ has probability equal to the same
product times $1/p$ with relative error $O(M_Zp^2/x)=o(1)$ by
coprimality. The sum of the extra $1/p$ is $O_C(1/\log\log x)$
when there are extra primes, by the bound on $\pi(Y)$ above. The
union bound and Mertens prove the claim, uniformly. Thus a density
bound of the indicated form survives for these cutoffs. **Summability
itself is false.** For instance take $x=2^k$,
$X=Y=(\log x)/10$, $C=1$, $\varepsilon=1/20$. One block satisfies
$x^{0.12}\le M\le x^{0.6}$ and $D=o(1)$, yet the probabilities are
of order $1/\log k$. This also tests the slow-growth proposal in §9.11
in a case free of block dependence. Choosing $(\log x)^\alpha$ with
$\alpha>1$ would leave that theorem's range.

**What is being counted.** For each prime a representation is equivalent
to a hit *and* $p^2\le n$. A hit below $p^2$ occurs precisely for
$n<p$, with quotient zero. At $X=\lfloor\sqrt x\rfloor$ every
representation yields a hit but the converse fails, e.g. $n=1$.
The equality in §10.2 therefore fails. At a truncated cutoff,
absence of a small-prime representation need not imply an exception,
contrary to Theorem 9.11 step 2. Already $n=11=3^2+2$ has no
representation with $p\le2$. The safe bound for $X\le\sqrt x$ is
$|E\cap[1,x]|\le xP(S=0)+\lfloor X\rfloor$, because an exceptional
integer above $X$ has no hit. The additive correction is small for
density, but none of these observations justifies the asserted
equality or a finiteness argument.

**Borel–Cantelli.** Even summable proportions say only that a sample
from each range hits the exceptional event at most finitely often
almost surely, after the samples are placed on a common probability
space. Take the infinite deterministic set $\{2^j:j\ge0\}$.
Its proportions through $2^k$ are $(k+1)/2^k$, summable, yet every
dyadic interval contains an element. The claim
$\sum_k|E(2^k)|<\infty$ in §§9.9 and 10.3 loses a factor $2^k$.
For cumulative counts the series actually diverges already because
$1\in E$. With disjoint counts the factor is still needed. Thus even
a much stronger density bound would not supply the step in Theorems
6.9, 8.5, 9.11, 9.13 and 10.2. Theorem 9.14 summarizes those routes.
Citing it and then the same roadmap in Theorem 12.2 supplies no
separate proof.

## Premises and source interfaces

No native L-claim or pending local dependency is used by the frozen
deduction. There is no batch acceptance order. I treat the external
statements below only to the depths indicated. The decisive failures
persist if the GRH premise and the cited prime estimates are granted.

- **GRH.** Alpöge, original edition of 20 November 2026,
  `src/Main.lean`, `LFunction_eq_zero_re`, and `src/Statements.lean`,
  `DirichletLZerosOnLine`. The supplied extract is from `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
  and `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/04_l_function_eq_zero_re.txt`.
  **Claims checked** against the provided definition and header. The
  nonzero natural modulus, complex character, strict strip, vanishing
  of the character's own continued function and real part $1/2$
  match the hypothesis in the restatement. This includes imprimitive
  characters and modulus 1. The premise supplies the stated GRH
  alternative exactly. I did not inspect or replay a formal proof or
  independently verify the library definitions. This is an assumption
  for the implication. It has no variance or entropy conclusion.
- **[14] Picard-Weibel and Guedj**, arXiv:2202.05568v1, 11 February
  2022, §3.1, p. 4, (4) and following inequality. **Claims checked,
  finite specialization proved independently.** For real measurable
  $h$, the displayed identity is
  $\log\int e^h\,d\pi=\sup_{\nu:D(\nu\|\pi)<\infty}
  (\int h\,d\nu-D(\nu\|\pi))$. In the finite case subtracting each
  objective from the left side gives the divergence from
  $e^h\pi/\int e^h\,d\pi$, nonnegative by convexity and zero at that
  tilted law. With $\nu=P,\pi=Q,h=-tS$ this is a bound on $-tE_PS$.
  It does not yield Lemma 6.3. I did not verify the general measurable
  case. [12] Cover–Thomas (2nd ed., 2006, Lemma 11.6.1 p. 370 as
  cited) and [13] Donsker–Varadhan IV (1983) were **unread**,
  outside the supplied set. Neither is needed as authority. The
  alleged inequalities in Lemmas 6.3 and 8.2 were checked directly.
- **[15] Thorner and Zaman**, arXiv:2108.10878v2, 21 September 2021,
  pp. 1, 3. **Claims checked**, proofs uninspected. For $q\ge2$,
  $(a,q)=1$ write $T=\sum_{x-h<p\le x,\ p\equiv a\bmod q}\log p$.
  Equation (1.1) under GRH states
  $T=h/\varphi(q)+O(\sqrt x\log^2 x)$, $x\ge q$, in a discussion of
  equidistribution when $h/\varphi(q)\ge\sqrt x\log^2 x$.
  Theorem 1.1 uses $4\le h\le x$, $(\lambda,\theta)=(1,7/12)$
  without an exceptional real zero in
  $\Re s\ge 1-1/(13\log(q(|\Im s|+3)))$. With such a zero
  $\beta_1$ of the unique nontrivial real character $\chi_1$ identified
  there, $\theta=32/37$ and
  $\lambda=h^{-1}\int_{x-h}^x(1-\chi_1(a)t^{\beta_1-1})\,dt$.
  For $0<\eta<1-\theta$, $\lambda h/\varphi(q)\ge x^{\theta+\eta}$,
  it gives $T=(\lambda h/\varphi(q))(1+O_\eta(e^{-c_1\log x/B}))$
  with effective $c_1(\eta)>0$ and
  $B=\log q+(\log(x/h))^{2/3}(\log^+\log(x/h))^{1/3}
  +(\log x)^{2/5}(\log\log x)^{1/5}$, the middle term zero at $h=x$.
  Corollary 1.4, $h=x$, $x\ge q^{12}$, gives the same main term with
  relative error $O(e^{-c_4\log x/\log q}
  +e^{-c_4(\log x)^{3/5}/(\log\log x)^{1/5}})$ with effective absolute
  constants. GRH excludes the indicated exceptional zero within
  $0<\Re s<1$. Even granting $\lambda=1$ throughout, none supplies
  estimates of the required strength on all divisors of the large $M$,
  nonunits or integer counts.
- **[16] Dudek, Grenié and Molteni**, arXiv:1606.08616v1, 28 June
  2016, pp. 1–2. **Claims checked** for Theorem 1.1 and Table 1,
  proof uninspected. With GRH, $q\ge3$, $(a,q)=1$ and any listed
  tuple $(\alpha,\delta,\rho,m,m')$, if
  $h\ge\varphi(q)(\alpha\log x+\delta\log q+\rho)\sqrt x$ and
  $x\ge(m\varphi(q)\log q)^2$, a prime in the class has $|p-x|<h$.
  Replacing $\alpha$ by $\alpha+1$ and $m$ by $m'$ gives at least
  $\sqrt x$ such primes. For example the first tuple is
  $(1/2,1,30,70,130)$. The listed Theorem 1.2 is **unavailable and
  unread**. The second supplied page contains only Table 1. The
  nearby bound attributed there to Dusart is for $\psi$ with
  $x\ge\max(\exp(5q/4),10^{10})$ and constant $1/(4\pi)$. The visible
  text does not support §9.2's uniform
  $|\pi(x;q,a)-\operatorname{Li}(x)/\varphi(q)|
  \le\sqrt x\log^2(xq)/(8\pi)$ for all $q\le x$ and reduced $a$.
  I make no assertion about the omitted text.
- **Scope of the extra estimates.** Lemma 9.12(b) and Theorem 9.13
  add “uniform estimates” of [15,16]. I grant even the desired
  reduced-class bound
  $\pi(x;q,a)-\pi(x)/\varphi(q)=O(\sqrt x\log(qx))$ for $q<x$
  in §9.5 for the sake of testing the inference. It has not been
  established here from those extracts. Changing prime weights to
  counts would require partial summation and checking the ranges.
  Neither that change nor a stronger prime error bound would change
  $N(x;q,b)-x/q$ in Lemma 9.1. On the prime reading even $b=0,q=2$
  counts only one prime while the proposed main term is $\pi(x)$.
- **Classical background.** The supplied Mertens estimate
  $\sum_{p\le y}1/p=\log\log y+O(1)$ is taken as stated, used also
  in the product estimates by expanding the log with summable
  quadratic error. [19] Davenport, 3rd ed., Ch. 1 as cited for it,
  was **unread**. No prime number theorem is needed for the checks.
  The first Borel–Cantelli lemma as supplied follows directly from
  the tail union bound on a common space, without independence.
  Neither a sharper Mertens constant nor independent sampling is
  assumed.

## Checklist verdicts

1. **Quantifiers and scope — fail.** The almost-all to all upgrade
   fails. The exceptional set is dropped in passing from sampling to
   deterministic coverage. The cutoff and the quotient-zero boundary
   invalidate exact identifications. No separate liminf versus limsup
   comparison occurs.
2. **Circularity — no direct circular premise found.** No induction
   presupposes termination and no assumption equating to finiteness is
   used to initiate the proof. Theorem 12.2 invokes 9.14 which already
   announces the same conclusion. This reuses an unsupported route.
3. **Model and convention changes — fail.** Convergence in the product
   law, in blocks or at a truncated cutoff does not give the requisite
   assertion for integers. Residue and bit laws differ, as do prime and
   integer discrepancies. The named model-class classification test
   for extensions of an axiom system is inapplicable. The analogous
   entailment checks for the actual changes of model fail.
4. **Finite and statistical overreach — fail on averaging.** The
   probabilistic deduction from dyadic proportions fails even with
   independent draws. The blocks share a single input and their
   correlations remain unbounded by the stated argument. No finite
   experiment is used as more than base-case evidence in this scope,
   and there is no inference from finitely tested parameter instances.
5. **Uniformity — fail.** The marginal error, primitive sums, divisor
   remainder, ranges of $q$, extra modulus in the variance target,
   block count and the optimized exponent fail as specified above.
   The required uniformity in conditioning histories is absent. There
   is no valid bound with the claimed constant dependence in those
   ranges. The named finite-to-infinite extrapolation pattern is absent
   as a *testing* issue. These defects are analytical.
6. **Extremal conclusions — fail.** In the actual energy units the
   empirical minimum for $M>x$ is $1/x$. In the product bound the
   supremum of $1-e^{-t}$ is 1, unattained at finite $t$. The sharpness
   inference in Remark 9.3 is unsupported. The finite variational
   supremum in [14] is attained at the tilted law.
7. **Consequences and composition — fail.** The necessary inventory
   of feasible blocks, their total dependence, admissible moduli,
   expected errors and summability hypotheses are not supplied.
   A composition inherits these gaps. The claimed consequences in
   §§6–10 and 12 were tested separately above, including 9.11,
   9.13 and the roadmap. A one-block bound and a logarithmic-cutoff
   density estimate survive without the asserted finiteness.
8. **Computation — inapplicable.** No computational premise, certified
   bracket, iteration cap, phase window, harness leg or failure exit
   underlies this argument. Small examples and asymptotic families
   are derived above with exact inputs.
9. **Reproduction — inapplicable.** No rerun, coverage, pass-count,
   cache-based gate or generator claim enters this scope. There is no
   computational batch or prescribed second cycle.
10. **Source and verdict fidelity — mixed.** The frozen claim accurately
    reports the stated GRH branch and conclusion on both cited pages.
    The GRH declaration matches the premise. The entropy and progression
    applications fail the source and scope checks above. Verifier
    quotations and prior grading records were outside the read set.
    The verdict below is written in full.

## Verdict and grading

**Theorem 9.14, GRH branch — proof defective; statement unresolved.**
The predicted full energy and $o(1)$ divergence fail at the intended
large cutoff. The latter lower bound does not decide sUH itself, and
the passage from sUH to finiteness fails independently.

**Theorem 12.2, GRH branch — proof defective; statement unresolved.**
Even exact control of all one-block divergences as claimed does not
justify the joint estimate. Theorem 8.5 depends on the failed probability
and summation arguments.

**Problem 676 through the stated Dirichlet premise — proof defective; statement unresolved.**
Granting that premise does not validate this deduction. This review neither proves nor disproves eventual
representability, and does not certify or challenge a formal proof of
GRH. A separate grader must assess the report and independence.
