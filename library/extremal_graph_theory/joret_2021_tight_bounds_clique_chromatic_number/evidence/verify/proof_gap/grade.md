---
name: extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/grade
title: "Grade: second-cycle review of the account of a gap in the proof of Theorem 1 of Joret, Micek, Reed and Smid"
desc: |
  Pass for the second-cycle report on the account of a gap in the proof of
  Theorem 1, with the verdict refutation-failed accepted and no change to the
  page required; four defects of the assignment are resolved.
created: 2026-11-29T22:39:57Z
updated: 2026-11-29T22:39:57Z
---

# Grade: second-cycle review of the account of a gap in the proof of Theorem 1 of Joret, Micek, Reed and Smid

***

## Subject and independence

**Grader.** A grader working in a fresh context, commissioned for this grading
alone and given only its grading task. The grader did not write the report, the
page it reviews or the extraction the report read, and took no part in the
first cycle. It is distinct from the page's authors and from the reviewer.
Model: Claude Opus 5.5.

**Date of examination.** 2026-11-29 (UTC).

**What was graded.**

- The report:
  `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/review.md`.
- Its support file:
  `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/util/scripted_runs.py`.
- The assignment it answers:
  `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/assets/proof_gap/assignment.md`.
- The frozen extraction it read, the two files of
  `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/assets/proof_gap/extraction/`:
  `index.txt` and `01_e0610_problem.txt`.

Below, "the folder" is the report's folder,
`library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/`.

**Reviewed subject.** `wiki/problems/extremal_graph_theory/E0610/_index.md`
(Problem 610), the three paragraphs that begin "**The gap in the proof of
Theorem 1.**", "A run in which this happens" and "This is a gap in the proof",
as the page stood at its commit of 2026-11-29T22:02:20Z. As in the assignment,
the claim is called G1: what the three paragraphs assert, taken together.

**Rules graded by.** `docs/verification.md`, in full, and `docs/anatomy.md`,
section "Tiers", each as it stood at the same commit.

**External sources** (as the assignment's section 3.2 names them; each fetched
once, without credentials):

- G. Joret, P. Micek, B. Reed and M. Smid, *Tight bounds on the clique
  chromatic number*, Electronic Journal of Combinatorics 28(3) (2021), Paper
  P3.51, DOI 10.37236/9659, eight pages, from
  `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i3p51/pdf/`
  ("the journal edition").
- arXiv:2006.11353v1 (19 June 2020) and arXiv:2006.11353v2 (25 August 2021),
  from `https://arxiv.org/pdf/2006.11353v1` and
  `https://arxiv.org/pdf/2006.11353v2` ("v1", "v2").
- M. Molloy, *The list chromatic number of graphs with small clique number*,
  arXiv:1701.09133v2 (29 June 2018), 21 pages, from
  `https://arxiv.org/pdf/1701.09133v2` ("[Mo19] v2").

**Material read.** This grading task; the report, in full; its support file,
in full, and its output on a rerun; the assignment, in full; both extraction
files, in full; `docs/verification.md` at the commit, in full; `docs/anatomy.md`
at the commit, section "Tiers" and the list of the page's headings; for the
extraction check only, the full page at the commit; for the check of the
assignment's section 7 only, the first cycle's report, which is not filed with
the corpus; the journal edition, pp. 1--8; v1, pp. 3--10, and its first-page
arXiv stamp; v2, pp. 3--8, and its first-page arXiv stamp; [Mo19] v2, pp.
4--19, and its first-page arXiv stamp.

**The grader's exposures.** Each is recorded here. None is used in the
grader's own finding, which rests on the four PDF files read directly.

1. The tool harness placed two agent-instruction files in the grader's context
   unasked: an organisation-wide instruction file and the corpus repository's
   root instruction file. They hold general working rules, the repository's
   layout and its checks, and say nothing about Problem 610, the two papers or
   the step.
2. The full page at the commit, read for the extraction check: its front
   matter, Status and Source paragraphs, its Current assessment (including the
   page's own record of how and when the step was checked, where the run comes
   from, forum posts about the proof, the search scope and the remaining
   gaps), and its known results. This includes the page's standing for the
   problem.
