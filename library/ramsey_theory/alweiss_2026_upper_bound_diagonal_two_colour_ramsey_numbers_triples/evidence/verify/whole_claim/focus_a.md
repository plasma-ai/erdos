---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/focus_a
title: "Focused review of the counting and fitting arguments in §§2–4"
desc: |
  Conditional check of §§2–4 on counting, attachment, fitting
  and the minimization problem.
created: 2026-12-22T04:05:47Z
updated: 2026-12-22T04:05:47Z
---

# Focused review of the counting and fitting arguments in §§2–4

***

## Subject and independence

A fresh, isolated GPT-6 reviewer examined the material on 2026-12-22 UTC. The
question was whether the estimates in §§2–4 hold with the stated dependencies
and suffice at their points of use in the common argument for Problems 562
and 564. I had no role in constructing the argument, no previous review context,
and no exposure to other assessments or author working material.

I used the extraction frozen at 2026-12-22T03:46:01Z. I read the supplied
statement extracts, premises and relevant instructions in
`docs/verification.md`. The statement locators are

- `wiki/problems/ramsey_theory/E0562/_index.md`, lines 26–61, and
  `wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md`, lines 33–38.
- `wiki/problems/ramsey_theory/E0564/_index.md`, lines 26–48, and
  `wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md`, lines 33–38.
- `library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`,
  lines 13–32.

