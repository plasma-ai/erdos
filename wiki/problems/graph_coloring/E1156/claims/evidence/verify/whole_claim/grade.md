---
name: problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/grade
title: "Problem 1156 — grade of the written-proof review"
desc: |
  Grade for Problem 1156. The single weighted mean on p. 9 is incorrect.
  The finding concerns the November proof.
created: 2026-12-22T05:17:13Z
updated: 2026-12-22T09:29:10Z
---

# Problem 1156 — grade of the written-proof review

***

**PASS** for the independent report and its verdict
**proof defective; statement unresolved**. The claimed relative single mean
on p. 9 of Hexagon 2611.00582v1 is false for the stated edge weight. The
argument for the upper comparison at the transition therefore fails. This
grade grants no acceptance of Theorem 1.1, solution of either question, or
claim tier.

## Subject and independence

I am the independent mathematical grader, GPT-6. I examined the accompanying
`report.md` on 2026-12-22 at 04:02:35 UTC, against the extraction frozen
2026-12-22 at 03:46:11 UTC. The reviewer is a distinct GPT-6 mathematical
reviewer. I had a fresh assignment, had no part in the proof or the review,
and received no prior assessments or mathematical advice. I read only the
supplied report, `subject.md`, `verification.md` (`docs/verification.md`),
`proof.pdf` pp. 1–16 and the four premise files identified below. I checked
the critical printed displays. I used no outside sources, builds or
mathematical computations requiring rerun evidence.

The subjects are the Statement and Formulation in
`wiki/problems/graph_coloring/E1156/_index.md`, Claim, Covers
and Depends on in
`wiki/problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer.md`,
and the mathematical summary and Theorem 1.1 in `_index.md` and
`theorem_1_1.md` under
`library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/`,
with the supplied version 1 manuscript dated 17 November 2026. The report
gives the full refutation charge, reading boundary, unchanged extraction, and
fresh-context and exclusion facts. I find no evidence of contamination. I rely
on that record for the reviewer's isolation. I cannot check repository
integration or later revisions from this extraction.

The report meets the whole-claim contract. It restates the independent-edge
model and all quantifiers, gives explicit checklist findings including
inapplicable items, reconstructs three groups of vulnerable deductions,
presents a detailed attempted refutation and checks the outside interfaces
separately. It uses no native theorem row as an established premise. There is
no batch, prior-cycle leg, computational certificate or verifier quotation to
validate here. The negative verdict needs a demonstrated failure in an
essential step. It does not require successful verification of the remaining
steps.

## Independent test of the decisive estimate

Pages 4 and 6 specify the entire family $Y$ of independent $b$-sets, even
after trimming the matching choices. Whether a given $(b+1)$-set is
independent is determined by membership of its $b$-subsets in $Y$. Write $H$
for the pairs in those labels and $\mathcal A$ for avoidance of every other
$b$-set after forcing $H$ absent. Page 9 uses an edge tilt $t=f/(qN_x)$ on a
residue $V$ of size $x\asymp n$. For the centered edge weight, put $R$ equal
to the $f-h$ further pairs required absent by the partition. Let $P_t$ be the
product law with $H$ absent and present-edge log odds raised by $t$ on the
free pairs in $V$. Under $P_t^R$ we also force $R$ absent. Direct exponential
tilting gives the mean

$$
q^{f-h}\exp\{-pt(|H[V]|+f-h)+pqN_xt^2/2+o(1)\}
\frac{P_t^R(\mathcal A)}{P_0(\mathcal A)} .
$$

Here $p=q=1/2$, $N_x=\binom{x}{2}$, $t=O(\log n/n)$, $h\le n^{2/5}$ and
$|H|\le n^{4/3+o(1)}$. Both the cubic error and the quadratic cost of deleting
the forced coordinates vanish. The prefactor is exactly the printed asymptotic
expression, since $pt|H[V]|=\lambda_V$ and $th=o(1)$. Thus the issue is the
*relative* probability in the last factor.

I tested whether conditioning on the other candidates could remove the star
cost. The two bounds (B) in the report survive the following checks.

