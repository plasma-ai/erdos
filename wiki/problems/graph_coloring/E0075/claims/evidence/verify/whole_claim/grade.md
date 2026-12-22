---
name: problems/graph_coloring/E0075/claims/evidence/verify/whole_claim/grade
title: Problem 75 — grade of the independent mathematical review
desc: |
  Grade of 22 December 2026. Both verdicts receive PASS, including
  the finite coloring estimate and both consistency directions.
created: 2026-12-22T04:37:56Z
updated: 2026-12-22T04:37:56Z
---

# Problem 75 — grade of the independent mathematical review

***

**Overall grade — PASS.** I accept both verdicts on the frozen claims.

| Claim | Grade | Mathematical verdict |
| --- | --- | --- |
| Avart, Łuczak and Rödl, first question | **PASS** | **refutation-failed** in ZFC |
| Davis, linear question | **PASS** | **refutation-failed** for the CH construction, the opposite forcing direction and their joint relative consistency conclusion |

**Grader.** Independent mathematical grader (GPT-6), in a fresh context distinct from the authors and the independent reviewer (GPT-6). I did not construct the subject or write the review. I used only the supplied packet. The report graded is `report.md`, examined under `verification.md` against `subject.md` and the reading copies identified below. All short paths are relative to this record.

**Dates.** The subject was frozen on 2026-12-22 at 04:18:11 UTC. The report dates its examination to 2026-12-22 by 04:30:58 UTC. Graded on 2026-12-22 04:34:17 UTC.

## Subject, independence and contract

The Statement is from `wiki/problems/graph_coloring/E0075/_index.md`. The two Claim sections are from `wiki/problems/graph_coloring/E0075/claims/2014_01_01_avart_luczak_rodl.md` and `wiki/problems/graph_coloring/E0075/claims/2026_12_12_davis.md`. I graded those extracts and their specified proof sections, including the quantitative consequences. Simple undirected graphs, vertex coloring and ordinary independence number are the right conventions. Deleting edges cannot decrease independence number. Induced subgraphs themselves are among the subgraphs tested.

The report records a fresh, isolated refutation assignment, no part in authorship, the allowed and actual readings, the unchanged extraction and the absence of external assessments, searches or contact. The supplied statement and mathematical material contain no standing or sibling verdict. I found no contrary evidence. The supplied comparisons for properness and preservation are part of the assigned argument. I checked their deductions directly and give no independent-discovery credit for repeating them.

**Exposure ruling.** The neighboring lines around Lemma 3.8, including the start of Proposition 3.9, and the references to the Proper Forcing Axiom in the assigned Davis sections are immaterial. They supply neither a premise nor guidance for the counterexample at 25, the test of the iteration hypothesis or the strength of either verdict. Nothing in the reasoning needs excluded material. This finding rests on the supplied record and contents. I did not independently authenticate the reading copies or inspect activity outside the packet.

Both claims have separate restatements, explicit checklist findings, independent derivations of the weak steps, genuine attempts at refutation, premise boundaries and full verdict words. The combined computation and reproduction entries explicitly cover both inapplicable items. No numerical or executable evidence, cached gate, independent computational leg, prior-cycle comparison or Lean audit is involved. No verifier quotation is present in the extracts. I found no native L-claim dependency or cross-use of the two answers, including in the consequence sentences. The second answer checks each branch separately before combining them.

## First question

I checked the definitions, the triple case through Theorem 2.3(i) and the upper bound in Lemma 3.8 in `alr_2014.pdf`, *On generalized shift graphs* (2014), pp. 173–177 and 180, DOI 10.4064/fm226-2-6.

- Definition 1.1 has the incorrect count identified in the report. Definition 1.2 and the displayed inequalities specify the disjoint triple relation unambiguously. Choosing unbounded fibers of the third coordinate, then of the second, then of the first works for any countable palette by regularity of $\omega_1$. The choices in order $a_1,a_2,b_1,a_3,b_2,b_3$ give the same color on both triples. This avoids the bad subscript and uses only valid increasing tails. Cardinality supplies the matching upper bound.
- In a split into consecutive halves, two triples of the first mixed type violate $a_3<b_2$ and two of the second violate $a_2<b_1$. The two pure halves can reuse colors. Starting from the one edge on six ground points gives $g(6\cdot 2^k)\le 2+2k$. For the least such covering size with $k>0$, the actual ground size $m$ exceeds $3\cdot2^k$, so $2+2k<2\log_2 m$. Restriction supplies all intermediate sizes. The disproof of the extra printed equality is real. A split into 3 and 4 gives $g(7)\le3$, so $g(25)\le g(28)\le7$ where the printed equality would give 8.
- The union of $n$ triples embeds in $[3n]$ with order and overlaps intact. For $n\ge2$ the ground size used is at least 6. A largest color class has size at least $n/(2\log_2(3n))$, strictly exceeding $n^{1-\epsilon}$ eventually for each fixed $\epsilon>0$, uniformly over all such subgraphs of the same graph.

