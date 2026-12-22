---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/focus_c
title: "Focused review of copying, insertion, promotion and first arrival"
desc: |
  Conditional check of §§8–10 on replication, insertion, promotion
  and first arrival.
created: 2026-12-22T04:05:47Z
updated: 2026-12-22T04:05:47Z
---

# Focused review of copying, insertion, promotion and first arrival

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined §§8–10, pp. 41–51 of
[*An upper bound for diagonal two-colour Ramsey numbers of triples*, Hexagon 2612.02598v2](https://hexagonmath.org/pdf/2612.02598v2),
version of 19 December 2026. The subject was frozen at 2026-12-22 03:46:01 UTC
and examined on 2026-12-22 UTC. The common result is identified by
`library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`,
lines 13–32. The two applications are identified by
`wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md` and
`wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md`, lines 33–38 in
each, with the Statements and Formulations in the respective directories'
`_index.md`, lines 26–61 and 26–48.

I had a fresh, isolated context, no part in constructing the proof and no
exposure to other reviews, advocacy or outside searches. I used the frozen
extracts, premise boundaries, verification rules and original print provided for
this assignment. I read pp. 41–51 in detail and consulted pp. 1–2, 6–16, 20–28,
34–36 and 52–68 for definitions, premises and uses. The three historical print
extracts were allowed and unused. The reviewed inputs were unchanged. The checks
below are mathematical and use no computational evidence.

## Question and finding

Can a small exceptional set, a false independence assumption, a scope change or
an unpaid price invalidate Lemmas 8.1–8.2, Proposition 8.3, Proposition 9.1,
§9.2 or Proposition 10.1? In particular, the comparisons must handle arbitrary
finite bases, all choices of tags simultaneously and all allowed laws on a
screen fixed in advance. The upper bounds must carry the old energy once, with
coefficient one. Equation (8.5) must use the comparison threshold only once as
well.

**Finding.** I found no counterexample or missing essential deduction in this
range, conditional on the inputs below. The strongest attack was to make the
selected copies highly dependent and then to put the sender's current pair law
on a tiny part of the birth distribution. The batch calculation survives by
deleting down to the batch before taking a power. The reversal survives because
(9.4) holds at every saved pair and the sender supplies a bounded factor on the
new bases. A lower bound averaged only against the birth law would fail this
test.

## Inputs and limits

I assumed these results where used, checking their statements and the fit of the
hypotheses. I did not independently certify their proofs.

- Section 1, p. 1, and §1.6, pp. 6–7, fix finite bases, absolute mass for the
  $L^1$ norm, natural logs and uniform polynomial costs. Independent copies are
  distinct coordinates and may attain equal values. Section 4.1, pp. 20–21,
  allows only unary, pair and triple requirements using at most one future,
  identical across future indices. The priors and factors of different futures
  may differ. I use the block bound $|O|+m+1\le t$ with $m\ge2$, $t\ge10$ and
  the coefficient restrictions of §4.1. The energy is (4.5), excluding (4.6)
  even at a penalized minimum.
- Throughout §§8–10 I use $E\le D$, $D\ge2$, $\alpha_v\log(1/\gamma)\le\beta$,
  $gt^2(L+2)\le1$, $B_o\ge L+1$ and $\eta t^3(\Lambda+1)\le1$. A changed copy
  uses a probability $\xi_v\le e^{R_v}\nu_v$ with $\alpha_vR_v\le1$ and the
  specified upper tests. Displacements of several copies of the same type may
  differ.
- Theorem 2.1 and §2.1, pp. 10–11, give near-unit mass using (2.1)–(2.3) and
  upper deletion against any mask on retained roots. A deleted scope must meet
  that mask properly. Products are simple and each retained triple keeps its
  three host pairs. Lemma 2.3, pp. 15–16, gives (2.14) for independent leaves
  with the two mean tests, upper tests, no factor on two leaves and the
  indicated bounds on (2.13). Its exceptional exponent enters only the sharp
  error.
- I used the optimizer and smoothing properties (4.8)–(4.15), pp. 21–22, Lemma
  4.1(a),(c), p. 23, (4.18)–(4.20) and Lemma 4.2, pp. 23–24, and Lemma 4.3 with
  its incident-mean refinement, pp. 25–26. These supply the graph caps and
  tests, calibration (4.16), score tails, energy comparison (4.21), raw arm cap
  (4.23) and the triple tests, means and screen for one changed position. I used
  the rectangle-to-price argument following Lemma 5.1, p. 28, without assuming
  the experiment for the inserted weights.
- For the application I assumed the transfer and agreement conclusions of
  Proposition 7.1 and Corollary 7.2, pp. 34–35, 41, the local state and branch
  invariants in §§12.1–12.4 and the simultaneous availability of the tolerances,
  allowances and law dominations in §13. Below I check what these must supply. I
  did not verify global termination, the full parameter induction, Lemma 1.2,
  Theorem 1.1 or either Ramsey deduction. No further literature result or native
  claim is used in the reviewed argument.

## 1. Energy and replication

**A test of the price changes (§8.1, pp. 41–43).** On the restriction of mass
$p\ge e^{-A}$ normalize to $S$. Write $K$ and $F$ for the retained products,
$\Pi'$ for the new independent bases, $Z_K=\int K\,d\Pi'$ and $T$ for the sum of
graph log caps. The test field $\log K-T$ in (4.1), with each edge shifted
separately, gives

$$
D_0-(1-\beta)G_0
\le A+S(\beta\log K+\log F)
+(1-\beta)((1-\eta)\log Z_K+\eta T).
$$

Zero factors carry no trial mass. One may replace $-\infty$ entries by $-M$ and
take $M\to\infty$ on this finite space. Graph deletion gives $Z_K\le2$ and
$\eta T\le1$. In (4.5) the singleton terms have nonpositive sign.

Let $r=b_{ve}/c_e$ before copying. Since $\nu_v/\pi_v\ge\gamma$, subtracting
$r\log(1/\gamma)$ per incidence from $\log M^\dagger_e$ restores the cap.
Subtract a further $r\log_+(\xi_v/\nu_v)$ on the new support. This gives a
template bounded by the exact rebase in (4.18), even if $\xi_v/\nu_v$ has no
positive lower bound. Dividing (4.2) by $c_e$ shows why increasing the ratios is
safe. Here $c'_e\le c_e$, $\alpha'_v\ge\alpha_v$ and

$$
c'_e r(\log(1/\gamma)+R_v)\le(\beta+1)/t.
$$

The additional term from changing an arm to an old pair is
$+g\log M^\dagger_e\le g(L+2)$, costing at most one in total. Unrelated new
pairs can use template one. These errors fit $10(t+1)^3$ in (8.2). Paying the
displacement with the original coefficient is essential for the increases to
$\alpha_{\rm pkt}$ and $\alpha_0$.

**Testing rare tails (§8.2, pp. 44–45).** If $P$ is a projection and $P'$ the
induced product, deletion implies $(P-P')_+(1)\le\epsilon P'(1)+\epsilon$ at the
chosen precision. Near-unit mass of both then bounds the full $L^1$ difference.
On singletons, allowed pairs and allowed triples, the induced measures are
$\nu_v,\widetilde Q_e,\Gamma_f F_f$. Smoothing and $\Gamma_fF_f\le Q_f$ of mass
at least $1-\delta$ give the required comparisons to $Q$. Only the small scopes
used here get this comparison to the optimizer.

Flooring each $F_f$ at $e^{-J}$ increases the integral to at most
$2(1+e^{-J})^{t^3}$ by expansion with omitted triples. The entropy inequality
and (4.16) therefore bound the sum of expected floored triple logs by $R+2$.
Adding (4.21) gives (8.6). By (4.20) the expense of raising a pair's lower tail
to $-J$ is at most $2\beta e^{-J/\beta}$. Clipping the upper tail to $D_1^*$
only decreases its mean. After clipping the summed projection cost is at most
$2t^3(D_1^*+D_F+J)$ times the maximal marginal error, so the integral under
$P_{\rm full}$ is at most $E+5$.

For the discarded mass, the pair upper tails cost at most $(D+20t^3)/D_1^*$.
Each lower tail costs at most $2e^{-J}$ at its comparison law, using the graph
bound for the triples. Even bounding $J+1$ by $10100t(D+2)/\theta$, the
upper-tail cost takes less than half the allowance $\theta/[100(D+2+t^3(J+1))]$
for $t\ge10$. The exponential tails and arbitrarily small inverse-polynomial
projection errors fit the rest. This also removes zero templates and failures of
all hard conditions, combined per scope. An unbounded score on zero-template
entries cannot be transferred by marginal proximity alone.

**From a low score to an actual trial (pp. 45–46).** For each fixed selection
$|I|\le3$, keep one chosen coordinate per selected role and all outside
positions. The event tested after dropping other conditions contains the
projection of the original bad event. Its mask meets every deleted scope
properly. If the failure mass of (8.7) exceeds $\tau$, deletion with multiplier
two and error $\tau/4$ leaves mass greater than $\tau/4$.

For any duplication let $\mu$ be the remaining product, $f$ the integral of the
incident factors and masks. All earlier tests involving that coordinate must be
imposed on each new copy. Independence in the base gives $\int f^a\,d\mu$, at
least $(\int f\,d\mu)^a/2^{a-1}$ since $\mu(1)\le2$. With
$k=\prod_{i\in I}a_i\le t^3$, the final mass exceeds $2(\tau/8)^k$. The same
inequality gives the single-future replication at the end of §8.1. Averaging
$T_I$ over replica indices cancels each incident multiplicity exactly. Every
required scope occurs in a tested tuple. Equation (8.2) at $A=t^3\log(16/\tau)$
now contradicts absence of a strict decrease by $A_I$. This includes
$I=\varnothing$ with threshold one.

At most $(t+1)^6$ choices cost at most $2(t+1)^6\tau$ together with the initial
exclusions. The clipped sum is bounded below everywhere by $-2t^3J$. Thus on the
remaining set the nonnegative $T_\varnothing-E+1+H_2$ has integral at most
$12+2H_2$, using the total mass within $\tau$ of one and $-1\le E\le D$ from
(4.20)–(4.21) at small smoothing. Markov at $H_3$ costs less than $\theta/2$.

For one selected role the expected score over uniform tags equals the original
score less the sum of terms repeated in that role. Hence that sum is at most
$A_0+H_2+H_3$. Applying the other floors gives (8.5) with coefficient one on
$A_0$. For up to three selected roles the omitted union has sum at least
$-2t^3J$. Every uniform choice has mass at least $t^{-3}$. Subtract the common
lower bound $E-A_0-H_2$ before bounding an individual value by its mean times
$t^3$. Finally any summand depends on at most three selection bits, even when a
repeated role turns it off. The alternating differences through order three
determine the fully selected score with loss at most
$\sum_{j=0}^3 2^j\binom tj$. This gives (8.3) simultaneously without summing
failure probabilities over all representatives. Projection to the old tuple and
$Y$ costs at most another $\theta$ for conclusions testable there.

## 2. Changing one role and paying for insertion

**Testing the weight family (§8.3, p. 46).** For a rectangle with a side smaller
than $e^{-2H_w}$, (8.8) gives at most $e^{-H_w}$ including its multiplier.
Otherwise the extra factor is at most $e^{4H_w d_w}$, giving (2.1) with excess
$2\rho_w$ after layering. In the price test at either endpoint,
$b'=\alpha_{\rm pkt}/(t(\beta-g))\ge2d_w$. Layering $f^{1-b'}$ and using Hölder
on the decreasing rearrangement costs at most
$(1-d_w)(1-d_w/b')^{-b'}\le e^{2d_w}$. Thus $(1+\rho_w)e^{4d_w}\le1+2\rho_w$ and
$w/(1+2\rho_w)$ is admissible directly at the new priors. No marginal or mean
assumption on $w$ enters. The graph bound with $H_w=100(t+1)^3(\Lambda+2)$ and
the stated multiplier keeps the predictor normalizer below two. The charge in
(8.9) follows. These weights enter only after the attachment calculation.

**Testing a highly concentrated clique law (§8.4, pp. 46–47).** Other old
positions have singleton roles for this comparison. Thus even a comparison
selecting three roles can change only the specified old role and the future
type. If no such comparison is inexpensive, the failure of $c_1$ depends just on
$(z,Y,X)$ after representatives are fixed. Passing from $P_{\rm full}$ to the
induced product and then to the marginal in the one-leaf system with $m$ future
copies costs at most two additional $\theta$ in total. The failure mass for any
fixed future is at most $3\theta$. After intersecting all $m$ tests, the leaf
marginal differs from $\nu_X$ by at most $(1+3m)\theta\le4t\theta$. Hence the
loss for the second mean test of Lemma 2.3 is at most $4t\theta/b=\delta_*/25$.
The shifted-test screen costs at most another $\delta_*/2$. The first mean test
is Theorem 2.1 on $(z,y_1,\ldots,y_m)$.

On this one screen each $\xi_j$ may differ. Before insertion there is no factor
on two leaves. The masks for a single leaf are the product of its $m$ tests, and
(8.11) is precisely (2.13) for each marked future. Even if $W'$ concentrates on
the exceptional leaf tuples of Lemma 2.3, their weighted mass is at most
$e^{a^2\Lambda}e^{-d-a^2\Lambda-10}=e^{-d-10}$. By (8.10) and (2.14) the joint
mass is at least $e^{-d}/8$. Averaging over one leaf and one future cancels
$a,m$ and $am$ on the three kinds of incident terms. Other old terms count once.
All previous requirements survive substitution because none uses two tags of the
changed role. The trial cost is bounded by

$$
E-1+H_1+d+\log 8+\binom a2(d+1)+10(t+1)^3.
$$

This proves (8.12) with coefficient $1+\binom a2$ on $d$. The tuple is paid for
once across the futures.

## 3. Simultaneous responses and a saved pair

**Testing dependence in Proposition 9.1 (pp. 48–50).** For the screen on p. 49
the product is the original one on all old types and one future. By the end of
§8.2 the integral of the failure against it is at most $2\theta$. Screening
where the conditional integral exceeds $u$ costs at most
$2\theta/u\le\delta_*/50$. This leaves room for the incident tests and means of
Lemma 4.3. Neither the demands nor the active set are used to fix the screen.

The enlarged product has at most $2+t+\ell\sum_i a_i^2\le s$ positions. It omits
repeated **types**, retaining interactions between different original tags of
the same role. This distinction ensures that every configuration replacing at
most three anchors by copies of their respective types induces the original
one-future product. Every included factor has at most one changed argument. Thus
(2.3) still holds by the shifted means and the opposite degree one on each arm.
No mean for a two-future triple is required.

Write $p=e^{-A}$. Testing the upper tail of $q_r$ by deleting the two arms costs
at most $(pp_0/(400t))/(p_0/4)=p/(100t)$ in $\xi^2$ per tag. Deleting onto the
complement of the surviving active set and using total mass at least $1-u$
leaves at least $.99p-3u$. Conditional independence in the enlarged weighted
system would be unjustified. Instead delete onto one batch and both futures,
preserving the failure mask. The only remaining factors are its arms because all
batch members have the same type. At a responding pair the integral is exactly
$(q_r-p_r)^\ell\le(p/(100t^2))^5$. Summing the upper bounds, including
multipliers and additive errors, loses at most
$t^2((1+u)(p/(100t^2))^5+u)<p/50$. The at most $2(1+s)^3$ anchor tests lose at
most $2(1+s)^3(2u+u^2)$. This leaves mass at least $p/2$ even when the failures
are correlated.

There are at most $\prod_i a_i\ell^{a_i}\le N_1$ tag and batch choices. Fix one
working on mass at least $p/(2N_1)$. For any one selected copy per role, vary
between it and its anchor. Every individual factor or hard test occurs already
at a change of at most three anchors. The replicated sum at each future has
degree at most three in the bits, so the same finite difference bound gives
deviation at most $(1+2t)^3H_1$ from $E-A_0$. Uniform averaging over selected
copies cancels each $a_i$, preserving the mixed weight $m$. This is
deterministic averaging on a single point.

For the last deletion take as root mask the conclusions for the fixed surviving
positions. The rule for choosing successful copies need not be measurable on
those positions. The remaining positions within each role all have a single
type, so the induced product now omits repeated **roles**. The mass is at least
$(p/(2N_1)-p/(100N_1))/(1+u)\ge p/(5N_1)$. One can take the symmetric event
defined by the conclusions themselves. Only $\log(5N_1)$ enters the additive
exponents. Since $\log(5N_1)=\log5+t\log((t+1)\ell)$, the resulting $A_3$ is $A$
plus a polynomial in $t,1/p_0$. Both $1/p$ and $1/u$ are polynomial in the
indicated data since $A=100\log(100t)$.

**Concentration at birth and reversal (§9.2 and Proposition 10.1, pp. 50–51).**
Removing pairs with $Z_1<\delta_b$ costs at most $\delta_b$ against $\xi^2$.
This leaves mass at least $e^{-A_3}/2$ and gives (9.4) pointwise on the
symmetric $D_b$. Here $2\le b\le m-2$ counts new tags, leaving $m'=m-b\ge2$
futures. In both constructions write $I_{r,s}$ for the integral with $r$ copies
of $x$, $s$ of $y$, a single $G$, one $U$ per position and $1_{E_b}C$ on each
cross pair. At birth $C=1$ and both bases are $\xi$. At reversal use the
respective bases $\lambda,\sigma$. Jensen twice gives

$$
I_{b,m'}\ge I_{1,1}^{bm'}2^{1-bm'}.
$$

Indeed the two remaining masses are $\int G U_y$ and
$\int G(\int U_x\,d\lambda)^b$ with the appropriate bases. Each is at most two
by deletion, and neither contains $C$. At birth this proves the claimed lower
bound. Averaging the single-future scores over the $b+m'=m$ values charges each
mixed occurrence once. Increasing $\alpha_1$ to $\alpha_0$ on both groups and
converting $z$-to-$x_j$ arms use exactly the adjustments in §8.1. The retained
$z$-to-$y_k$ arms keep their allowances. Unit templates on new pairs suffice for
(9.5).

At reversal $x$ is the sender's future and $y$ its old tag. It is $x$ that
becomes old at the receiver. Use $Q^s_{xy}$ before smoothing. Restrict its
density against $\lambda\sigma$ to $S$ and the cap from (4.23). The retained
mass is at least $9/10-1/20\ge4/5$. By (4.13) the raw rectangle deficits are at
most $d'=(\alpha_{\rm pre}+\eta)/\beta$ with multiplier at most
$\exp(2\eta/\kappa)$ for this unpenalized sender. Equation (4.14) gives the
graph test at the required ordinary exponent. Restriction only decreases
integrals. By (10.1), $2d'\le\alpha_0/(t^2\beta)\le\alpha_0/(t\beta)$. The same
layer bound gives a multiplier below two, so $C/2$ is a valid template at the
target priors with log cap $L_{xy}+C_1$.

This argument allows an asymmetric sending screen. It uses symmetry only of the
birth data. Since the actual sending pair is supported on $D_b$, (9.4) gives
$I_{1,1}\ge(4/5)\delta_b$ even if $\lambda\sigma$ is very different from
$\xi^2$. The two Jensen steps then cost at most $bm'(A_3+\log25)$. The extra
arms meet two changed positions, so the original one-position tests would not
justify them. Their own graph test and template just proved suffice, and the
exact additional score is $\beta bm'\log 2$. Every original factor still uses at
most one changed position. This proves (10.2) relative to the energy at
promotion.

## Checks at the boundaries

- In §11.1, pp. 52–53, the only triple restrictions needing (8.5) include at
  least two tags of the certified role. On its internal pairs
  $g\log K_e=d_e+(\beta-g)\log(M^\dagger_e/K_e)$. The extra tail beyond $Z_+-Z$
  is below $b^3$ by (4.20). Arms instead use (4.23) and (11.1). The restricted
  rectangle estimate after a leaf shift loses at most
  $\exp((\alpha_1+\eta)R_X/\beta)$ by layering the restricted leaf density.
  Together with the original multiplier this fits (8.8) by (4.14).
- In §§11.2–11.3, pp. 53–55, (11.4) gives $\xi_j\le e^{R+2}\nu_X^w$ on the
  receiver's screen. The row remainder has integral at most $2\tau_0$. Testing
  it after division by $e^\Lambda$ bounds each cross contribution by $4\tau_0$
  except on the stated sharp tail. The common-row term is at most twice the
  centre response. The exceptional mass multiplied by $W'$ is at most $e^{-d-5}$
  and $2p_0+8\tau_0<5p_0$. Thus failure of (11.3) supplies both (8.10) and
  (8.11). A centre active event of mass at least $(100t)^{-100}$ supplies (9.2)
  with the blue demands. One witnessing law or list suffices after the screens
  are fixed.
- Sections 12.1–12.4, pp. 55–60, attach pair conditions to the actual copied
  tags. The incoming uncertified role has no two-tag condition. Receiver
  insertion on the designated position $X$ with $\alpha_X=\alpha_1\le\alpha_0$
  uses $\alpha_{\rm pkt}=10t\alpha_0<\beta/2$ on its copies and preserves other
  certificates. Centre comparisons may clear the selected old roles, and
  promotion clears all old certificates. The one-future clauses cover all
  transversals using at most one new value. For the two new values together,
  activity gives their class pair and the demands give each required blue
  triple. No clause requires two tags of the new uncertified role together.
  Distinctness follows on the required scopes only. First arrival uses the saved
  old tuple and the current sending screen in its given orientation.
- Equations (12.1)–(12.3), p. 61, can use the bounds above without multiplying
  $E$. In §§13.1–13.2, pp. 63–66, $D_F=4D+40$ and the profile tolerances permit
  the middle errors independently of $\Lambda$. The large leaf exponent is
  needed only in the sharp error. The allowance increment includes $C_1$ and the
  absolute cap covers the predictor shifts. With (13.2)–(13.3),
  $\alpha_1 R_{\rm post}=V^{-4}$, $\alpha_{\rm pre}/\alpha_0=V^{-4}$ and
  $\eta\le\alpha_2/V^2$, as needed for displacement and (10.1). The two sending
  laws must stay on the original screen. The bounds stated in §13.3(i),(iii),
  pp. 67–68, are respectively $R+1+(N_{\rm loc}+3)V^2/\alpha_{\rm pre}$ and
  $R+1+(N_{\rm loc}+3)(R_{\rm mid}+V^2/\alpha_{\rm mid})$. Both are below
  $R_{\rm post}$ for the specified large $V$ since $N_{\rm loc}\le V$. The
  separate support condition on the actual pair is indispensable, as smoothing
  alone would not preserve it.

This is a focused conditional finding for the shared proof. It makes no
whole-claim determination.