* At phase tending to $1/3$, the shared-pair cost from a given label is
$n^{-2/3+o(1)}$, the cost at intersections 3 through $b-2$ is
$n^{-5/3+o(1)}+n^{-2+o(1)}$, and the close cost is $n^{-1+o(1)}$. Multiplying
by $m=n^{4/3+o(1)}$ rules out the middle. A close hull has at most one missing
pair. Any internal nonlabel uses that pair, which cannot be in $R$ for a
nonzero mean. A further outside attachment at two or more vertices has
vanishing total cost over the $n^{1/3+o(1)}$ expected close pairs. Four
ordinary linked labels cost $n^{4/3-3(2/3)+o(1)}$. These counts allow all
labels within a complete hull.
* The factorial bound for disjoint components gives
$\Delta_H\le n^{1/3+o(1)}$. The common-neighbor argument needs distinct
witnesses. Outside adjacency into a base is bounded by counting components
prescribing a pair, at cost $n^{-2/3+o(1)}$ each. Hence one component at an
endpoint accounts for boundedly many intermediates outside common bases. Ten
paths with disjoint components across paths then cost at most
$n^{2-10/3+o(1)}$ over all endpoints. Within one path two ordinary supporting
labels can share a pair at constant cost. The bounded-degree ambiguous pairs
follow from the $n^{-1/3+o(1)}$ cost of a nontrivial component through a
vertex. This justifies the codegree bound used in (B).
* With at least $0.6b$ vertices in one base, $r$ outside vertices cost
$n^{4/3-r+o(1)}$ for fixed $r\ge1$, and at most $n^{4/3-(0.2-o(1))r+o(1)}$ for
$r\ge11$. At $r=1$ an $R$-contact reduces the outside choices from $n$ to
$O(b^2)$. Otherwise the connected marked-support exponent before
multiplication by $m$ is $-2(j-1)/3+o(1)$ for bounded size $j$, and at most
$2/3-(1/15-o(1))j$ for $j\ge40$. The latter follows from
$e_H\le0.3bj+O(j^{3/2})$. Products cover disjoint supports by the single
uniform-set inclusion bound. An $R$-contact with a fresh vertex saves
$n^{-1+o(1)}$. Inside the marks a single edge cannot qualify. A three-vertex
path or two disjoint edges with such a contact contribute at most
$n^{-1/3+o(1)}$ or $n^{-1+o(1)}$ after multiplication by $m$. Larger supports
already give $o(1)$.

Write $\kappa=m\binom b2/\binom n2$. Split the avoidance event into $U$ for
candidates avoiding $R$ and $T$ for those meeting $R$. In the log ratio the
denominator for avoiding $T$ given avoidance of $U$ costs at most
$+\kappa|R|+o(1)$ by Harris, (B) and the product lower bound. The tilt on
avoidance of $U$ costs at most $+\kappa f+o(1)$. Indeed the logarithmic
derivative at a free pair is $p_s y/(1-y)$ for the conditional
incident-success probability $y$ after excluding nonincident candidates. Here
$p_s$ is the presence probability at tilt $0\le s\le t$. Harris gives
$y\le\kappa+r_e$ and $y\le1/2$, where $r_e$ sums the untilted incident
probabilities for candidates touching $H$. Thus the integrated errors are
bounded by constant multiples of
$f\kappa^2+t^2N_x\kappa+t\binom b2 n^{2/3+o(1)}=o(1)$. The leading term is
$ptN_x\kappa$.

In the forced numerator the candidates with just one $R$-pair and no hole have
mean $2\kappa|R|+o(1)$. The errors from extra contacts cost at most
$n^{1/3-2/3+o(1)}$. Each class of size $c=b-1$ also supplies stars to outside
vertices with no hole into the class. Their supports are free. Excluding
$O(c\Delta_H)$ choices per class and applying the tilt cost $o(1)$ in total
mean. The remaining mean is

$$
\nu+o(1),\qquad \nu=k_c(n-c)q^c=\Theta(\log n),
$$

since $k_c=\Theta(n/\log n)$ and $q^c=\Theta(\log^2 n/n^2)$. The restrictions
are nonvacuous. In a uniform placement the expected hole count is at most
$n^{1/3+o(1)}$. Two holes in a class cost
$O(n\Delta_H^2(b/n)^2+|H|^2(b/n)^3)=o(1)$, two internal holes from one base
cost $O(|Y|b^4(b/n)^2)=o(1)$, and missing hull pairs in classes cost
$n^{-2/3+o(1)}$.

