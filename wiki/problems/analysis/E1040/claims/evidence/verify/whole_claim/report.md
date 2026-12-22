---
name: problems/analysis/E1040/claims/evidence/verify/whole_claim/report
title: "Independent review of the two minimal area questions in Problem 1040"
desc: |
  Review for Problem 1040. The proof covers the vanishing conclusion even at
  diameter one. It uses a reconstruction of the argument.
created: 2026-12-22T02:43:23Z
updated: 2026-12-22T02:43:23Z
---

# Independent review of the two minimal area questions in Problem 1040

***

## Subject and independence

I reviewed the written arguments as an independent refutation reviewer
(GPT-6) on 2026-12-22 UTC. The subject was frozen on 2026-12-22 at
02:32:20 UTC. I used the statement and conventions from
`wiki/problems/analysis/E1040/_index.md`, the first question from
`wiki/problems/analysis/E1040/claims/2026_04_03_ghosh_ramachandran.md`,
the second from
`wiki/problems/analysis/E1040/claims/2026_09_06_gessel.md`, and the
packet section “Written deduction for the second question.” These names
identify the supplied extracts. I did not inspect the underlying files.

The exact allowed and actual read set was `subject.md` and
`verification.md` in each of the Problem 1040 and Problem 1133 packets.
The latter problem is independent and supplies no premise here. I worked in
a fresh context, had no part in constructing the subjects, used the frozen
texts unchanged, and saw no author deliberations, prior verdicts, outside
search results or other review communications. No external text or formal
proof was consulted. All checks are mathematical and given here. No code,
data files or computational reruns are required.

Both questions concern the infimum $\mu(F)$ of planar Lebesgue areas
$|\{|p|<1\}|$ for monic products of positive degree whose roots belong to a
closed infinite $F\subseteq\mathbb C$. Repetitions are allowed. I use
transfinite diameter in the pairwise-distance normalization of the packet,
with value $+\infty$ on unbounded sets.

## First question

### Restatement

For each $0<t<1$ there is a disk of transfinite diameter $t$ with
positive infimum, and for every $a>0$ there are two symmetric intervals
whose union has that same transfinite diameter and infimum less than $a$.
Thus equal transfinite diameters need not give equal infima.

### Weakest steps and independent checks

1. **Disk.** For the closed disk $|z|\le t$, Hadamard's inequality
   applied to the Vandermonde columns gives
   $V_n\le n^{n/2}t^{n(n-1)/2}$, with equality at the scaled roots of
   unity by column orthogonality. The diameter is $t$. For $|z|<1-t$,
   every allowed factor has modulus $<1$. Every positive-degree product
   therefore contributes area at least $\pi(1-t)^2$. This suffices
   even without a sharp disk theorem.

2. **Exact matching for finite interval pairs.** Fix $j>0$, set
   $b=\sqrt{j^2+4t^2}$, $c=j^2+2t^2$, and take
   $E_j=[j,b]\cup[-b,-j]$. For $m\ge1$ let
   $Q_m(w)=2t^{2m}T_m((w-c)/(2t^2))$, where
   $T_m(\cos\theta)=\cos(m\theta)$. Its leading coefficient is one
   by the cosine recurrence. On $E_j$, $Q_m(z^2)$ has norm at most
   $2t^{2m}$, and multiplication by $z$ increases this bound by at most
   $b$. Together with $1,z$, these monic polynomials give a column of
   each degree $k$ with norm at most $A t^k$ for
   $A=2\max(1,b/t)$. Triangular column operations preserve the
   Vandermonde determinant. Thus
   $V_n(E_j)\le (A\sqrt n)^n t^{n(n-1)/2}$, giving diameter at most $t$
   for each fixed $j$.

   For the reverse bound take all $2m$ roots of $P(z)=Q_m(z^2)$.
   They lie in $E_j$ and are distinct. At a zero
   $w=c+2t^2\cos\theta$ of $Q_m$ one has
   $|Q_m'(w)|=m t^{2m-2}/|\sin\theta|\ge m t^{2m-2}$.
   Hence the squared Vandermonde product is
   $\prod_{P(z)=0}|P'(z)|\ge(2jm t^{2m-2})^{2m}$.
   Raising this bound to $1/(2m(2m-1))$ gives a limit of $t$.
   Thus the equality holds for each pair before taking $j$ large.

