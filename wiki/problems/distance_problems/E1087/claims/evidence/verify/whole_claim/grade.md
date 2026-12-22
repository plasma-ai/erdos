---
name: problems/distance_problems/E1087/claims/evidence/verify/whole_claim/grade
title: "Problem 1087 — grade of the written-proof review"
desc: |
  Grade for Problem 1087. The written proof covers Lemma 2.1, its grid
  estimate and Theorems 2 and 1. The review excludes the Lean development and
  the sharper logarithmic question.
created: 2026-12-22T04:01:42Z
updated: 2026-12-22T04:01:42Z
---

# Problem 1087 — grade of the written-proof review

***

**PASS.** I accept the **refutation-failed** verdict in
[the independent report](report.md) for each of the following parts of the
frozen argument.

| Subject | Grade | Scope |
| --- | --- | --- |
| Lemma 2.1 | PASS | Both inequalities for every $n\ge4$ and the grid lower bound $M(n)\gg n^2\log n$ for all sufficiently large $n$ |
| Theorem 2 | PASS | $M(n)\ll_\epsilon n^{2+\epsilon}$ for every fixed $\epsilon>0$, uniformly over planar configurations |
| Theorem 1 and the exponent question | PASS | Strict eventual $f(n)<n^{3+\epsilon}$ for each $\epsilon>0$ and $\log f(n)/\log n\to3$ |

## Subject and independence

I graded the adjacent report on 2026-12-22 UTC. I am the independent
mathematical grader (GPT-6), distinct from the proof authors and from the
independent reviewer (GPT-6). My assignment began in a fresh context with no
role in constructing the argument or the review. I read only the supplied
frozen subject, grading rules, final report, complete proof extract, both DLMF
formulas and all supplied pages of the five PDF sources. I received no prior
assessment, private argument or guidance on the mathematical outcome. The
reviewer records a separate isolated refutation assignment, the same frozen
mathematical inputs, no input changes and no excluded exposure. The supplied
subject contains the statement and mathematical source material without
standing or advocacy. I found no evidence of contamination. I rely on the
reviewer's disclosure for their context and the supplied identification of the
extracts for provenance.

The subject frozen at 03:47:28 UTC on 2026-12-22 comprises the Statement and
Claim in `wiki/problems/distance_problems/E1087/_index.md` and
`wiki/problems/distance_problems/E1087/claims/2026_12_12_howe_et_al.md`, and
the statements of `theorem_1.md`, `lemma_2_1.md` and `theorem_2.md` under
`library/distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/`.
The proof is Howe, Huffman, Kohlmeyer and Kruer, *Repeated distances in planar
four-point sets*, 12 December 2026, in the exact external edition and TeX
ranges named in the report. I compared its text through §10 and reference [5]
with the report. The definitions agree throughout. A repeated length on
incident edges qualifies, each four-set counts once, the apex is marked and
the base unordered. No restriction on position enters.

## Contract

The report identifies the frozen subject and conventions, restates the
quantifiers, answers all ten Erdős checklist items and explains the
inapplicable computational checks. Its three weakest-step derivations and
strongest attack address the proof's main risks. In particular the reviewer
tests concentration on a single axis after a source-dependent change of level,
and separately checks that a bound per test suffices when there are many
spectral directions. I checked the remaining deductions as well. The argument
is mathematical. There is no computational evidence or rerun claim to
reproduce. The three results form one argument. Lemma 2.1 and Theorem 2 stand
independently of Theorem 1, whose deduction consumes both. I found no native
L-claim premise or outstanding conditional assumption.

## Mathematical checks

