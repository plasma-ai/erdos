---
name: ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/evidence/verify/whole_claim/grade
title: "Grade of the whole review of the triples bound"
desc: |
  PASS on 22 December 2026 for both refutation-failed verdicts
  on the full written proof and its applications.
created: 2026-12-22T04:05:47Z
updated: 2026-12-22T04:05:47Z
---

# Grade of the whole review of the triples bound

***

**Problem 562 — PASS.** The [whole report](report.md) meets the independence and
report contract for the claimed disproof. I accept **refutation-failed** for
that claim. The universal assertion fails at uniformity three.

**Problem 564 — PASS.** The same report meets the contract independently for the
second claimed disproof. I accept **refutation-failed** for that claim. Every
fixed positive linear coefficient in the proposed top exponent fails on a whole
tail.

## Subject and independence

I graded [report.md](report.md) on 2026-12-22 UTC as a fresh, isolated
mathematical grader (GPT-6). I took no part in writing, developing or reviewing
the argument before this grading assignment. The whole reviewer (GPT-6) worked
in a separate context. The report's “Subject and independence” identifies the
refutation charge, frozen texts, actual reading, lack of prior involvement and
exclusions. I checked these against the supplied cut. I saw no outside
assessment, author rationale, working copy, or other review. The original title
page mentions production and internal checks. It supplies neither a mathematical
argument nor an attack direction. The reviewer explicitly set it aside. I find
no material exposure.

