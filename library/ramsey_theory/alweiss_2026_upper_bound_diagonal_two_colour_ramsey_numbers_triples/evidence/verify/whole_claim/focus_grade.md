---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/focus_grade
title: "Grades for five focused reviews of the common argument for 562 and 564"
desc: |
  PASS on 22 December 2026 within each of five focused scopes.
  The reports test implications conditional on their stated inputs.
created: 2026-12-22T04:05:47Z
updated: 2026-12-22T04:05:47Z
---

# Grades for five focused reviews of the common argument for 562 and 564

***

## Subject and independence

I graded the five reports named below on 2026-12-22 UTC as a separate GPT-6
mathematical grader. I had a fresh context, no role in constructing the proof or
writing any of these reports, and no previous assessment of this argument. I
used only the supplied frozen statement extracts, premise boundaries, applicable
provisions of `docs/verification.md`, the original print, the three historical
extracts and the five reports. I received no author working material, other
report or prior grade. The checks are mathematical. No computation or external
theorem supplies evidence here.

The extraction was frozen at 2026-12-22 03:46:01 UTC. All proof locators refer
to
[*An upper bound for diagonal two-colour Ramsey numbers of triples*, Hexagon 2612.02598v2](https://hexagonmath.org/pdf/2612.02598v2),
version of 19 December 2026, pp. 1–68. The native subjects are

- `library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`,
  lines 13–32.
- `wiki/problems/ramsey_theory/E0562/_index.md`, lines 26–61, and
  `wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md`, lines 33–38.
- `wiki/problems/ramsey_theory/E0564/_index.md`, lines 26–48, and
  `wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md`, lines 33–38.

Report paths are relative to this grade. Each report identifies its reviewer as
an independent GPT-6 reviewer, dates the examination, gives the exact frozen
subject and reading limits, and records separation from authorship and other
reviews. The first four reviewers left the historical extracts unused. The fifth
checked them for formulation. I accept each independence record on these
disclosures. I found no sign of an excluded source shaping any attack or
finding. The five assignments cover different questions. Overlap at a proof step
supplies no extra independent cycle.

I applied the focused-review contract and the relevant audit items. Each grade
covers the report's stated question for the common argument, with the internal
inputs assumed there. No grade warrants a tier for either claim.

## `focus_a.md` — PASS

**Counting, attachment, fitting and optimization, §§2–4, pp. 10–26.** The
reviewer derives the local estimates from the elementary premises and checks
later uses conditionally. The strongest test concerns the gain in (2.11). I
checked what happens when two marked edges use the same row variables. For $q=2$
the row measure at fixed $A$ is invariant under permuting the relevant copies.
The column Gram matrices therefore agree. With $n=\binom{h+r}{h}$, the gain in
each marked trace bound is $n^{-3/2}$. For $q=3$ permutation gives equality
after exterior integration and a gain $n^{-1}$ on each of three edges. In either
case (2.6) gives $n^{-1}$ overall without independence of the edge estimates.
The two size cutoffs on p. 13 keep the pair cap out of the requirement on $B$.

I also tested concentration of the leaf mask and dependence of the fixed tuple.
In (2.15)–(2.16) the leaf mask remains scalar or unary and there is no leaf-leaf
edge, so the middle error retains its mean. In (3.1) the second star uses
independent old leaves before transferring the exception to the conditional old
law. The bound $e^{D_0}$ survives that conditioning because the intersection is
empty or a singleton of the prescribed marginal. The clipping argument uses
(3.2) only on the target support. The review checks existence, the sign of the
touching bound in (4.9), and the small-mass cases of (4.15). On pp. 25–26 the
two errors proportional to $a_X$ and $e^{-R_X}$ survive the change of law
separately. This addresses the failure that would occur with just one ordinary
additive error.

## `focus_b.md` — PASS

**Experiments and transfer, §§5–7, pp. 26–41.** The graph, fit and optimizer
inputs of §§2–4 are explicit assumptions. The review checks the distinct
conditional means in (5.4), the trim rejection rule and the stopping argument. I
checked that the count bound is available before termination. At an ordinary
decision the posterior has mass one against a probability base, so its uniform
log cap cannot be negative. Equations (5.4)–(5.5) then bound the accumulated
predictive mass, while a violation forces a positive lower bound on its next
increment. Continuing trims strictly reduce finite support.

The attempt to put the separating law on arbitrarily rare neighbour pairs tests
both (6.6) and (7.10)–(7.11). In (6.9) the other crossing factors have shifted
tests and the two truncated part densities each meet a crossing pair in one
coordinate. This puts the large caps in sharp precision and leaves the mixed
increment independent of $L$. The projected likelihoods use the original
conditional laws even on paths with discarded full points. At the neighbour the
new separating factor is bounded by $4e^\Lambda$ for the first fit and by
$8e^\Lambda$ for the second, using $Q_X/\nu_X\le2$. This avoids any uniform
bound on the separating density ratio. The report preserves the distinction
between exact agreement of the trials and the distance estimate or individual
drop after reoptimization. It also checks why the conditioned calculation in
§7.6 can use its own loss tolerance.

## `focus_c.md` — PASS

**Copying, insertion, promotion and first arrival, §§8–10, pp. 41–51.** The
assumed counting, variation, price and transfer inputs are identified, as are
the later history and scale requirements. I tested the case in which the
successful copies are strongly dependent. On p. 49 deletion onto one batch and
the two future arguments removes the outside factors that can couple its
members. Within the batch all members have the same type, so only the arms
remain. The failure integral is $(q_r-p_r)^\ell$. The earlier system keeps
interactions between different types of the same role. The final system keeps
one type per role. The report distinguishes the two and explains how the tests
on at most three changed anchors cover the selected copies simultaneously.

The comparison in (8.7) duplicates with all earlier masks imposed and averages
the replicated scores. The one-role average pays $A_0$ once in (8.5). In
(8.10)–(8.12) the $e^{-d-a^2\Lambda-10}$ leaf exception costs at most
$e^{-d-10}$ after weighting. The tuple costs $d$ just once across all futures.
For reversal the pointwise lower bound in (9.4) applies on the actual sending
support. Restricting the raw sender kernel to the screen and cap retains at
least $4/5$ of its mass. The extra cross factor has its own rectangle and price
tests. The two Jensen denominators omit that factor, and the resulting loss does
not multiply the birth energy. These checks cover changes of both marginals at
first arrival.

## `focus_d.md` — PASS

**Split tests and termination, §§11–12, pp. 52–63.** The review assumes the
earlier analytic estimates and availability of the stated precision. It examines
the choice of screens, actual branch changes, local counts and the termination
proof. I tested whether a small disagreement could exhaust a weighted sparse
witness. In (11.4) the common term costs at most twice the centre response. For
each remainder the shifted test gives $\tau_0 s\le2e^{\Lambda-H'}$ on the bad
set. With the report's choice of $H'$ the union costs at most $e^{-d-5}$ after
weighting. In the extension direction the cuts and one-leaf mean are checked at
the original bases before the choice of leaf laws. This preserves the
independent exception and the fixed extension laws.

I checked a crossing that immediately erases its entering edge. The receiving
action spends credit first on that site's history, even when the subsequent copy
keeps a different tag and branch. Nonempty centre comparisons erase at most
three certificates and their decrease pays for the extra insertions in (12.3).
In the attachment induction of Lemma 12.1 a move copying only attachments still
reduces base height. A crossing starts at the attaching endpoint, so removing
that attachment uses the smaller count with the same root. Rejoining uses
smaller edge budget. The finite branching argument concerns the projected
labelled trees alone.

## `focus_e.md` — PASS

**Scales, histories, refinement and both applications, §§13 and 1, pp. 63–68 and
1–7.** The reviewer assumes the local results of §§2–12 and tests their
simultaneous use. The actual $D=t^{C_D}(1+d)$ in (8.5) is essential. Paying
$w\log(1+d)$ by $d+w\log(1+w)$ keeps the linear coefficient in (11.2) bounded in
terms of $n$ alone. The worst $D_{\max}$ can still set the common caps. I
checked both parking cases on p. 67. A first arrival starts the opposite tag at
the sending marginal, within a factor two of the saved reference, and cannot
insert. Ordinary parking permits the separate $R+2$ insertion cost. Copying a
different tag replaces its reference too. These distinctions support the
$R$-independent $R_{\rm mid}$ and the final $RV^{60}$ bound.

For (1.6) the extension uses no old-old weight. Only the nonexceptional term
pays the extension loss. The two upper bounds are $e^{-d_i}/2$ and at most
$e^{-d_*}/2$. At size two the resulting probability bound contradicts the
largest-atom estimate. Rounding up preserves the asymptotic bound.

- **562.** The $r$ factors in Erdős–Hajnal–Rado (1965), §16, pp. 139–140, (1),
  give $r-1$ exponentiations. The theorem would force the double log divided by
  $n$ to tend to zero at $r=3$, enough to contradict the universal lower
  assertion. No separate higher case is covered.
- **564.** The conjecture after (16.4) and Conlon–Fox–Sudakov,
  arXiv:1501.02474v3, p. 7, Conjecture 2.6, use a linear top exponent. The
  double log of $2^{2^{cn}}$ eventually exceeds the proposed upper bound for
  each fixed $c>0$. This rules out both readings conditionally. The separate
  $n^c$ consequence on p. 1 follows for every fixed $c>0$ with its own
  threshold.

## Compatibility and limits

I found no mismatch at the interfaces examined. In particular (4.14) can be
imposed at the post precision before choosing the drops in 7.2. The stronger
transfer tolerances apply to unpenalized minima. Equations (13.2)–(13.3) give
exceptional products $V^{-4},V^{-4},V^{-12}$ for post, middle and ordinary pre
use respectively. The old $X$ of the receiver is excluded from (7.4) and the
centre supplies its new reference. The first-future comparison pays the extra
$8\gamma$ before (11.4). The same family (8.8) works in both directions because
the displacement is charged at the old coefficient before increasing the
insertion coefficients.

The local history estimates and the scale choices use simultaneous induction
through completed actions with room for one further action. They do not require
a bound on total play length. I found no additional premise needed for these
checks. The five favorable findings remain conditional within their respective
scopes. Combining them does not constitute whole-statement verification or
acceptance of either claim.