For the lower bound on successive hazards it is valid to expose avoidance of
nonneighbors first, fix the current absent pairs, and apply Harris to prior
neighbors. The generic overlap error is at most $n^{1/3-2/3+o(1)}$. Reversing
the sum for prior candidates touching $H$ costs
$n^{2/3+o(1)}(n^{-1+o(1)}+n^{-2/3-1+o(1)})$, since at intersection two the
forced pair needs another vertex. Each prior generic or $U$-candidate meets a
top class in at most two vertices, and each free edge belongs to at most two
selected stars. This bounds the mixed cost by
$O(q^c b^2(m+n^{2/3+o(1)}))=o(1)$. Star pairs share at most one free edge, at
total cost $O(\nu c q^c)=o(1)$. Dropping other changed candidates is
legitimate for this upper bound.

The three contributions give a log ratio at most

$$
\kappa|R|+\kappa f-2\kappa|R|-\nu+o(1)=-\nu+o(1),
$$

because $\kappa h=o(1)$. This proves the reported contradiction even if other
newly likely candidates cause further suppression. The slot sum over separated
holes contributes at most $(1+o(1))e^{\lambda_V}$, since the falling
denominator has relative error $O(n^{4/5}/x)=o(1)$. It cannot restore the
omitted factor.

## Effect, possible repairs and other checks

The upper bound (3.1) can afford this extra suppression. The relative second
moment on pp. 9–10 needs an accurate single lower bound. Its proposed squared
normalization is too large by at least $e^{2\nu-o(1)}$. Even interpreting the
weight as rescaled by a deterministic constant would require a corresponding
pair calculation. Page 12 explicitly treats extensions one size higher in a
different background. It supplies neither the transition lower bound nor the
joint avoidance estimates with the full $H$. Corrected factors could cancel.
The report does not prove that the true relative second moment fails to tend
to one.

The transition occurs along integer orders since $\alpha_0$ crosses each large
integer plus $1/3$ in steps $O(1/n)$. The lower drift exponent and the
competing $\phi$ error meet there. The two-count estimates require the
positive margin for $na^C/\mu^3=o(1)$. Neither fixed neighboring interval
supplies this case. Consequently §6 cannot deliver the all-orders result as
written.

I checked the other attacks against the manuscript. The shared-index matching
ratio $1/P_J$, the entropy margin $1/26<0.0499$, and the chord drift support
the lower-root analysis. The separate residue estimates need the $1/E_p$
factor in (3.5) when using the complementary profile. The pathwise assertion
on p. 10 can be replaced in expectation by the conditional switch bound
$pt/(1-qt)\le t$ and Harris as the report explains. This repair does not give
the transition budget. In §§4–5 the core replacement costs
$O_P(Sa^4\mu^2/n^2)=o_P(1)$. In (5.2) the two linear variances and diagonal
variance give $3B/2$ against $-4B$, and the integrated top intersection adds
$2B$. The remaining $-B/2-R_3$ cancels against the top factorial correction at
$j=S$. The count restriction requires a measure for the transform comparison
and one common count event. The report appropriately distinguishes these
requirements from a bare transform upper bound. These are checks of the
review's reasoning, without separate acceptance of the compressed pair
estimates.

I checked `premises/hp.pdf` (arXiv:2306.07253v3), PDF pp. 6, 8–24, 36–43,
48–54 and the relevant counts on pp. 61–62. The partial numerator $(x)_h$
follows by counting and agrees with (A.3). The tilt, rounding, threshold and
subprofile interfaces in §§3 and 7 fit the report's stated ranges. The
increasing partial sums on p. 53 justify the compactness use despite the
missing monotonicity in Lemma 3.9. The similar-pair count (6.28) is on a
common domain. The tame-profile witnesses give no automatic transfer to
singleton completion or forced holes. I checked the event-supremum convention
and independence in `premises/agg.pdf` pp. 2–3, the sum form of (2.6) in
`premises/hoeffding.pdf` pp. 2 and 5, and the bounded-interval wording in
`premises/heckel.png`. I did not independently reprove those literature
results. None supplies the missing comparison.

Finally, the claimed supremum would bound the mass of any deterministic set of
at most $C$ integers by $C L_n(n^d)$, irrespective of separation. Every
permitted open window lies inside the closed one, uniformly in its center, so
the strict half-mass bound would follow eventually. The implications survive.
The supplied proof leaves their common hypothesis unresolved.
