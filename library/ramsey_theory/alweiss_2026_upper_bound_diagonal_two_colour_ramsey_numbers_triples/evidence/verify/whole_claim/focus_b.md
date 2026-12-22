---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/focus_b
title: "Focused review of the pair experiments and energy transfer"
desc: |
  Conditional check of §§5–7 on stopped experiments, overlapping
  blocks, transfer and reoptimization.
created: 2026-12-22T04:05:47Z
updated: 2026-12-22T04:05:47Z
---

# Focused review of the pair experiments and energy transfer

***

## Subject and independence

I found no failed deduction in §§5–7 conditional on the earlier results listed
below. The strongest attempted refutation was to concentrate a neighbour's law
on pairs of arbitrarily small original mass. Such a change could invalidate both
the entropy estimate and the new price caps. I checked separately how the proof
controls those two effects.

The reviewer was a GPT-6 mathematical reviewer in a fresh, isolated context,
with no part in constructing the argument and no prior review, advocacy or
outside search exposure. I examined the frozen extracts of 2026-12-22 03:46:01
UTC on 2026-12-22 UTC. The proof is *An upper bound for diagonal two-colour
Ramsey numbers of triples*,
[Hexagon 2612.02598v2](https://hexagonmath.org/pdf/2612.02598v2), version of 19
December 2026, §§5–7, printed pp. 26–41, through Corollary 7.2.

The common result is recorded at
`library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`
(lines 13–32). The two applications are identified by the following paths.

- `wiki/problems/ramsey_theory/E0562/_index.md`, lines 26–61, and
  `wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md`, lines 33–38.
- `wiki/problems/ramsey_theory/E0564/_index.md`, lines 26–48, and
  `wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md`, lines 33–38.

The permitted reading was the supplied extracts, premise and verification
instructions, the original print and the three historical extracts. I read the
statement extracts and instructions, the full assigned proof and relevant
statements, arguments and application sites on pp. 1–2, 6–12, 16–25, 41–43,
46–47, 50–61 and 63–68. I used the frozen text unchanged. The historical
extracts were unnecessary. No other sources, native claim premises, computations
or formal certificates enter this review.

The question is whether the finite experiments of Lemmas 5.1–5.3 and 6.1 supply
all the bounds needed for Proposition 7.1 and Corollary 7.2, with the stated
uniform parameter costs. In particular for arbitrary permitted unpenalized
blocks, new coefficients and tolerances, does one get a single-block trial
within $\epsilon_{\rm one}$, a decrease by $\Delta_0$ or reliable sending
screens, and under (7.1), (7.4) and the stored screen hypotheses simultaneous
trials within $\Delta$ in total, with exact shared pair agreement? Does
independent penalized minimization then give either an individual drop or the
stated energy and pair distance bounds? I checked these outputs against their
later uses. This is a conditional finding about the common argument only. It
does not settle Lemma 1.2, Theorem 1.1 or either application.

## Assumptions checked at the points of use

All spaces are finite, logarithms natural and the distance is the full $\ell^1$
norm (§§1.6–1.7, pp. 6–8). Products use independent positions even for repeated
types. Caps are upper bounds on logarithms. I used the elementary probability,
entropy, convexity and stopping facts specified in the premise instructions. I
checked the statements and relevant proof passages of these internal inputs,
assuming their general validity.

- Equation (2.1) and the graph deletion rule (§2.1, pp. 10–11) allow bounded
  masks meeting each deleted pair in at most one variable, with their suprema
  paid on additive errors. For degree-one kernels I use Lemma 2.2 and its signed
  and rooted consequences (pp. 11–12) with independent exceptional mass
  $e^{-R}$, multiplier precision depending on size and desired relative
  accuracy, and sharp exponent also depending polynomially on $R$ and the log
  caps.
- I assume (3.4), p. 19, from Lemma 3.1, pp. 17–19. For prescribed fixed-set,
  free singleton and free-incident pair marginals, a sum of scope fields with
  upper tails $e^{-u}$ above $T+u$ and exponential integral at most one against
  the fixed law times the free marginals has expectation at most the sum of the
  corresponding free-incident pair informations plus the accuracy. The tests
  include fixed-set internal pairs. Only $\log(2+T)$ enters the sharp
  requirement from the tails.
- I assume the minimum and support assertions for (4.1)–(4.7), pp. 20–21,
  including conditional independence of futures given the old positions, the
  price criterion (4.3), variation (4.9)–(4.10), the raw and refreshed rectangle
  bounds (4.13)–(4.15), pp. 21–22, and Lemmas 4.1–4.2, pp. 23–24. In particular
  I use the two-sided fit comparison, (4.16), (4.22) and the simultaneous
  high-probability bounds (4.23). The inputs to §7 have $E\le D$, $m\ge2$,
  common $\beta,g,\eta,B_o$, $0<\alpha_v,\alpha'_v<\beta/2$ and no penalty. The
  small-penalty hypotheses are needed later for estimates on the post
  optimizers. I checked the penalty comparison directly below.

## The adaptive experiment and entropy bound

**Lemma 5.1, pp. 26–28.** For positive-mass rows of a violating maximizer,
deleting a row of mass $w<u$ and conditional probability below $(1-d_i)p/u$
leaves a fraction of the numerator greater than
$1-(1-d_i)w/u\ge(1-w/u)^{1-d_i}$. This contradicts maximality. The full row case
is equality before the factor $1-d_i$. The same argument works for columns. Null
rows can simply be omitted.

The choice of the next query, including whether a trim is needed, is determined
by the history. At a chosen ordinary query the successive filtrations exposing
the past alone, also the full point, or also just endpoint $i$ give success
probabilities $kp,k1_E,kp_i$ respectively. Thus $B_e,D_e,A_{e,i}$ each
compensate the same count in their own filtration. No independence across edges
or endpoints is needed. At other queries use zero increments. For either sign
$z=\pm k/2$ the conditional expectation multiplier of $\exp(zN-(e^z-1)M)$ is at
most one. Since $|z/(e^z-1)-1|\le k$ and $|e^z-1|\ge k/4$, crossing the
corresponding boundary in (5.4) forces a value at least $e^{kC_*/4}$.

For $e^{V_i}$ condition on the history and $x_i$. A counted step has mean
multiplier $\sum_{y:p(y\mid x_i)>0}p(y)\le1$, and the decision to omit an
incident ordinary query is predictable. For the reciprocal trim likelihood use
the history alone. The one continuing outcome contributes one in expectation
when possible, zero otherwise, with the process killed on rejection. The initial
low-density event costs at most $te^{-C_*}$. A trim rejecting a point detects an
already failed condition for that point. Union bounding even four two-sided
Bernoulli comparisons per edge, the $t+1$ other processes and the initial event
costs less than $\tau$ at the displayed $C_*$. This argument works at every
finite depth.

Bayes' formula for the joint density divided by the actual singleton product
leaves exactly $J_e$ on the two endpoints after the other increments have been
charged to the $V_i$. Success costs at most
$-\log(1+\rho)-\log(1-d_i)-\log(1-d_j)\le-\rho/2$ in log units. At failure use
$\log(1-x)\le-x$ and $-\log(1-x)\le(1+2k)x$ for $x\le k$. Extending the failure
estimate to all ordinary queries costs at most $2kN_e$. Substitution of (5.4)
gives coefficient $10k+4k^2<\rho/10$ on $N_e$ and less than $10C_*$ in
constants. This gives (5.5). Initial marginal replacement, spectator increments
and retained trim costs together cost at most $(2t+1)C_*$. The resulting cap
$b+C-\rho N/4$ also works with $a,V$ in place of $b,1$ on the positive support.

At ordinary decisions and acceptance the absolute cap cannot be negative, by
normalization against the product probability. Hence $N$ and then $\sum B_e$ are
polynomially bounded. Before each ordinary query $p\le e^{b+C}uv$ by projection,
so the violation forces $u^{d_i}v^{d_j}\ge e^{-b-C}$ and
$p\ge uv\ge e^{-2(b+C)/d_{\min}}$. Each ordinary step therefore adds a fixed
positive amount to $\sum B_e$. Allowing one last unchecked outcome bounds their
number on every branch. Every continuing trim removes a positive support point.
This proves finite termination without assuming it for the stopping estimates.

Failures and retained trims have total negative log probability at most
$2\sum B_e+C_*$. Each success costs at most $2(b+C)/d_{\min}+\log(1/k)$. Its
marginal multiplier at $i$ is at most $e^{b+C}v/p\le e^{b+C+(b+C)/d_i}$, and at
a third position it is at most $e^{b+C}uv/p$. Including the initial marginal cap
proves (5.2) with the individual $d_i$ in the prior cost, essential for later
shifts.

**Consequences on p. 28.** When a side has mass below $e^{-H}$ use the marginal
bound. Otherwise removing the powers costs at most $e^{\rho/5}$ for
$d_i,d_j\le\rho/(10H)$. For a density bounded by $e^{U_i}$ restricted to a set
of new mass $s_i$, layer integration and concavity give a factor
$e^{d_iU_i}s_i^{1-d_i}$. Applying this on both sides gives (5.6) and its
restricted form. For the price norm, integrating the layers against
$(1-d)u^{-d}du$ on decreasing rearrangements and using Hölder with exponents
$1/(1-b')$ and $1/b'$ gives $(1-d)(1-d/b')^{-b'}\le e^{2d}$ when $2d\le b'<1$.
Thus $(1+\rho)e^{2d_i+2d_j}\le1+2\rho$. This last argument needs only the
rectangle estimate, allowing the nonnormalized uses below.

**Lemmas 5.2–5.3, pp. 29–30.** Each part update in (5.7) has mean multiplier at
most one by summing the conditional probability vector over positive predictive
outcomes. Markov and a union bound cost $t/K$ under the input path law. Internal
queries cancel, ordinary crossings leave $J_e$, and retained crossing trims cost
at most their reciprocal predictive probability. Summing (5.5) and the trim
costs gives the printed $C'_0$.

For (5.8), project the joint cap to obtain both the fixed-set and pair caps. The
prescribed marginals in (3.4) are those of the posterior itself. On its support
$A\ell_\omega$ is positive. The field
$\log(A\ell_\omega/(w_\omega\sigma^\omega))$ has exponential integral at most
one. Each base ratio has a probability numerator against the corresponding
actual marginal, hence log tail at most $e^{-u}$. Masks add no positive tail.
Combine by scope and allow the factor caps and $\log(1/(\zeta p_\omega))$ in the
threshold. This explains the double logarithm of the inverse weight in the
precision requirement. Subtracting (3.4) from the divergence bound gives the
right-hand integrand in (5.8) plus $\log(w_\omega/p_\omega)+\zeta$. The weighted
logarithms sum to at most $\sum w_\omega-p\le A(1)+\zeta p-p$ and $p\le1$.

## Overlapping blocks and cap losses

**Lemma 6.1, pp. 30–34.** I checked the construction for the star of blocks in
§6.1, including empty private sets and $r=0$. The initial old-only restriction
has mass at least $1-\chi$, so normalization costs less than one log unit. Lemma
5.1 gives both preliminary caps in §6.2, using $V=H^0$ for the second. Apply
(5.8) to the normalized old input against $\sigma_OH^0$ with no fixed positions.
The input log ratio is at most $d+1$, comparison mass at most two, and the
negative part of $\log(P_h/(s_hG_h))$ integrates to at most $\int G_h\,ds_h\le2$
by graph deletion. Multiplying back the original restriction probability gives
the bound $d+6$ on the weighted positive part. With empty $O$ it is zero.

The discarded positive tail costs at most $\chi/100$. Initial restriction loss
plus later loss outside $G$ costs at most $\chi$ in total since the likelihoods
sum to one. Discarding paths with less than half remaining at most doubles these
two losses. The first rejection, second rejection and partition exceptions add
at most $\chi/100+\chi/10+\chi/10$, leaving more than $1-4\chi$. In particular
the second input has the factor two in (6.8). Multiplying the two conditional
path weights and both retention masses gives precisely $T\ell_h k_u$ restricted
to the retained points. This identity only defines a submeasure of the
unrestricted path law. Restrictions on full points never need to be query masks.
Extending each fixed decision tree by complementary outcomes gives the pointwise
likelihood identity even on rejected or originally null inputs.

The second starting cap follows from (6.8), the absolute preliminary cap and
(6.1), using at most $t^2$ individual caps. The new joint and pair caps $B'$ are
independent of $J$ and the deficits. For $n\le t^2$ graph deletions with two
extra densities bounded by $e^{T_0}$, the total additive error is bounded for
instance by $n10^n\exp(nL'+2T_0-H')$, so $H'$ polynomial as stated suffices. The
final deficits on p. 33 give both requested sharp tests and prior cost
$P_1/a_v$. The first excess can be fixed in terms of $t$ alone for (5.8) at
$1/20$ and deletion. With first deficits $a_v/F$ the needed sharp exponent grows
at most polynomially in the data and $\log F$, since the first negative log path
weight is at most a polynomial times $F/\min a_v$. The available exponent grows
linearly in $F$ for fixed excess. Taking $F$ sufficiently large polynomially and
at least $100(P_1+H'+10)$ works by §1.6. Combining the two (5.2) bounds, the
starting restriction and the half-mass test yields both $P_*$ bounds in (a).

I checked the change of tests without assuming that an additive error survives a
large density change. The restricted layer estimate instead gives multiplier at
most $(1+\rho_h)e^{2P_1/F}$ for $G_h$ factors, or $4e^{2P_*/P_{\rm mix}}$ for
(6.3). When both masses exceed $e^{-2H'-10}$ removing powers costs at most
$e^{(4H'+20)/F}$ or the same with $P_{\rm mix}$ in the denominator. The total is
below ten. With a smaller side its power alone pays $e^{-H'}$ including the
multiplier, by the lower bounds on $F,P_{\rm mix}$ on p. 33.

For (6.7) retain all old factors in the comparison and pay the mixed caps
$L+D_*$ on $G$. The preliminary relative cap and the second optional estimate in
Lemma 5.1 give $P^\omega\le e^{C_1}qH$ without charging any absolute old cap.
For $W=\prod_{\rm old}\max(1,K'_e)$, expansion and deletion give
$\int W\,dq\le2^{t^2}(10^{t^2}+1)$. Multiplying the excess $(\log(W/H)-C_o)_+$
by $H$ bounds it by $e^{-C_o}W$, which gives the required mean. A zero of $H$
cannot carry posterior mass.

For (6.6) I tried allowing arbitrary dependence in the part complementary to the
isolated vertex $v$. On the retained input the $G_h$ factors at $v$ and the
mixed factors there are precisely the crossing factors. If $v=Y_i$, expanding
the conditional for $B_i$ leaves $H^i$ on the complement and all its private
arms crossing. The other private conditionals do not depend on $v$. For $v\in A$
all private conditionals stay intact. The two indicators in §6.4 depend only on
complementary coordinates. Integrating private coordinates, then $X$, then the
remaining old graph bounds the complementary mass by $2\cdot2\cdot2$. The extra
constant is at most $2e^{d_1+2d}$. Lemma 5.2 with $K_0/8$ costs at most
$8t^2/K_0<\chi/10$ for all these partitions, yielding (6.9) with no $L$ or
$\Lambda_0$ in $C_3$.

Restricting each part to its product support loses no posterior mass. Truncating
its density at $e^{T_0}K_0$ by discarding larger points costs at most
$2e^{B'-T_0}$ jointly under the posterior. The omitted excess has mean at most
$2B'e^{B'-T_0}$. On the remainder $b_eU_e\le e^{D_*-C_m}K'_e$ by (6.1). Replace
this factor before integrating, then enlarge the domain. Each remaining crossing
factor has the shifted test proved above, since a second mixed edge can occur
only at $Y_i$. Each part density divided by $K_0$ is a bounded mask after
rescaling and meets each crossing edge in just one coordinate. Deletion costs at
most $K_0^2(10^{t^2}+1)$ including the final product of the two part masses.
With the printed $T_0,C_m$ the sum of the omitted cost and this bound times
$e^{C_3+D_*-C_m}$ is below $\zeta$. Thus only the sharp precision needs to pay
the large absolute caps.

## Transfer on the original and conditional laws

**Selection and screens, pp. 34–37.** Write $\mathbf Q$ for the full minimum and
$Q$ for a one-future projection. The identity $r_0-r_1=\log(Q_O/\Gamma_O)$ and
(4.7) make the average score over the $m$ choices equal to
$\mathbf Q(\log(\mathbf Q/\Gamma_{\rm full}))+g\sum_{\rm old}\mathbf Q(\log^+K_f)$.
By (4.16) the first term differs from the full residual by at most its fit
error. Splitting $\epsilon_0$ between this and (4.22) proves the first half of
(7.5) for one minimizing choice common to every arm.

For $A_0$ take pair roots in the rooted estimate, paying the graph caps on the
exceptional set. Its retained pair measure is the refreshed one within $4\gamma$
of $Q_e$ in full norm. For $A_1$ a signed star comparison at the future,
starting with leaf $i$, removes all other arms for a fixed mask on $iY$. Its
exception $U$ need only be small in $\nu_O$. Integrating (4.9) by Hölder and
applying Lemma 4.1(b) gives
$Q_O(U)\le e^{C_0}(2e^{t^2\Lambda-J}+e^{-J})^{1-\beta}$, since the auxiliary
product in (4.9) has mass at most one. The printed $J$ pays $2e^{t\Lambda}$ on
this set. Replacing $Q_i$ by $\nu_i$ costs at most $2\gamma$ by degree one. This
gives $2\delta+6\gamma$ per mask, enough for the full norm by using the two
signs separately. The exceptional set may depend on that mask. With no old
positions both comparison masses are one. Conditional divergence gives
$Q(r_j\mid e)\ge-\log((A_j)_e/Q_e)$ on positive entries. The mean negative part
is bounded by the marginal discrepancy, using $\log^+ x\le(x-1)_+$. Summing with
weights $1,m-1$ and retaining the nonnegative old term proves the other half of
(7.5).

Test (i) on p. 37 follows by dividing these errors by the allowed relative
excess. For (ii) the conditional failure threshold $\chi/(100t)$ divides the
unconditional allowance $\delta_*\chi/(1000t)$, giving cost $\delta_*/10$.
Projection does not change any retained pair kernel. For (iii) the old graph
rooted at $X$ is tested under the neighbour's own bases before any shift and
$Q_X\le2\nu_X$. These auxiliary tests can have arbitrarily small prescribed
inverse polynomial cost. The score test itself still needs the alternative of
§7.6.

**The source in (7.6) and the good set, pp. 36–38.** The stored positive pair
support gives $S_i^{\rm sep}\ll Q_{i,e_i}$, hence the block projection is
exactly $h_iQ_i$, with the same private conditional law given its pair. Under
the centre law, excluding $\nu^0_{Y_i}>2Q_{0,Y_i}$ costs at most $2\gamma$ per
position by smoothing. On the remainder the density against the neighbour's
future reference is at most $2e^{R_i}$ by (7.1). Layering this restricted
density on the private arms costs at most
$\exp((\alpha^i_{Y_i}+\eta)(R_i+1)/\beta)\le2$ by (4.14). The centre supplies
the separating kernel itself. Together with the original powers this gives
multiplier at most four in (6.3). No change of the neighbour's old $X$ is
charged here.

Test (ii) continues to hold with its conditional error under any reweighting on
the screened pair. With the unconditioned centre bound from (4.23) this gives
(7.8) for the stated $B_o$ and a mixed increment $D_*$ independent of $L$. Test
(i) gives $\int h_l\,dA_j\le1+\zeta$ even for unbounded ratios, using the mass
comparison when $h_l=1$. Consequently the negative tail of $r_j$ is at most
$2e^{-z}$ under $h_lQ_l$. Each negative part has mean at most two. Since
$m_l\ge2$ and the old term is nonnegative, each positive part has mean at most
$D+1+2m_l$ under the assumption in (7.7). The two absolute values per block
exceed $d_0$ with combined cost at most $2t(D+2t+3)/d_0\le\chi/10$.

For the one-arm conditioning case $h_0\le1/p_0$ and $T_O=h_OQ_O$. The set
$h_O<\chi/100$ costs at most $\chi/100$ in $T$, leaving $h_O$ and $h_0/h_O$ both
at most $100/(\chi p_0)$. This and the two log ratios give the first two bounds
of (6.1). For a neighbour divide $Q_i\le e^{d_0}\Gamma_i$ by its actual pair
law. The two bases and the pair factor divide to at most two by (i), leaving
precisely the private conditional comparison. Test (iii) supplies the first
bound of (6.2). For the other, test the set where the arm integral exceeds two,
keeping $O$ as roots in deletion. A multiplier strictly below two makes its
independent mass as small as the sharp error up to a constant. The exponent on
p. 38 pays $e^{d+t^2\Lambda}$ to pass to $T_O$ on the previous good set. These
losses, the outgoing $\chi/10$, the conditional failures and the smoothing cost
fit within $\chi$. The full-point restrictions are used only in the retained
submeasure.

**Trial construction and weighted residuals, pp. 38–40.** The choice
$a_v=\min(1,\min_{l,e\ni v}\alpha'_v/(tc_{l,e}))$ has $a_v\ge\alpha'_v/t^2$.
Thus $P\ge t^2P_{\rm mix}$ in (7.4) pays all required deficits. When $r=0$ no
mixed test (6.3) is required. Lemma 6.1 gives deficits at most half of each new
incidence ratio, so dividing the posterior kernels by $1+\zeta$ suffices in
(4.3). Downward truncation preserves admissibility. Each arm loses at most
$\zeta$ in mean log beyond the division by (6.6). On old edges
$\sum\log^+K'_e\le B_o/2+C_o+b_o$ by (6.7), (7.8). Since $B_o\ge2C_o$ the total
log excess from old truncations is at most $b_o$. Old edges occur only once
across the system.

The actual singleton priors and separating laws agree by projection of the same
posterior. The full trial repeats the selected conditional law independently
given the old tuple. Each hard condition involves at most one future and is
identical across copies, including the new pair screen. Priors are the repeated
new law, with the cost against the specified selected input law. The chain rule
gives full divergence $D_0+(m-1)D_1$ and all singleton divergences vanish. Each
repeated arm has the same information and log loss. The untruncated predictor
has positive normalizer since it is positive on trial support. Graph deletion on
independent positions gives normalizer at most $1+\zeta/2$ at the finer
precision $\zeta_f$. Shifting terms down by their caps costs
$\eta t^2 B'\le\zeta/2$, giving $G_0\ge I^*-\zeta$. The prices cover
$\beta I^*-g\sum_{\rm old} I(e)-O(t^3\zeta)$ including multiplicities.
Substituting in (4.5) leaves
$\bar R_0+(m-1)\bar R_1+g\sum_{\rm old} I(e)+O(t^3\zeta)$. Applying (6.7) once
to the combined old terms gives (7.9).

**Strongest attack, (7.10)–(7.11).** Taking $Q_{i,e}$ tiny on most of the mass
of $S_i^{\rm sep}$ makes a direct upper bound on $\log h_i$ unusable.
Conditioning the experiment on all good points could also destroy the pair
factorization. Neither loss is needed. Fix a transcript and assign each query to
one containing block. For the centre, the private variables integrate
independently given their pairs in the original source. For a neighbour the
entire exterior law given its block depends only on its separating pair. Hence
the exterior contributes pair masks, even with adaptive choices along the fixed
path. Use one common conditional kernel on each null argument for every path.
Then summing these integrated likelihoods including rejection gives one on the
entire local space. Projecting (6.4) and dropping full-point exclusions on the
dominating side proves both inequalities of (7.10).

For the centre $h=1$ or is bounded by $1/p_0$ on one pair. At a neighbour
replace the two separating bases by the centre bases and write on the support of
$h$

$$
C=\frac{\widetilde Q_e}{Q_e}
\frac{S_i^{\rm sep}}{\nu_X^0\nu_Y^0}
\le 2(1-\gamma)^{-2}e^\Lambda\le4e^\Lambda .
$$

Set $C=0$ elsewhere. The first bound uses test (i) and domination of the
centre's actual law by its refreshed one. For $hA_0$ this is the new pair
factor. For $hA_1$ take old probability $\nu_X^0 Q(dB_i\mid X)$ and factor
$C Q_X/\nu_X\le8e^\Lambda$, defining the conditional arbitrarily where $Q_X=0$.
Thus both comparison measures have the exact form in Lemma 5.3 with log cap
$\Lambda+\log(8/p_0)$. The change is an identity of measures and does not
presume a lower density bound at $X$.

Use (5.8) with no fixed set for $j=0$ and the whole old tuple fixed for $j=1$.
In the latter all old-only masks enter its single scope. The left sides are
exactly the weighted residuals because the second fit subtracts only arm
information. The log ratio on the right is $r_j$. The omitted submeasure has
mass $m'\le4\chi$. Restoring it costs at most
$\int_0^\infty\min(m',2e^{-z})\,dz \le4\chi\log(e/\chi)$, including zero loss at
$m'=0$. The mass term and fit error add at most $4\chi+3\zeta$. Restoring
positive old logs only increases the bound. This proves (7.11), with the copied
residual counted $m-1$ times. Dividing by $p\ge1-4\chi$ costs at most the error
divided by $p$ plus $4\chi t(D+1)/p$ beyond the input sum, even if some scores
are negative. One path realizes (7.7) simultaneously for the sum.

**Tolerances and forcing, pp. 40–41.** Take $\zeta_f$ small enough for graph
deletion and Lemma 5.3 in terms of $t,1/\zeta$. The latter's additional sharp
cost uses $\log(2+P_*/\min a_v)$. As $B'$ is independent of $J_*$ and $P_*$
polynomial in $J_*$ and (6.5), only $\log(2+J_*)$ feeds back. The fixed-list
choice in §1.6 yields polynomial $J_*,P$ in (7.3). Choose $\chi,\zeta$ for the
first two errors in (7.11) and division before paying $gC_o$. For (a) take
$\epsilon_{\rm one}/3$ and (7.5) sufficiently precise. For (c) take $\Delta/4$
and $s_*=\Delta/(10^3t)$. Each neighbour then contributes at most $E_i+s_*$ by
averaging its score screen against the actual separating law. The centre
contributes at most $E_0+2t^2g+\epsilon_0$. These bounds meet the $D+1$
hypothesis.

Fix the latter $\chi$ first and put $u_*=\min(u/4,\chi/(10^4t))$, $a=u_*s_*$. If
a score exceeds $E+s_*$ on mass at least $u_*$, (7.5) at cost
$2t^2g+\epsilon_0\le a/32$ implies mean positive deficit at least $31a/32$. Off
$\{j_e\le E-a/4\}$ its contribution is at most $a/4$, and on that set at most
$D$ times its mass plus $a/32$. Thus the set has mass at least $a/(2(D+1))$.
Losing less than $a/(8(D+1))$ to auxiliary screens leaves at least
$p_0=a/(4(D+1))$. Condition there and apply (7.7) with error $a/16$. The gain
$3a/16$ suffices for $\Delta_0=a/8$. Otherwise each screen fails on at most
$2u_*$ and the union costs less than $\chi/10$. The conditioned calculation has
its own smaller loss tolerance and requires no outgoing screens. Taking the
strongest auxiliary tests across the three calculations therefore introduces no
recursion in $u_*$. In particular $\Delta_0$ is independent of
$\epsilon_{\rm one}$. The mixed increment depends only on the data $\mathcal R$
of p. 35. Only $C_o$ also needs $L$ in (7.2). The larger absolute caps enter
ordinary precision and the predictor shift, which can be met by reducing $\eta$
as allowed in Lemma 4.1.

## Reoptimization and later interfaces

**Corollary 7.2, p. 41.** The trial supplies nonempty support in each new
problem. Its penalty is zero. Separate minima therefore satisfy
$\sum_l(\widehat E_l-E_l+U_l)\le\Delta$. If every difference is at least
$-\Delta'$, isolating one difference gives the stated $\Delta+t\Delta'$ upper
allowance and dropping all differences gives the same bound on total penalties.
For a target $T_e$, Cauchy–Schwarz gives
$\|\widehat Q_e-T_e\|_1^2\le2\sum_z (\widehat Q_e(z)-T_e(z))^2/(\widehat Q_e(z)+T_e(z))$
with zero denominators omitted. The two first-future targets coincide, so the
triangle inequality gives exactly $2\sqrt{2(\Delta+t\Delta')/\omega}$. This
conclusion uses arbitrary $\omega,\Delta'>0$. The later stability estimates on
optimizers use the additional smallness choices of §13.

I checked the following uses at their actual strength, assuming the surrounding
constructions and local history bounds of §§8–13.

- Section 8.3 (p. 46) uses the layer argument with
  $\alpha_{\rm pkt}/(t(\beta-g))\ge2d_w$. In (8.8) small sides require the
  $e^{-2H_w}$ split since these weights need not have unit degrees. In
  Proposition 10.1 (p. 51) (10.1) gives
  $2(\alpha_{\rm pre}+\eta)/\beta\le\alpha_0/(t^2\beta)$. The raw pair law has
  the marginals used there. Restriction to $S$ and the cap only decreases its
  kernel, so division by two suffices. Lemma 11.1 (pp. 52–53) uses the
  restricted form of (5.6), with multiplier cost $e^{(\alpha_1+\eta)R_X/\beta}$
  covered by (4.14).
- Sections 8.1 and 11–12 (pp. 41–42, 52–59) use the first post future for pair
  agreement. Refreshing each of two coordinates changes one pair law by at most
  $4\gamma$ in full norm, hence at most $8\gamma$ extra between blocks. With
  $\Delta+t\Delta'\le\omega(\delta_*\tau_0)^2/320000$ and
  $8\gamma\le\delta_*\tau_0/200$ this meets Proposition 11.2 (p. 54). Section
  13.1(3) (p. 64) can choose $\omega$ first for (4.14), then these drops and
  then $\epsilon_{\rm one}$. The extra transfer precision is imposed on
  unpenalized inputs. For zero neighbours there are no comparison pairs or
  penalties.
- Sections 12.1–12.4 (pp. 55–60) bound the joint sizes by $t$. Sending screens
  lie inside the actual pair support by test (i), hence inside any previous hard
  pair condition. This yields the nesting on reversal and the support required
  in (7.6). The first-arrival screen has probability above $9/10$ as needed on
  p. 51. The receiver gets the new condition at every future. Only one block
  need be committed after a drop. A trial or post optimizer is an admissible
  comparison for ordinary minimization before (a) converts the coefficients.
  With the choices on pp. 60–61, the $\epsilon_{\rm one}$ charge preserves the
  stated minimum decrease $\min(\Delta_0,\Delta')/4$. Consulting a high-energy
  optimizer in the drop branch requires no later estimates on that optimizer.
- Section 13.1(4)–(5) (p. 64) uses the larger shared allowance before the
  additive increment, as permitted on p. 34. The increment is independent of
  $L,B_o,\Lambda$ and of the shift exponents, so the endpoint count bound (12.4)
  can set $L$ before $g,B_o$. In §§13.2–13.3 (pp. 65–68) the ratios
  $\alpha_{\rm pre}/\alpha_0=V^{-4}$ and $\alpha_2/\alpha_1=V^{-20}$ pay (7.4),
  since $\eta\le\alpha_2/V^2$ and $P,1/\beta\le V$. The neighbour's old $X$ is
  excluded exactly where necessary. The centre making a joint transfer has no
  unstarted neighbour. The old tag costs against a parked future are at most
  $R+2+(N_{\rm loc}+3)V^2/\alpha_1$ or
  $\log 2+(N_{\rm loc}+3)V^2/\alpha_{\rm pre}$ as applicable on p. 67. Using
  $N_{\rm loc}\le V$ these leave more than ten units under $RV^{38}$ or
  $V^{18}$, respectively, as required in (7.1) and (4.14). Each copied future
  takes the same reference from the selected input, using the centre's law at a
  shared coordinate. Thus the individual prior costs, including support, have
  the direction used in the history estimates. Hard pair supports are asserted
  for actual laws only.

These checks concern the interfaces to the later argument. They do not verify
the independent counting, insertion, promotion, history or termination arguments
there, or the underlying fit theorem. No counterexample or missing estimate
survived within the stated scope.