3. The first cycle's report, which is not filed with the corpus, read for the
   check of the assignment's section 7. This includes its verdict and its
   findings.

## The assignment

**The seven items** of `docs/verification.md` "Independence and the
assignment":

1. *Refutation charge.* Present (section 1). It names concrete targets in both
   directions, including that the paragraphs claim "more than the run
   supports, or less than they should say", and says that agreement is not the
   goal.
2. *Claim, convention and consumed rows.* Present (section 2). The claim is
   the three paragraphs, with a summary that says it is not the claim. The
   conventions are right: the paragraphs' lemma and page numbers for the 2021
   paper are the journal edition's, those for [Mo19] are v2's, and the clique
   convention the assignment supplies is the one the page's Formulation fixes.
   "Consumed ledger rows: none" is right: the kept text names no native corpus
   claim, and the paragraphs rest on none.
3. *Exact subject.* Present (section 3.1): the page path, the three paragraphs,
   the freeze time, and the extraction's path, cut by a preparer distinct from
   the reviewer. The revision is named by its commit time, as convention 9
   requires of tracked text.
4. *Complete checklist and contract.* Present (sections 4.1 to 4.5). The
   grader compared each block with the rule page at the commit by exact text
   comparison. All five are identical character for character: 4.1 is the
   whole section "Report contract — void if any part is missing"; 4.2 the whole
   section "Audit checklist — the canonical failure modes"; 4.3 and 4.4 the
   whole Erdos-specific subsections "Whole-claim report" and "Audit checklist";
   4.5 the two named paragraphs of "Grading and claim standing" and the named
   paragraph of "Durable reports and current standing". Nothing is shortened or
   changed.
5. *Durable home.* Present (section 5), with instructions to keep reasoning,
   code and inputs with the report and temporary work in scratch.
6. *Dependency standing.* Present (section 6); no corpus claim is consumed.
7. *Second cycle.* Present (section 7). Its fidelity is ruled below.

**Exclusions.** The assignment carries no private plans, motivating narrative,
advocacy, sibling verdicts or unrelated approach information. Its description
of the subject is neutral: it says what the paragraphs say and asks whether it
is correct.

**Facts it states about the subject.** Checked against the sources: the
editions, their dates (the arXiv stamps read 19 June 2020, 25 August 2021 and
29 June 2018), their page counts, and the clique convention are right. Two
points:

- Section 2 calls the run "a two-step run". The paragraphs describe the first
  two steps of a call that does not stop there: after the second step $B_b$
  and every $B_u$ hold within distance 2 of $v$. The phrase is a slight
  misdescription and harmless, as the report says.
- Section 3.2 gives the journal pages of [Mo19] as 264--284, while the 2021
  paper's reference [11] gives 234--264 (journal edition p. 8, v2 p. 8, v1
  p. 10). The four sources cannot settle which is right. Reference details are
  outside the claim (assignment, section 2), so this has no effect.

**Section 7.** The seven attacks it lists are each found in the first cycle's
report and are stated neutrally, without their results; the section gives no
finding or verdict. One phrase leans: item 7, "three ways one might try to
repair the proof", hints at the direction of the first cycle's result. It is
ruled immaterial under "Independence and exposure ruling".

The list is not complete. The first cycle's report also:

- checked its own statement's account of the two papers at the same passages
  the paragraphs cite: the lemma correspondences, the log line and its index
  set ([Mo19] v2 p. 10), the size bound, Remark (1) on p. 7, why membership
  holds in Molloy's setting ([Mo19] v2 pp. 4--5), and the 2021 paper's p. 6
  remark with its pointer to the "10th and 11th line";
- raised the order of the root calls against the least label of $v$, using the
  journal edition p. 5, [Mo19] v2 p. 13 and the quantifier of the paper's
  Lemmas 7 and 8;
- assessed consequences: the per-line budget at the step where the list
  product is 1, the clique chromatic number of the graph, Corollary 2's route
  through Theorem 1, and the step's consistency with Lemma 6.

Section 7's sentence "The first cycle did not have the page's wording, so every
statement the paragraphs make in their own words about the two papers and about
what the run shows is a surface it did not attack" is therefore wrong in
substance. The wording differs, but the facts checked and the passages read are
largely the same. This is an assignment defect (D1 below).

