---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/report
title: "Whole-statement review of the upper bound for triples and its two applications"
desc: |
  The whole review of 22 December 2026 returned refutation-failed
  for the disproof of each of Problems 562 and 564.
created: 2026-12-22T04:05:47Z
updated: 2026-12-22T04:05:47Z
---

# Whole-statement review of the upper bound for triples and its two applications

***

## Subject and independence

- I reviewed both claimed disproofs as a fresh, isolated mathematical reviewer
  (GPT-6), charged to try to refute them. I had no role in constructing the
  argument or in building on it. This is a mathematical review only.
- The examination date was 2026-12-22 UTC. The extraction was frozen at 03:46:01
  UTC that day. The two subjects are **Statement** and **Formulation** in
  `wiki/problems/ramsey_theory/E0562/_index.md`, lines 26–61, and
  `wiki/problems/ramsey_theory/E0564/_index.md`, lines 26–48, with the
  respective **Claim** in
  `wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md` and
  `wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md`, lines 33–38
  in each. The common result is
  `library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`, lines 13–32,
  restricted to v2. Both concern two colours on all unordered
  triples of distinct vertices. I use natural logarithms except where a base is
  displayed.
- I used the unchanged frozen extracts of those texts, the premise
  specification, the contract in `docs/verification.md`, the three print
  extracts identified below and the complete 68-page
  [Hexagon 2612.02598v2 print](https://hexagonmath.org/pdf/2612.02598v2), *An
  upper bound for diagonal two-colour Ramsey numbers of triples*, version of 19
  December 2026. The front matter carries 13 December. My proof locators
  throughout refer to the supplied v2 pagination. I read §§1–13 through the
  references and checked the argument from its elementary inputs, including the
  proof of Lemma 1.2. This was the entire permitted mathematical reading set. I
  received no private author rationale or outside review, saw no other
  assessment and used no outside search or live working copy. The title-page
  assertions about production and checks carry no evidentiary weight here.
- All independent derivations and attacks are below. This is a noncomputational
  proof. There is no numerical certificate, proof-assistant result, independent
  program or rerun procedure to rely on.

### Common result, premises and order

For some finite absolute $C$ there is an $n_0$ such that for every integer
$n\ge n_0$, the least $N$ forcing an all-red or all-blue $n$-set in every
colouring of $\binom{[N]}3$ satisfies $\log\log r_3(n,n)\le C(\log n)^3$. The
separate consequence on p. 1 is that for each fixed $c>0$, eventually
$r_3(n,n)<2^{2^{n^c}}$. The threshold here may depend on $c$.

I checked the common proof first and the two deductions independently after it.
There are no local theorem rows invoked, pending standings, or premises drawn
from the other application. In particular neither the source card nor any
recorded status of the paper serves as a premise. I used finite conditional
probability, elementary calculus, Jensen, Hölder, Cauchy–Schwarz, Markov and
union bounds, finite-dimensional spectral theory and compactness. For entropy I
used the chain rule from splitting log ratios, the normalized exponential tilt
identity including its support restriction, and $\|P-Q\|_1^2\le2D(P\Vert Q)$ for
probabilities by binary projection. Here $\|\cdot\|_1$ counts both sides.
Negative log-mass bounds for finite measures follow by normalizing first. The
only maximal estimate needed is the finite-horizon expectation bound after
stopping a nonnegative supermartingale at its first crossing, followed by
increasing the horizon. These are the elementary premises of §§1.6–1.7, pp. 6–8
and the supplied specification. I checked the particular matrix, optimization
and experiment arguments below. No bound from the older Ramsey literature
enters.

For formulation only, I checked the supplied print of *Partition relations for
cardinal numbers*, Acta Math. Acad. Sci. Hungar. 16 (1965),
[DOI 10.1007/BF01886396](https://doi.org/10.1007/BF01886396), §16, pp. 139–140,
through (1). It defines $g(b,r)=f(b,b,r)$, uses right-associated powers and
includes the top argument in the count of factors. After (16.4) the proposed
triple lower bound has $c_3 b$ at the top and (1) has $c_r b$ with $c_r$
independent of $b$. I also checked the displayed Conjecture 2.6 in *Recent
developments in graph Ramsey theory*,
[arXiv:1501.02474v3](https://arxiv.org/abs/1501.02474v3), §2.2, p. 7. It says
$2^{2^{c't}}$ with $c'>0$. The reference to a power in the top exponent on v2 p.
1 should be read with care. This extract gives a linear top exponent, which
implies a bound with $t^c$ for fixed $0<c<1$ eventually. It does not literally
display the latter formulation. This is immaterial to the proof. These are
statement checks on the extracts only. I did not inspect proofs of historical
estimates, the live problem index [3], v1, or bibliographic priority. None
supplies a mathematical step.

## Common proof coverage and attempts to break it

### 1. Exact split and use of its quantifiers (§§1.1–1.3, pp. 1–4)

I checked the following strength of Lemma 1.2. Fix integers $N\ge n\ge3$, a
colouring with no blue $n$-set, integers $q\ge1$, $t\ge(100nq)^{10}$, and real
$d_*,H_*,R_*\ge1$. One increasing family $\mathcal W_u(\sigma,\tau)$ for $u\ge1$
on pairs of vertex laws must include $1$ and consist of nonnegative weights at
most $e^{\Lambda_*}$. It must work for *every* list of at most $q$ classes,
$2\le a\le n$ integral, initial probability $\pi$, $1\le d\le d_*$ and
$1\le R\le R_*$. With one absolute exponent large enough,

$$
\Lambda_*=(100+t+d_*)^C,\quad B_{\rm ext}=n^Cd+t^C,\quad
B_{\rm law}=R(100+t+d_*+H_*+\log(2+R_*))^C .
$$

For that split one fixes a law $\mu$, a partition of each graph into active
pairs and at most $n$ children, and $a$ laws $\rho_i$ for each extension child.
Empty parts are allowed. Both $\mu$ and the $\rho_i$ are at most
$e^{B_{\rm law}}\pi$ including supports. For every $\lambda\le e^R\mu$ the
active part has $\lambda^{\otimes2}$-mass at most $(100t)^{-100}$ in each class.
For any list of $a$ such laws the red sparse-child clique integral against their
independent product times any product (1.1) at $d$ is at most $e^{-d}$. For an
extension child and each such list, one product at $B_{\rm ext}$ on the
concatenated bases, using only pairs meeting the new positions, gives parent red
clique integral in $\bigotimes\rho_i$ at least $e^{-B_{\rm ext}}$ on red child
cliques except for independent old-list probability at most $e^{-H_*}$. Only the
weights and exceptional set here may vary with the list. Distinctness is
required even for a pair. All weights are unnormalized.

I tried to make a sparse red event concentrate entirely on the extension
exception, and to break admissibility after several law changes. For $n=2^{p+1}$
there are at most $n^i$ classes at level $i$ and $a_i=n/2^i$ reaches 2. With
(1.4)–(1.5), $d_{i-1}$ exceeds both $d_i$ and $B_{\rm ext}(d_i)$ and the two
sets of weighted pairs are disjoint. Hence the induction uses exactly a legal
parent product. The two contributions to the child integral are at most

$$
e^{B_{\rm ext}(d_i)-d_{i-1}}+e^{t^2\Lambda_*-H_*}\le e^{-d_i}/2+e^{-d_*}/2 .
$$

No conditional exception bound is needed. The base case uses absence of a red
$n$-set. Writing $U=100+t+d_*+H_*$, $V=U^{C_2}$, the term $\log(2+R_*)$ is at
most $2+2pC_2\log U$. Since $p\le t$, a fixed sufficiently large $C_2$ gives
$B_{\rm law}(R_i)\le VR_i$ for $R_i=V^{2(p-i)}$. Then
$R_i+B_{\rm law}(R_i)\le R_{i-1}$, also covering the preassigned new laws and
empty levels. At the end every distinct pair is covered and has total
probability at most $q((100t)^{-100}+e^{-d_p})<1/10$. The collision probability
is at most $\max\mu_p\le e^{R_0}/N\le1/10$ when $N\ge10e^{R_0}$, a
contradiction. Finally $\log t=O((\log n)^2)$, the affine recursion gives
$\log U=O(\log t+p\log n)$, and $\log R_0=2p\log V=O((\log n)^3)$. The ceiling
changes the double logarithm by a bounded amount. Moving up to the next power of
two costs at most a factor two in the target and uses restriction of the found
clique. This argument would fail with an arbitrary polynomial in $t$ multiplying
$d$ at every level, so I checked the sharper coefficient separately below.

### 2. One-sided product tests (§2, pp. 10–16)

For deletion of a triple, every other triple meets it properly. After freezing
the exterior, crossing pairs are unary. In the middle error of (2.2), bounding
the other triples and expanding the three unary means yields the graph with just
the three host edges removed. It does not introduce a factor exponential in the
pair cap beyond the graph deletion error. This gives
$e^{p^3D-B}U_p+e^{p^3D+p^2L-H}$ per triple as printed. Root masks are legal when
the deleted scope has a nonroot position. For (2.15)–(2.16), even an arbitrary
leaf mask survives in the middle error with its mean because there is no edge
between leaves. Each forbidden indicator meets every deleted scope properly once
its two incident pairs are kept. The distinction matters for exponentially rare
leaf sets.

For Lemma 2.2 I tried to make a star fail despite good halves. On the disjoint
half-spaces of the proof the centred product vectors have cross inner product
$Z_{A+C}-Z_A-Z_C+1$. On good halves this is below $-8a$ on the bad lower event
and at most $3a$ except for upper failures, including on two copies of the same
half. Integrating its odd power gives a squared tensor norm. Thus positive
contributions bounded by $(3a)^p$ and the exceptional cap $(4e^{2sL})^p$ times
the upper failure mass control the lower tail. The factor four for restricting
to the two halves suffices. Taking the printed odd $p$ absorbs the union over
the balanced tree, and $10^{\lceil\log_2 s\rceil}b\le(10s)^5 b$. For the signed
variant one fixes the preceding leaves, applies both nonnegative tests $1\pm f$
at the next leaf, then subtracts the unsigned prefix integral. The polynomial
sum of these errors and the caps paid on exponentially small exceptions justify
rooted graph integration. There is no simultaneous exceptional set claimed for
all signed masks.

For (2.6) diagonal convexity controls the sums of cubes of the norms in the
singular-vector trace expansion. For (2.7) first average $W^*W$ in its mean's
eigenbasis using orthogonality of the sign characters. Stacking the coefficient
matrices and passing to $AA^*$ gives the second inequality by diagonal convexity
in the separate block eigenbases. Identical Gram contributions give $n^{3/2}$ by
testing in their common eigenbasis. In (2.8), $\int WD_0=\sum\sigma_i^3$, and
$D_0^2$ is the kernel product of the two tensor-square embeddings.
Cauchy–Schwarz against $W\ge0$, then (2.6), gives
$T(W)^6\le m(W)^3T(W)T(W')T(W'')$ with the zero case immediate. Doubling either
side with independent arguments keeps hosts present and doubles the size bound
at most. In (2.9) the coefficients of $\delta j$ sum to $3$ and the new
coefficient of $aj^{5/4}$ is $(3+40\cdot2^{5/4})/5<20$. Direct caps start the
descending induction. Above $(2D/a)^4$ the mass estimate can pay all triples and
delete the graph alone. Thus the cutoff involving $L$ never forces $L$ into $B$.

The critical sign calculation and the dependence on the size of the star are
rederived under Weakest steps below. This verifies the lower half of Theorem 2.1
including omitted triples. For attachment, normalize $Gh$ once. Its one-leaf
means become at least $1-2b$ and (2.15) gives (2.5) with $10b$. The star loss
$(10t)^5\,10b$ leaves the unnormalized integral above $.99$ with the stated
slack. Testing (2.16) on the bad set with $p_i\le5p_0$ charges at most
$e^{-H_0}/b$ per event. The sum $t^3(10p_0+2b)<.01$ leaves more than $1/2$. Only
the sharp error must pay for the requested exceptional exponent.

### 3. Fitting and optimization (§§3–4, pp. 16–26)

I tested (3.1) with correlated old positions. In the upper test one retains the
target pair when needed. If the root specifies an old endpoint $i$ and a
different old $j$ is needed in a singleton or pair, the remaining old
conditional is $K_{ij}\nu_j$. The two masks meet $ij$ separately, permitting its
deletion. A target equal to the full old tuple retains the actual conditional of
$P$. For the lower bound one may first integrate the free nonroots, paying
$e^{2U+10+D_0+s^2L-W}$ on bad roots after conditioning. Unless the whole old
block was fixed, at most one old coordinate is fixed. For each remaining old $j$
the star at $j$ gives average degree at least $1-2h^2$ and upper deletion
against the degree excess gives positive excess at most $2h^2$. Thus the mean
chance of a degree below $1-h$ is at most $4h$. On sections of relative free
mass at least $e^{-W/4}$ use the free tuple as star centre. The independent old
exception costs at most $e^{D_0-W}$ under the actual old conditional because the
fixed old part is empty or one coordinate with its exact marginal. Smaller
sections cost at most $e^{2U+10-W/4}$. This justifies the lower bound without
conditional independence of the old tuple.

The discrepancies of one common measure agree on intersections in marginal
measure, enough for (3.2) even with zero kernel entries. Singleton corrections
add only on retained free coordinates and pair corrections cancel unless both
endpoints remain. Clipping at $b_n=2^{-n}b$ leaves a linearization error at most
$(r+20r^2)bb_n<b_n/2$. Conditional expectation contracts the integrated clipping
errors. Iterating the displayed recurrence on p. 19 gives the factor $(N+1)r^N$
against $e^{s^2L+L-U}$, covered by the stated $U$. Normalization fits the
remaining constant-field and marginal tolerances. In (3.3) thinning controls
each projected submeasure by $Q_S$ and removes all forbidden entries of the
field. The lost mass $d$ costs at most $d\log(2e/d)$ per lower log-density tail
and $d(T+1+\log(1/d))$ per upper field tail. For (3.4) taking $R$ polynomial in
$\log(2+T)$ as well as the accuracy data makes $dT$ small. No bound on a
smallest positive atom is needed.

For (4.2)–(4.3), optimizing the two density logs against a test probability
gives the two marginal divergences. Subtracting these from the joint divergence
leaves exactly the stated mutual information and incidence charges. Zero
integrals give the inequality directly. In (4.1) the zero field is feasible and
the score is at most $D_0+\eta\log Z$. Near-maximizers thus have $Z$ bounded
away from zero on the fixed finite support and finite lower bounds at positive
limiting marginal entries. Compactification at $-\infty$ gives the upper limit
and finite truncation gives the lower limit. The price domains are closed in
bounded boxes, the lost template at positive mass costs infinity, and the
penalty is continuous even at zero. A supported point mass with unit prices
gives finite energy. These facts justify attainment. Conditional factorization
(4.7) preserves all one-future restrictions and costs apart from $D_0$, whose
decrease is exactly conditional divergence.

I checked the boundary derivative in (4.8) at field zero and the sign of the
normalization in (4.9). The fixed optimizing fields give a touching upper bound
on the minimized objective. On its positive support, subtracting the mean
derivative leaves the penalty variation bounded by $20t^2\omega$ and the factor
$e^{(1-\beta)\eta\tau}$ on the $Q$ side. Hölder and $(1-\eta)W_S\le Q_S$ give
(4.10). Conditioning on a product of indicators costs
$L_Q-\sum_v(\beta-\alpha_v)D_v^\Phi$ beyond the linear terms, plus at most $u_0$
in penalty remainder. Forbidding the failures in the fitted field gains
$(1-\eta)L_W$. This proves (4.11), hence the rectangle powers by support and
(4.8). Independent refreshment preserves the powers by separate concavity and
bounds the kernels by splitting each marginal ratio at $\gamma$. Tiny sides at
$X$ cost $e^{-H-R_X}$ and tiny ordinary sides cost $e^{-H}\nu_X(u_X)$ in (4.15).
This detail prevents an $e^{R_X}$ loss after changing law.

Lemma 4.1 uses a normalized fit with $d\le 5t^2\eta^3\le\eta^2$ lost in
thinning. The term $(m-1+\eta)\log Z$ is nonpositive. Shifting the fit down to
admissible fields costs only $\eta C$ in the opposite comparison, so Pinsker at
the chosen discount pays $e^{-P}/2$. The uniform correction then gives both
measure comparisons and (4.16). Rebasing a price subtracts the incidence
log-density terms, as follows directly from (4.2). Integrating $e^{-z_e}$ in the
refreshed pair law leaves at most the integral of $1$, $M^\dagger$, or
$(M^\dagger)^{c_e/\beta}$, each at most one. In $E-R$ the remaining singleton
terms are $(\alpha_v-b_v)D(Q_v\Vert\pi_v)-(\beta-b_v)D(Q_v\Vert\nu_v)$, bounded
below by $-2\beta\gamma$ per slot. This proves (4.21) and gives (4.22) by
retaining $g\log K$ on old pairs. The raw arm correction in (4.23) uses
$\log^+(\nu_v/Q_v)$ of expectation at most one, so the mixed increment is
independent of the original price caps.

For Lemma 4.3 I tested concentration on very small shifted rows. Remove rows of
excessive additive $W$ error before projecting. Deleting the exterior graph
leaves errors $e^{-35P_0}(a_X+e^{-R_X})$ by keeping the unary mask at $X$. The
enlarged masses $a'_v$ cost at most $\exp(\sum(\alpha_v+\eta)(30P_0+R_v))$ in
changing the powers. Splitting at $u=e^{-5B}a'$ then costs $e^{5B\kappa}$,
within the multiplier budget by (4.14), (4.24). The enlarged mass difference
fits the sharp errors. Separately, on $d_e\ge-\beta J$ and $s_v\ge e^{-J}$ the
extra log cost in the last display on p. 25 is bounded by
$t^2\beta J+t\beta(J+\log2)<2$. The discarded $Q$-mass is at most $\delta/4$.
The arithmetic–geometric mean bound on p. 26 and ordinary projection give
$Q_f\le e^{D+5}\Gamma_f$ up to additive mass $\delta$. Thus the cap $4D+40$
suffices independently of the graph caps. Clipping down preserves the tests.
Projection and Markov on each incident mean give the required further screen
before changing law.

### 4. Two experiments and transfer (§§5–7, pp. 26–41)

I tried to force infinitely many vanishing-probability queries and to invalidate
the likelihood estimates by revealing a hidden endpoint. Removing a row
violating (5.3) would improve the rectangle ratio by concavity, except in the
last-row case where its conditional equals $p/u$. At each query the pair and
mask are chosen from the past. At the designated ordinary queries the relevant
compensators for the same success count are $kp$, $k1_E$, $kp_i$, $kp_j$ in four
filtrations with respectively no extra information, the point, or one of the
endpoints. The exponential bound in (5.4) applies separately, with zero
increments elsewhere. With $x_i$ exposed, the conditional mean of
$p(y)/p(y\mid x_i)$ is at most one. On a trim, retaining with reciprocal
probability and killing on rejection has mean at most one in the path
filtration. The initial low-marginal loss is bounded by $te^{-C_*}$. All bounds
therefore hold for ever violating the thresholds by first applying the union
bound at a finite horizon. This avoids presuming termination.

At a success the pair correction $\log J_e$ is at most
$-\log(1+\rho)-\log(1-d_i)-\log(1-d_j)\le-\rho/2$. The failure sum has
coefficient at most $-2(1-k)+2(1+2k)(1+k)+2k<\rho/10$ on $N_e$, and constant at
most $10C_*$. Thus (5.5) gives an overall density bound $e^{b+C-\rho N/4}$
against the posterior product at every ordinary decision. Nonzero probability
forces $N\le4(b+C)/\rho$, so $\sum B_e$ is bounded too. Violation and the
density cap imply $u^{d_i}v^{d_j}\ge e^{-b-C}$, hence a strictly positive
uniform lower bound on the predictable success probability at decisions.
Continuing trims remove a support point. This proves finite termination,
including rejected paths, and gives the transcript cost. At a success the
endpoint increment is at most $e^{b+C}/u$ and a third position costs at most
$e^{b+C}$. This is why the individual bound uses its own $d_i$. The same
likelihood proof works carrying an extra fixed nonnegative factor. For (5.7),
within-part likelihoods and the two endpoint likelihoods separately update
measures of supermartingale mass. At a crossing the remaining factor is $J_e$ or
at most the reciprocal retained trim probability. Null conditional entries can
be filled by probability vectors.

The conversion of rectangle powers to prices in §5.1 uses the concave layer
bound on densities of bounded height for (5.6). For arbitrary densities the
rearrangement integral is at most $(1-d_v)(1-d_v/b')^{-b'}\le e^{2d_v}$ by
Hölder when $b'\ge2d_v$. The product of the two losses times $1+\rho$ fits
$1+2\rho$. For (5.8), inserting $A\ell_\omega/(w_\omega\sigma^\omega)$ in (3.4)
is legitimate on every retained support. The shift is at most
$\log(1/(\zeta p_\omega))$ and each base ratio has the requisite exponential
upper log tail under its own marginal. Summing
$p_\omega\log(w_\omega/p_\omega)\le w_\omega-p_\omega$ costs at most
$A(1)+\zeta p-p$ because the **sum** of likelihoods is at most one. The sharp
requirement consequently uses only the log of the transcript log cost.

For Lemma 6.1 I checked that the two restrictions before the second experiment
are never asserted to be binary pair queries. At the first stage (5.8) with
$A=\sigma_OH^0$ bounds the positive log ratio to $s_hG_h$ by $d+6$ on average,
since the negative part costs at most its graph mass 2. The cut at $d_1$ loses
at most $\chi/100$. Discarding paths with losses over half at most doubles the
point losses. With the two experiment rejections and the partition exceptions
this leaves (6.4). At an empty old set the first stage is deterministic. The
final starting density under $\sigma^h$ is bounded using (6.1), (6.8) and the
first cap, independently of the deficits. Thus $B'$ and $H'$ can precede the
choice of the first-stage deficit divisor $F$. The first-stage log-log
transcript cost adds only $\log F$ to those demands. Layering to the new
marginals costs at most $e^{2P_1/F}$ on $G_h$ edges and $e^{2P_*/P_{\rm mix}}$
on (6.3) edges. Splitting at $e^{-2H'-10}$ gives the claimed multiplier 10 and
sharp error.

For (6.7), retain $H$ by the optional first and second cap bounds. The product
of $\max(1,K'_e)$ over old pairs has integral at most $2^{t^2}(10^{t^2}+1)$ by
expansion. Multiplying the excess log over $\log H+C_o$ by $H$ costs at most
this product times $e^{-C_o}$. For (6.6) one must save the **individual** $L_e$.
Isolate its endpoint $v\in O$. The complementary starting measure integrates to
at most $2\cdot2\cdot2$ using (6.2) and deletion of the old graph. If $v=Y_i$
one expands its private conditional, leaving all other private conditionals
intact. These are the only other mixed crossing edges needing (6.3). Apply (5.7)
and truncate the two resulting densities at $K_0e^{T_0}$. The loss is at most
$2B'e^{B'-T_0}$ in excess expectation. On the remaining support
$b_eU_e\le e^{D_*-C_m}K'_e$, and both extra density masks meet each crossing
edge in a single position. Deletion gives the second term on p. 34. This
prevents an increment proportional to $L$ or $\Lambda_0$ in the mixed allowance.

For (7.5), averaging the one-future score over the $m$ choices counts the old
log ratio once and each conditional ratio once by (4.7). The least choice
therefore works simultaneously for all arms. Its conditional score on a pair is
bounded below by the negative log of the projected mass ratio for each raw
product, with the relevant multiplicity. The positive part of that log
integrates to at most the marginal $L^1$ discrepancy. For $A_1$ I checked the
signed star estimate at centre $Y$ for each fixed pair mask. On the old
exception $U$, (4.9) gives $Q(U)\le e^{C_0}W(U)^{1-\beta}$, so the chosen
exponent pays even the full arm cap. This handles the correlated $Q_O$. Screens
(i)–(iii) on p. 37 then follow by ratio tests, conditional Markov and the rooted
estimate. The high-score alternative follows by writing the mean deviation from
$E$ as the expected excess minus the expected deficit. If its mass is at least
$u_*$ then the expected deficit is at least $31u_*s_*/32$. Outside the low-score
event the deficit is at most $u_*s_*/4$ and the negative tail contributes at
most $u_*s_*/32$. Even after the other screens at least $p_0=u_*s_*/(4(D+1))$
remains. In the conditioned one-block transfer one does not impose outgoing
high-score tests. Its smaller error $u_*s_*/16$ therefore gives
$\Delta_0=u_*s_*/8$ without a tolerance cycle.

In §7.3 the actual centre pair is supported on the neighbour's screen. Dividing
the neighbour's graph comparison by that pair law costs at most two from (i),
with no old-$X$ density hypothesis. On $jY_i$ remove $\nu^0_{Y_i}>2Q_{0,Y_i}$ at
smoothing cost. The remaining density change is at most $2e^{R_i}$, and (4.14),
(7.4) pay for its powers. The two log ratios have negative tails bounded by
$2e^{-z}$ in the tilted law because $hA_j$ has mass at most $1+\zeta$. Their
positive parts are therefore controlled by the score bound including
multiplicity. The conditional centre restriction costs at most $\chi/100$ where
$h_O$ is too small. These checks give (6.1) and the graph integrations in (6.2),
including (7.8) by choosing $B_o$ large enough.

On the retained path the marginal product is the new prior and $K'_e/(1+\zeta)$
satisfies the price test at those bases. Mixed truncation loses at most $\zeta$
per arm, and (7.8), (6.7) bound the sum of old losses by $\zeta$ when
$B_o\ge2C_o$. Conditional independent copying preserves each separating pair
exactly and every single-future hard condition. It gives divergence
$D_0+(m-1)D_1$ and predictor gain at least $I^*-\zeta$ by graph deletion and
shift cost $\eta t^2B'$. The remaining old price deficit is $g\sum I(e)$,
bounded by (6.7) as in (7.9). The likelihood step from here to (7.11) is
rederived below. Dividing by the retained mass loses at most the prescribed
allowance using the upper bound $t(D+1)$ on the input sum. Thus one path
suffices, even though separate paths might optimize individual blocks better.
With zero trial penalties, if no block drops by $\Delta'$ the sum of optimum
penalties is at most $\Delta+t\Delta'$. The inequality
$\sum (P-T)^2/(P+T)\ge\|P-T\|_1^2/2$ and the common centre of the two penalties
give the factor $2\sqrt{2(\Delta+t\Delta')/\omega}$ in Corollary 7.2.

### 5. Replication, certificates and first passage (§§8–10, pp. 41–51)

A one-sided projection bound plus near equality of masses bounds the negative
part of the difference by the positive part and the mass error. I used this only
for products with the required retained means. In Lemma 8.1 normalizing an event
of mass at least $e^{-A}$ costs at most $A$ above the expected logs. The graph
predictor cancels $1-\beta$ of its logs. Rebasing first to $\nu$, then reducing
at an increased density by the positive log only, costs at most $(\beta+1)/t$
per incidence by the original coefficient. Lowering the arm price coefficient to
$\beta-g$ costs at most $g(L+2)$ per converted arm. The target incidence ratios
only increase in the uses here. The predictor shift, log normalizer and these
costs fit $10(t+1)^3$. If an occurrence is copied, Jensen on the remaining
measure of mass at most 2 gives $p^k/2^{k-1}$ for $k$ independent copies from a
mass $p$.

For Lemma 8.2 the floored triple product has mass at most $2(1+e^{-J})^{t^3}$ by
expanding and deleting subsets. The entropy inequality, (4.16) and (4.21) then
give (8.6). Clipping below costs the integrated exponential tails, and clipping
above can only lower the integral under $Q$. The bounded clipped terms transfer
by projection. In particular $(D+20t^3)/D_1^*$ covers the upper pair tails, and
the $e^{-J}$ errors and chosen projection errors fit the remaining failure
allowance. The lower test in (8.7) depends only on the surviving tags. Deleting
the others loses at most the factor two and additive $\tau/4$. Duplicating at
most three chosen tags with the Jensen bound leaves at least $(\tau/16)^{t^3}$.
Requiring the surviving test for every choice of one replica per selected role
makes the actual trial score its average, contradicting the lack of a cheaper
comparison. This also works for the empty selection. After the union over at
most $(t+1)^6$ choices, the omitted mass times the lower clipping and energy
bounds is covered by the stated $\tau$. Markov on the nonnegative corrected
score gives $H_3$. The difference between the full score and the average for one
selected role is precisely the sum on its repeated-tag scopes. Subtracting the
other lower floors bounds an individual such score by $A_0+H_2+H_3+2t^3J$. For
up to three roles every tag choice has probability at least $t^{-3}$, giving the
two-sided bound. Inclusion–exclusion stops in degree three since a term meets at
most three roles. This yields (8.3) without estimating an exponential family of
bad sets.

The families in §8.3 have no lower mean assumption. Their two tests follow from
(8.8) at $e^{-2H_w}$ and the layer bound with
$\alpha_{\rm pkt}/(t(\beta-g))\ge2d_w$. An inserted edge contributes only
$g\log w+(\beta-g)\log(1+2\rho_w)\le d+1$ at the target bases. In Proposition
8.3 the original outside roles are singletons in the comparison. The selected
$X,Y$ test needed for all future copies therefore imposes all previous relevant
conditions. Its one-leaf projected failure is at most $3\theta$ per future, so
the degree screen loses at most $4t\theta/b$ in addition to the change-of-law
screen. Lemma 2.3 with exponent $d+a^2\Lambda+10$ pays the full weight cap,
leaving at least $e^{-d}/8$ including the half-mass attachment. Averaging over
one leaf and one future cancels both multiplicities. The normalization costs
$d+O(1)$ only once and at most $a^2$ inserted pairs cost $d+1$ apiece. This
explains the coefficient $(1+a^2)d$ used in §13.

I attacked Proposition 9.1 by letting the demand select a different responding
type at every active pair. The preliminary projected failure at each screened
future is at most $u$ before any demand is chosen. Enlarging by the batches
still uses independent base arguments and at most one changed position per
factor. The active mass remaining is at least $.99p-3u$ after excluding
excessive $q_r$. On a responding pair the integral for a wholly unsuccessful
batch is at most $(q_r-p_r)^\ell\le(p/(100t^2))^5$. Upper deletion retains just
the two arm sets. At most $t^2$ batches and $2(1+s)^3$ tests replacing up to
three anchors leave at least $p/2$. Fixing the types and copies costs at most
$N_1=((t+1)\ell)^t$. For either future the third-order finite-difference
expansion controls arbitrary simultaneous replacements by $(1+2t)^3H_1$, and
every individual support requirement occurs in a tested configuration. Averaging
over the selected copies cancels the multiplicities. The final deletion pays
$p/(100N_1)$ only through its log, and the conclusions themselves give a
symmetric event. This proves (9.2) with polynomial $A_3$.

Discarding rows of pair integral below $\delta_b$ loses at most $\delta_b$ and
gives the pointwise guarantee (9.4). Two successive duplications with factors
left once off the duplicated position give mass at least $p^{bm'}2^{1-bm'}$ from
the two-position event of mass $p$. The score is the average over the $b+m'=m$
former futures. Thus (9.5) uses the previous energy once. On first arrival the
current screened and truncated sender kernel $C$ has mass at least
$1-1/10-1/20>4/5$. Its support lies in $D_b$, so the new starting mass is at
least $(4/5)\delta_b$ even for different laws $\lambda,\sigma$. The raw
rectangle powers and (10.1) give graph tests and permit $C/2$ as template at the
new priors. It costs $\beta\log 2$ per new arm after graph prediction. No large
log of the current kernel is paid in (10.2). This is where average mass at birth
alone would have been insufficient.

### 6. From responses to a legal split (§11, pp. 52–55)

Activity is symmetric. Inactive pairs go to one failed role by a fixed tie rule.
A certified role requires failure of every tag, an uncertified one only its
designated tag. For Lemma 11.1 the clipped weights have $g\log w\le Z_+$ and log
cap at most $B_o$. Layering a changed leaf costs $e^{(\alpha_1+\eta)R_X/\beta}$,
permitted by (4.14), while the powers are within $d_w$. On an internal pair
$g\log K=d_e+(\beta-g)\log(M^\dagger/K)$. The repeated-role score bound and the
exponential tail for the inverse ratio give the claimed loss at most $2b^3$. For
an arm (4.23) and $g(L+C_1)\le1$ suffice. Each triple with two or more tags is
covered by the repeated-role score bound because $d_f=\log F_f$. Certification
is a conjunction of local conditions, so union of projection errors costs at
most $10t^3b^3$. The leaf degree test loses at most $10t^3b^2$. Lemma 2.3 now
applies to every allowed list with exponent $H_*$. Distinctness and
$E$-incidence are already imposed for each leaf and tag. An unmarked triple with
two leaves is therefore red when its blue indicator is excluded. Removing at
most $2n^3$ triple factors of log cap $Z$ leaves at least $e^{-2n^3Z}/2$. The
only retained pair factors are the required extension weights. The tag laws
$\rho_i=\nu_i$ are fixed in advance.

For Proposition 11.2 the shared bound is on probability tables. It gives no
pointwise ratio bound on the kernels. With $r=\|P_v-P_w\|_1$, the first cut of
(11.4) costs at most $2r$ and the row distance has mean at most $2r$ under the
centre marginal. The bad $Y$ columns have receiver mass at most $r$. Markov and
the receiver screen transfer cost at most $3\delta_*$ together. For a retained
row let $T_x\nu_Y^w$ be the minimum of the two row measures off those columns
and $L_x=K^w(x,\cdot)-T_x$. Then $\int L_x\,d\nu_Y^w\le2\tau_0$. The common part
of the product is bounded by $2p_v$ because its *one* denominator $\nu_Y^w$ is
at least $\nu_Y^v/2$ there. For a fixed $x$ the bad partner set of mass $s$ for
the first remainder satisfies

$$
4\tau_0s\le 3\tau_0s+2e^{\Lambda-H'}.
$$

This uses the shifted test against $L_x/e^\Lambda$. The same calculation in the
other direction and a union over ordered pairs make the total independent loss
at most $e^{-d-a^2\Lambda-5}$ with the advertised sharp precision. Thus even
after weighting, failure of (11.3) leaves more than $e^{-d}/2$ in (8.10). On
this set $p_w\le2p_v+8\tau_0<5p_0$. Applying insertion gives a certificate
because the prior transversal conditions already require all tag-future pairs
distinct and in $E$.

All these screens and the response partition precede the choice of the
witnessing laws. Their total loss is below $1/10$ by the polynomial size bound
and $\delta_*=(1000t)^{-6}$. Normalization costs less than one log unit and the
receiver comparison less than one more. If an active obstruction occurs for even
one law, promotion applies. If a sparse obstruction occurs for even one list and
weight product, insertion applies. At a stopping state there is therefore no
such witness. The extension exception concerns a separate independent list for
each application. There is no union bound over the continuum of admissible laws.

### 7. State invariants and stopping (§12, pp. 55–63)

The hard conditions can be written on singletons, allowed pairs and triples. A
transversal with the future would give a blue $n$-set at $n-1$ roles of one
class. Consequently there are at most $n-2$ roles per class, at most $n^2q$ tags
and at least four remaining futures with the stated initial multiplicity, even
allowing one tentative extra role. A joint consultation has at most $1+nq$
blocks of size at most $1+m_{\rm init}$, covered by $t$. There is no requirement
that two tags of an uncertified role differ. In particular no new such hard
requirement has been smuggled into a copying comparison.

I followed an incoming edge through a drop, through a replacement removing that
edge, and through certification. Crossing parks the sender before any branch
replacement. Its selected screen is within the support of its actual pair and
thus within the previous condition. A receiver trial imposes the new screen at
each future. If the incoming tag is discarded the old branch is discarded with
it. If retained or copied, every actual copy carries its own incident branch and
its pair condition. No other tag points to that parked copy by implication. A
receiver comparison treats all old roles except the incoming uncertified one as
singletons and preserves their certificates. A centre comparison clears only
selected old roles. Insertion replaces the incoming role's branches by copies of
the parked sender. Promotion clears certificates and creates one new role, with
separate unstarted neighbours having the old data and the symmetric birth
condition. The conditions for its blue transversals are exhausted by the two
single-future systems, membership of the future pair in $E$, and the blue
demands at each selected tag. On first arrival the same verification uses the
saved event with the then current sender screen, and the $b-1$ additional
branches copy the component after cutting the incoming edge. First arrival needs
no nested first arrival. In every committed action the unpenalized minimum can
only improve the proposed energy, then Proposition 7.1(a) costs at most
$\epsilon_{\rm one}$ to reach the pre coefficients.

Along one inherited local history, promotions are bounded by $t$. If $N_c$
nonempty cheap centre comparisons occur, at most $t(t+1)+3N_c$ insertions are
possible by counting certificates created and erased. Each such comparison saves
at least $A_0/2$, of which $3C_{\rm ins}\le A_0/4$ pays for the corresponding
extra insertions. Other decreases save at least $\sigma_0$ including pre
conversion and the post error where applicable. Unstarted birth and first
arrival use a single increase from the original energy at promotion. This gives
(12.3) for every prefix. The lower bound $E\ge-1$ follows from (4.22) with the
small chosen $g$. Hence (12.4) covers decreases, insertions, promotions and
arrivals.

A bound for one lineage alone would not prove termination. In Lemma 12.1 the
credits and edge budgets are integers. Each crossing consumes budget because the
destination immediately spends a local action, at most $2N_{\rm loc}$ between
the two endpoint histories over the life of an inherited edge. A paid root move
creates finitely many root copies of lower credit with inherited branches, so
the stated game includes all the actual actions. For the attachment induction,
finite duration implies finite height by finite branching on labelled rooted
isomorphism types. A move inside the base still projects to a height-decreasing
move even if it copied only attachments. A crossing out of the base starts at
its root. Removing just that attachment gives a finite-duration base side by the
smaller attachment count. With the entered state as base, the edge now has
smaller budget, giving the other induction. Budget zero allows no crossing. This
proves the gluing assertion without assuming any general finite-duration result.
Applying it to the smaller-credit singletons after a paid singleton move, then
recursively along any finite tree, closes the proof. Arbitrary choices of real
laws do not affect this discrete argument.

### 8. Order and size of the parameters (§13, pp. 63–68)

At the actual $d$ the cost estimates are
$C_{\rm ins}\le(1+a^2)d+t^{C_1}(1+\log(D+2))$, $A_0=20(C_{\rm ins}+1)$ and
$C_{\rm pr}\le t^{C_2}(1+A+A_0+\log(D+2))$. In (12.2) $D=t^{C_D}(1+d)$ works
since $\log(D+2)\le C_D\log t+2+d$ and the other powers of $t$ are fixed. The
previous energy appears exactly once in each increase. The common cap choices
then use $D_{\max}$ with $d_*$. The multiplier and middle precision in §§8–11
depend only polynomially on $t,D_{\max}$ at the given profile losses. The batch
count is polynomial and only the log of the final selection cost enters. The
sharp exponent alone pays for $H_*$ and the large graph caps. Hence one can take
$\delta,B$ before $\beta$ in (4.24), then the post precision, then the penalty
$\omega$, then $\Delta,\Delta'$ with $2\sqrt{2(\Delta+t\Delta')/\omega}$ below
half the pair tolerance, and $\epsilon_{\rm one}$ after $\Delta_0$. Subsequent
transfer precisions concern unpenalized minima.

The mixed increment of Proposition 7.1 is independent of $L$, and the
first-arrival increment depends only on $t,D,1/\beta$. On copying an edge the
starting maximum at its two ends follows that very edge's history. It cannot
accumulate the increases of unrelated displaced edges. Thus
$(2N_{\rm loc}+10)(C_{\rm step}+1)$ covers $L$ including one extra consultation.
Now $1/g$, $gB_o$ and $\Lambda$ can be taken polynomial in $100+t+d_*$ with
(7.2), (11.1). Equations (12.2) and (12.3) leave room for the next post and
conversion comparisons before charging the completed action. This is a
simultaneous prefix bound, with no global time estimate. In (8.5) one must still
use actual $D$ and $\theta$ depending on $t$ alone. Then
$Z_+\le20(1+a^2)d+\mathrm{poly}(t)(1+\log(1+d))$. Concavity gives
$w\log(1+d)\le d+w\log(1+w)$ for $w\ge1$. This absorbs the polynomial
multiplying the logarithm, leaving $2n^3Z_++\log2\le n^Cd+t^C$.

For (13.2)–(13.4) take $V$ as in §13.2. The implicit dependence of the ordinary
precision demands on the new scales is through at most $100\log V+\log(2+R_*)$
beyond the prior polynomial inputs. The first-experiment and transfer precision
loops close by the same argument on $\log F,\log(2+J_*)$ since $B'$ is
independent of $J_*$. A fixed large power therefore dominates all these demands
including the logs of $1/\eta$ and $1/\gamma$. In particular one can impose
$\eta\le\alpha_2/V^2$, $\gamma=\eta^3$ and $8\gamma$ below the reserved half of
the pair tolerance. Ordinary $(\alpha_v+\eta)(H+1)$ is at most $4V^{-7}$. The
three exceptional products before adding the discount are
$V^{-4}, V^{-4}, V^{-12}$. For (7.4) the old-to-target ratio is at most $V^{-4}$
and the joint centre future ratio is $V^{-20}$. A centre with an unstarted
neighbour cannot enter that transfer. A site parked by first arrival must take a
receiving action before becoming an ordinary centre again. This also checks
(10.1). The family (8.8) uses only common $\alpha_0,\beta,g,B_o,\rho_w$ and the
common upper scales. In particular neither of the two coefficients involving
actual $R$ defines it. The different law budgets are checked next.

## Weakest steps in the common proof

1. **The sign gain in (2.11), pp. 14–15.** I recomputed the trace estimate with
   a common set of $h$ indices and $r$ private indices per marked edge. Each
   common row contributes $Z/2^q$ after integration and each private row
   contributes $m_\ell$. Factoring signs on one edge makes its desired entry the
   Fourier coefficient on the common indices. With $n_1=\binom{h+r}{h}$,
   permutations give equal integrated $T$ on all those coefficients. For three
   marked edges (2.7) thus saves $n_1^{-1}$ per integrated $T$. For two marked
   edges the row space consists of independent $X$ coordinates with the same
   measure given the first block. A permutation is an isometry on the row space
   and leaves the column Gram matrix identical, giving $n_1^{-3/2}$ per marked
   edge. The unmarked edge needs no saving. In both cases the cube root in (2.6)
   leaves exactly $n_1^{-1}$ overall. All sign choices retain simple products
   with the host pairs required by their surviving triples. On the event of good
   proper substars and bad whole star, $|Z|>(10^6-7)\alpha$ and
   $m_\ell\ge1-\alpha$. Since $h$ is even, $n_1\ge\alpha^{-h}$ and the
   graph-to-leaf loss is at most $e^{s^3D}$, the mass is bounded by
   $(8e^9/(10^6-7))^h\le b$. Integrating the proper-star union bound gives
   (2.10). After a three-edge step every proper term misses a cross term, so the
   next two-edge step reduces the leaf count to at most $4/5$ (handle two leaves
   separately). The factor $(2\cdot10^7)^{3+2\log_{5/4}s}$ fits the printed
   polynomial slack. Summing the truncated deficits over eliminated centres
   proves the needed lower count.
2. **Unbounded changes on a separating pair, (7.6)–(7.11), pp. 36–40.** Write
   $h=S^{\rm sep}/Q_e$ in the receiving block. For each fixed path, the exterior
   integral conditional on the block is a product of pair masks at the centre
   and a single pair mask at a neighbour by the original conditional
   decomposition. Fix the same exterior conditionals on null arguments for every
   path. Then $\sum_\omega\psi_l^\omega\le1$ everywhere and
   $p_\omega P_l^\omega\le hQ\psi_l^\omega$. Arbitrary point exclusions remain
   on the left. Rebase the separating pair to the centre laws. Its new factor is
   $(\widetilde Q_e/Q_e)(S^{\rm sep}/(\nu_X^0\nu_Y^0))\le4e^\Lambda$ by (i) and
   centre smoothing. For $hA_1$ take old base $\nu_X^0 Q(dB_i\mid X)$ and
   multiply that factor by $Q_X/\nu_X\le2$. Both uses of (5.8) now have capped
   fields without bounding $h$. The two left sides are exactly the all-pair and
   fixed-old residuals. The missing submeasure of mass at most $4\chi$ increases
   the right side by at most
   $\int_0^\infty\min(4\chi,2e^{-z})\,dz\le4\chi\log(e/\chi)$ per residual.
   Weighting the second by $m-1$ and restoring the nonnegative old log sum in
   (7.9) recovers the input score once, giving (7.11).
3. **Accumulation of displacements, §13.3, pp. 66–68.** I followed the actual
   tag and surviving branch, measuring log domination in one direction. Write
   $k=N_{\rm loc}+3\le V+3$. An outward tag facing an unstarted site starts at
   cost $R+1$ against the birth future and later uses coefficients at least
   $\alpha_{\rm pre}$, even if copied over an incoming tag. It costs at most
   $R+1+kV^{16}$. Toward a site parked by ordinary transfer the first cost may
   use $\alpha_1$, with insertion adding $R+2$. The bound $R+2+kRV^{32}$ fits
   $RV^{38}-10$. Toward a site parked by first arrival the starting marginal
   costs at most $\log 2$ against its smoothed baseline, so
   $\log 2+kV^{16}<V^{18}-10$. These give (7.1) with the additional ten units. A
   future with unstarted neighbours can undergo only unilateral decreases and
   returns after first-arrival sends until they disappear. All come from one
   birth. A return costs at most $V^{18}$ against its own saved future by the
   last case. Its total $R+1+k(V^{18}+V^{24})$ and the sending tag cost both fit
   $RV^{26}-10$. Thus both first-arrival laws remain on the original
   single-position screen. Ordinary changes for any future cost at most
   $RV^{52}$ per action and incoming costs can be charged against the site's own
   earlier law. Adding one more outward comparison for old extension tags gives
   at most $(N_{\rm loc}+6)(2RV^{38}+3RV^{52})\le RV^{60}$ against $\pi$. This
   proves (i) of Lemma 1.2. Hard **pair** screens must still hold on the actual
   joint laws, since smoothing does not preserve them. The construction uses the
   unsmoothed support for those crossings.

## Strongest attack and common verdict

I tried to put essentially all the central pair mass on a negligible part of a
receiver's pair distribution and then repeat this after copying. Even shared
support alone gives no uniform density bound in that direction. A direct
comparison of log likelihoods using $\sup h$ could destroy the polynomial cap
bound, and an $L^1$ error alone could be amplified by the later weight product.
The re-expression in item 2 uses the centre bases on the shared pair even for
the fixed-old comparison, and the screen bounds the ratio of the refreshed and
actual *receiver* tables. This removes the uncontrolled log ratio. After
reoptimization, the row and column cuts of (11.4) plus the shifted upper tests
give exponentially small failure under the independent shifted laws. The tag and
future estimates in item 3 justify the next such comparison even after copying.
I found no missing support, scale or quantifier in this chain.

**Common mathematical verdict — refutation-failed.** I checked the full v2 proof
of the splitting lemma and Theorem 1.1 within the stated elementary premises.
For the further consequence on p. 1, $(\log n)^3/n^c\to0$ for every fixed $c>0$,
while $\log\log(2^{2^{n^c}})=(\log2)n^c+\log\log2$. Thus the strict comparison
follows for all sufficiently large $n$ depending on $c$. No uniform threshold in
$c$ is asserted. I found no unresolved mathematical gap. This is a
human-readable proof assessment with polynomial existence bounds, without a
formal verification or an explicit numerical value of the final constant.

## Problem 562

### Restatement and premises

For each fixed integer $r\ge3$ the proposed assertion requires positive
constants $c_r,C_r$ and a threshold $n_r$ such that for every integer $n\ge n_r$
the least size forcing an $n$-vertex monochromatic complete $r$-graph in every
two-colouring of all $r$-subsets has $(r-1)$-fold iterated log between $c_rn$
and $C_rn$. The claim reviewed says this universal assertion fails already at
$r=3$ by the absolute eventual upper bound just checked. It says nothing
separately about $r\ge4$. I used the common proof in full and the definition of
$g$ and factor convention checked on pp. 139–140 of the 1965 extract. No prior
upper bound for general $r$, stepping-up premise, native theorem or conclusion
about Problem 564 is used.

### Weakest steps

1. A bijection to $[N]$ identifies the two definitions at $r=3$ exactly. In the
   convention of (1) on p. 140, three factors are $2,2,c_3n$, hence two
   exponentiations. For a base $b>1$ the double logarithm is
   $(\log\log x-\log\log b)/\log b$, so changing base cannot turn an $o(n)$
   double log into a positive linear lower bound.
2. Since $R_3(n)\ge n$, its double log is eventually nonnegative. Theorem 1.1
   bounds the ratio to $n$ above by $C(\log n)^3/n\to0$. Any fixed positive
   $c_3$ therefore fails eventually, which negates the universal assertion
   without a simultaneous choice of constants for other $r$.

### Strongest attack and verdict

I tried allowing both constants and the starting threshold to vary arbitrarily
with $r$, and reading the conclusion as a statement about every separate higher
uniformity. Fixing $r=3$ before choosing $n$ defeats the former escape. The
latter would exceed the argument and is explicitly excluded by the supplied
claim. The checklist for this application is the Problem 562 column below,
incorporating the common proof checks.

**Verdict for the claimed disproof — refutation-failed.** The original universal
assertion is false under the given convention. No ruling follows here about an
individual larger uniformity.

## Problem 564

### Restatement and premises

For the complete 3-uniform hypergraph and two colours, the proposed bound asks
whether there exists one $c>0$ with $R_3(n)\ge2^{2^{cn}}$ for every integer
$n\ge3$, or even for every sufficiently large $n$. The reviewed claim says that
for each fixed positive $c$ all sufficiently large $n$ have the strict opposite
inequality. I used the common proof in full and the supplied complete-hypergraph
convention, consistent with the diagonal $g(b,3)$ on pp. 139–140 and the
displayed Conjecture 2.6. No invocation of Problem 562, native theorem or
historical Ramsey bound is necessary.

### Weakest steps

1. The input colours every unordered triple. Restriction to the proposed $n$
   points therefore requires exactly all edges of a complete monochromatic
   3-graph. An arbitrary incomplete host would give a different problem. The
   formulation resolves that ambiguity.
2. The threshold tested here has double natural logarithm $cn\log2+\log\log2$.
   For any fixed $c>0$ choose $n$ large enough that $C(\log n)^3/n<c\log2/2$ and
   $|\log\log2|/n<c\log2/2$, also beyond the theorem threshold. Strict
   monotonicity gives the desired strict upper bound.

### Strongest attack and verdict

I tried to preserve a very small $c$ using a late starting threshold or an
infinite sparse sequence, and checked whether the printed $n^c$ consequence
could be confused with $cn$. The calculation above is directly in $cn$ and works
on an entire tail for that $c$. No fixed $c$ works even infinitely often.
Conversely, if an eventual lower bound had held, each of finitely many omitted
orders $n\ge3$ would allow some positive coefficient because $R_3(n)\ge n>2$, so
shrinking the coefficient would suffice. Orders 1 and 2 are vacuous for triples
and need not be used as counterexamples. The checklist for this application is
the Problem 564 column below, incorporating the common proof checks.

**Verdict for the claimed disproof — refutation-failed.** The answer to the
proposed lower bound is negative on both readings.

## Checklist verdicts by claim

The two columns apply independently. A reference to a common check includes that
derivation above for the indicated claim. The first table uses the
Erdos-specific items. The second spells out the general failure modes and named
patterns.

| Item | Problem 562 | Problem 564 |
| --- | --- | --- |
| Quantifiers and scope | Clear. One fixed $r=3$ defeats the eventual universal statement. The common proof covers all large integer targets. | Clear. Fix $c>0$ first, then obtain a strict upper bound on a whole tail. The lower endpoint is 3. |
| Circularity | Clear. The depth induction assumes absence of both cliques for contradiction. The internal split uses only absence of blue. | Clear. The same split and contradiction require no competing lower bound or conjecture. |
| Model and convention changes | Clear. The three-factor convention gives exactly two iterates. Pair weights are removed at the unit-weight final test. | Clear. The complete host agrees with the source. Distinct pairs and red clique events transfer by the hard conditions and the final collision bound. |
| Finite and statistical overreach | Clear. The estimates apply to arbitrary finite $N$ and laws. Adaptive queries use conditional compensators. | Clear. Path restrictions use domination and missing mass. Independent copies are explicit base positions, never inferred from observed correlations. |
| Uniformity | Clear. §§12–13 give absolute powers independent of $N$ and avoid an extra $t$ factor on $d$. No uniformity across larger $r$ is needed. | Clear. The absolute upper constant is independent of the challenged $c$. Only the comparison threshold depends on $c$. |
| Extremal conclusions | Clear. Forcing at the ceiling suffices for the least order by well ordering. The ratio in the proposed lower bound tends to zero. The field extrema were checked in §4. | Clear. The least forcing order exists by the upper bound and monotonicity. The possible fixed lower coefficient is tested in double base-two logs divided by $n$, tending to zero. No sharp positive constant is claimed. |
| Consequences and composition | Clear. Lemma 1.2 supplies (1.6) with the same families, then $o(n)$ defeats the lower half at 3. No separate higher case follows. | Clear. The common proof and explicit strict comparison cover both readings. The distinct $n^c$ consequence was checked separately. |
| Computation | Inapplicable. No code, numerical enclosure or sampled evidence enters. | Inapplicable. All comparisons and constants are analytic. |
| Reproduction | Inapplicable to executable evidence. No rerun, cache or reported test count is consumed. The independent derivations are recorded here. | Inapplicable to executable evidence. No computational premise or cached success is used. The analytic comparison is given above. |
| Source and verdict fidelity | Clear within scope. I checked the v2 statement and proof and the 1965 factor convention. No other review is invoked. | Clear within scope. Both historical conjecture displays for triples are linear at the top. The p. 1 wording caveat above does not affect the deduction. No other review is invoked. |

| General mode or named pattern | Problem 562 | Problem 564 |
| --- | --- | --- |
| Almost all upgraded to all | Absent. Every colouring is covered by contradiction. | Absent. Every sufficiently large order is covered, including between powers of two. |
| Induction presupposes termination | Absent. The experiment first uses finite horizons and Lemma 12.1 proves finite play. | Absent. The local credit bound is supplemented by the attachment induction. |
| Probabilistic or averaging heuristics | Absent. The star estimates use moments and the trial selection uses an actual weighted inequality. | Absent. Jensen duplicates arguments under a specified finite measure. Missing likelihood mass is charged. |
| Circular equivalent claim | Absent. No tower lower bound enters the split. | Absent. No disproof for another problem is assumed. |
| Dropped exceptional sets | Absent. Active and leaf classes are summed with $q$, and old weights on the extension exception cost $e^{t^2\Lambda_*}$. | Absent. Changed-law row errors pay the inserted weight cap and the same extension exception is included. |
| Relaxed or averaged system substituted | Absent. The endpoint counts actual distinct vertices and a class of pairs at unit weight. | Absent. Hard support, insertion, and extension give actual complete sets underlying the contradiction. |
| Model-class transport instead of entailment | No axiom extension. The semantic implication is direct specialization at 3. | No axiom extension. The complete triples and two-colour quantifiers agree by relabelling. |
| Uniformity from finitely many instances | Absent. All parameter choices are symbolic and the required failure occurs at a fixed uniformity. | Absent. The argument works for arbitrary positive fixed $c$, without testing a finite grid. |
| Extremum in the claim's own units | Checked. The two-iterate ratio to $n$ tends to zero. | Checked. The double base-two log divided by $n$ tends to zero. |
| Consequence sentences | Checked. The lower half fails at 3, refuting the universal assertion only. | Checked. Strict eventual failure implies failure for all-orders as well. |
| Carry hypotheses actually used | Checked. The blue-free assumption bounds local roles and $q,t$ bound all finite consultations. | Checked. All three displacement scales, actual supports, and fixed preassigned extension laws are available. |
| Composition inherits its premises | Checked. Full v2 proof first, direct specialization next. No pending premise. | Checked. Full v2 proof first, direct comparison next. No pending premise. |
| Reproducibility notes | Inapplicable. No rerun claims. | Inapplicable. No rerun claims. |
| Verifier quotations | Inapplicable. No quoted verdict in the mathematical subject. | Inapplicable. No quoted verdict in the mathematical subject. |
| Verdict words in full | Complied with throughout. | Complied with throughout. |
| Certified brackets and caps | Inapplicable. No numerical bracket routine. | Inapplicable. No numerical bracket routine. |
| Test leg with no failing input | Inapplicable. No computational harness. | Inapplicable. No computational harness. |
| Gate reading cached results | Inapplicable. No computational gate. | Inapplicable. No computational gate. |

The dependency lists are empty in both applications apart from the common
argument examined here and the stated elementary background. There is no
pending-premise reading, computational reproduction leg or second-cycle
comparison. The verdicts are confined to these frozen statements and this
version of the proof. Any grading or standing decision belongs to a separate
role.