3. **Area.** The allowed polynomial $(z-j)(z+j)$ has one distance
   at least $j$ everywhere. In its strict sublevel set the other is
   less than $1/j$, so $\mu(E_j)\le 2\pi/j^2$. For any $a>0$, all
   sufficiently large $j$ give an area below $a$. In particular choose
   $a=\pi(1-t)^2$. Both sets are closed and infinite since $b>j$.

### Strongest attack

A family with diameter only tending to $t$ would not refute dependence
on the diameter. I tested both inequalities for the diameter separately,
including the factor of two from the two square roots and the exponent
for the squared determinant. They give equality at the same finite $j$
that makes the area small. The construction would lose the positive disk
bound at $t=1$ and the infinite intervals at $t=0$. Neither is claimed.

### Premises and limits

The supplied account identifies Ghosh and Ramachandran, *A note on the
Erdős minimal area problem*, arXiv:2604.03036v3, Example 2.1. I checked
the example's claimed comparison as summarized. The paper itself is
unread. The attributed Erdős–Netanyahu bound has no definition of
$r(t)$ or precise theorem locator in the packet. Its exact numerical
form and attribution remain unchecked. The only disk fact the inference
requires is strict positivity, proved above. The diameter checks also
avoid relying on an unexamined conversion from logarithmic capacity.
No native claim, external example or sharp radius formula is left as a
necessary premise of this comparison.

### Checklist verdicts

- **Quantifiers and scope.** Valid for every indicated $t$ and every
  positive target area. No almost-everywhere statement is made universal.
- **Circularity and termination.** Neither dependence on the diameter nor
  its failure is assumed. There is no termination assumption.
- **Model, conventions and entailment.** Both sets use the same diameter,
  the same monic products and ordinary area. No classification of axiom
  systems is involved.
- **Finite or statistical overreach.** The inequalities hold for arbitrary
  degree or an unbounded subsequence establishing the limit. No sampling,
  averaging heuristic or exceptional density set enters.
- **Uniformity and hypotheses.** $A$ depends on $t,j$ and stays fixed in
  the degree limit. The subsequent choice of $j$ is unrestricted.
- **Extrema.** The lower bound is for every disk product. The interval
  upper bound needs only one admissible product. No attainment of either
  infimum or sharpness of the disk bound is used.
- **Consequences and composition.** Strict separation of infima follows
  at equal diameter. The comparison needs no premise from the second
  question.
- **Computation.** Inapplicable. There are no numerical enclosures, step
  limits, test harnesses or alleged failing inputs.
- **Reproduction.** Inapplicable. There are no generators, cached results
  or rerun claims. Both bounds are derived above.
- **Source and verdict fidelity.** The extracted claim is sufficient to
  identify the comparison. The independent check covers the comparison
  only. Source wording and the unspecified radius are outside that check.
  No prior verifier ruling is used or quoted.

### Verdict

**refutation-failed** for the negative answer and the comparison at
every $0<t<1$. This does not certify any stronger disk estimate.

## Second question

### Restatement

For every closed infinite $F$ with transfinite diameter at least one,
including equality and unbounded sets, and every $a>0$, some admissible
product has strict sublevel area less than $a$. There is no regularity
or connectedness requirement. This asserts an infimum of zero.

### Weakest steps and independent checks