## The extraction

**Method.** The grader aligned `01_e0610_problem.txt` with the page at the
commit, line by line. Every line of the extraction that is not a cut marker
equals a line of the page, in the page's order. Each of the five markers stands
for one contiguous block of whole lines. There is no unmarked gap and no changed
line. `index.txt` describes the file correctly.

**What the cuts removed.**

1. After the first front-matter line: the page's `name` field.
2. After the `title` field: the rest of the front matter (the description,
   which states the page's view of the gap, the tags, the status and claim
   fields and the timestamps), the navigation links, the Statement,
   Formulation, Status and Source paragraphs, and the bold "References." label.
   The marker names everything except that label line.
3. After the [JMRS21] entry: six reference entries that the kept text does not
   cite.
4. After the [Mo19] entry: two more reference entries, the Formalization
   paragraph, the "Current assessment" heading, and the seven paragraphs of
   that section that precede the subject.
5. After the third paragraph: the paragraph that follows it (where and when the
   page's author checked the step, where the run comes from, forum posts about
   the proof, and whether a repair is known), the Search scope, Remaining gaps
   and Known results, and the generated library links.

**Cut text the review needed.** None. One cut item bears on how the claim is
read: the Formulation's clique convention, which the assignment's section 2
supplies accurately. The description and the Status paragraph restate the
claim's conclusion as the page's standing. The Current assessment's earlier
paragraphs include a reading-depth sentence on the step. The paragraph after
the subject and the Remaining gaps record the page's own check and the run's
provenance. All of this is standing, review-report or provenance text, and the
cut is right to exclude it.

**Kept text a reviewer should not have had.** None of substance. The three
paragraphs lie inside the page's Current assessment section, which item 3 lists
among text that does not travel; they are the claim, so they must travel, and
the section's heading and other paragraphs were cut. The two kept reference
entries are there for the keys, as the assignment says. The [Mo19] entry says
that a forum thread's post of 18 May 2026 points to the paper and that the page
reads it in its second arXiv version; the [JMRS21] entry links corpus cards.
None of this carries standing, a verdict or anything about the gap, and the
report uses none of it.

## Assignment defects

**D1. Section 7 omits first-cycle attacks.** Described under "The assignment".
The report does not disclose it and could not: the reviewer was rightly denied
the first cycle's report. It is a defect of item 7. The reviewer's handling was
sound given what it had: it named its attacks and explained their difference
from the seven listed. Relative to the first cycle's report, that explanation is
wrong for some attacks. The defect is resolved by the grader's disjointness
ruling under "Contract, part by part". It does not leave the verdict
unsupported, because the verdict rests on attacks that are each correct, and
each load-bearing sentence either has a structurally different attack or is a
citation or elementary fact that a direct reading checks completely.

**D2. A leaning phrase in section 7, item 7.** A defect of neutrality, minor.
Ruled immaterial by the content test below.

**D3. "A two-step run" (section 2).** Disclosed by the report. A slight
misdescription of the subject. The reviewer's handling was sound: it checked
that the call continues (W1, path D). No effect on the verdict.

**D4. [Mo19]'s journal pages (section 3.2).** Disclosed by the report. Not
resolvable from the four sources and outside the claim. No effect.

No other defect was found. The report's further note, that sections 4.1 to 4.4
copy the rule page word for word, is confirmed, and section 4.5 is exact too.

## Contract, part by part

**Subject block.** Present. It gives the reviewer's role, independence facts
and model; the assignment's path; the subject's path and freeze time, read
through the named extraction; the claim's scope and conventions; the external
sources; the date; and the support program's path, what it does and its exact
rerun command. A short verdict paragraph precedes it, while the contract says a
report opens with its subject block. This hides or removes no part and is a
point of form only.

**Independence section.** Present. It records how the reviewer was separated
from authorship, the allowed material and what was actually read with its
depth, that the subject read is the frozen text by the extraction's
construction, and two exposures. It does what the contract asks.