**Counts and reduction.** The maxima exist by the finite ranges of the integer
counts. Each four-set allows at most $4\binom32=12$ marked wedges. Applying
this to a wedge maximizer requires no common maximizer. The ordered-segment
square sum bounds the disjoint case even with extraneous orientations and
coincidences. Swapping the grid legs preserves their sum and the norm of their
difference, which recover $t,w,s$ by primitivity and positivity. Of $3D^2/4$
candidate vectors, at most $D^2\sum_{d\ge2}d^{-2}$ are lost. The sum is
strictly below $1/4+\sum_{d\ge3}1/[d(d-1)]=3/4$. Rounding and padding preserve
the lower estimate for all large orders. Using $\epsilon/2$ absorbs the upper
constant strictly, and the extension lower bound gives $f(n)\gg n^3\log n$.
These imply both sides of the logarithmic limit.

**Extremizers and laws, §§3–4.** An unbounded ratio supplies records at a
single $0<\delta<1$. The random augmentation in (2) can overlap the original
subset, since only the missing prescribed labels need inclusion. Deleting an
endpoint removes its entire reflected pair on a kept axis. Charging a deleted
axis to its original center count only when that count is at least two makes
the $O(tn^2)$ budget valid. The retained degree sum less the internal
contribution gives the small-cut estimate, and the two record bounds on
complementary subsets give a fixed margin on the other cuts before the degree
cap is chosen. This supplies both marginal control and expansion. The extra
linear term in $m_e^2$ costs $O(a^2/h)$ in (4).

The logarithmic phase and uniform orientation give a common error law at every
real threshold. Nesting and the separation bound give finite sharing depths
almost surely and integrable extrema for each finite configuration. Only
finitely many finite places contribute. I checked (7) with a complement
duplicating another cell. Both occurrences are needed. The product formula
then gives (8) off the diagonal. For signed laws fixed independently of places
and grids, cancellation of total mass leaves only the **sum** of the marginals
to control. No diagonal error is integrated over a singleton ray.

**Changes of level, §§5–6.** I tested the possibility that many marks on the
same leg break the comparison. When dropping the mark, the residual full-shell
events depend only on the leg and hierarchy and the tilted law is dominated by
$18q_0$. The two missed intervals have lengths $(-\Delta_1-\Delta_2-H_\nu)_+$
and $(\Delta_1+\Delta_2-H_\nu)_+$. There is no cumulative error at finite
places. The nongiant case uses (8) on the full law after reflecting the level
per shell. A change in giant status costs at most $2H_\nu$ in level length per
shell.

For a giant with the target outside, the reflection has absolute derivative
one **per marked leg**. Fixing the new level, axis and target leaves a chain
of actual cells containing the target. If the center fraction is at most
$\varepsilon$, the union still has conditional center mass at most
$\varepsilon$. The product law within that axis permits summation over
endpoints. This is enough for (10), since a larger conditional mass $m$ gives
$D_i\ge m^2/2$ and the negative part costs $O((D_1+D_2)/(\varepsilon t))$. The
four chosen parameters give at least the stated power $\delta^2/16$. For (13),
early endpoints are charged to $D_1$ before the level change. A later exit
outside forces at least a $\rho$ fraction outside, even with tied exits away
from threshold levels. Equation (14) is already available from (10). On larger
complements the disjoint maximal small cells are fixed independently of the
marks. Their total internal mass is $O(\tau^\delta)$ and the new level measure
is at most $A/\eta$. The successive limits therefore close without assuming
(13).

**Uniform pairs and families, §§7–8.** The median argument gives a gap on the
uniform mean-zero subspace. The rectangle bound with $u=(1+\delta)/(2+\delta)$
gives the norm estimate since $p_0u>1$. Interpolation multiplies the
reciprocal deficit by $1/(p_0-1)>1$ until the endpoint estimate can be used.
The trace bound gives at most $O_{e,r}(N^{2-2/(1+e)})$ large directions for
fixed $r$, with $e$ arbitrarily small. Tilts and the inverse applied to
$g-(\sigma g)D\mathbf1$ give the correct centering at $\xi(C)$. The
per-direction saving in (16) beats that count, and Parseval controls the rest.
Conditioning $\xi^2$ on distinct labels before using (8) keeps the summed
marginal error $O(\sigma/N)$. The large-cell comparison then gives (18) by
subtraction and domination.