The report proves the required specializations directly and identifies the defects in the printed reasoning. No false equality or additional assertion about finite chromatic numbers is needed. I accept the upper bound and the first answer without a change to the claim.

## Linear question

I checked the fixed Davis source of 12 December 2026 identified in `subject.md`, in `results/erdos-hajnal-szemeredi-independence/`. Coverage is `continuum-tree.md` through the finite bound, `repetitions.md` through the profile corollary, `coloring.md` through properness and `iteration.md` through the conclusion.

**Formulation and positive direction.** The reduction to a reciprocal integer works even for an eventual bound. Choose its denominator larger than the size threshold and $1/c$, using a singleton below the threshold. Relabeling by $\omega_1$ and reducing constants preserve the problem. The tree has continuum many nodes. Its length and last-zero bit give at most $\aleph_1$ colors. In a countable coloring every color still available at the union of the successive choices was seen on its defining interval. The sibling excludes its own color from the smaller cone. Countable limits cannot restore a loss, so $\omega_1$ strict losses are impossible. CH gives the required order.

In the finite tree of maxima and common prefixes, each occupied child cone gives exactly one retained branch at a split, also for limit-length prefixes. Counting gives excess $L-1$ for $L$ maxima. Charging each source once gives at least $n-L+1$ independent sinks. On the maxima a cycle would require a directed cycle because each outdegree is at most one. Lexicographic decrease excludes that. The maximum of the sink bound and $L/2$ dominates their weighted average with weights $1/3,2/3$, namely $(n+1)/3$, also at $L=1$ and $L=n$. No addition of overlapping independent sets occurs.

**Repetitions and profiles.** The earlier source and current target witness each forbidden directed pair of old labels, including loops. First appearances cost at most $W$ in all, giving $r(cW-\alpha_m)\le W-\alpha_m$ and the stated cutoff only for positive denominator. Taking arbitrary lengths for fixed weights, then continuity and separation of the downward convex hull, gives the required marginals. The free ultrafilter construction enforces ordered adjacency and distinctness. The reverse construction by column images uses cofinite tails. Compactness combines finite distributions since coordinate events are clopen. No independence of samples is assumed.

Countably many finite unions approaching the supremum suffice for each essential union. This avoids taking a simultaneous uncountable union of null errors. Conditional expectations vanish on opposite measurable pieces of each edge. Centering gives inner product at most $-c^2$. The coordinate truncation error in the inner product is less than $c^2/2$, whereas equal signed prefix colors force nonnegative truncated inner product. Finite Boolean combinations give the claimed density bound. Local profiles are subsets of countable ordinals, so there are at most continuum many without any extra cardinal arithmetic assumption. Pullback preserves independence. Finite unions of generators missed by a given ultrafilter are still missed. Closing the list under nonempty finite intersections permits one common index for the whole layer.

**Forcing and amalgamation.** The projection argument gives finite intersection for the joint filters even with external forbidden sets. Singleton and adjacency tests give free last-coordinate images concentrating on the common height, with exactly the required common neighborhood trace. Intersecting the chosen ideals preserves this trace and avoids every image. For concatenation, the trace of an upper fiber supplies a countable positive witness. Only existence of such a witness is reflected, so there is no assumption that the trace itself belongs to its model. The predicate makes the tests absolute on $H_{\omega_2}$. The auxiliary membership-chain proof uses the full ideals in the larger structure instead.

I checked Asperó and Mota, `am.pdf`, arXiv:1712.07724v7, Definition 2.2 and Lemma 2.3, pp. 10–11. The internal system contains the requisite intersection. The displayed union is exactly the supplied amalgam. The report also verifies it directly. Old lower models have preimages by the shoulder and closure axioms. Equal-height maps fix intersections, so common points of two copies have the same preimage. Closure for higher old models follows by first passing to a model of their height containing the copying model. This uses no CH hypothesis from the surrounding theorem.