**Restatement.** Present. It restates the relevant parts of both proofs and
then G1 in the reviewer's own words, with the run's existential quantifiers
against the universal lemma, the scope conditions (the range of $\varepsilon$,
large $\Delta$, the labelling) and the clique convention. Checked against the
sources below; it is accurate.

**Checklist.** Present and complete: all ten Erdos items, all seven shared
canonical failure modes and all twelve named patterns, each with an explicit
verdict and a reason for each one marked not applicable; the two neighbouring
disciplines are addressed. One harness note is wrong in detail (ruled below);
the verdict it supports stands.

**Weakest steps.** Present: W1 (a failure at the second step against a count of
runs of at least $2n$ steps), W2 (a root call at $b$ against the least label of
$v$) and W3 (the range of $\varepsilon$ behind "$\Delta$ large"). Each is
rederived with how it composes with the argument. These are the right three:
they are where the run's bearing on the proof could fail.

**Strongest attack.** Present: a scope attack in three legs, each shown to
fail. Sound.

**Premises.** Present: no corpus claim consumed; each source with its interface
and reading depth; the assignment's assumption, with a note on the fit of the
2021 paper's "10th and 11th line" pointer; the reviewer's own assumptions;
batch order. Complete.

**Finding on each asserting sentence.** Present. The grader segmented the
three paragraphs itself: the bold heading, seven sentences in the first
paragraph, twelve in the second and three in the third. Each has a finding
(S1.1--S1.7, S2.1--S2.12, S3.1--S3.3), and the heading is ruled to assert
nothing on its own.

**Verdict and limitations.** Present. The verdict is written in full, with four
limitations and two optional clarifications.

**How the attacks differ from the first cycle's.** Present. It names eight
attacks, gives a reason why each is new, describes the computational route and
says where no different attack was possible.

**Ruling on disjointness.** Checked against the first cycle's report, which is
not filed with the corpus.