The proof examined is *An upper bound for diagonal two-colour Ramsey numbers of
triples*, [Hexagon 2612.02598v2](https://hexagonmath.org/pdf/2612.02598v2),
version of 19 December 2026, in the supplied 68-page print. All page and
equation numbers below refer to that version. I checked the proofs on pp. 10–26
through the end of §4, including unnumbered assertions. I read pp. 1–2 and
§§1.6–1.7 for the target and conventions and inspected the uses on pp. 26, 28–61
and 63–68. I used no other source, search, verification report, historical print
extract or computational test. The historical extracts were permitted but
irrelevant to the local implications. The frozen inputs were unchanged.

## Scope and result

I found no counterexample or missing essential deduction within §§2–4. In
particular I checked that large pair caps and exceptional changes of law need
not enter the middle exponent in the applications. This is a local finding. I
did not verify the whole Splitting Lemma 1.2, Theorem 1.1, either application to
the two questions, or the remaining sections as complete proofs.

The premises here are the supplied elementary finite probability, convexity,
entropy and linear algebra facts, with the conventions on pp. 6–7. I use
independent base coordinates even for repeated types, natural logarithms, full
$L^1$ distance, and agreement up to a multiplier and an additive measure of
bounded mass in each direction. In particular I do not assume that the kernels
are bounded away from zero, that the laws of future positions agree, or that an
optimizer has full support. No external Ramsey bound, native claim, experiment
or later result is needed to establish §§2–4. The interface checks below take
the surrounding constructions and their stated hypotheses conditionally.

## Counting and attachment

**Deletion and pair stars, pp. 10–12, (2.1)–(2.5).** In a simple product the
three host pairs of a deleted triple are used exactly once, inside (2.2).
Conditional on the exterior, each crossing pair is a singleton weight. I tested
the case where all such weights have very large suprema. For the middle error
their products occur at their singleton means. Expanding the three integrals
gives the original pair graph with precisely the three hosts absent, on
independent variables. The other triples cost at most $e^{p^3D}$. Graph deletion
gives $U_p=e^{\delta p^2}(1+p^2e^{p^2L-H})$, so the middle cost is at most
$e^{p^3D-B}U_p$. The sharp cost can pay $e^{p^3D+p^2L}$. The displayed choices
on p. 11 absorb at most $2p^3$ costs and accumulated multipliers. A test on
arbitrary roots survives only when each deleted scope has a position outside
those roots. Additional masks must meet the deleted scopes properly.

For Lemma 2.2, deletion on at most $2s$ leaves gives the multiplier in (2.5)
since $e^{2s\delta}\le e^{b/50}$. Testing $Z_I>1+b$ costs $2e^{-H_0}/b$. For
children within $a\ge b$ of one, form the disjoint half-weighted union of the
two good sets without dividing by their masses. With vectors $\prod T_i-1$, each
Gram entry is at most $3a$ except for the upper tails, and at most $4e^{2sL}$ in
absolute value everywhere. Bad cross pairs with $Z_{A+C}<1-10a$ contribute below
$-8a$. The odd tensor moment is nonnegative, so their original mass is at most

$$
4(3/8)^p+(8e^{-H_0}/b)(4e^{2sL}/(8b))^p.
$$

This uses the self-pairs of lists as well as cross pairs. Independent repeated
copies are covered by (2.5). The odd $p$ and $H_0$ on pp. 11–12 pay for every
node, and $10^{\lceil\log_2 s\rceil}\le(10s)^5$. Thus the lower bound is
conditional on the individual degree tests as stated.

For the signed version, insert leaves after the marked one. The two nonnegative
preceding products with $1\pm f$ have cap $2e^{(s-1)L}\le e^{sL}$. Subtracting
the unsigned increment from each upper inequality bounds both signs by a
polynomial in $s$ times $b$ on good prefixes. Union over prefixes requires only
a larger sharp exponent. The rooted graph estimate follows by successively
integrating one star with two-sided unit degrees. On each exceptional set the
remaining products cost at most $e^{s^2L}$, so increasing the exception exponent
by $O(s^2L+\log(s/\varepsilon))$ before Markov suffices. The exceptional root
law is the independent one.

**Matrix step and triple stars, pp. 12–15, (2.6)–(2.11).** My strongest
attempted refutation was to lose the binomial gain in (2.11) when different
marked kernels share coordinates. The following checks are needed even if every
unmarked product has small mean.

- In (2.6) the singular expansion of the first operator leaves two lists of
  vector norms. Their cube sums are bounded by the corresponding traces by
  convexity of $x^{3/2}$ on each unit vector in an orthonormal family. Hölder
  gives the stated inequality on unnormalized spaces. In (2.7) orthogonality of
  sign characters removes mixed terms in the expected Gram matrix. Apply the
  same diagonal inequality in an eigenbasis of its expectation and Jensen, then
  to the block matrix of the vertically stacked coefficients in diagonal-block
  eigenbases. If $n$ column Gram matrices coincide, their sum dominates $nG$ and
  the diagonal estimate in a $G$-eigenbasis gives the stronger $n^{3/2}$ factor.
- For (2.8), $\int WD_0=\sum\sigma_i^3$ and Cauchy–Schwarz with weight $W\ge0$
  introduces exactly one $m(W)$. The pointwise square of $D_0$ factors through
  the two tensor-square row maps. The Gram matrices of these maps are those
  obtained by doubling independent columns and rows, respectively. Applying
  (2.6), cubing and cancelling $T(W)$ yields (2.8), with the zero case
  immediate. Doubling keeps the undoubled side measure once and makes fresh
  copies of every incident factor and its necessary hosts. No scope is used
  twice.
- With $a=\theta/(20M^{5/4})$, the trivial integrated trace bound $e^{7j(D+L)}$
  suffices above the large cutoff on p. 13. Below it, sizes $j\ge(2D/a)^4$ can
  pay $jD$ directly in the mean estimate. Only smaller sizes need triple
  deletion. Descending from $2j$ in the trace bound, Hölder gives coefficients
  $3/5,1/5,1/5$ on the three log bounds. The linear coefficient is $3\delta j$,
  and $(3+40\cdot 2^{5/4})/5<20$. This separates the threshold on $B$ from $L$.
- For $q=2$ the factors internal to $A$ and the incident pairs from the common
  copies to $A$ belong to the conditioning and row measures. Selecting $1$ in
  place of $vG$ removes every use of that copy's pairs to the second block
  within that edge calculation. The other marked edge has the same property.
  Thus each sign choice separately satisfies (2.9). Permuting the $h+r$ relevant
  indices is a measure-preserving row permutation at fixed $A$. All order-$h$
  coefficients therefore have identical column Gram matrices, giving $n^{-3/2}$
  per marked edge for $n=\binom{h+r}{h}$. For $q=3$ the common copies are
  exterior variables and permutations preserve the integrated trace, giving
  $n^{-1}$ per edge. The sign coefficient indexed by the common set is exactly
  the product of the signed halves there and the positive halves on the private
  indices. Applying (2.6) before exterior Hölder gives $n^{-1}$ overall in
  either case. Independence between the different edge estimates is unnecessary.
- In the bad event of p. 15, expansion yields $|Z|>(10^6-7)\alpha$ and
  $m_\ell\ge1-\alpha$. With the stated $h,r$, the costs for the leaf triples,
  trace bound and private terms are at most $e^h,e^h,e^{7h}$, respectively.
  Since $n\ge\alpha^{-h}$ and $h$ is even, the event has mass at most
  $(8e^9/(10^6-7))^h\le b$. Proper-substar failures transfer by deletion against
  their own roots. Integrating the union bound, including the interval below
  $10^6 b$, gives (2.10). A missing cross term permits the two-edge step. Each
  proper substar after the three-edge step has such a missing term. Within two
  steps the leaf count falls to at most $4/5$ of its previous value, including
  the special two-leaf split. The singleton and present two-leaf bases use (2.3)
  and the positive-part deletion bound. Consequently the displayed
  $(10s)^{190}b$ error pays for all $s$ eliminations with
  $b=\varepsilon(10s)^{-200}$. All enlarged systems have size polynomial in
  $s,D,1/b$. This checks both signs in Theorem 2.1 and the omission rule for
  triples.

**Attachment, pp. 15–16, (2.12)–(2.16).** The danger is a forbidden event or an
arbitrary leaf mask making the middle error depend on $R$. After dropping $c$,
retain $h$ in (2.15). In (2.16) drop $h$ as well, retaining the two pairs of
(2.13). The forbidden indicator meets every deleted triple properly and each
deleted pair in at most one position. There are no leaf-leaf factors. Hence the
leaf mask is scalar or unary at each deletion, and can remain inside the means
in the middle error. The residual graph against that mask is bounded by twice
its expectation plus a sharp error. This yields the $b\,\mathbb E M$ terms with
$B$ depending on $t,D$ alone. Only $H$ must pay for $L,R$ and the exponent $H_0$
in the pair-star step. Normalizing by $\int Gh\in[1-b,1+b]$ yields singleton
means at least $1-2b$ and (2.5) at $10b$. After undoing normalization the
unrestricted integral exceeds $.99$ except on the stated small set. On
$p_i\le5p_0$ each integral of a violation exceeds $10p_0+2b$ on mass at most
$e^{-H_0}/b$ by (2.16). Summing over at most $t^3$ tests loses less than $.01$
in the integral. The exception in (2.14) is under the independent leaf laws,
before any reweighting.

## Fit on overlapping scopes

**Lemma 3.1, pp. 16–19, (3.1)–(3.2).** I tried concentrating the old probability
$P$ on dependent tuples with good pair marginals, then conditioning on a rare
event on a root. An argument that simply replaces that tuple by independent old
positions would fail here.

For the upper estimate in (3.1), work against an arbitrary root mask. Keep the
allowed pair of $T$ if it lies outside the root and delete the other nonroot
pairs. The fixed density $P/\nu_O$ costs only $e^{D_0}$ in the sharp error
because every deleted pair meets the old positions at most once. When $T=O$ the
remaining conditional integral uses $P$ given the intersection. For an old
singleton or a mixed pair whose old endpoint $j$ is outside $S$ and with an old
$i$ in $S$, reduce the old marginal to $K_{ij}$ and delete this last edge. The
retained terms touch it only at $j$. These cases give the stated $P_{ST}f$. For
$S=T$ the identity convention also works at a zero kernel entry because $D_S$
omits the internal kernel.

For the lower estimate condition on any $E$ of root mass at least $e^{-2U-10}$.
Integrate outside free positions first with the rooted graph bound, paying
$e^{2U+10+D_0+s^2L-W}$ on its exceptional set. This already treats the fixed
root and empty old set. Otherwise $B=S\cap O$ has at most one point and
$\sigma_S=\nu_S$. Under the conditioning, the remaining old law given $B$ is
unchanged, and the free root coordinates have law $\omega_B$ independently of
it. For each other old $j$, the star centred at $j$ with leaves $S$ gives
$\mathbb E_B p_j(d_j)\ge1-2h^2$. To bound the excess above one, keep $K_{Bj}$
and delete the one or two edges of $H_j$ against $1_E$ and $1_{\{d_j>1\}}$.
These masks each touch every deleted edge at only one end. Hence
$\mathbb E_B p_j((d_j-1)_+)\le2h^2$ and the mean probability of $d_j<1-h$ is at
most $4h$. Small sections of $E$ cost $e^{2U+10-W/4}$. On other sections
deletion gives the pair test for $H_j$ at centre $\omega_B$, costing $e^{W/4}$
only in sharp errors. The second star estimate transfers from independent old
leaves to $P(\cdot\mid B)$ at cost $e^{D_0-W}$ because the marginal on $B$ is
the original base. The combined loss, including $4sh$ and $(10s)^5 h$, is below
$\theta/20$ at the displayed choices. The upper estimate applied to $(1\pm f)/2$
now gives the signed estimate. In particular $D_0,U,L$ do not dictate the
multiplier.

The overlap identity follows by projecting the discrepancies on intersections.
An edge contribution cancels unless both ends are retained, and the old term
supplies the old intersection. Equality in (3.2) is needed only in $\mu_S$. The
projections contract $L^1$ by consistency of the common marginals. At each step
the clipped fields are fixed functions when applying (3.1), so it need not hold
on one set for all possible functions. The conversion to $\mu_S$ loses at most
$e^L$. The field bounds $2rb,rb_n$ give a Taylor remainder plus projection error
at most $(20r^2+r)bb_n\le b_{n+1}$. The excess recursion on p. 19 then follows
from contraction and the global bound $1+e^{1+s^2L}$. The chosen $U$ dominates
$N\log r+s^2L+L+R'$ and the remaining logarithmic factors. Thus the geometric
clipping threshold and the accumulated exceptional error sum to at most
$e^{-R'}/10$. Normalizing costs at most the mass discrepancy on each marginal
and twice that in the constant field. This verifies the norm budget even when
$O$ is empty or a singleton.

**Comparison, p. 19, (3.3)–(3.4).** Marginal domination forces $Q\ll A$ and the
thinned law has $B_S\le Q_S$ for every scope. It therefore avoids all forbidden
entries of the comparison field. For $m>0$, replacing $B$ by $Q$ in the log
density costs only the negative tails of the base and pair logs, each at most
$\int_0^\infty\min(d,2e^{-z})\,dz=d\log(2e/d)$. For the subtracted field it
costs only positive tails, at most $d(T+1+\log(1/d))$ per scope. The field
correction costs $d\varepsilon$ and $-m\log m\le d$. This gives (3.3), including
the limit at $d=0$. Exact target marginals give $d\le(s+1)^2e^{-R}$, so one may
take $m>0$ and pay these errors using $R$ polynomial in
$s,1/\varepsilon,\log(2+T)$. With $\Pi=\sigma$ the remaining pair logs integrate
to the stated mutual informations. This verifies (3.4) for the stated normalized
fields.

## Optimizer and changes of law

**Existence and variation, pp. 20–22, (4.1)–(4.13).** In the variational formula
for (4.3), the positive powers of $p,q$ make their optimizers the marginal
densities of the trial probability. Subtracting the joint divergence leaves
exactly the mutual information and singleton coefficients of (4.2). Zero
integrals impose no constraint. The capped domains are closed by (4.3) and
bounded. The zero field gives score zero, while $D_0+\eta\log Z$ bounds every
score from above. On the fixed prior support $D_0$ is bounded, so
near-maximizers have normalizers bounded away from zero and cannot send a
positive limiting marginal entry to $-\infty$. Vanishing marginal entries
contribute at most zero in the upper limit. Finite truncations give the reverse
semicontinuity. The negative price terms are lower semicontinuous at
simultaneous zeros by the finite upper caps. A feasible point with unit
templates has finite value. Thus a minimum exists with positive templates on the
corresponding marginal supports. The penalty is continuous, bounded by
$2t^2\omega$, and its coordinate derivative is $1-4T^2/(q+T)^2$ before
weighting, with right derivative one at the double zero. Cauchy–Schwarz gives
the lower bound on p. 21.

Replacing the future conditional law by the product of its conditionals
preserves all hard scopes, marginal terms and penalties. The decrease of $D_0$
is the divergence from that product, proving (4.7) without exchangeability. For
a field entry the derivative is $Q_S-(1-\eta)W_S$ and has the correct
nonnegative sign at the upper boundary. A forbidden entry has $W_S=0$. For (4.9)
fixing maximizing fields gives an upper bound touching the minimized objective
because the sign of $G_0$ in (4.5) is negative. On the positive face the first
derivative is constant. Its mean after dropping the same constants is $E+Q(U')$,
giving the sign $+(1-\beta)\eta\tau$ on the left and $\lambda=Q(U')-U'$ on the
right. The derivative bounds give $|\lambda|\le u_0$. Hölder and $\Pi_*(1)\le1$
bound $\tau$, and projecting before Hölder with (4.8) yields (4.10).

Conditioning on $\Phi$ stays on that face or its boundary. The linear terms
cancel, and the entropy remainders are $L_Q-\sum_v(\beta-\alpha_v)D_v^\Phi$. The
penalty remainder is bounded by $2t^2\omega+6t^2\omega\le u_0$. Forbidding the
failed masks in the field gains $(1-\eta)L_W$ with $W(\Phi)>0$. Minimality gives
(4.11). The singleton divergence bounds and (4.8) then give (4.12)–(4.13), with
power deficits $(\alpha_v+(1-\beta)\eta)/\kappa\le(\alpha_v+\eta)/\beta$.

**Refreshment, fit and prices, pp. 22–24, (4.14)–(4.23).** Independent
refreshment gives both unit degrees, full prior support and the two stated
domination factors. In the unrefreshed summand of the pair density, divide
(4.10) by the two refreshed singleton ratios. The inequality on p. 22 costs at
most $(1-\gamma)^{-1}\gamma^{-\alpha_v/\beta}$ per end. The other summands are
controlled by their corresponding product terms. The cap $\Lambda$ follows.
Separate concavity passes the rectangle powers through the independent refresh
decisions. Above thresholds $e^{-4H-R_v}$ the total logarithmic loss is bounded
by

$$
(u_0+2\eta)/\kappa+\sum_{v\in e}(\alpha_v+\eta)(4H+R_v)/\beta,
$$

within $\log(1+\rho)$ by (4.14). Below threshold at $X$ use its marginal. If
only the ordinary side is small its power costs at most $e^{-3H}$ and the
exceptional side remains proportional to its own mass. Layering proves (4.15).

For Lemma 4.1 use Lemma 3.1 at empty fixed set. Refreshing two coordinates
changes their marginal in $L^1$ by at most $4\gamma$, hence
$d\le5t^2\gamma\le\eta^2$. In (3.3) the fields have $T=0$ and
$m\log Z\le(1-\eta)\log Z$. Conversely shifting each log factor of $A/\Pi$ down
to be nonpositive costs at most $\eta C$ in the objective because $A$ is
normalized. The shift $C$ on p. 23 covers the singleton logs by (4.10), the pair
caps and the correction. The stated $\log(1/\eta)$ and $\gamma=\eta^3$ pay for
$C$ and give $2d+\sqrt{2D(B/m\Vert W)}\le e^{-P}/2$. Multiplying back by
$e^{\pm\varepsilon/100}$ yields both measure comparisons, while the two
objective bounds give (4.16). Large $1/\alpha_v$ enters the precision here
through its logarithm.

Rebasing in (4.18) subtracts the same marginal log ratios on the two sides of
(4.2). The cap restoration reduces the price. Integrating $e^{-z_e}$ against the
refreshed pair law leaves $1$, $M^\dagger$ or $(M^\dagger)^{c_e/\beta}$ against
the product base. The norm bound and concavity give (4.20), including zero
templates. In $E-R$ the coefficient of $D(Q_v\Vert\pi_v)$ is $\alpha_v-b_v\ge0$
and the remaining divergence costs at most $2\beta\gamma$ per vertex. This
yields (4.21). Old pairs retain $g\log K_e$, whose negative parts cost at most
$2t^2g$, with the other $O(t^2\gamma)$ losses absorbed in $\epsilon_0$. This
gives (4.22). The summed positive scores have expectation at most
$D+1+2t^2\beta$. The arm estimate for $K^0_e$ adds two singleton logs of mean
positive part at most one each. Markov gives (4.23) with the displayed $C_1$
independent of the price caps and of $g$.

**Triple test and cap, pp. 25–26, Lemma 4.3.** I tried taking $R_X$ arbitrarily
larger than the ordinary exponents. A plain additive error under the original
law would be amplified by $e^{R_X}$. The proof uses one common upper comparison
of $W$ against $\Gamma$. The $X$-rows with error above $e^{-40P_0}\nu_X(x)$ have
mass at most $e^{-60P_0}$. For a screened indicator of mass $a_X$, deletion at
an edge containing $X$ uses (4.15), retaining the unary restriction. For an edge
away from $X$ the restriction stays outside the integral. The $e^{t^2\Lambda}$
caps and multipliers fit within the gap from $40P_0$ to $35P_0$. Thus the two
sharp terms for $W(\Phi)$ retain $a_X$ and $e^{-R_X}$ respectively.

The key loss in (4.12) is controlled by flooring $a_v$ at $e^{-30P_0-R_v}$
before changing each exponent to $\kappa$. The logarithmic cost per end is at
most $(\alpha_v+\eta)(30P_0+R_v)$, covered by (4.14) at $100P_0$. Splitting at
$u=e^{-5B}a'$ bounds $u^{1-\kappa}(a')^\kappa$ by $e^{5B\kappa}(u+e^{-5B}a')$.
Here $\kappa\le 2\beta$ by (4.14), so (4.24) gives room for all multiplier
losses. The excess $a'-a$ is bounded by $3e^{-30P_0}a_X+e^{-30P_0-R_X}$. This
recovers the **full** sharp exponents after the fractional powers. Inserting the
changed density into the unary mask and scaling by $e^{R_X}$ costs at most
$2e^{-H}$ after integration. No small exceptional set needs to be transferred by
multiplying its mass by $e^{R_X}$.

For truncation, (4.20) and $Q_v\le2\nu_v$ give the exceptional mass on p. 25. On
the good set the logarithm of $\exp(\sum a_e)\Pi_*^\beta/\Gamma^\beta$ is at
most $\beta t^2J+\beta tJ/2+\beta t\log 2<2$. Equation (4.9) and weighted
arithmetic-geometric mean then give the bound on p. 26. Projecting with the
ordinary comparison and deleting nonroot pairs costs at most $2e^{D+3-35P_0}$
additively before restoring the discarded mass. Consequently the excess over
$e^{4D+40}\Gamma_f$ is at most $\delta$, proving the cap independent of all
price caps. The $X$ projection of the truncated measure differs from $\nu_X$ in
$L^1$ by at most $\delta+2\gamma$. Markov and a union over at most $t^2$
incident triples give the claimed additional mean screen by tightening the input
tolerance. This is a separate step from the upper test.

## Interfaces and limits

I checked the following uses conditionally on the stated surrounding inputs. I
did not certify the production of the transcripts, trials or histories.

- **Lemma 5.3 and Lemma 6.1, pp. 29–33, and Proposition 7.1, §§7.4–7.5, pp.
  38–40.** The posterior cap $B'$ passes by projection to both the old law and
  all pair kernels. The field on p. 29 is finite on the posterior by the
  likelihood domination. Its exponential integral is at most one even if the
  denominator law omits support. The log base ratios have upper tails $e^{-u}$
  under the posterior marginal. Combining masks by scope leaves the constant at
  most $\log(1/(\zeta p_\omega))$ and the factor caps. Thus (3.4) needs only the
  logarithm of this threshold in the sharp exponent. The empty old experiment is
  separate. The two later applications respectively fix no positions and the
  whole old tuple. On a neighbour's separating pair the factor $C$ on pp. 39–40
  absorbs the possibly unbounded ratio $h$ using the stored comparison to the
  refreshed pair, and $Q_X/\nu_X\le2$. This supplies the claimed field cap.
- **Proposition 7.1 and Corollary 7.2, pp. 36–41.** Conditional independence
  gives the exact average in (7.5) before selecting a future. The signed
  estimate after Lemma 2.2 is integrated under $Q_O$ only after (4.9) and Lemma
  4.1(b) pay for the independent exception and the other caps. The rooted
  estimate and (4.23) supply the additional screens by Markov. Layering the
  restricted change at $Y_i$ in §7.3 uses the smoothed powers and (4.14), with
  no comparison of the neighbour's old $X$ required. The penalty lower bound
  suffices for the triangle inequality on the two new pair marginals.
- **Lemmas 8.1–8.2 and Proposition 8.3, pp. 41–47.** Upper deletion gives
  projection domination, and the mass estimates of Theorem 2.1 give the other
  direction in $L^1$. Allowed triples use the truncated law, so possible
  failures of hard conditions are charged at the projection stage. Equations
  (4.16), (4.20), (4.21) give the terms in (8.6) and the tail bounds. The
  one-sided price adjustment on p. 43 only reduces the exactly rebased template.
  In Lemma 2.3 at insertion the tuple consists of the other old positions and
  copies of $Y$. Each leaf uses the screened $X$ law. The conditional lower
  bound is screened at the original law before choosing the leaf laws. The
  future marks are precisely (8.11). The exponent $d+a^2\Lambda+10$ pays for the
  cap of $W'$ without changing $B$.
- **Propositions 9.1 and 10.1, pp. 48–51.** The replicated nonunit factors each
  use at most one changed coordinate. The mean screen is needed for Theorem 2.1
  in §9.1. The final smaller deletion error requires only $\log(5N_1)$ in the
  exponents. The additional cross factor in §10 is handled separately by the
  sender's raw rectangle estimate (4.13), (4.23) and the price test, so it does
  not use a two-coordinate version of Lemma 4.3.
- **Lemma 11.1 and Proposition 11.2, pp. 52–55.** The extension uses the
  certified role as the tuple and the future as the leaf. Inactivity bounds
  (2.13) on every leaf pair. Restrictions on positive contributions allow
  removal of the triple weights at cost $e^{2n^3Z}$. Here the exception is under
  the independent leaf law at exponent $H_*$. In the shared-pair comparison the
  shifted pair test costs $2e^{\Lambda-H'}$ after scaling $L_x$. Taking $H'$
  above $d+a^2\Lambda+10+t+\Lambda+\log(2/\tau_0)$ pays the displayed
  exceptional threshold. No uniform exceptional set over all lists of laws is
  required.
- **§§12.1–12.5 and 13, pp. 55–61, 63–68.** The local hard conditions meet at
  most one future. The use of $E\ge-1$ in (12.4) follows from (4.22) for the
  stated low-energy prefixes with sufficiently small $g$. Section 13 fixes
  $D_F$, triple tolerance and $B$ before $\beta$ and the pair caps. The post
  penalty is chosen for those multiplier demands. Later tighter transfer demands
  concern unpenalized minima. The ordinary exponent inputs in (4.17) depend
  logarithmically on the large displacements and reciprocal coefficients. With
  (13.2)–(13.3) the three exceptional products are $V^{-4},V^{-4},V^{-12}$ and
  $\eta\le\alpha_2/V^2$. These leave room in (4.14) and for the smoothing
  constraint. The per-position bound used in §13.3 follows directly from (4.10).
  This checks compatibility of the local estimates with the proposed scales,
  conditional on the history bounds there.

The review is analytical. It uses no finite sample as evidence for a uniform
statement. The only iterations within scope have explicit finite bounds or
decrease the number of leaves. All conclusions above concern the frozen v2
argument in the stated range.
