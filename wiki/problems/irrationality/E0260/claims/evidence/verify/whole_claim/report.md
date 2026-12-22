---
name: problems/irrationality/E0260/claims/evidence/verify/whole_claim/report
title: "Problem 260 — Independent review of the written proof"
desc: |
  Independent written review of Han Wang's dyadic density theorem
  and its application to the irrationality question in Problem 260.
created: 2026-12-22T05:01:40Z
updated: 2026-12-22T05:01:40Z
---

# Problem 260 — Independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6). I had a fresh
context, had no role in constructing the argument, and had not used it in
other work. I was charged to find a counterexample, a missing essential
deduction or a failure of the audit. I received no private reasoning,
prior verdicts, grading information or other mathematical material outside
the assigned extraction. No excluded exposure occurred.

**Frozen subject.** The freeze was 2026-12-22 04:37:38 UTC. I examined the
following frozen text on 2026-12-22, 04:47–04:51 UTC.

- `wiki/problems/irrationality/E0260/_index.md`, Statement.
- `wiki/problems/irrationality/E0260/claims/2026_06_23_wang_grau_ribas.md`,
  Claim, including the conclusion about the sequence and the answer to the
  problem.
- Han Wang, *Positive dyadic density for rational weighted binary
  expansions*, [arXiv:2606.24972v3](https://arxiv.org/pdf/2606.24972v3),
  17 July 2026. Theorem 1.1, Corollary 1.2 and the written proof, §§1–9,
  Appendices A–E. The version and sole authorship agree with the title page.

**Reading boundary.** The allowed and actual read set consisted of
`subject.md` (the frozen statements, conventions and source identification),
`verification.md` and the supplied `wang.pdf`, pp. 1–32. I read the
mathematical text of p. 24 from the page image, including the end of §8,
§9 and Lemma A.1. The process declaration was omitted in the reading copy.
The supplied texts stayed unchanged. I used no live repository, external
search, other report, formalization or implementation. The analysis and
independent checks are below. This proof requires no mathematical code,
external data or computational rerun.

## Restatement

Use positive integers for the values of the strictly increasing sequence,
as specified by the claim and §1, and take dyadic scales to mean
$X=2^L$ for positive integers $L$. For each positive integer $Q$ there
exists $c_Q>0$ such that for **every** infinite set $S$ of positive
integers and every integer $P$ with $(P,Q)=1$ and
$\eta_S=\sum_{a\in S}a2^{-a}=P/Q$, there is an $L_0$ such that
$$
  \#(S\cap(2^L,2^{L+1}])\ge c_Q 2^L\qquad(L\ge L_0).
$$
The constant is independent of the support, numerator and scale. An onset
that may depend on the support suffices. If “denominator $Q$” permits a
nonreduced expression, take the minimum of the positive constants for the
finitely many divisors of $Q$.

For **every** strictly increasing positive integer sequence satisfying
$a_n/n\to\infty$, the count in $(X,2X]$ is $o(X)$, so its weighted
binary series is irrational. This answers the assigned question.

## Premises and reading depth

I traced all deductions through the frozen proof and the consequence back
to the hypotheses above. No native claim, pending premise, batch ordering
or live standing check is involved. The source interface is Wang v3,
Theorem 1.1 (p. 2, proved through p. 24), applied to the support of the
sequence with its rational value written in lowest terms, and Corollary
1.2 (p. 3). **Proof verified** for these two results in the stated scope.
I checked the arithmetic, combinatorial and measure arguments below,
including the supporting lemmas in Appendices A–D. Appendix E is
illustrative. No other literature theorem is needed. I did not check the
historical or comparative claims in §1 against their cited works. They
supply no deduction of irrationality. There is no assumed gap condition,
density statement, randomness, or bound on the descriptive complexity of
the support.

## Checks of the argument before the two counts

**Carries and endpoints (§3, §4.1).** Absolute convergence follows from
$\sum_{n\ge1}n2^{-n}=2$. Put $d_n=1_S(n)$. Subtracting
$Q\sum_{n\le x}nd_n2^{x-n}$ from $P2^x$ gives an integer
$R_x=Q\sum_{j\ge1}(x+j)d_{x+j}2^{-j}$ for each integer $x\ge0$.
Infinitude gives $1\le R_x\le Q(x+2)$, and advancing one place gives
$R_{x+1}=2R_x-Q(x+1)d_{x+1}$. Through the zeros of a gap $g$ after
$x$, $2^{g-1}\le Q(x+g+1)$. The ratio on the left divided by
$x+g+1$ increases with $g$, so for large $x$ even $g=x$ is impossible
and $g\le\log_2 x+O_Q(1)$. This also controls a gap beginning well
before a cut. For small starting coordinates the same inequality bounds
the gap by a constant depending only on $Q$ and the finite range of $x$.
It applies at $x=0$ for the first support point as well. Thus all gaps
starting at or before $2X$ have size at most $L+C_{\rm gap}$ after
enlarging the constant. There are $\gg_Q X/L$ points available before
an anchor, and all $m=1+\lfloor\kappa L\rfloor$ gaps stay in the
stated $O_Q(mL)$ enlargement, even at either end of the dyadic block.

**Sparse lower bound (4.1–4.3).** Let $i,\ell$ index the first and
last points in $(X,2X]$. For each $0\le j<m$ the sum over anchors of
$g_{k-j}$ telescopes to $a_{\ell+1-j}-a_{i-j}$. This is at least
$X-O_Q(mL)$, including when a support point equals a cut. Summing gives
$mX-O_Q(m^2L)$, sufficient uniformly for $m=O(L)$. The anchor is
$a_k$ and the window ends at $a_{k+1}$. This last gap has been counted.
Take $I_L=[2L+C_0,2L+C_0+c_IL]$ with $C_0>C_{\rm gap}$ and $c_I>0$
fixed. With $K_X$ the anchor count and $y=(W_k^{(s)}-T-\varepsilon L)_+$,
one has for every $T\in I_L$
$$
 \sum_k y(k,T)\ge mX-O_Q(m^2L)
              -K_X\big((2+c_I+\varepsilon)L+C_0\big).
$$
For example $\varepsilon=1$ and
$\delta_{\rm lb}<\kappa/[4(4+c_I)]$ allow $c_{\rm lb}=1/2$
eventually when $K_X\le\delta_{\rm lb}X$. Thus the integrated lower
bound is on the exact quantity used later. If $K_X\le c_*X$, the
part with $0\le y\le mZ_0$ contributes at most
$Z_0 c_* mX|I_L|$. No average gap estimate has been used as an
individual gap bound.

**Prefix, entropy and lattice (§5.1, A.1–A.2, B.1, C.1).**
Fix $C_{\rm aff}>2$, $B>2$, $\Gamma>1$, $0<\rho<1/6$.
For binary entropy $H_2$, write $E(A)=A H_2(\kappa/A)$, $\Delta=E(C_{\rm aff}+1)$ and
$\delta_{\rm ext}=E(\Gamma+1)$. Both exponents vanish with $\kappa$,
so the two strict margins in (2) and the entropy ratio conditions are
simultaneously possible. For a span bound $N=AL+O_Q(1)$, the total
number of positive words of at most $m$ gaps is bounded by
$\sum_{r\le m}\binom Nr$ after integer rounding. This follows by
recording all partial sums as a subset of $[1,N]$. At $a=m/N<1/2$,
weighting the binomial expansion by powers of $a/(1-a)$ bounds the sum
by $2^{NH_2(a)}=X^{E(A)+o(1)}$. This also gives the fixed-span bound
in A.1 by selecting $r-1$ cuts among $h-1$ places.

When $y>mZ_0$, the shortest prefix spanning more than $C_{\rm aff}L$
ends by $(C_{\rm aff}+1)L+O_Q(1)$. The available window has span
$y+T+\varepsilon L$. Since $m>\kappa L$, a fixed large $Z_0$ ensures
both existence and remaining span at least $y/2$. Count each anchor
admitting any such threshold just once in determining frequency.
Rarity gives fewer than $R_X=X^{1/2+\rho}$ anchors per word. Their
mass divided by $mX|I_L|$ is at most
$(L+C_{\rm gap})X^{\Delta+1/2+\rho-1+o(1)}=o(1)$.

For prefix partial sums $G_j$ and total $G$, the carry at the end is
$2^G R_x-Q\sum_j(x+G_j)2^{G-G_j}$. Differences $(u,v)$ of points
$(x,R_{x+G})$ therefore satisfy
$v\equiv-Q(\sum_j2^{G-G_j})u\bmod 2^G$. In the determinant of two
differences the multiple of $u$ cancels. A nonzero determinant would
have magnitude at least $2^G>X^{C_{\rm aff}}$, impossible since both
diameters are $O_Q(X)$. This uses the coefficient one of the carry
and works even when $Q$ is even. Different anchors give distinct
starts $a_{k-s}$. Translation to $x+G$ preserves their differences.
A frequent prefix therefore gives a unique line of primitive direction
$(H,K)$ with $0<H\ll_Q X/R_X$. The realized starts may skip arbitrarily
many lattice points. The full progression is only an upper bound.

**Actual continuations (§5.2, C.2).** A gap $g$ sends $(x,R)$ to
$(x+g,2^gR-Q(x+g))$. The direction becomes $(H,2^gK-QH)$,
so its primitive horizontal step divides $H$ and its normalized slope
changes by $\mu\mapsto2^g\mu-1$. These identities apply on each
subfamily realizing that gap, even a singleton. The next strictly
interior gap requires $2^{-g}<\mu<2^{1-g}$, permitting at most one
choice. A boundary value cannot reenter the interior. Zero goes to
$-1$, and one persists only with unit gaps. The transition costs at
most one entry gap, $m$ unit moves and one exit gap, hence at most
$m+2(L+C_{\rm gap})$. This covers starts on the boundary and an
unfinished transition. A start already exterior costs nothing.
For sufficiently large $Z_0$ this cost is at most $y/8$. If the initial
interior span is less than $y/8$, at least $y/4$ of the window must
therefore follow a genuine exterior state. Otherwise the pair is
assigned to the interior, even if it later exits.

## Weakest steps and independent derivations

### 1. Can a long interior path have too few usable blocks?

In §§6.1–6.2 the path is a suffix of the initial interior segment once
its denominators stabilize. Initially its reduced denominator divides
$QH$, so its power of two has exponent at most $L+O_Q(1)$. For a
reduced slope $u/q$, reducing $(2^g u-q)/q$ cancels precisely
$\gcd(2^g,q)$. The odd part stays fixed. For initial exponent $a$,
the first span at least $a$ leaves an odd denominator and costs at
most $a+L+C_{\rm gap}$.
A pure power of two would then give an integer in $(0,1)$, impossible
on a path this long. One more gap if needed makes the numerator odd.
The total loss is at most $3L+O_Q(1)$, at most half the initial
interior span by the cutoff. The remaining $n$ gaps, $1\le n\le m$,
have span $G\ge y/16$ with a common odd $q>1$.

One can test the denominator bound on the **largest** gap. At its
start $\mu\ge1/q$ and $2^g\mu<2$, giving $q>2^{g-1}\ge
2^{G/n-1}$. This implies Lemma 6.3 directly. It also checks the
product argument there, since $2^gK_i=QH+K_{i+1}<2QH$ and each
$K_i\ge1$. In the bands $D\le q<2D$, $Z\le G/n<2Z$, this gives
$D>2^Z/4$, $Z\ge Z_0/32$ and every gap at most
$\ell_D=\lceil\log_2(4D)\rceil\le L+O_Q(1)$.

I tried concentrating almost all the span in a final incomplete block
and blocks with excessive numbers of short gaps. Greedy completion at
$B\ell_D$ gives spans $h\le(B+1)\ell_D$. The suffix lost through
incompletion or the forward test costs at most
$3L+2C_{\rm gap}+(B+1)\ell_D$, at most $G/4$ once $Z_0$ is fixed
large enough. The disjoint remaining blocks failing $r\le4h/Z$
cost at most $Zn/4\le G/4$, whatever the clustering. Therefore
$H_{\rm cov}\ge G/2$. The split $yh/H_{\rm cov}$ sums exactly to $y$
and is at most $32h$. The block selection uses only the anchor.
For each encoding band, A.1 bounds the number of words by
$C_B\ell_D^3 2^{(B+1)\ell_D H_2(5/Z)}$. For all large $Z$ the
entropy coefficient is below $1/8$. Using $2^{\ell_D}\le8D$ and
$D>2^Z/4$, the polynomial prefactor even after multiplication by
$\ell_D$ is eventually absorbed within $D^{1/2}$ together with the
exponential. This verifies (9) and A.5 uniformly up to unbounded $D$.

### 2. Can one encoding hide parallel translated lines?

This is the critical step of §§6.3–6.4 and C.2–C.4. Take any two
realizations of the same encoding, allowing different initial prefixes,
parameter origins and block offsets. The final interior slope after the
block is $2^h\mu-M$ for the same integer $M$ (A.4). The two starting
slopes differ by less than $2^{-h}<1/(4D^2)$, whereas distinct fractions
in the band differ by at least $1/(4D^2)$ by cross multiplication
(A.3). The common slope $u/q$ forces the primitive direction
$$
 (H,K)=\big(q/\gcd(q,Q),\, Qu/\gcd(q,Q)\big).
$$
Indeed $K/H=Qu/q$ in reduced coordinates. Thus $H$ is odd and
$\gcd(H,2^gK-QH)=1$ for every next gap. No primitive scaling is lost
on the block or its reserved continuation. Both occurrences realize the
same forward gaps through the first span $G_*>2L+C_{\rm gap}$ by
interior uniqueness. The last-gap bound puts that word within the
reserved $3L+2C_{\rm gap}$.

For a direct test of translation ambiguity, subtract the two actual
states at matching stages and put
$D_i'=H\,\Delta R_i-K_i\,\Delta x_i$. Then $\Delta x_i$ stays fixed,
$\Delta R_{i+1}=2^g\Delta R_i-Q\Delta x_i$, so
$D'_{i+1}=2^gD'_i$. At the forward endpoint
$|D'_{\rm end}|\ll_Q HX$ by the carry box and $0<K_i<QH$.
At the block endpoint this forces
$$
 |D'_{\rm block\ end}|\ll_Q HX2^{-G_*}
 \ll_Q R_X^{-1}<1
$$
eventually. This integer vanishes, and reversing through the block
gives $D'_{\rm start}=0$. Equivalently $b=HR-Kx$ agrees at both
starts. Its single-state update is $2^g(b-Kg)$, as in (10). The
common line follows without identifying any original parameter origins.

Coprimality now puts the block starts in one residue class modulo $H$.
Their count is at most $1+4X/H\ll_Q X/D$ since $H\ge D/Q$ and
$D\le QH\ll_Q X$. If $x_b=a_i$, the offset $j$ gives
$k=i-j+s$. The anchor fixes the construction and the start identifies
the retained block uniquely. Even repeated identical words in one
window do not create a second factor $m$. Thus a single encoding
costs $O_Q(mX|I_L|\ell_D/D)$ in mass after integrating its components
over their allowed thresholds. By (9) the normalized cost of its band
is $O_Q(D^{-1/2})$. The sum over dyadic $D\gg_Q2^Z$ is
$O_Q(2^{-Z/2})$. Summing over dyadic $Z\ge Z_0/32$ costs at most
$C_Q\sum_{j\ge0}2^{-2^j Z_0/64}$, tending to zero independently of
the support. This checks Theorem 6.9 and the interior estimate of D.1.

### 3. Can an exterior trajectory lose its original parameter?

In §7 and B.3, C.5 fix a frequent prefix $p$ and its original
parameterized line. For realized exit data, the number of interior
moves determines those moves successively. If a boundary is reached
from the interior, its specified value fixes the entry gap by
$2^g\mu=1$ or $2$. A starting boundary needs no entry gap.
The recorded number of unit moves at one and the exit gap complete
the word. An initially exterior state uses the empty word. I read
the empty-interior equivalence on p. 21 in its stated direct-exit
case only. A starting slope one can wait through unit gaps.
These cases use $O_Q(m^2L)$ labels.

Keep $H$ from the original line throughout. At the first exterior
state, the integer $K_{\rm ex}$ is at most $-1$ or at least $QH+1$.
If negative, $-K$ grows by at least $2^g$ as a factor at each step.
If above $QH$, then
$K'-QH=2^g(K-QH)+(2^g-2)QH\ge2^g(K-QH)$.
Hence after a common post-exit word of span $G$, two original
parameters separated by $d$ differ by at least $2^G|d|$ in carry
or in complementary carry $Q(x+2)-R$, respectively. Both coordinates
lie in intervals of length $O_Q(X)$. This proves the
$1+O_Q(X2^{-G})$ bound of 7.1–7.3, even after transformations with
nonprimitive direction.

Choose $Z_0$ so $mZ_0/4>\Gamma L$. The shortest post-exit word
crossing $\Gamma L$ spans at most $(\Gamma+1)L+O_Q(1)$ and has at
most $m$ gaps. The subset count above gives $X^{\delta_{\rm ext}+o(1)}$
choices including the exit labels. Since $\Gamma>1$, each fixed
prefix, exit label and word admits at most one original parameter
eventually. Every counted anchor supplies one and, conversely, its
post-prefix coordinate minus $G(p)$ fixes the left support point and
therefore the anchor. The normalized mass is at most
$(L+C_{\rm gap})X^{\Delta+\delta_{\rm ext}-1+o(1)}=o(1)$.

## Strongest attack

I tried to invalidate Theorem 7.5 by merging coincident geometric lines
and then counting only one window at a given endpoint. Minimality of the
prefix alone cannot recover its start. For $M=\lfloor C_{\rm aff}L\rfloor$
take gaps totaling $M-1$, followed by a gap of two. Prepending a unit
gap gives a different word ending at the same place. Both first cross
the required span on that last gap. The $M-1$ can be divided into a
fixed number of positive pieces of size at most $L$ for large $L$.
This tests indexing alone. I make no claim that a rational support
realizes these words.

The attack fails because (4) fixes the realized parameter set **for
each prefix**, and both the end of Proposition 7.3 and C.5 explicitly
use the fixed initial prefix for recovery. Count the labels $\ell(p)$
with their prefix index even if two geometric lines agree. There are
still at most $X^{\Delta+o(1)}$ labels, the very factor used in 7.5.
Every exterior anchor is in the image for its own label. Injectivity
of a map from parameters to anchors alone would not give the needed
upper bound without that coverage. In the interior count geometric
coincidence is harmless because the absolute block start and offset
recover the anchor directly. No unproved uniqueness of a prefix from a
geometric line is required.

## Composition and application

**§§8–9, Lemma 3.4 and Appendices B, D.** For each anchor, $y$ is
continuous piecewise affine in $T$. All section tests are finite
inequalities, with equality at $mZ_0$ assigned to bounded excess and
equality at $G_{\rm int}=y/8$ assigned to the interior for large
frequent pairs. A single anchor may change class with $T$, but the
pair belongs to exactly one class. All actual component weights are
measurable. Finite pointwise summation of the interior weights recovers
$y$ before integration. None of the upper estimates used a disjointness
assumption on projected anchor sets. Bounding each allowed threshold
section by $|I_L|$ is legitimate.

Fix the structural choices as functions of $Q$ or absolute constants,
then $\kappa$, the sparse constants and
$0<\theta<c_{\rm lb}/8$. All demands on $Z_0$ are fixed lower bounds,
including the one ensuring the interior tail is below $\theta/3$.
The two remaining normalized errors vanish with exponents separated
from zero by (2). For fixed $Z_0$ both are eventually below
$\theta/3$ independently of $c_*$. The window boundary loss divided
by $mX$ is $O_Q(L^2/X)$. This gives Proposition 8.2 with $r_Q=0$.
Choose $0<c_Q\le1$ with $c_Q<\delta_{\rm lb}$ and
$Z_0 c_Q<c_{\rm lb}/4$. Each sufficiently large scale with
$K_X<c_QX$ would give normalized mass at least $c_{\rm lb}$ and
less than $3c_{\rm lb}/8$ simultaneously. This excludes even isolated
late sparse blocks. The auxiliary lower-density observation on p. 3
also follows. For $X\le x<2X$, the block $(X/2,X]$ gives
$A_S(x)/x\ge c_Q/4$ eventually.

**Corollary 1.2 and the local consequence.** Strict increase supplies
an infinite support with no multiplicities. For $n=A_S(x)$ and
$x\ge a_1$, $n/x\le n/a_n\to0$ since $n\to\infty$ with $x$.
Thus $0\le K_X/X\le 2A_S(2X)/(2X)\to0$ even allowing arbitrary
real $X\to\infty$ in this last estimate. A rational sum would have
one fixed denominator and the opposite positive lower bound on the
dyadic scales. This is a contradiction.

The problem excerpt alone omits the range of $a_n$. The assigned
positive-integer convention matters. If arbitrary real values were
allowed, one could choose $a_n>2$ with
$a_n2^{-a_n}=2^{-(n+1)^2}-2^{-(n+2)^2}$. The right side is strictly
decreasing and positive, and $x2^{-x}$ decreases continuously to zero
on $[2,\infty)$. These solutions increase and exceed $(n+1)^2$,
yet the sum telescopes to $1/16$. This tests the scope only. The
source and frozen claim both specify the integer problem.

**Appendix E.** I checked the examples separately. For the even support
the geometric series gives $8/9$ and $R_{2m}=6m+8$, so $1/3$ is fixed
by gap two and $D=Z=2$. In the local second example the constant parts
of the carries run $624,624,619,454,9696,31$ and their increments
run $1,1,1,1,33,35$ under gaps $5,5,5,6,1$ at horizontal step $31$.
These satisfy the indicated bounds for $t=0,1,2$ and give the stated
direct exit and recovery. No infinite support or frequent occurrence is
inferred from that trace.

## Checklist

1. **Quantifiers, scope and exceptional sets — clear.** Every late
   dyadic scale is covered, with the two endpoint conventions checked.
   No almost-all upgrade or exceptional set was used. Infinitude,
   positive integer entries and strict increase are essential hypotheses.
2. **Circularity and termination — clear.** The carry law follows from
   rationality. The lower count needs only the gap bound. All searches,
   greedy blocks and transitions use finite words with positive gaps and
   the span guarantees proved above. No induction presumes the result.
3. **Model and convention changes — clear.** Realizations map to actual
   integer points. Enlarging to a lattice gives upper bounds only.
   Integrated weights are recovered exactly. No relaxed-system convergence
   or transport between axiom or certificate classes is used. Classification
   of such extensions is inapplicable.
4. **Finite and statistical overreach — clear.** The overlapping windows
   are counted with their multiplicities. No independence, sampling,
   heuristic averaging or extrapolation from finite examples occurs.
5. **Uniformity and inventory hypotheses — clear.** The common entropy,
   determinant, coverage and dyadic estimates hold over all realized
   labels. Every finite inventory has a proved bound. The two infinite
   band sums have a convergent majorant independent of the support.
   The order of choices leaves $c_Q$ dependent only on $Q$.
6. **Extremal conclusions — clear.** The positive lower bound is in
   units of count divided by $X$. The lower-density consequence is in
   units of $A_S(x)/x$. No optimal constant or attained extremum is
   asserted. Shortest and maximal segments exist in finite lists where
   used.
7. **Consequences and composition — clear.** The four contributions,
   transfer to an arbitrary sequence and separate $o(X)$ assertion were
   checked above. No unsupported premise or additional gap assumption
   enters the composition.
8. **Computation — inapplicable.** There are no numerical enclosures,
   bracket caps, test harnesses, failing-input requirements or exit
   codes. The arithmetic examples are exact and optional.
9. **Reproduction — inapplicable.** No computational coverage claim,
   rerun command or cache-based gate supports the argument. The
   independent mathematical derivations are retained here.
10. **Source and verdict fidelity — clear within scope.** The named
    version gives both results under the stated conventions. There is
    no prior verifier quotation in the extraction to validate. Standing
    prose and historical attributions are outside this review. Verdicts
    are written in full.

## Verdict and grading

- **Theorem 1.1 and the frozen block-density claim — refutation-failed.**
- **Corollary 1.2, the block-count consequence and the affirmative
  answer to Problem 260 under the assigned convention — refutation-failed.**

I found no unresolved essential deduction in this written proof. The
prefix index in the exterior count and the positive-integer convention
are the limits described above. This report addresses no other weights,
bases or formal proof. Grading and the independence ruling belong to a
distinct grader.