- *Structurally different:* A2 (v1, which the first cycle did not read, and the
  three-edition comparison behind S2.12); A5 ([Mo19]'s Section 4, which the
  first cycle did not use); A6 (a proof that a shared non-Blank color on
  adjacent vertices needs a triangle through the centre of the later
  recoloring, a different statement from the first cycle's invariant
  argument); A7 (the range of $\varepsilon$, which the first cycle did not
  analyse); the witness run under flaw-ordered root calls (path C); the
  continuation to $2n$ steps (W1, path D); the reading of S2.10; and the
  computational route (scripted outcomes at an exact parameter point, against
  the first cycle's enumeration of first-step outcomes on small instances).
- *The same checks made again:* most of A1 (the same passages checked for the
  same facts); A3's argument, though not its witness run; A4's per-line budget
  point, though not its bridge to $2n$ steps; and A8, apart from the
  re-derivation of the p. 4 argument and the reading of step 1 as a rare event
  of Lemma 6(a) at $b$. These count as one route tested twice.
- *Where no different attack exists.* For sentences that only report what a
  cited page says (S1.2's lemma correspondences, S1.3, S1.4, S1.6 and S3.3),
  the check is to read the cited page, and that check is complete in itself.
  The same holds for S3.1's clique chromatic number, settled by an explicit
  2-coloring and the existence of a maximal clique. A second reading is the
  same route, and that is acceptable here. The report should have said so, as
  the assignment allowed, instead of counting A1 and A8 as new.
- *Every other load-bearing sentence* (S1.5, S1.7, S2.4 to S2.12 and S3.2) has
  at least one structurally different attack.

So the second-cycle requirement is met. A reliability argument that relies on
both cycles may count as distinct coverage only the attacks listed above as
structurally different.

## Independence and exposure ruling

**The reviewer is independent.** It worked in a fresh context, given the
assignment and a commissioning message of paths and working rules, took no
part in writing the page, either paper or the first cycle's review, and
disclosed its model.

**Exposure 1: two agent-instruction files placed in context by the harness.**
They hold general working rules and say nothing about the subject. Nothing in
the report could only have come from them, and no attack's direction follows
them. Immaterial.

**Exposure 2: a one-sentence description of the subject in the commissioning
message.** It repeats what the assignment's first section says. Immaterial.

**Background knowledge.** The reviewer knew of both papers and recalls no
earlier discussion of a gap. Every statement in the report traces to the four
sources and the extraction.

**Undisclosed exposure.** None inferred. A3 parallels a point in the first
cycle's report, but it is the natural question raised by the paragraph's
"when $v$ has the least label" and by the assignment's attack 2, its argument
uses only the two papers, and its witness run is new. A4's budget point follows
from [Mo19] v2 pp. 11--12 and the run. Nothing in the report could only have
come from the first cycle's report or from the page's cut text.

**The leaning phrase of D2.** The report says nothing about repair; its charge
and the strength of its conclusions follow the assignment's section 1 and the
sources. Immaterial.

## The grader's own finding

The grader read the papers at the step and checked every asserting sentence.

**First paragraph.**

- S1.1. The proof of Theorem 1 runs from "Proof of main theorem" on p. 3 to the
  end mark on p. 7 of the journal edition. P. 4 defines $L^v_u$ as the colors
  of $\mathcal C_u=\{1,\dots,q\}$ not on $N(u)-N(v)$, with Blank, and says that
  each $u$ draws from it uniformly; p. 5 calls this "the only modification"
  (journal edition, p. 5). Correct.
- S1.2. The journal edition labels its Lemma 7 "Lemma 8 in [11]" (p. 6) and its
  Lemma 8 "Lemma 9 in [11]" (p. 7). Lemma 7 also takes $\sigma_0$ and $f$,
  which are fixed for a call. Correct.
- S1.3. [Mo19] v2 p. 10: the call writes, before the recoloring, an index into
  $\mathcal B(\mathcal L)\cup\mathcal Z(\mathcal L)$, the assignments from the
  lists set at the call for which $B_v$ or $Z_v$ holds. P. 11, item (b), bounds
  the index by $|\mathcal B|+|\mathcal Z|<2\Delta^{-4}\Lambda_i$, where
  $\Lambda_i$ is the number of assignments; p. 12 uses the same bound. Correct.
- S1.4. [Mo19] v2 p. 7, Remark (1), says this. Correct.
- S1.5. In [Mo19] colors come from the lists and Blank is the only color two
  neighbours may share (v2 pp. 4--5), so a colored $u$ carries a color of
  $\mathcal C_u$ absent from $N(u)$, which lies in $L_u$. Correct.
- S1.6. Journal edition p. 6: the list-invariance remark "remains true by the
  very definition of $L^v_u$". Counting lines in [Mo19] v2 p. 11, lines 10 and
  11 of the proof of Lemma 8 are exactly the triangle-free invariance remark
  the 2021 paper points to. Correct.
- S1.7. No passage of the journal edition, v1 or v2 checks membership. Two
  adjacent $u,w\in N(z)$ draw independently from lists that ignore $N(z)$, so
  they may share a color; the paper's own p. 4 remark contemplates
  monochromatic cliques inside the recolored neighbourhood. Correct.

**Second paragraph.** Degrees: $\deg b=\Delta$, $\deg x=\Delta-q+1$,
$\deg u=q+2$, $\deg v=\Delta-q$. Since $N(v)\cap N(u)=\emptyset$ and
$N(b)\cap N(u)\cap N(x)=\emptyset$, the maximal cliques are exactly the
triangles $\{b,u,x\}$ and the edges $\{v,u\}$. In the all-blank coloring
$\sum_c|T_{b,c}|=q\Delta>\tfrac1{10}L(q+1)$, so $Z_b$ holds. At the first step
$N(x)\setminus N(b)=\{b\}$ and $N(u)\setminus N(b)=\{b,v\}$ are blank, so all
lists are full, and the stated outcome needs only $\Delta-q\ge q$. Every maximal
clique contains $b$ or $v$, so it is a partial clique coloring. Afterwards every
$|L_w|=1<L$, $\operatorname{dist}(b,v)=2$, and in Molloy's order ([Mo19] v2
p. 6) $B_v$ comes first when $v$ has the least label. For $u\in U$,
$N(u)\setminus N(v)=X\cup\{b,v\}$ carries all $q$ colors, so $L^v_u$ is
$\{\text{Blank}\}$; the erased coloring is outside these lists; and on the only
assignment, all-blank, $|L_v|=q+1\ge L$ and every $T_{v,c}$ is empty, so neither
flaw holds and the indexed set is empty. With $X$ fixed, the state after the
second step is the same for every coloring of $U$ that uses all $q$ colors. The
reconstruction therefore fails, and the count's justification fails with it.
v1 (pp. 5, 7, 8) and v2 (pp. 4, 6, 7) have the same definition, the same index
set and the same remark. Every sentence is correct.

**Third paragraph.** Coloring $b$ and $v$ with 1 and $X\cup U$ with 2 is a
clique coloring, and one color fails because a maximal clique exists, so the
clique chromatic number is 2. Nothing in the run shows that the algorithm fails
to stop. The p. 4 argument is sound, and every coloring of the run is a partial
clique coloring; at the second step a flaw at $v$ after the recoloring has
probability 0, which agrees with Lemma 6. The proof of Corollary 2 (pp. 2--3)
applies Theorem 1 and gives no other route. Every sentence is correct.

**Attacks of the grader's own**, none of them made in the report:

- *Sequential recoloring.* Algorithm 1 (p. 5) colors $N(v)$ one vertex at a
  time. Since $L^v_u$ depends only on colors outside $N(v)$, which the loop
  never changes, the draws are independent and uniform as S1.1 says, and the
  first step's outcome has probability $(q+1)^{-\Delta}>0$. The attack fails.
- *The count's scope in $n$.* Theorem 1 covers every graph with
  $\Delta\ge\Delta_\varepsilon$, whatever its order; the run's graph has
  $n=\Delta+2$. The inequalities of [Mo19] v2's proof of Lemma 9 (p. 12) need
  $n\log_2(q+1)+O(n)<\tfrac43 n\log_2\Delta$, true for large $\Delta$ at every
  $n$, and $2n\Delta\log\Delta<\Delta^{n/6}$, true for $n\ge\Delta$ and large
  $\Delta$. So Lemma 8 claims its bound for this graph, and the run does not
  sit in a corner the count could exclude. The attack fails.
- *The 2021 paper's own budget.* The journal edition's Lemma 8 (p. 7) defines
  $\Lambda_i$ with the lists $L^{v(f_i)}_u$. At the second step all are
  $\{\text{Blank}\}$, so $\Lambda=1$ and $2\Delta^{-4}\Lambda<1$ in the paper's
  own terms, not only in [Mo19]'s. This supports S2.11.
- *A weaker reading of Lemma 7.* If "reconstruct the first $t$ steps" meant
  recovering the colorings $\sigma_1,\dots,\sigma_t$ rather than the random
  bits, it would still fail: outcomes with identical
  $(\sigma_0,\sigma_2,f,H_2)$ have different $\sigma_1$. The attack fails.
- *The report's harness note.* The checklist says that "A $U$ coloring missing
  a color fails the bad-step legs". A probe shows otherwise (below): at the
  report's parameter point a coloring of $U$ missing one or two colors still
  leads to $B_v$ and passes every bad-step leg, since $|L_v|\le3<L$, and one
  missing three or more fails the "next flaw is $B_v$" leg instead. As a side
  result, more colorings of $U$ collapse to one state than S2.10 counts; S2.10
  is still true, because it speaks only of colorings that use all $q$ colors.

**Attacks the report says failed.** Each was checked against the sources: the
three legs of the strongest attack; W1 (after the second step, $B_b$ and every
$B_u$ hold within distance 2 of $v$, and the stated outcomes recreate the state
after the first step); W2 (neither paper fixes the root order: journal edition
p. 5, [Mo19] v2 pp. 7 and 13; Lemma 8 holds "For any partial clique colouring
$\sigma$ and any flaw $f$ of $\sigma$", journal edition p. 7; and in path C,
$Z_b$ is the least flaw after $U$ is colored with one color); W3 ([Mo19] v2
assumes $\varepsilon<1$ on p. 4 and uses it on p. 8); and A2, A5, A6 and A7.
A2's two textual differences are real: v1 has "least such flaw" where the later
editions have "first such flaw" (p. 5), and v1 counts "12 such occurrences in
part (a)" (p. 7). A5 is right: [Mo19]'s Section 4 draws uniform partial color
assignments whose color classes are independent sets (v2 p. 14), so its
membership claim (pp. 18--19) does not carry over. A6's proof is right; the
case where the partner $u$ is the centre $z$ itself also gives the
contradiction, since $z\in N(w)\setminus N(z)$.

**The report's program.** `scripted_runs.py` in the folder's `util/` computes
what the report says. Its comparisons with $L$ are exact: both sides are
nonnegative, so raising them to the fourth power keeps the order. Its $Z$ sum,
taken over blank neighbours, equals $\sum_{c\in L_w}|T_{w,c}|$ after exchanging
the order of summation. Its step lists count the centre in
$N(u)\setminus N(\text{centre})$, as they should. In path D it evaluates the
next flaw at the centre of the innermost call. The leg "the per-line bound
$2\Delta^{-4}\Lambda$ is below 1" follows from the leg $\Lambda=1$ checked just
before it, so it adds nothing; this is harmless. Rerun as stated, it printed 49
passing checks and "all checks passed", with exit status 0, as the report
records.

**The grader's program.** `util/grader_probe_legs.py` in the folder loads the
report's `scripted_runs.py` from the same folder as a module, applies first
steps in which $X$ gets all $q$ colors and $U$ misses $k$ of them
($k=1,2,3,5$), records the next flaw, and runs the report's bad-step checks
whenever that flaw is $B_v$. It exits 1 unless the cases with $k=1,2$ reach
$B_v$ with no failing bad-step leg and those with $k=3,5$ reach $B_b$. Rerun
from the repository root:

```sh
nice -n 19 python3 -I library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/util/grader_probe_legs.py
```

On 2026-11-29 it printed "all cases as expected" with exit status 0. The
grader's exact comparisons of the assignment with the rule page and of the
extraction with the page read text at a commit, which a retained check may not
do, so they are not kept; their method is stated above.

**Conclusion.** The three paragraphs are correct about what each paper says and
what its proof uses, about the run, and about what the run does and does not
show.

## Rulings on the report's findings and limits

**Verdict.** Refutation-failed: upheld.

**Sentence findings.** Each of S1.1 to S3.3 is upheld. On the report's notes:

- The heading asserts nothing on its own: agreed. What it announces is asserted
  by S1.7 and S3.1, which are graded.
- S1.2 omits $\sigma_0$ and $f$: agreed that the sentence is still accurate.
- S2.1 needs $\varepsilon$ in the proof's range: agreed; "$\Delta$ large" for
  fixed $\varepsilon$ in that range is enough, and no sentence is false
  without a stated range.
- S2.2 is a construction: agreed. It belongs to the claim only in that the
  graph must exist with $U$ able to carry all $q$ colors, that is
  $\Delta-q\ge q$, which holds for large $\Delta$ and is covered by the
  findings on S2.5 and W3.
- S2.10: agreed that it is correct when "final" means after the second step,
  the reading its context gives, and that it remains true for the whole call
  only with the later random choices fixed. "Final" is imprecise, because the
  call does not stop there, but the sentence is not wrong. The optional
  rewording is acceptable and not required.
- S2.11 leaves implicit the bridge from a second-step failure to runs of
  $2n$ steps: agreed, and the bridge holds (W1, A4). The grader adds that the
  count is claimed for this graph's order and that the 2021 paper's own
  $\Lambda$ is 1 at the step.

**Checklist verdicts.** Upheld, with one correction. Under "A harness leg with
no failing input is decoration", the failing input the report names for the
bad-step legs is wrong: a coloring of $U$ missing one or two colors passes
them. The verdict "pass" stands, because each leg does have a failing input: a
step where $X$ misses a color, so that some $L^v_u$ is not
$\{\text{Blank}\}$, fails the list leg; a regular step fails the
erased-coloring leg; and a coloring of $U$ missing three or more colors, like
the negative control, fails the "next flaw is $B_v$" leg. This is a defect in a
reproducibility note about the support program, which is cited only as a check
of derivations. It does not touch the verdict.

**Weakest steps, strongest attack, A1 to A8.** Upheld as mathematics. The
claims that A1, A3, A4 and A8 are new are partly overruled (see "Ruling on
disjointness").

**Computational route.** Upheld: its primitive differs from the first cycle's
computation.

**"Part where no structurally different attack was possible".** Upheld for the
arithmetic of the two steps, and extended by the grader to the citation
sentences and S3.1's coloring.

**Premises.** Upheld. Assumption 1's note on the "10th and 11th line" is right:
the grader counted the lines. Assumption 2 is sound.

**Limitations.** Each is upheld. (1) The review is focused and carries no tier.
(2) The journal edition of [Mo19] was not read; this rests on the assignment's
assumption. (3) Lemma 6's proof was not verified; S3.2 needs only that the run
is consistent with Lemma 6, not that Lemma 6 is true. (4) The program covers one
parameter point; the general claims rest on derivations the grader checked.
None of them leaves the verdict unsupported.

**Optional clarifications.** The rewording of S2.10 is acceptable and not
required. A stated range of $\varepsilon$ is not required.

**Notes on the assignment.** The rule copies are confirmed exact. The
discrepancy in [Mo19]'s journal pages is outside the claim and cannot be
settled from the four sources. "A two-step run" is a harmless misdescription.
All upheld.

## Disagreements with the report

1. **Disjointness.** The report counts A1, A3, A4 and A8 as new. Against the
   first cycle's report, most of A1, A3's argument, A4's budget point and most
   of A8 repeat its checks. The cause is the assignment's section 7 (D1), not
   the reviewer.
2. **Assignment defects.** The report finds no defect in section 7. There is
   one (D1), which the reviewer could not have seen.
3. **The harness note.** The report names a failing input for the bad-step legs
   that does not make them fail.
4. **Form.** The report opens with a verdict paragraph before its subject
   block. This is minor.

There is no disagreement on the mathematics, on any sentence finding, or on the
verdict.

## Grade

**Pass.** Every part of the contract is present and does what the contract
asks, and the reviewer's independence record holds. The faults found are the
disjointness claims that D1 caused, the harness note and the point of form.
They are resolved above and do not void the report. None of the assignment's
defects leaves the verdict unsupported.

**Verdict accepted: refutation-failed.** Here, as the assignment's section 4.5
defines it, this means that the three paragraphs survived the commissioned
attacks: no asserting sentence was shown false, and neither paper was shown to
justify the step.

**Page change.** The grade calls for no change to the page. If the page's
authors want the clarification the report offers, the sentence

> With $X$ colored in one way, every coloring of $U$ that uses all $q$ colors
> leads to the same final coloring and the same sequence of flaws.

may become

> With $X$ colored in one way, every coloring of $U$ that uses all $q$ colors
> leads to the same coloring after the second step and the same sequence of
> flaws.

The verdict holds for the page with or without this change.

This is a focused review, and the grade asserts no tier.

## Accepted judgment

The grade accepts that the three paragraphs are right. The 2021 paper's proof
of Theorem 1 adapts Molloy's algorithm and checks that the new lists do not
change during a recoloring step. It does not check that the coloring a step
erases is an assignment from those lists, and that coloring need not be one.
The run on the explicit graph is a run of the paper's algorithm with the stated
properties. In it, the log cannot record what the second step erases, so the
reconstruction lemma (the paper's Lemma 7) fails for that run, and the count of
its Lemma 8 is not justified as written. Both arXiv versions have the same
step. The run's graph has clique chromatic number 2, so the run is not a
counterexample to Theorem 1, and it does not contradict Lemma 6 or the fact
that every recoloring leaves a partial clique coloring. The paper proves
Corollary 2 only through Theorem 1.

The grade concerns one step of one published proof, as these three paragraphs
describe it. It does not say that Theorem 1 or Corollary 2 is true or false,
that the rest of the proof is sound (Lemma 6's proof and the completion lemma
were not verified), or that the proof cannot be repaired. It does not cover the
page's other text, such as its status, search and provenance paragraphs, the
reference entries' bibliographic details, or the journal edition of Molloy's
paper. It asserts no tier. A reliability argument that relies on both review
cycles may count as distinct coverage only the attacks listed as structurally
different under "Ruling on disjointness".