Truncating outgoing levels loses $o(W_r)$. Incoming atoms at retained targets
are $O(n^{-3\delta/4})$, enough for the uniform-set decomposition by
successive splitting. The component weights are independent of the grids. For
(19) I recovered the second marginal $\sigma$ of $R_B$ and the correction
coefficient $2k/N-1$. Large-cell errors cost $O_M(N^{c-\gamma}W_2)$. Small
cells with two hits are controlled by the distinct-pair probability and (18).
All three signed terms vanish on singletons.

**Both scale alternatives, §§9–10.** If $W_2=o(\mathcal W)$ on a diverging
subsequence, (13) and $q'\le2q$ give negligible leg overlap. The minimum of
the two local potentials then has integrated mean at least $A-o(\mathcal W)$.
Conditional independence on one subshell and (19) give the incompatible upper
bound $O(W_2)+o(\mathcal W)$, including the one-hit cost $O(N^{-\gamma}A)$.
Central cuts thus have comparable total length. Complement symmetry permits
(21) on the original trees. The reciprocal relation shifts the depth
difference by a constant, and the two infinite values at $z=y$ contribute
identical indicators. Edge imbalance gives the exact transport cost by upward
matching. Two independent conditional source couplings give law $\sigma^2$
independent of the target before moving that target. Against (24), the doubly
centered distance has squared norm at least $4(d/2)^4\ell_j^2$ by nesting or
disjointness of every pair of positive cuts. Dividing the second moment of the
distance difference by $\ell_j$ when positive yields the claimed linear
contradiction before averaging.

For bounded scale, selection uses total complex weight one. The normalized log
bound excludes atoms and escape to infinity, with diagonal mass $1/N$
retained. The translated unit interval of grid levels costs at most
$\sqrt{K(R,s)V}$ in large-cell discrepancy and $O(K(R,s)N^{-c})$ on small
occurrences. Fixed $R,s$ precede passage to the limit. Incoming conditional
tests give independence of each source coordinate from the entire target pair,
enough to exclude degeneracy. The Möbius determinant is $-(a'-a)(b'-b)$, so
failure of the pushforward identity on the nondegenerate domain is open.
Bounded targets with $a$ arbitrarily close to $a'$ have positive probability
at each tolerance. Along the selected sequence the image tends to a constant
off one null pole, even for $b\to\infty$, since
$|b(1-\theta)+b'\theta|\ge |b|(1-|\theta|)-R|\theta|$. This contradicts
nonatomicity by bounded convergence.

## Sources and limits

I checked the cited statements and specializations against the original packet
pages at the report's locators. OpenAI Theorem 1.1 controls the frequency of
large fibers. The stronger weighted steps are proved here without importing
the graph density bound (2.2), subset bound (2.4) or conclusion (4.5) of that
source. DLMF supplies the stated series value. Kuhlmann 3.1 and 4.1 apply to
the finite rational sign system. Milne 7.14–7.16, 8.6 and 8.8 give exactly the
finite local-degree weights and the complex factor two. Tamuz 5.13 applies on
the finite probability spaces with the stated ordered endpoints. Van Gaans
3.2(d), 4.1–4.2 and 5.3 apply on the compact metric spaces used here. The
report correctly flags the proof slip on pp. 9–10. Shrinking neighborhoods
intersect in the closure, so restriction to closed sets gives the needed
equality and convergence test. No stronger Borel-set assertion is used.

The stated reading depths are supported by the comparisons and derivations.
This grade relies on the external theorem statements where proofs extend
beyond the extracts. I found no outstanding repair to the reviewed argument. I
did not verify remote editions, live repository standing, publication history
or the status of the sharper logarithmic question. The grade covers the
specified written proof only. It grants no formal verification or native tier
and establishes no matching $O(n^3\log n)$ upper bound.
