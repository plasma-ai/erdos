---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/focus_d
title: "From a failed split to a legal move"
desc: |
  Conditional check of §§11–12 on the split alternatives,
  inheritance, action counts and termination.
created: 2026-12-22T04:05:47Z
updated: 2026-12-22T04:05:47Z
---

# From a failed split to a legal move

***

## Subject and independence

I reviewed §§11–12, pp. 52–63 through the sentence above §13, of *An upper bound
for diagonal two-colour Ramsey numbers of triples*,
[Hexagon 2612.02598v2](https://hexagonmath.org/pdf/2612.02598v2),
19 December 2026.
The subject was frozen on 2026-12-22 at 03:46:01 UTC and examined on 2026-12-22
UTC. The question is common to the two applications in the following frozen
extracts.

- `wiki/problems/ramsey_theory/E0562/_index.md` lines 26–61 and
  `wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md` lines 33–38.
- `wiki/problems/ramsey_theory/E0564/_index.md` lines 26–48 and
  `wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md` lines 33–38.
- `library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`
  lines 13–32.

I was the independent focused reviewer (GPT-6), in a fresh context, with no role
in constructing the argument. I was restricted to the frozen extracts, premise
list, verification contract (`docs/verification.md`), v2 print and three
historical extracts. I used the first four, including the relevant contract
provisions. I did not use the historical images. The only mathematical text I
examined beyond the assigned sections was in this same print. I read the
assigned sections in full, consulted pp. 1–2, 6–8, 10, 15–16, 20–25, 30–31,
34–51 and 63–68 for definitions and interfaces, and used the print's section and
result headings to locate them. I used the frozen text unchanged. I received no
author commentary, other findings or excluded search material. This is a
mathematical check with no computational premise.

## Question and finding

Fix $N\ge n\ge3$, a two-colouring of triples with no blue $n$-set, $q\ge1$,
$t\ge(100nq)^{10}$ as in Lemma 1.2, and $d_*,H_*,R_*\ge1$. For any one list of
at most $q$ pair classes, $2\le a\le n$, input probability $\pi$,
$1\le d\le d_*$ and $1\le R\le R_*$, does every nonterminal situation admit an
action within the available histories, and must the actions stop? A terminal
split must work for **all** laws dominated by $e^R\mu$ with the same partition
and extension laws. It must give (ii)–(iv) of Lemma 1.2 at the stated costs and
use actual states to which §13's domination argument for (i) applies. I use the
ordered-pair, distinct-vertex, unnormalized weight and full $L^1$ conventions on
pp. 1–2, 6–7.

**Finding.** I found no defect in this implication under the premises below. In
particular the two screens being compared in Proposition 11.2 can be chosen
before the list of sampling laws. Crossing to a receiver whose action erases the
incoming edge still spends credit there. I checked Lemmas 11.1 and 12.1,
Proposition 11.2 and the intervening construction and counts. This finding does
not establish the assumed analytic estimates, the entire choice of scales, Lemma
1.2 as a whole, Theorem 1.1 or either application.

## Premises used at their printed strength

I checked the following statements against their uses. I assume the results
outside §§11–12, with the indicated applications checked below. I did not
independently establish their full proofs.

- Theorem 2.1 and upper deletion (§§2, 2.1, p. 10), the projection consequences
  in §8.1 (pp. 41–42) and Lemma 2.3 (pp. 15–16). The first two give near-unit
  masses and scope agreement at original bases. The last requires upper tests at
  the actual leaf laws, a two-sided mean for the core and a pointwise lower mean
  for one leaf. It gives (2.14) with exception in independent leaf probability.
- The block domain, existence and support conventions of §§4.1–4.2 (pp. 20–22),
  (4.10), (4.13)–(4.15), Lemmas 4.1–4.3 (pp. 23–25), especially (4.19)–(4.23).
  These apply to minima with energy excluding the penalty at most $D$, with the
  small penalty allowed in post states. The old and mixed pairs have different
  price coefficients. A refreshed pair is a kernel times its two refreshed
  marginals. It need not satisfy the hard pair support.
- Proposition 7.1(a)–(c) (pp. 34–35), with the block pattern of §6.1, the single
  selected future and actual screens of §§7.2, 7.6 (pp. 36–37, 40–41), the
  copies in §7.4 (p. 38), and Corollary 7.2 (p. 41). I assume the trial energy,
  prior, cap and screen promises, including simultaneous pair agreement of the
  trials. I checked separately what survives reoptimization.
- Lemmas 8.1–8.2 (pp. 42–46), §8.3 and Proposition 8.3 (pp. 46–47). I use
  replication on retained scopes, (8.5) for repeated roles, the families (8.8),
  and the alternative giving (8.10)–(8.12) with changed old priors. I assume
  Proposition 9.1 and the birth construction (9.2)–(9.5) (pp. 48–50), including
  the symmetric event and the uniform lower bound on each surviving pair, and
  Proposition 10.1 (pp. 50–51) for the delayed trial.
- I take the precisions of §13.1–13.2 (pp. 63–66) as available, including room
  for the next consultation. I checked the inequalities and histories that
  §§11–12 require from §13, including the reference changes in §13.3 (pp.
  66–68). I do not assume termination, the asserted conclusion of §13, or a
  joint law on the whole tree. I used only elementary finite measure estimates
  and induction in addition to these internal premises. There is no external
  theorem or native claim used as a further premise.

## Test of the certified roles

In §§11–11.1 (pp. 52–53), use $b=(1000t)^{-8}$ from (2.12), distinct from the
later birth multiplicity. The centre post block uses $\alpha_0$ on tags and
$\alpha_1$ on the first future $X$. A certified role $I$ has all its tags
eligible. Every leaf pair assigned to $I$ has $p_i<p_0$ for **each** $i\in I$.
Ties between failing roles can be resolved on the unordered pair, since both the
demands and the responses are symmetric. Values outside the retained support do
not affect the admissible tests.

I tried to invalidate the weight by concentrating a leaf law on rare points. Put
$r_v=(\alpha_v+\eta)/\beta$ for the deficit bound at position $v$. All these
deficits are at most $d_w=2\alpha_0/\beta$. Layering $1_B\lambda/\nu_X$ on
$[0,e^{R_X}]$ and using concavity bounds the integral of the level-set masses to
power $1-r_X$ by $e^{r_X R_X}\lambda(B)^{1-r_X}$. The other endpoint keeps its
power. The log multiplier is at most $(u_0+2\eta)/\kappa+r_XR_X$, within
$\log(1+\rho_w)$ by (4.14) at $\rho\le\rho_w/10$. The stronger (4.14) matters
here. The bare inequality $\alpha_1R_X\le1$ alone would not suffice. Cutting
$K_e$ at $\exp(Z_+/g)$ only lowers rectangle masses. By (11.1) the cap is at
most $e^{B_o}$ and the charge at most $Z_+$. This gives (8.8), also after
transposing an arm to put leaves first in (1.1).

I next checked where the cuts can be paid. Work at **original** bases first. For
an internal pair, (8.5) and projection give $d_e\le Z$ and positive template
outside refreshed mass $b^3$. On the rest,
$g\log K_e=d_e+(\beta-g)\log(M_e^\dagger/K_e)$. By (4.20) the extra bad mass is
at most $\exp(-(Z_+-Z)/(\beta-g))<b^3$. For an arm, (4.23) at $b^3/10$ and
(11.1) suffice with the refresh error. For internal triples and two-tag triples
with $X$, there are two tags of the same role, so (8.5) applies to $\log F_f$
with error at most $b^3$ in $\Gamma_fF_f$. The red, distinct and pair conditions
in $h,c$ are actual hard conditions on single scopes. In particular (i) of §12.1
supplies the tag-to-future pair condition even when $I$ is the only role in the
class.

There are at most $t^3$ pairs and triples together in either product. Adding
these losses and the projection errors below $b^3/10$ per comparison gives room
in $10t^3 b^3$ for the core mean error and for the $L^1$ error in the one-leaf
marginal. The latter gives a bad density set of mass at most
$10t^3b^2<\delta_*/2$. Intersecting with the shifted-test screen of Lemma 4.3
gives the pointwise mean on every retained support. This avoids paying a factor
$e^{R_X}$ on any bad mass. The upper tests now hold separately for each new leaf
law.

Apply Lemma 2.3 with exponent $H_*$, marking every tag. A red child clique
supplies the leaf-only conditions and the bounds in (2.13). The masks $h,c$ give
the internal and one-leaf conditions. Avoiding distinct blue triples with one
tag and two leaves gives red because those vertices are already distinct. On the
surviving integrand every pair weight agrees with its uncut kernel. There are
$\binom a3+a\binom a2\le2n^3$ triple factors, each at most $e^Z$. Removing them
leaves at least $e^{-2n^3Z}/2$, sufficient by (11.2). In that comparison use the
actual $D=t^{C_D}(1+d)$ of (13.1). Then (8.5) has the form
$Z_+\le 20(1+\binom a2)d+ \operatorname{poly}(t)(1+\log(1+d))$ after including
the extra terms of $Z_+$. For $w\ge1$ the bound $w\log(1+d)\le d+w\log(1+w)$
follows from the tangent at $w$. This absorbs even the polynomial in $t$
multiplying the logarithm, leaving $n^C d+t^C$ as in (1.2). The exception is
unconditional under the product of leaf laws. The $\rho_i=\nu_i$ are fixed
before those laws. No test asks for a pair weight on two leaves.

## Strongest attack on the sparse alternative

On pp. 53–55 I tried to make a tiny disagreement of the two pair laws dominate a
weighted clique test after the leaf laws changed. Ordinary total variation alone
would leave this possibility open. Write $r=\|P_v-P_w\|_1$, $\tau=\tau_0$ and
$B$ as in (11.4). The receiver screen costs at most $\delta_*+r$ at the centre.
Rejecting $\nu_X^v>2\nu_X^w$ costs at most $2r$. The integrated row distance
against $\nu_X^v$ is at most $2r$ by adding and subtracting $\nu_X^v R^w$. Also
$\nu_Y^w(B)\le r$. The last two cuts cost at most $2r/\tau+r/\tau+r$. The total
is below $3\delta_*$ at the stated threshold. This argument permits arbitrary
rows at null points. Retained centre support lies in receiver support and the
loss of one unit in the permitted log density covers the factor 2.

The common part $T_x\nu_Y^w$ loses at most $\tau+\tau/2$ from $R_x^w$. Where
$\nu_Y^v$ vanishes its contribution is zero. Elsewhere on $B^c$, the product of
two common parts divided by $\nu_Y^w$ is bounded by twice the product of the
centre rows divided by $\nu_Y^v$. The two remaining terms have the form
$L_x K_w(x',\cdot)$ in opposite orders. Fix $x$. For a bad set of $x'$ of
changed mass $s$ where the integral exceeds $4\tau$, apply the shifted (2.1)
with masks $L_x/e^\Lambda$ and the bad-set indicator. The result is

$$
4\tau s\le 3\tau s +2e^{\Lambda-H'}.
$$

Thus $H'\ge\Lambda+d+a^2\Lambda+10+t+\log(2/\tau)$ suffices. Independence allows
integration in the fixed argument. Summing over at most $t^2$ oriented pairs
loses at most $e^{-d-a^2\Lambda-5}$ before weighting. The cap
$e^{\binom a2 B_o}\le e^{a^2\Lambda}$ leaves a loss at most $e^{-d-5}$. On
failure of (11.3), the remaining red cliques therefore have weighted mass above
$e^{-d}/2$. For every pair on these cliques, $p_w\le 2p_v+8\tau<5p_0$ by the
designated tag's inactivity. These are precisely (8.10) and (8.11). The incoming
role at the receiver is uncertified, so no old requirement involves two of its
tags. The copied conditions enforce distinctness and adjacency with each future.
The forbidden event excludes the only remaining bad colour. The red child clique
already lies in the parent class. This produces the full certificate, even for
different $\xi_j$.

## A single choice of screens

In §12.3 (pp. 58–59) the penalties in Corollary 7.2 sum to at most
$\Delta+t\Delta'$ if there is no drop. Each unpenalized post energy is then at
most its own pre energy plus that amount. By (4.6) and agreement of the trial
pair laws, each actual disagreement is at most
$2\sqrt{2(\Delta+t\Delta')/\omega}$. Refreshing two arguments changes a pair law
by at most $4\gamma$ in $L^1$, so the allowance $8\gamma$ covers both blocks.
Section 13.1(3) reserves half the threshold for the first error, leaving room at
the stated smoothing precision. If a drop occurs, only the decreasing block
needs to be used. No high-energy post estimate is needed on discarded blocks.

The tests of §§11.1–11.3 require at most one screen per role and one per class,
each costing at most $3\delta_*$, well inside $1/10$. Proposition 9.1 permits
even subsequent choice of demands. On normalizing the intersection, any
$\xi\le e^R\mu$ has log cost at most $R+1$ at the centre and $R+2$ at each
relevant receiver. Thus $R_X=R_{\rm post}\ge R+3$ suffices also for the $R_X-1$
in Proposition 11.2. If (ii) fails, the probability exceeds
$e^{-A}=(100t)^{-100}$, enough for Proposition 9.1. Equality also permits an
action. An empty set of roles makes all of that class active and the demands
vacuous. A single failure of (iii) gives the preceding insertion. If neither
action is available the universal bounds follow, without a union over laws,
weights or exceptional events.

## Actual blocks and branch inheritance

I checked the following invariants through the action table on p. 58.

1. **Sizes and support (pp. 55–57).** A supported point with $r_E$ roles gives
   $r_E+1$ distinct vertices with all triples blue by picking one tag per role
   and one future. Hence $r_E\le n-2$. This uses no distinctness within an
   uncertified role. Before promotion $m\ge4+2nq$, so moving $a\le n$ positions
   to the old tuple leaves at least four futures. A successful trial also proves
   the new role count is allowed, even when promotion at a saturated class would
   contradict the colouring. There are at most $nq$ roles and $n^2q$ tags. Even
   $(1+nq)(1+m_{\rm init})$ fits in $t$. Separate branches give distinct
   receiver sites and disjoint private positions as required in §6.1. The empty
   block starts at energy zero by (4.4) at the product prior, with no allowed
   pair or triple.
2. **Crossings (pp. 57–59).** A parked sender's selected future is fixed by
   §7.2. Its sending tag belongs to an uncertified role. The screen includes
   $Q_e>0$ (p. 37), so it lies inside the former pair condition. Until entry,
   its block and selected future stay fixed, including in copies. The near tag
   imposes that screen on every future. A later reversal therefore gives a
   subset of the former screen. This uses actual support, never support after
   refreshment. With an unstarted neighbour, apply 7.1(b) only to its arm and
   either decrease or go there immediately. Otherwise the designated screens
   have the combined failure guarantee of 7.1(b). The trials of 7.1(c) impose
   the new sender screen against every receiver future. Reoptimization retains
   it as a hard condition. A centre action changes no neighbour. A receiver
   action parks the pre centre and changes just the entered block. The case of
   no designated arms uses a single block without penalties.
3. **Comparisons and insertion (pp. 59–60).** For the centre use the actual
   roles plus the future role in Lemma 8.2. Replacing a selected old role by
   copies of one tag preserves every transversal condition by substitution.
   Clear only selected old certificates, at most three. The empty selection
   clears none. At a receiver take just the incoming role as a nonsingleton
   among old positions. Singleton selections change no other old type. The
   incoming role has no certificate to erase. Changing the future type is
   harmless because each hard condition involving it is the same at every
   future. The branch and mixed allowance follow the **chosen** old type. If it
   is a different tag the entering edge may disappear. If it is the entering tag
   all copies point to separate parked senders with that same screen. Insertion
   always takes this last branch, with $\alpha_{\rm pkt}$ on the new copies, and
   certifies just the incoming role. Extra weights are trial factors only.
4. **Birth and delayed arrival (§9.2, pp. 50–51, 58–60).** Promotion copies old
   types, clears all certificates and creates an uncertified role of $b=a$ tags.
   A transversal using at most one of the two distinguished values is covered by
   the retained one-future conditions. Their pair is a distinct edge in $E$ and
   the demand covers every triple using both values and any selected old tag of
   $E$. Other classes use only one future. Each tag condition holds at both
   values. Thus either orientation works. The centre trial enforces $D_b$ on
   every new arm. At each additional site save the birth data before conversion
   and the actual copied old branches. Only the entering edge of its new role
   exists yet. Old branches cannot change on that side before first passage. At
   that passage the current sender pair is supported on $D_b$ and its screen has
   mass at least $1-u>9/10$. The sender's future becomes the old $x$, its tag
   the future $y$. Symmetry and the pointwise (9.4) permit these changed
   marginals. Proposition 10.1 uses the saved $z$ and enforces both $E_b$ and
   the **current** sending screen for every $x_j,y_k$. Copy the component on the
   sender's side after cutting the edge, giving $b$ separate parked branches in
   total. This cannot require another first arrival.
5. **Conversion (p. 56).** A supported trial witnesses nonempty support after
   forgetting trial-only constraints. Removing a penalty and taking the minimum
   bounds energy by the trial's unpenalized value. Proposition 7.1(a) then costs
   at most $\epsilon_{\rm one}$ for the pre coefficients. This leaves one
   allowance per tag common to all futures. Shared allowances start at their
   maximum for the output, leaving the parked block unchanged. Newly old pairs
   take $B_o$, new mixed pairs at birth start at zero and first arrival uses the
   actual sending allowance plus the increment of 10.1.

## Attempt to break the history bounds

The most problematic branch replacement I found is a return to a parked site
with a remaining unstarted sibling. The receiver can prune the branch just
crossed by copying that sibling. It cannot inherit the incoming tag's
displacement budget while retaining the sibling's birth record. The sibling was
private in the post block, at $\alpha_0$, and the saved baseline, branch and
allowance travel together. Insertion instead removes all such siblings of the
incoming role. No site with an unstarted neighbour can promote. Before a
promotion all its immediate old neighbours were parked. Consequently every
surviving unstarted neighbour at a site comes from one birth and remains on an
uncertified role. A site can send while it has one only by first arrival. Even
after sending to its last one it stays parked at $\alpha_{\rm mid}$ until a
receiving action installs a new pre state. A joint centre therefore starts at
$\alpha_2$ on its future. The other positions subject to (7.4) start at most at
$\alpha_{\rm pre}$ and go to $\alpha_0$. The old incoming $X$ is exempt. The
ratios $V^{-20},V^{-4}$ in (13.2) give (7.4) and
$2t^2(\alpha_{\rm pre}+\eta)\le\alpha_0$ in (10.1).

More explicitly, put $k=N_{\rm loc}+3$. From (4.10) and 7.1 use $V^2/\alpha$ per
action at coefficients at least $\alpha$ for the fixed number of ordinary
changes. Against the neighbour's selected pre future, ordinary parking starts
the opposite tag with a transfer at $\alpha_1$, possibly followed by an
insertion displacement $R+2$. Its cost through later copies is bounded by
$R+2+kV^2/\alpha_1<R_{\rm pre}-10$. First-arrival parking starts that tag at the
actual marginal, dominated by twice the refreshed law, and gives
$\log 2+kV^2/\alpha_{\rm pre}<R_{\rm mid}-10$. These give exactly the direction
needed in (7.1), including its extra ten units. Until passage to an unstarted
site, its opposite tag costs at most $R+1+kV^2/\alpha_{\rm pre}$ against the
birth post future. Each return to the site with unstarted neighbours costs at
most $R_{\rm mid}$ in addition to ordinary changes. Thus the future costs at
most $R+1+k(R_{\rm mid}+V^2/\alpha_{\rm mid})$. Both are below $R_{\rm post}-10$
by (13.2)–(13.3), $N_{\rm loc}\le V$. Both supports lie on the birth screen.
These bounds follow the surviving type through each replacement. They use no
global bound on operations while parked. The same references return the future
to its own preceding baseline, and old extension laws need only one additional
comparison to a neighbour's future. This matches the $RV^{60}$ allowance on
p. 68.

For the energy count (§12.5, pp. 60–61), follow one copy of a local history. A
delayed site pays the increase from the original pre energy at promotion to
first arrival just once. Equations (9.5) and (10.2) use the same birth post
energy with coefficient one. There is no intervening local action. Include the
post overhead and conversion in $C_{\rm pr}$ and $C_{\rm ins}$, the latter with
linear term $(1+\binom a2)d$ from (8.12). Drops and unilateral decreases save at
least $\sigma_0$ after conversion. A comparison at threshold 1 saves at least
$1-1/10-\epsilon_{\rm one}>\sigma_0$. A nonempty centre comparison saves at
least $A_0/2$. These and promotions are the only possible certificate erasures.

There are at most $t$ promotions since no action deletes a role on its own
lineage. With $N_c$ nonempty centre comparisons, at most $t^2+3N_c$ certificates
have been erased. Add at most $t$ still present to bound insertions. Hence
$3N_c C_{\rm ins}\le N_cA_0/4$ and (12.3) follows with $N_d$ other decreasing
actions. By (4.22) and the small $g$ of §13.1(5), $E\ge-1$. Thus
$N_c+N_d\le(D+1)/\sigma_0$. Add at most $t(t+1)+3N_c$ insertions and $2t$ births
and first arrivals for (12.4). A pending birth already counts even without a
completed energy comparison there. The prefix upper bound in (12.3) is below
$D/100$ by (12.2), leaving room for the next trial and conversion. An allowance
on an edge can grow only through actions at its two endpoints. The maximum of
the two allowances plus a bounded increment per action fits
$(2N_{\rm loc}+10)(C_{\rm step}+1)$ even for an extra consultation. Together
these checks justify using the previous completed prefix for the next action. No
induction assumes eventual termination.

## Projection and termination

In §12.6 (pp. 61–63) give each site $C=N_{\rm loc}$ less its own paid count, and
each edge $2C+1$ less the crossings on its inherited history. Crossing is the
first move, followed by a paid action at the new root even if that action cuts
off the old sender. At most $2C$ crossings can have occurred along a surviving
edge lineage because its endpoints inherit their counts. A promotion spends one
credit on every copy of the root and creates a star of $a+1$ sites. Each copies
any original incident branch at most $a$ times. First arrival, insertion and
comparisons use one root and at most $a$ copies per original branch. Other
actions simply keep one root. Thus $b_*=t$ suffices. Only fresh edges receive
fresh budgets. Unchosen trials cause no moves.

I checked the possible loss of the induction in Lemma 12.1 when a base move
copies many attachments. Integer labels and bounded copying give finite
branching up to rooted isomorphism, hence a finite maximum duration for each
state admitting no infinite play. Smaller labels and pruning simulate in the
larger tree by making the same choices and reducing the excess afterwards. In
the attachment induction order the budget bound $d$, base height, then
attachment count. A base move still crosses a base edge or spends base credit
after erasing attachments, even when it only copied attached branches. Its
projected base height strictly falls. Each surviving attachment is a copy or
reduction of a finite-duration state. At $d=0$ this exhausts the moves. On
crossing an attachment, the endpoint on the base side was the root. Removing
just that attachment therefore leaves a finite-duration state by the smaller
count, without a rerooting assumption. Attach this state to the entered side
with budget at most $d-1$, then allow pruning or label decreases. This proves
the joining step. Induct on credit for a singleton, joining the finitely many
lower-credit singletons along their new tree. The joining step then covers every
finite initial tree.

This proves termination of the projected play. The actual choices of priors and
witnesses need not be finitely branching. Every failure to produce a split
permits at least one projected move, so finite height suffices for the existence
argument. I found no dropped exceptional set, extra independence assumption, or
loss proportional to the global duration in the assigned sections.