1. **A nonnegative limiting potential at equality.** If $F$ is
   unbounded fix one point and take a second at distance $D$ tending
   to infinity. The same two-distance argument gives area at most
   $8\pi/D^2$. In the compact case the Vandermonde maxima exist and
   are positive since $F$ has arbitrarily many distinct points.
   Deleting each point in turn gives $V_n^{n-2}\le V_{n-1}^n$ for
   $n\ge3$, since each pair survives $n-2$ deletions. Consequently
   every normalized diameter is at least one. Eventual ratios
   $V_n/V_{n-1}<e^{-1}$ would force $V_n\to0$. Along the selected
   unbounded sequence, division by the determinant after deleting
   $t_i$ gives $|p_n'(t_i)|\ge e^{-1}$. Off the union of disks of
   radius $1/n$, the constant interpolation formula gives
   $1\le |p_n(z)|\sum_i 1/(|p_n'(t_i)||z-t_i|)\le e n^2|p_n(z)|$.

   On the fixed disk $B$ in the subject the logarithm kernels are
   uniformly bounded in $L^2$ since
   $\int_0^1 r|\log r|^2\,dr<\infty$. Truncation outside a disk
   containing $B-F$ realizes them as restrictions of translates of
   one $L^2$ function. Translation continuity and compactness allow
   approximation uniformly in $t$ by a finite sum of fixed kernels
   with continuous partition weights. Weak convergence applies to those
   weights, with error bounded by the uniform approximation error for
   each probability. Thus along a weakly converging subsequence of
   empirical probabilities the normalized logarithms converge in
   $L^2(B)$ to $U$. For any fixed $d>0$, the set $U<-d$ lies, up to
   null sets for large $n$, in the deleted disks or the set where the
   approximation error exceeds $d/2$. Their areas tend to zero by
   $\pi/n$ and the squared norm estimate. No summability of $1/n$
   is needed. Outside $B$ all distances exceed one. The exterior of
   the filled support is connected, $U$ is harmonic there, and
   $U(z)=\log|z|+o(1)$ at infinity. Continuity and the minimum
   principle yield strict positivity throughout that exterior.

2. **Which harmonic polynomials are available.** The filled support
   $K$ is compact inside $B$, and $\partial K\subseteq
   \operatorname{supp}\sigma$ since a small disk missing the support
   belongs to a single complementary component. For real $v\perp W$
   the uniform kernel bound and Cauchy–Schwarz justify interchanging the
   integrals. Testing against all bounded real densities forces
   $A_v=0$ almost everywhere for $\sigma$, then everywhere on its
   support by continuity. The same translation argument works on every
   compact set of evaluation points. When $\int_K v=0$, expansion
   outside a disk containing $K$ gives $A_v(t)=O(1/|t|)$. Applying the
   maximum principle to both signs on the exterior cut off by large
   circles proves vanishing there even for rough boundaries. On such a
   circle the absolutely convergent expansion is
   $-\operatorname{Re}\sum_{k\ge1} t^{-k}\int_K z^kv(z)\,dA/(k)$.
   Fourier coefficients of both signs recover the complex moments
   because $v$ is real. This annihilates all real harmonic polynomials,
   which are sums of constants and real and imaginary parts of powers.

   If every annihilator has integral zero then $1\in W$ by closed
   subspace duality. Otherwise the normalized $v_0$ in the proof exists,
   and $v-(\int_K v)v_0$ is a mean-zero annihilator. Consequently
   $\Lambda(h)=0$ suffices for a real harmonic polynomial to be in
   $W$. The normalization gives $\Lambda(1)=1$. Even if $K$ has area
   zero the first case applies, with the constant as a representative.

3. **The sign perturbation and the return to products.** For a strip
   of width $w$, $|B\cap S|\le w\operatorname{diam}(B)$. Use a cover
   by open horizontal strips with this bound below $\tau$. If
   $K\setminus S$ is empty the zero polynomial works. Otherwise,
   failure on that strip would imply positivity of $\Lambda$ on
   polynomials nonnegative on $K\setminus S$. Indeed, from such a
   $q$ with $\Lambda(q)<0$, the polynomial
   $(q-\Lambda(q))/(-\Lambda(q))$ would work. Testing both signs
   shows the functional factors through restrictions, and testing
   $\|q\|_\infty\pm q$ there gives norm one. A norm-one real extension
   preserving the value one on constants is positive by testing $1-f$
   for $0\le f\le1$. Riesz representation supplies a probability.

   Failure on every strip would therefore give probabilities on the
   compact complements with equal complex moments of every order.
   Their transforms agree for $|w|>\max_K|z|$ by the geometric series.
   Each nonempty intersection of two strips is connected and contains
   points of this exterior, so the identity theorem gives agreement on
   the whole overlap. The glued function is entire and is
   $1/w+O(|w|^{-2})$ uniformly at infinity by the common compact
   support bound. Liouville would force zero, contradicting the mass.
   This proves existence of the required $h$. In the first duality
   case simply take $h=1$ without the strip argument.

   The map $g\mapsto Tg$ is real linear, so finite sums already have
   the form $Tg$ with bounded $g$. Choose
   $\|Tg-h\|_2^2<\tau/4$. Outside the strip the area where
   $Tg\le1/2$ is then less than $\tau$. Choose
   $s>0$ with $s\|g\|_\infty<1/2$. On the good part of $K$ the new
   potential is strictly positive almost everywhere. On $B\setminus K$
   the failure indicators tend to zero as $s\downarrow0$, since the
   original potential is strictly positive there and $Tg$ is finite
   almost everywhere. Take $s$ small enough to lose less than $\tau$
   there. Division by the positive new mass preserves the sign.

   On finite partitions of $F$ with mesh tending to zero, approximate
   the cell masses by nonnegative rationals summing to one with total
   error tending to zero. Place the masses on points in their cells.
   Clearing denominators gives positive-degree empirical products
   using repeated roots. Weak convergence gives $L^2(B)$ convergence
   by step 1, hence almost everywhere convergence along a subsequence.
   On the positive set of the normalized potential dominated convergence
   loses less than a further $\tau$ for some product. The bad area is
   at most $4\tau$, counting the strip, approximation inside $K$,
   exterior loss and empirical loss. For degree $N$, negativity of
   $N^{-1}\log|p|$ means exactly $|p|<1$, including zeros with the
   extended logarithm. Outside $B$ there are no such points.
   Taking $4\tau<a$ proves the claim.

### Strongest attack

At diameter one the limiting potential can vanish on a region of positive
area. Mere convergence in measure could leave all approximants negative
there. I tried to prevent the positive perturbation by allowing a
nonzero-mean annihilator and a different representing measure for every
strip. Equality of harmonic moments does not in general imply equality
of planar measures. Here it gives exactly the shared exterior transform
needed for gluing. Even disconnected supports or bounded complementary
holes do not obstruct the overlap argument. The subsequent area estimate
uses strict positivity before the final approximation, so it does not
pass signs through the original zero set.

### Premises and limits

The supplied claim attributes the result to the manuscript *Vanishing
minimal lemniscate area at critical transfinite diameter*, 6 September
2026. The manuscript and the mentioned formal statement are unread.
Neither is used as a proof premise. I checked the packet's written
deduction itself. Its standard analysis inputs are weak sequential
compactness of probabilities on a compact metric space, $L^2$
translation continuity and subsequence convergence, Fubini and dominated
convergence, Hilbert space orthogonality, real Hahn–Banach and Riesz
representation on compact spaces, and the harmonic and holomorphic
principles applied above. No external capacity theorem, regularity theorem
or native claim is required. The two problem parts do not depend on one
another. There is no pending local premise or acceptance order.

### Checklist verdicts

- **Quantifiers and scope.** Valid for each closed infinite set of the
  stated diameter, with no upgrade from almost all sets. Almost-everywhere
  bounds on points are used only for area or extended by harmonic
  continuity where justified. All exceptional areas are charged.
- **Circularity and termination.** No induction or use of the desired
  infimum occurs. The ratio subsequence follows from $V_n\ge1$ alone.
- **Model, conventions and entailment.** Empirical measures are recovered
  on $F$ itself. The filled hull is used only as an integration region.
  No formal model classification is involved.
- **Finite or statistical overreach.** No finite experiment, independence
  assumption or probabilistic heuristic is used. Weak compactness and
  the return from the limiting measure are justified separately.
- **Uniformity and hypotheses.** The kernel bound depends on the fixed
  compact set and disk. The strip, density, perturbation and degree may
  depend on the requested area. No uniform degree is asserted.
- **Extrema.** The determinant maximum exists by compactness. Actual
  areas are nonnegative and arbitrarily small. No product attaining zero
  area is asserted.
- **Consequences and composition.** Both the unbounded quadratic and the
  compact construction meet the stated convention, including equality
  of the diameter to one. The area argument needs no smoothness.
- **Computation.** Inapplicable. There is no numerical bracket, cap,
  harness or finite certificate.
- **Reproduction.** Inapplicable. No generator, cached check or command
  coverage is claimed.
- **Source and verdict fidelity.** The supplied mathematical statement
  matches the second question. No independent check of manuscript or
  formal-text identity, and no verifier quotations or prior rulings,
  enter this conclusion.

### Verdict

**refutation-failed** for the written deduction of vanishing infimum
throughout the claimed range, including the critical case.