I used only the report, the supplied subject and premise specifications, the
contract in `docs/verification.md`, the three formulation extracts and the
complete [Hexagon 2612.02598v2 print](https://hexagonmath.org/pdf/2612.02598v2),
*An upper bound for diagonal two-colour Ramsey numbers of triples*, version of
19 December 2026, §§1–13, pp. 1–68. The front matter dates the manuscript 13
December. The repository subject was frozen on 2026-12-22 at 03:46:01 UTC.

- For 562 I checked **Statement** and **Formulation** in
  `wiki/problems/ramsey_theory/E0562/_index.md`, lines 26–61, and **Claim** in
  `wiki/problems/ramsey_theory/E0562/claims/2026_12_16_alweiss.md`, lines 33–38.
- For 564 I checked **Statement** and **Formulation** in
  `wiki/problems/ramsey_theory/E0564/_index.md`, lines 26–48, and **Claim** in
  `wiki/problems/ramsey_theory/E0564/claims/2026_12_16_alweiss.md`, lines 33–38.
- The common result is the v2 portion of
  `library/ramsey_theory/alweiss_2026_upper_bound_diagonal_two_colour_ramsey_numbers_triples/theorem_1_1.md`, lines 13–32.
  I checked Theorem 1.1, the consequence on p. 1 and Lemma 1.2
  against the print. The report examines the proof internally, including the
  construction of the split.

## Contract and source checks

The report gives its shared reasoning once, then restates each application,
identifies the weakest links, tries a separate refutation and records a verdict
and scope for each. Both checklist columns cover the ten applicable audit
headings and the general modes and named patterns. In particular, the first
table's finite and statistical overreach row and the second table's uniformity
row together dispose of finite verification overreach. Neither argument infers a
general bound from a finite check. The explicit inapplicability findings for
computation, reruns and their failure modes are warranted. There is no
computational leg, prior verdict, pending premise, or native theorem row needed
by either claim. The common proof comes first. Neither application uses the
other.

I checked §16, pp. 139–140, through (1) in
[*Partition relations for cardinal numbers*](https://doi.org/10.1007/BF01886396)
and §2.2, p. 7, Conjecture 2.6 in
[*Recent developments in graph Ramsey theory*](https://arxiv.org/abs/1501.02474v3)
at the level of the supplied displays and surrounding extracts. The former
counts the final argument among the factors and uses right-associated powers.
The latter actually displays $c't$ in the top exponent. The reviewer's
qualification about the wording on p. 1 is accurate. These identify formulations
only. No cited historical estimate enters the proof. The remaining background is
finite probability, entropy, linear algebra, compactness and elementary
inequalities within the specification.

## Tests of the shared proof and the report's coverage

I compared the eight parts of “Common proof coverage and attempts to break it”
and the three shared rederivations with the deductions in the print. The report
makes substantive attacks throughout. The following checks mattered most to my
grade.

1. **Weights and the depth induction, pp. 1–4.** I tried to concentrate the
   child clique mass on the exceptional set in Lemma 1.2(iv). Only the old
   weights must be paid there, so the loss is at most $e^{t^2\Lambda_*-H_*}$. On
   the complement the extension integral gives the other cost
   $e^{B_{\rm ext}(d_i)-d_{i-1}}$. The two products use disjoint pairs and the
   same families. The child and new laws fit at the parent by (1.3)–(1.5).
   Together the two costs fit $e^{-d_i}$. At depth $p$ the unit-weight event is
   an actual distinct pair, and $\mu_p$ is admissible back through every split.
   The union bound and the atom bound thus refer to the same draws. The report
   also checks empty levels, rounding up and the size of $\log R_0$.

2. **Products and fitting, pp. 10–19.** A loss exponential in the pair cap in
   the middle error would upset the later scale choices. Expanding the three
   singleton means restores the graph with the host triangle removed. In
   (2.15)–(2.16) the leaf mask can remain because no two leaves form an edge. In
   (2.9) the graph-only range starts at $(2D/a)^4$, independent of $L$. I
   checked the sign gain in (2.11) in both cases. For two marked edges the
   relevant row permutations preserve the measure at fixed $A$, hence each
   column Gram matrix is unchanged. The two gains of $\binom{h+r}{h}^{-3/2}$
   give the same trace saving after the cube root as three gains of
   $\binom{h+r}{h}^{-1}$. This supports the report's use of the lower estimate
   even with omitted triples. In (3.1) the dangerous old conditional has at most
   one old coordinate fixed unless the entire old block is fixed. The
   denominator there is its true singleton marginal. Thus the exceptional mass
   conversion costs $e^{D_0}$. The correction in (3.2) needs consistency only in
   marginal measure. The report checks clipping, iteration, normalization and
   the thinning needed for (3.3)–(3.4), including zero entries.

3. **Optimization and shifted tests, pp. 20–26.** The finite zero field gives a
   lower bound on the supremum and $D_0+\eta\log Z$ prevents a maximizing
   sequence from losing its normalizer. Restricting variation to positive
   support suffices for (4.9) and for conditioning in (4.11). I checked the sign
   of the field gain on forbidding failures. It is $(1-\eta)L_W$ before
   multiplying by $1-\beta$. The resulting rectangle powers survive independent
   refreshment by separate concavity. A single exceptional density changes the
   additive error in (4.15) by at most the advertised factor two after layering.
   The row cut in Lemma 4.3 is essential here. On the good set there the extra
   exponent is bounded by $t^2\beta J+t\beta(J+\log 2)$, so the triple cap
   avoids dependence on the pair caps. The report checks the fit comparison and
   the separate old and mixed price estimates used later.

4. **Adaptive paths and transfer, pp. 26–41.** I tested whether rejection or
   conditioning could invalidate the comparison. The four compensators in (5.4)
   use separate filtrations. Finite-horizon bounds apply before termination. The
   decreasing density cap in (5.5) bounds successes, and a violating rectangle
   under that cap has a positive lower bound on its mass for fixed inputs.
   Continuing trims reduce the finite support. In §6 the arbitrary restrictions
   enter on the dominated side of (6.4). Isolating the old centre endpoint in
   (6.9) retains the allowance of the individual arm. The other crossing factors
   have tests by the first experiment or (6.3). This is needed for the later
   bound on $L$.

   I also tried allowing an unbounded ratio of the two actual separating laws.
   At a receiver (7.10) integrates the exterior conditional on just the shared
   pair. A common extension of these conditionals at null entries preserves the
   likelihood sum bound. The changed pair factor is bounded by $4e^\Lambda$ by
   screen (i) and centre smoothing. For the fixed-old fit one uses the centre
   base at $X$ followed by the receiver's old conditional and pays at most
   another factor two. The missing mass in each use of (5.8) costs at most
   $\int_0^\infty\min(4\chi,2e^{-z})\,dz\le4\chi\log(e/\chi)$ on the negative
   tail. Weighting the conditional residual by $m-1$ recovers the full score
   once. The report follows this through path selection, the low-score
   alternative and the common penalty targets in Corollary 7.2.

5. **Replication and split, pp. 41–55.** A score on chosen representatives alone
   would give no trial. The report checks the deletion and successive Jensen
   duplications in (8.7), the averaging of actual scores and the degree-three
   expansion. The one-role comparison isolates the repeated terms with
   coefficient one on $A_0$ in (8.5). For insertion the weighted leaf event is
   sampled once for all futures. Its mass is at least $e^{-d}/8$ after the
   attachment, giving the coefficient $1+a^2$ on $d$ including the inserted
   pairs. In §9 even a responding type selected after seeing the pair is covered
   by the simultaneous batch tests. Only the log of the final selection count is
   needed. At first arrival a new law could concentrate on pairs with tiny old
   mass. The pointwise cut (9.4) and the current screened kernel give mass at
   least $(4/5)\delta_b$ before duplicating. The old energy is counted once.

   For (11.4) I checked the common-row product with a single denominator
   $\nu_Y^w$. Its cost is at most $2p_v$. Each remainder has integral at most
   $2\tau_0$ in its row. The shifted test bounds the bad partner mass by
   $2e^{\Lambda-H'}/\tau_0$, enough even after the weight cap and union bound.
   In Lemma 11.1 every tag is marked for the forbidden blue event. The triples
   with one tag and two leaves have no triple factor. Distinctness and exclusion
   of blue give red on those triples. The internal and one-leaf factors account
   for the rest. Screens, classes and extension laws are fixed before testing
   admissible lists.

6. **States and uniformity, pp. 55–68.** I followed a crossing that immediately
   discards the incoming branch and one that copies it. The sender parks first.
   The retained tag carries the condition of its actual branch and its endpoint
   history. Each crossing still spends a destination action. The local
   certificate count pays at most three extra insertions per nonempty cheap
   centre comparison. A local bound alone would leave open an infinite play
   through copies. In Lemma 12.1 a move within the base decreases its height
   after projection, while crossing an attachment uses the smaller attachment
   count on the abandoned side and smaller edge budget on rejoining. This covers
   the additional copies at first arrival.

   The report checks the ordering in §13, especially that post precision
   precedes penalties and drops, and the tighter transfer estimates use
   unpenalized minima. The three exceptional products are
   $V^{-4},V^{-4},V^{-12}$. A return to a site with unstarted branches uses the
   first-arrival baseline and costs at most $V^{18}$ against its own saved
   future. This keeps both first-arrival marginals within the original screen
   and $RV^{26}$ allowance. Ordinary returns fit $RV^{38}$ and the total
   comparison to $\pi$ fits $RV^{60}$. These are one-direction support
   dominations. Hard pair screens still use the actual laws. The families (8.8)
   are independent of actual $d,R$. Using actual $D$ in (8.5) and absorbing
   $w\log(1+d)$ as on p. 64 leaves $n^Cd+t^C$. A factor polynomial in $t$
   multiplying $d$ at every depth could have invalidated the final growth
   estimate.

## Applications and limits

**562.** At $r=3$ the least forcing order agrees by relabelling. Three factors
in the 1965 convention give two exponentiations. For any fixed logarithm base
greater than one the double log changes by a positive constant factor and an
additive constant. Since $R_3(n)\ge n$, the eventually nonnegative double log
divided by $n$ tends to zero by Theorem 1.1. Allowing arbitrary constants and
thresholds depending on $r$ cannot save the lower half at three. No individual
case $r\ge4$ is adjudicated.

**564.** The formulation specifies the complete host. For fixed $c>0$,
$cn\log 2+\log\log 2$ exceeds $C(\log n)^3$ on a whole tail. Thus even an
arbitrarily late threshold fails. The finite initial orders $n\ge3$ would allow
shrinking a positive coefficient since $R_3(n)>2$. The separate p. 1 consequence
uses $n^c$ in place of $cn$ and follows from $(\log n)^3=o(n^c)$ for each fixed
$c>0$.

I found no unresolved essential step or missing refutation attempt in the shared
argument or either application. These grades concern the written v2 proof and
these frozen disproofs only. They give no formal verification, explicit
numerical value for the absolute constant, or assessment of other editions,
historical proofs or subsequent revisions.