The master proof requires exactly the retained coloring and additional tuple in the dense-set witness. This excludes untested vertices. All new conflicts of equal full color are forbidden by finite unions in the same ideal. Lower layers are precisely those of the internal condition, with identical relation traces on tuples below each copied height. The upper layers stay unchanged. This proves predensity for arbitrary dense sets, also for an empty residual tuple. The analogous chain union works for `coloring.md`. The iteration uses only the localized version.

**Iteration and external premises.** I checked the following interfaces at statement depth and tested their applications.

- Shelah, `sh119.pdf`, Definition 2.1, p. 7 (1981), uses the opposite order. Extensions of a maximal antichain form a dense set, and an internal such extension has an internal witness. One master therefore confines all ordinal values of a proposed enumeration to a countable model. Kellner and Shelah, `sh905.pdf`, §1 p. 51 and [6] p. 75 (2010), state preservation of properness for countable support iterations of forced proper factors. The nontrivial and trivial branches both qualify.
- Mildenberger and Shelah, `ms.pdf`, Sh:951, Definition 2.12 p. 10, require both masters and the further extension equivalence. Closure under the two trace maps gives the equivalence already at every stronger condition. Directedness then gives equality of the two generic traces under the isomorphism. This supplies the conclusion of Shelah and Zapletal, `sz.pdf`, Sh:561, Definition 31 p. 109. The report correctly flags the switches of variables and the elementary-model reading. The poset tag and singleton side models ensure that any relevant regular ambient structure containing the poset has the smaller structure available. No ordinal separation stronger than the source assumes is used.
- Fact 32 on that page needs ground CH, countable support and the forced isomorphism condition at each stage. Its last conclusion is the $\aleph_2$ chain condition, also available for prefixes by padding. No bounding or diamond assumption from the other paper is imported.

I also checked the report's independent argument for this last conclusion. Pressing down and CH give a common initial part and isomorphic countable models with disjoint remaining coordinates. At successors the master and trace hypotheses transport decisions on the chosen names. Common well-ordered codes by subsets of $\omega_1$ fix shared objects in $H_{\omega_2}$, since a disagreement would be witnessed below the common height. The common poset name is fixed separately. Dense-set witnesses in the evaluated models return to the original models by deciding ground values. At limits the projected refinements are dense below the chosen prefix, and the master makes an internal witness available. Successive extensions preserve their earlier prefixes exactly. Countable supports in the models leave no unhandled tail beyond the supremum of their coordinates at that limit. Dense-set hits and decisions of membership yield both masters and symmetry. Joining the disjoint remaining supports contradicts the proposed antichain. This check addresses the ambiguity of the printed definition independently.

**Bookkeeping and conclusion.** Properness preserves $\omega_1$. Deciding antichains of size at most $\aleph_1$ bound the range of any proposed cofinal map from $\omega_1$ to the old $\omega_2$. In the GCH ground $(\aleph_2)^{\aleph_1}=\aleph_2$. The dense-set induction uses names for indices in the factor surjections, totalized off the relevant prefix. Mutual extension at each coordinate suffices at limits. The same bound counts graph names and yields $2^{\aleph_1}=\aleph_2$ at each stage. A schedule fixed before constructing the lists can process a list at its own stage. Only at the final regular length is bounded support of a whole graph name needed. The integer test is absolute, and the directed union of the scheduled generic coloring is total, proper and permanent.

The stated Gödel constructibility theorem and the ordinary set forcing theorem give both relative consistency directions from consistency of ZFC alone. The argument assumes neither a transitive model from mere consistency nor the Proper Forcing Axiom. I found no unsupported essential deduction or unacknowledged repair in either answer.

## Limits

I rely on the supplied constructibility theorem as stated and the standard mathematical background identified in the report. I did not verify the proofs behind the cited preservation statements, inspect Jech, or assess the Proper Forcing Axiom consequence, priority, unrelated source claims or later revisions. No correction to the frozen statements is a condition of either PASS. This is a grade of the specified source arguments. Durable filing, comparisons with any excluded standing text and native tier records are outside this examination.
