---
name: extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/review
title: "Second-cycle review of the gap paragraphs of Problem 610"
desc: |
  The reviewer's second-cycle report of 2026-11-29 on the three paragraphs of
  the Problem 610 page that describe a gap in the published proof of Theorem 1:
  verdict refutation-failed, with a finding on each asserting sentence and
  three notes on its assignment.
created: 2026-11-29T22:39:57Z
updated: 2026-11-29T22:39:57Z
---

# Second-cycle review of the gap paragraphs of Problem 610

***

Verdict: **refutation-failed**. The three paragraphs survived every attack
below. No asserting sentence was found false, and the published proof was not
found to justify the step.

## Subject and independence

**Reviewer.** An independent reviewer working in a fresh context, commissioned
for this review alone. The reviewer was given the assignment named below and a
commissioning message that carried only paths and working rules. The reviewer
took no part in writing the problem page, either paper or the first-cycle
review, and has not seen the context in which the page was written. Model:
Claude Opus 5.5.

**Assignment.**
`library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/assets/proof_gap/assignment.md`.

**Frozen subject.** `wiki/problems/extremal_graph_theory/E0610/_index.md`
(Problem 610), the three paragraphs that begin "**The gap in the proof of
Theorem 1.**", "A run in which this happens" and "This is a gap in the proof",
as the page stood at its commit of 2026-11-29T22:02:20Z. The page was read only
through the supplied extraction,
`library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/assets/proof_gap/extraction/01_e0610_problem.txt`,
with its index `.../extraction/index.txt` in the same folder.

**Claim and conventions.** The claim G1 is what the three paragraphs assert,
taken together (assignment, section 2). A clique is an inclusion-maximal
complete subgraph with at least two vertices. Lemma and page numbers given for
[JMRS21] are those of its journal edition. Page numbers given for [Mo19] are
those of its second arXiv version.

**External sources** (the versions this review relies on):

- G. Joret, P. Micek, B. Reed and M. Smid, *Tight bounds on the clique
  chromatic number*, Electronic Journal of Combinatorics 28(3) (2021), Paper
  P3.51, DOI 10.37236/9659, eight pages; the journal's PDF from
  `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v28i3p51/pdf/`.
  Called "the journal edition" below.
- The same paper, arXiv:2006.11353v1 (19 June 2020) and arXiv:2006.11353v2 (25
  August 2021), from `https://arxiv.org/pdf/2006.11353v1` and
  `https://arxiv.org/pdf/2006.11353v2`. Called "v1" and "v2" below.
- M. Molloy, *The list chromatic number of graphs with small clique number*,
  arXiv:1701.09133v2 (29 June 2018), 21 pages, from
  `https://arxiv.org/pdf/1701.09133v2`. Called "[Mo19] v2" below.

**Date of examination.** 2026-11-29 (UTC).

**Independent reasoning and code.** The reasoning is in this report. One
support program checks the new derivations of attacks A3 and A4 at one
parameter point:

- `library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/util/scripted_runs.py`.
  It builds the paragraphs' graph with $\Delta=100$, $\varepsilon=1/2$ and
  $q=32$, and steps the algorithm through chosen outcomes. At each step it
  checks that the outcome is allowed by the step's lists, so it has positive
  probability. It evaluates every flaw from the definitions to find the flaw
  the algorithm takes next. All comparisons with $L=\Delta^{1/4}$ are exact
  integer comparisons. It checks the paragraphs' run (path P), the run under
  flaw-ordered root calls (path C), a continuation to at least $2n$ steps
  (path D), and a negative control. It prints one line per check and exits 1
  if any check fails. Rerun from the repository root:

  ```sh
  nice -n 19 python3 -I library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/util/scripted_runs.py
  ```

  It needs only the Python standard library and runs in a few seconds. On
  2026-11-29 it printed 49 passing checks and "all checks passed", with exit
  status 0.

**Allowed material.** The assignment; the two extraction files; the four PDF
files above, each fetched once without credentials; and `docs/verification.md`
(in full) and `docs/anatomy.md` (section "Tiers") at the subject's commit,
through the two `git show <commit>:<path>` commands the assignment allows.

**Material actually read.**

- The assignment, in full.
- Both extraction files, in full.
- `docs/verification.md` at the commit, in full.
- `docs/anatomy.md` at the commit: section "Tiers" in full. The command prints
  the whole page. Of the rest, the reviewer saw only the page's front matter
  and opening lines, which the tool displayed as a preview, and the list of the
  page's headings.
- The journal edition: pp. 1–8, every page.
- v1: pp. 1–10, every page. v2: pp. 1–8, every page.
- [Mo19] v2: pp. 1–21, every page. Section 3 (pp. 4–13) was read closely,
  Section 4 (pp. 13–19) closely at the recoloring and termination steps, and
  the rest at reading pace.

**Unchanged subject.** By the assignment's construction, the extraction is the
page's frozen text at the commit, with whole lines removed and each removal
marked. The reviewer read no other copy of the page. So what was read is the
frozen text of the three paragraphs.

**Exclusions and exposure.** The reviewer made no web search and contacted no
one. No other file of the corpus was listed, searched or read, and no git
command other than the two allowed ones was run. Two things are disclosed:

- The tool harness put two agent-instruction files into the reviewer's context
  without being asked: an organisation-wide instruction file and the corpus
  repository's root instruction file. Both hold general working rules, the
  repository layout and check commands. Neither says anything about Problem
  610, the two papers, the step or any review of it.
- The commissioning message described the subject in one sentence ("a page of
  a mathematics corpus says, in three paragraphs, that the published proof of
  a 2021 theorem is incomplete at one step, and describes a run of an
  algorithm to show it"). The assignment already says the same.

The reviewer knew of both papers from general background. It recalls no
earlier discussion of a gap in this proof.

## Restatement

**What the 2021 proof does** (journal edition, pp. 3–7). Set
$q=\lfloor(1+\varepsilon)\Delta/\log\Delta\rfloor$ and give every vertex the
palette $\{1,\dots,q\}$. Blank means uncolored. A *partial clique coloring*
leaves no maximal clique monochromatic in a color other than Blank (p. 3).
For a coloring $\sigma$, let $L_w$ be Blank together with the colors that do
not appear on $N(w)$. Let $T_{w,c}$ be the set of blank neighbours $y$ of $w$
with $c\in L_y$, for $c\neq$ Blank. The flaws are $B_w:|L_w|<L$ and
$Z_w:\sum_{c\in L_w}|T_{w,c}|>\tfrac1{10}L|L_w|$, with
$L=\Delta^{\varepsilon/2}$ (pp. 3–4).

The algorithm FIX$(f,\sigma)$ (Algorithm 1, p. 5) recolors $N(v)$ for
$v=v(f)$. It then repeatedly calls FIX on the next flaw $B_w$ with
$\mathrm{dist}(w,v)\le2$ or $Z_w$ with $\mathrm{dist}(w,v)\le3$. The one
change from Molloy is in the recoloring: $u\in N(v)$ draws uniformly from
$L^v_u$. This list is Blank together with the colors that do not appear on
$N(u)\setminus N(v)$ (p. 4). The flaw order is Molloy's: every $B$ before
every $Z$, each kind by vertex label ([Mo19] v2, p. 6).

Termination rests on three lemmas:

- Lemma 6 bounds the probability of a flaw at $v$ after the recoloring, and so
  bounds the sets $\mathcal B(\mathcal L)$ and $\mathcal Z(\mathcal L)$ of
  assignments from $\mathcal L=\{L^v_u\}$ under which $B_v$ or $Z_v$ holds.
- Lemma 7 is the reconstruction lemma.
- Lemma 8 is the count: the probability of at least $2n$ recoloring steps is
  at most $\Delta^{-n/2}$, for any partial clique coloring and any flaw of it.

The paper says these three lemmas carry over from Molloy's with the lists
replaced (pp. 5–7).

**What Molloy's proof does** ([Mo19] v2, pp. 9–12). When a call starts, the
log stores the coloring of $N(v)$ that the step is about to overwrite. It
stores it as an index $\ell$ such that the coloring is the $\ell$-th member of
$\mathcal B(\mathcal L)\cup\mathcal Z(\mathcal L)$, the assignments from the
current lists for which a flaw at $v$ holds (p. 10). The reconstruction
(Lemma 8, p. 11) recovers the overwritten coloring from that index. It uses
the fact that the lists do not change during the step, which Molloy derives
from triangle-freeness. The count (p. 11, item (b), and the proof of Lemma 9,
p. 12) budgets each index line at fewer than $2\Delta^{-4}\Lambda_i$ values,
where $\Lambda_i$ is the product of the list sizes at step $i$.

**What G1 asserts, in the reviewer's words.**

1. *About the papers.* The 2021 proof is Molloy's FIX with the one change
   above. The paragraph cites its termination lemmas correctly against
   Molloy's. Molloy's log stores the overwritten coloring as an index into the
   flawed assignments from the current lists, and the count rests on that set
   being smaller than $2\Delta^{-4}$ times the number of assignments. Molloy's
   Remark (1) says the probability lemma is used on the coloring that was
   there before the recoloring. In a triangle-free graph that coloring is an
   assignment from the lists because the coloring is proper. The 2021 paper
   checks that the new lists do not change during a step. It does not check
   that the overwritten coloring is an assignment from them, and in general it
   is not: two adjacent vertices colored in one earlier step can share a
   color.
2. *The run.* Fix $\varepsilon$ in the proof's range and let $\Delta$ be large.
   The graph is as follows: $X$ is independent with $q$ vertices, $U$ is
   independent with $\Delta-q$ vertices, $X$ and $U$ are completely joined, $b$
   is joined to $X\cup U$, and $v$ is joined to $U$. Its maximum degree is
   $\Delta$. Its cliques are the triangles $\{b,u,x\}$ and the edges $\{v,u\}$.
   Take the call FIX$(Z_b,\text{all-blank})$ and give $v$ the least label.
   With positive probability the first step colors $X$ with all $q$ colors and
   $U$ with all $q$ colors. Then $B_v$ is the flaw taken next, and every
   $L^v_u$ is $\{\text{Blank}\}$, so the second step blanks $U$. The coloring
   it overwrites is not an assignment from those lists. The indexed set is
   empty. For a fixed coloring of $X$, all colorings of $U$ that use all $q$
   colors give the same coloring after step 2 and the same flaws. So Lemma 7's
   reconstruction fails for this run, and Lemma 8's count is not justified.
   Both arXiv versions contain the same step.
3. *What the run shows.* It shows a gap in the proof, not a counterexample to
   Theorem 1. It shows that the log cannot record the overwritten coloring,
   not that FIX fails to stop. The run's graph has clique chromatic number 2.
   The run does not contradict Lemma 6, or the fact (p. 4) that every
   recoloring leaves a partial clique coloring. Corollary 2's only proof in the
   paper goes through Theorem 1.

The run's quantifiers are existential: one graph for each large $\Delta$, one
labelling (with $v$ least) and a set of outcomes of positive probability.
These are enough to refute Lemma 7 as stated, because Lemma 7 is universal
over runs.

## Finding on each asserting sentence

Sentences are named by paragraph and position. The heading "The gap in the
proof of Theorem 1." asserts nothing on its own. Except where a note says
otherwise, each finding is **correct**.

**Paragraph 1.**

- S1.1 "The proof of Theorem 1 ... (p. 4)." Correct. The proof starts on p. 3
  ("Proof of main theorem") and ends on p. 7. Journal edition, p. 5: replacing
  $L_u$ by $L^v_u$ "is the only modification". The definition of $L^v_u$ is on
  p. 4. Its palette $\mathcal C_u$ is $\{1,\dots,q\}$, so "the colors not
  appearing on $N(u)\setminus N(v)$" is exact.
- S1.2 "Termination is proved as in [Mo19] ...". Correct. The lemma
  correspondences match pp. 6–7. "Reconstructed from its last coloring and a
  short log" leaves out the first coloring and the root flaw, which Lemma 7
  also takes. Both are fixed for a given call, so the sentence is accurate.
- S1.3 "In [Mo19] the log records ... (p. 11)." Correct. On p. 10 the
  "COLOURS" line is written before the recoloring ("before they get
  recoloured"). Its index ranges over the union of $\mathcal B(\mathcal L)$
  and $\mathcal Z(\mathcal L)$, built from the lists in force at the call. On
  p. 11, item (b) bounds the index by
  $|\mathcal B|+|\mathcal Z|<2\Delta^{-4}\Lambda_i$. The formal count on p. 12
  uses the same budget.
- S1.4 "Molloy's Remark (1) on p. 7 ...". Correct. Remark (1) follows Lemma 7
  on p. 7. It says the lemma will be applied to count choices for the flawed
  coloring that was on the neighbourhood before the recoloring.
- S1.5 "In a triangle-free graph ...". Correct. Molloy's partial colorings are
  proper: Blank is the only color two neighbours may share ([Mo19] v2, p. 5).
  FIX keeps them proper, because $N(v)$ is independent and disjoint from
  $N(u)$. So each $u\in N(v)$ carries Blank or a color of $\mathcal C_u$ that
  is absent from $N(u)$, which is a member of $L_u$.
- S1.6 "[JMRS21] replaces the lists ... (p. 6)." Correct. Journal edition,
  p. 6: Molloy's observation that the lists do not change "remains true by the
  very definition of $L^v_u$".
- S1.7 "It does not check ...". Correct. The reviewer read the whole journal
  edition, v1 and v2, and none of them contains such a check. The named
  mechanism is real, and it is the only one (attack A6).

**Paragraph 2.**

- S2.1 "A run in which this happens: ... $\Delta$ be large." Correct as a
  set-up. It needs $\varepsilon$ in the proof's range; see weakest step W3.
- S2.2 "Take independent sets ...". This sentence defines the graph and
  asserts nothing.
- S2.3 "The maximum degree is $\Delta$, and the cliques are ...". Correct. The
  degrees are $\deg b=\Delta$, $\deg x=\Delta-q+1$, $\deg u=q+2$ and
  $\deg v=\Delta-q$. In $G[X\cup U]$, $u$ and $x$ have no common neighbour,
  and $u$ and $v$ have none at all. Rechecked by enumeration of all maximal
  cliques in the support program.
- S2.4 "In the all-blank coloring the flaw $Z_b$ holds." Correct: there
  $\sum_c|T_{b,c}|=q\Delta>\tfrac1{10}L(q+1)$. Every other $Z_w$ also holds,
  and no $B_w$ holds. The paragraph does not need either fact.
- S2.5 "Its step recolors $N(b)$ ...". Correct.
  $N(x)\setminus N(b)=\{b\}$ and $N(u)\setminus N(b)=\{b,v\}$ are blank, so
  every list is full. Since $|X|=q$, "$X$ all $q$ colors" is a bijection.
  Every maximal clique contains $b$ or $v$.
- S2.6 "Now $B_v$ holds, and it is the least flaw ...". Correct. After that
  step every vertex has $|L_w|=1$, so every $B_w$ holds, and all vertices are
  within distance 2 of $b$. So the flaw taken next is $B_w$ for the
  least-labelled $w$. That is $B_v$ exactly when $v$ has the least label, as
  the sentence says.
- S2.7 "For every $u\in U$ ...". Correct: $N(u)=X\cup\{b,v\}$ and $N(v)=U$.
- S2.8 "The coloring it erases is not an assignment from these lists."
  Correct.
- S2.9 "The set that the log indexes is empty ...". Correct. With $U$ blank,
  $|L_v|=q+1\ge L$, so $B_v$ fails. Each $L_u$ is $\{\text{Blank}\}$, so
  every $T_{v,c}$ is empty and $Z_v$ fails.
- S2.10 "With $X$ colored in one way, every coloring of $U$ ...". Correct
  under the reading the run's context gives: "final" means after the second
  step. There are many such colorings of $U$, since $|U|=\Delta-q\ge q$. If
  "final" were read as the coloring when the whole call returns, the sentence
  would hold only with the later random choices fixed. The state after step
  2, including the stack of calls, is identical, so with fixed later choices
  the sentence still holds. An optional clarification, not needed for the
  argument: replace "leads to the same final coloring and the same sequence of
  flaws" by "leads to the same coloring after the second step and the same
  sequence of flaws".
- S2.11 "So the reconstruction fails for this run, and the count of Lemma 8
  is not justified." Correct. The paragraph does not say why a two-step run
  bears on a count of runs of at least $2n$ steps. Attack A4 supplies the
  reason, and it holds.
- S2.12 "Both arXiv versions of the paper have the same step." Correct (attack
  A2).

**Paragraph 3.**

- S3.1 "This is a gap in the proof, not a counterexample ...". Correct.
  $\{b,v\}\mapsto1$ and $X\cup U\mapsto2$ is a clique coloring. One color
  fails because maximal cliques exist. So the value is 2, far below
  $(1+\varepsilon)\Delta/\log\Delta$. Nothing in the run shows that FIX fails
  to stop.
- S3.2 "The run says nothing against ... Lemma 6 ... or ... (p. 4)." Correct.
  The p. 4 argument is re-derived and holds, and every coloring of the run is a
  partial clique coloring. At step 2 a flaw at $v$ after the recoloring has
  probability 0. The outcome of step 1 is itself a rare event of the kind
  Lemma 6(a) bounds at $b$ ($|L_b|=1$). It has positive probability below
  $\Delta^{-4}$, so it agrees with the lemma.
- S3.3 "Corollary 2 has no proof in the paper other than through Theorem 1."
  Correct. The proof on pp. 2–3 applies Theorem 1 to $G_k$. Kotlov's bound,
  cited on p. 2, is $2\sqrt n$, which is weaker. No other route appears in the
  paper.

## Checklist

### Erdos audit checklist (assignment 4.4)

- **Quantifiers and scope: pass.** The run's claims are existential and are
  made at their actual strength ("with positive probability", "when $v$ has
  the least label"). They refute a lemma that is universal over runs. They lie
  inside Lemma 8's scope, which covers any partial clique coloring and any
  flaw of it, and inside its class of runs of at least $2n$ steps (attacks A3,
  A4). The boundary regime $\varepsilon\ge2$ lies outside the proof's own
  range (W3).
- **Circularity: pass.** The run is built from the definitions and does not
  use its conclusion.
- **Model and convention changes: pass.** The paragraphs' thesis is that one
  property (the overwritten coloring is an assignment from the lists) does not
  carry over from Molloy's FIX to the modified FIX. The reviewer tested the
  converse transport: Molloy's own Section 4 uses lists of the same form. That
  property does not carry over from Section 4 either (attack A5). The clique
  convention matches the journal edition, pp. 1 and 3.
- **Finite and statistical overreach: pass.** One witness refutes a universal
  lemma, which is the valid direction. The paragraphs expressly claim no
  counterexample to Theorem 1.
- **Uniformity: pass.** The run is a family in $\Delta$. Its conditions hold
  for all $\Delta\ge\Delta_0(\varepsilon)$ with $0<\varepsilon<1$:
  $\Delta\ge2q$, $1<L\le q+1$, and $q\Delta>\tfrac1{10}L(q+1)$. No constant is
  claimed uniform.
- **Extremal conclusions: pass.** "Clique chromatic number 2" and "maximum
  degree $\Delta$" are exact values. Each was checked from both sides.
- **Consequences and composition: pass.** S1.7 ("need not be"), S2.9
  ("because"), S2.11 ("So ...") and S3.1 were each attacked on their own (A4,
  A6).
- **Computation: not applicable to the subject; pass for the reviewer's
  program.** The paragraphs cite no computation. The reviewer's program uses
  exact integer arithmetic, has a negative control and exits nonzero on
  failure.
- **Reproduction: not applicable to the subject.** The kept text has no rerun
  line. The reviewer's own program was rerun as stated on 2026-11-29.
- **Source and verdict fidelity: pass.** Every characterisation of either paper
  was checked against the exact edition and page (A1, A2). The kept text
  quotes no verifier.

### Shared canonical failure modes (assignment 4.2)

- "almost all" quietly upgraded to "all": not found.
- Induction that presupposes termination: not found. The paragraphs make no
  induction.
- Probabilistic or averaging heuristics presented as proofs: not found. "With
  positive probability" rests on an explicit outcome allowed by the lists.
- Circular use of a statement equivalent to the claim: not found.
- Exceptional sets dropped from density arguments: not applicable. There is no
  density argument.
- Finite verification cited as more than base-case coverage: not found. The
  finite run is used only as a counterexample to a universal lemma. The
  reviewer's single-instance program is cited only as a check of a general
  derivation.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: not applicable.

### Named patterns (assignment 4.2)

- Model-class transport instead of entailment: not applicable as an
  axiom-system question. The related transport of the membership property from
  Molloy's Section 4 was checked (A5): not found.
- Uniformity over an infinite family asserted from finitely many instances:
  not found. The run is argued for general $\Delta$.
- Extremal claims audited in the claim's own units: pass. The clique chromatic
  number was computed exactly.
- Consequence sentences are claim surfaces: pass. Each consequence sentence was
  attacked separately (A4, A6). S2.11 leaves the run-length bridge implicit,
  and the bridge holds.
- Carry hypotheses actually used: pass, with a note. The run uses the least
  label of $v$ (stated), large $\Delta$ (stated), and two implicit hypotheses:
  $\varepsilon$ in the proof's range, and a root call at $b$. Both implicit
  ones are the papers' own conventions or freedoms (W2, W3).
- A composition inherits its unproved premises: pass. This is the paragraphs'
  own thesis about Lemma 8 consuming Lemma 7. They correctly call it a gap,
  not a disproof.
- Reproducibility notes are claims: not applicable. The kept text has none.
- Verifier quotations are claims: not applicable. The kept text has none, and
  this check is the grader's.
- Verdict words spelled in full: pass in this report.
- Certified-bracket functions fail loudly: not applicable. No enclosures are
  involved.
- A harness leg with no failing input is decoration: pass for the reviewer's
  program. Each leg has a failing input. With $b$ least, the "next flaw is
  $B_v$" leg fails, as the negative control shows. At a regular step the
  "erased coloring not in the lists" leg would fail. A $U$ coloring missing a
  color fails the bad-step legs.
- A gate that reads caches instead of re-running is defective: not applicable.
  No gate is involved, and the program recomputes everything on each run.

The two neighbouring disciplines: no statistical samples are involved. The
program's coverage is one parameter point with scripted outcomes, and it is
cited for no more.

## Weakest steps

**W1. From a two-step run to "the count of Lemma 8 is not justified".**
Lemma 8 counts runs of at least $2n$ recoloring steps, and the paragraph
exhibits a failure at step 2. Rederivation: Lemma 8's proof (Molloy's Lemma 9
proof, [Mo19] v2, p. 12) uses the reconstruction at $t=T=2n$. Each "COLOURS"
line of the reconstruction must hold an index into the flawed assignments. Any
run of the call that passes through the paragraph's two steps therefore makes
the encoding fail at step 2, however long it runs. Such runs of every length
have positive probability. After the bad step, $X$ still carries all $q$
colors, so $B_b$ and every $B_u$ hold within distance 2 of $v$, and the call
continues.

If $b$ has the second-least label, the loop takes $B_b$. Its lists are full,
since $N(x)\setminus N(b)=\{b\}$ and $N(u)\setminus N(b)=\{b,v\}$ are blank.
The outcome "$X$ and $U$ each carry all $q$ colors" recreates the state after
step 1, so $B_v$ is taken again and the bad step recurs. If some $u$ has a
smaller label than $b$, FIX$(B_u)$ recolors $X\cup\{b,v\}$ from full lists.
The outcome "$X$ carries all colors, $b$ and $v$ blank" keeps a $B$-flaw
alive, so the call again continues for as long as wanted.

There is a sharper point. At the bad step $\Lambda=1$, so the count's per-line
budget $2\Delta^{-4}\Lambda<1$ admits no index at all. The step draws no random
bits, but it destroys the information about which coloring of $U$ was drawn at
step 1. So the count's accounting fails at this step, not only the
reconstruction. Path D of the program runs 204 = $2n$ steps with 102 bad
steps, every outcome allowed. The step holds.

**W2. Is the run a run of the algorithm?** The paragraph needs $v$ to have the
least label, yet its run starts with a root call at $b$. If root calls had to
follow the flaw order, the first root call on the all-blank coloring would be
$Z_v$, because every $Z_w$ holds there and no $B_w$ does. Rederivation:

- Neither paper fixes the root order. The journal edition, p. 5, says to "call
  FIX at most once for each of the at most 2n flaws of that colouring". [Mo19]
  v2 says the same on p. 7, and on p. 13 says only that FIX is called on any
  flaw while one remains.
- Lemma 8 is stated "For any partial clique colouring $\sigma$ and any flaw
  $f$ of $\sigma$" (journal edition, p. 7), so FIX$(Z_b,\text{all-blank})$ is
  within its scope.
- Under the strictest reading (roots in flaw order, labels $v<b<$ the rest),
  the same defect still appears. Step 1 (FIX$(Z_v)$) colors $U$ with one
  color, which is allowed by full lists. Then no $B$-flaw holds, $Z_v$ fails
  (no blank in $U$), and $Z_b$ holds ($\sum_c|T_{b,c}|=q(q-1)$), so FIX$(Z_b)$
  is called. Step 2 colors $X$ and $U$ each with all $q$ colors, so $B_v$ is
  next. Step 3 has all lists $\{\text{Blank}\}$ and overwrites a coloring
  outside them.

This is path C of the program. The step holds.

**W3. The parameter range behind "$\Delta$ large".** The run needs $1<L\le q+1$,
$\Delta\ge2q$ and the $Z_b$ threshold. For fixed $0<\varepsilon<2$ and large
$\Delta$ all hold. For $\varepsilon\ge2$, $L\ge\Delta>q+1$, so the all-blank
end state has $B_v$ and S2.9 would fail. But then every $B_w$ holds in every
coloring, Lemma 6(a) is false, and the proof does not run at all. Molloy
assumes $\varepsilon<1$ ([Mo19] v2, p. 4), and the 2021 proof inherits his
estimates; Lemma 6(a) uses $\varepsilon<1$ ([Mo19] v2, p. 8). So the run sits
in the proof's own range. The step holds. A reader may want the range stated,
but no sentence is false without it.

## Strongest attack

The strongest attempt was a scope attack combining W1 and W2. It aimed to show
that the run lies outside the set of runs on which the proof of Theorem 1
actually relies, so that S2.11 and S3.1 would overstate what the run shows.
The attack had three legs:

- the run's root call at $b$ conflicts with the least label of $v$ if roots
  follow the flaw order;
- the run is two steps long, while Lemma 8's count concerns runs of $2n$
  steps;
- the indexed set being empty might only mean that the log line is
  undefined, which a convention could patch, rather than that the count
  fails.

It failed on each leg:

- Lemma 8 quantifies over every coloring and flaw, the root order is left
  open, and the defect recurs under flaw-ordered roots (W2).
- Runs of every length through the bad step have positive probability (W1).
- No convention can patch the log line. Any value written must lie in a range
  of fewer than $2\Delta^{-4}\Lambda=2\Delta^{-4}<1$ values, so no index is
  available. Whatever is written, all colorings of $U$ that use the $q$ colors
  lead to the same $(\sigma_0,\sigma_2,f,H_2)$, so the step-1 choices cannot
  be recovered.

## Attacks and their disjointness from the first cycle

The first cycle's attacks are those listed in section 7 of the assignment. The
reviewer did not repeat them. Following the run and the two proofs is
restatement, not an attack. The list below names each attack of this review
and says why it is not one of the seven.

- **A1. Source fidelity** of every sentence about the papers (S1.1–S1.7,
  S3.2, S3.3): pages, lemma correspondences, Remark (1), the log's index set,
  the $2\Delta^{-4}$ budget, the p. 6 check, the absence of any other check,
  and Corollary 2's route. *Why it is new:* the first cycle had no page
  wording. These are claims about how a text describes the papers, not about
  the algorithm's behaviour. Attacks 1, 4 and 6 asked what the papers do, not
  whether a text describes them correctly.
- **A2. Three-edition comparison** for S2.12, including v1, which the first
  cycle never read. *Why it is new:* new source and new sentence. Findings: in
  v1, Algorithm 1 (p. 5) says "least such flaw" where v2 and the journal
  edition say "first such flaw". v1 counts "12 such occurrences in part (a)"
  of Lemma 6's proof (p. 7) where v2 and the journal edition split them as 6
  and 7. The definition of $L^v_u$, the Lemma 7 remark and the Lemma 8
  adaptation are the same in all three (v1 pp. 5, 7–8; v2 pp. 4, 6–7).
- **A3. Root-call order and Lemma 8's quantifier**, tested against the label
  constraint (W2), with a new witness run (path C). *Why it is new:* attack 2
  varied which vertex has the least label in the inner loop. A3 keeps the
  paragraph's labelling and attacks the outer procedure (journal edition p. 5;
  [Mo19] v2 pp. 7, 13), and builds a different run.
- **A4. Run length and bit budget**: whether the run lies in the class of runs
  Lemma 8 counts, and what the per-line budget allows at the bad step (W1).
  *Why it is new:* attack 5 asked whether later log lines tell runs apart. A4
  asks whether the run is long enough to matter, and shows that the budget
  admits no index ($\Lambda=1$).
- **A5. Molloy's Section 4** (FIX2, [Mo19] v2 pp. 13–19). It uses lists
  $L^*_u$ of the same form as $L^v_u$, and states on pp. 18–19 that the
  overwritten coloring lies in
  $\mathcal B(\mathcal L)\subset\Omega(\mathcal L)$.
  *Why it is new:* attack 1 sought an invariant of FIX. A5 asks whether
  another algorithm of the adapted paper supplies the missing statement. It
  does not. FIX2 draws a uniform proper "partial colour assignment" (its color
  classes are independent sets), so the overwritten coloring lies in $\Omega$
  because the coloring stays proper. The 2021 paper cites only Section 3
  (journal edition, p. 5) and draws independently from $L^v_u$, which allows
  equal colors on adjacent vertices. The lists have the same form, but the
  property does not transfer. This confirms S1.5 and S1.7.
- **A6. Whether S1.7 names the only mechanism.** *Why it is new:* it attacks a
  sentence the first cycle did not have. Proof: let adjacent $u,w$ share a
  non-Blank color, and let the later of their last recolorings be at $z$, with
  $w\in N(z)$. If $u\notin N(z)$, the color of $u$ lies on $N(w)\setminus
  N(z)$, so it is not in $L^z_w$; a contradiction. So $u,w\in N(z)$, and
  $\{u,w,z\}$ is a triangle. The run realises this with $z=b$. So the defect
  needs a triangle, which agrees with S1.5.
- **A7. The run's parameter range** (W3). *Why it is new:* it is a uniformity
  and quantifier attack. Attack 6 recomputed values at fixed small instances.
- **A8. Side statements** S3.1–S3.3: the clique chromatic number from both
  sides, consistency with Lemma 6, and Corollary 2's route. *Why it is new:*
  the first cycle had no page wording for these sentences.

**Computational route.** The first cycle enumerated first-step outcomes on
three small instances. This review's program enumerates no outcomes. It
scripts chosen outcomes, checks that each is allowed, and evaluates every flaw
from the definitions to find the next one under a fixed labelling. It does so
at a parameter point ($\Delta=100$, $\varepsilon=1/2$) where all the
asymptotic inequalities of the run hold exactly. It covers paths the first
cycle did not compute: flaw-ordered roots and a continuation to $2n$ steps. A
bug that miscounts first-step outcomes cannot affect it, and a wrong choice of
next flaw would make its path legs fail.

**Part where no structurally different attack was possible.** The arithmetic of
the run's two steps (degrees, lists, flaws) has one natural derivation from the
definitions. This review re-derived it only as restatement and as a baseline
for the program (path P). It claims no new attack there.

## Premises

**Consumed corpus claims: none.** The kept text names no L-claim. The reviewer
found no corpus claim on which the paragraphs rest, so no ledger standing was
read or needed.

**External sources, interfaces and reading depth.**

- Journal edition. Used: the definitions (pp. 3–4), Algorithm 1 and the root
  procedure (p. 5), Lemmas 6–8 and their adaptation notes (pp. 5–7), the p. 4
  partial-clique argument, and Corollary 2's proof (pp. 2–3). Depth: read in
  full. Proof partially verified: the p. 4 argument was re-derived, and the
  Lemma 7 and Lemma 8 adaptations were checked against the run.
- v1 and v2. Used: the same passages, for S2.12. Depth: read in full and
  compared at the step.
- [Mo19] v2. Used: flaw definitions and order (pp. 5–6); Remark (1) (p. 7);
  the log, $\beta(\ell,\mathcal L)$ and the write statements (p. 10); Lemma 8
  and the budget (p. 11); Lemma 9 (p. 12); the proof of Theorem 1 (p. 13);
  Section 4.2 (pp. 18–19). Depth: read in full. The reconstruction and count
  steps were checked; Lemma 7's probability proof was read but not verified.

**Explicit assumptions.**

1. From the assignment: the second arXiv version of [Mo19] may stand for its
   journal edition at the pages read. The reviewer found no reason to doubt
   this. The journal edition, p. 6, refers to the "10th and 11th line in the
   proof of Lemma 8 in [11]". In [Mo19] v2, p. 11, lines 10–11 of that proof
   are exactly the triangle-free remark about the lists. This fits, but it
   does not prove that the journal text is the same.
2. The reviewer's own: the run is read in the proof's range $0<\varepsilon<1$
   ([Mo19] v2, p. 4) (W3). "First such flaw" (journal edition and v2) and
   "least such flaw" (v1) both refer to Molloy's order on p. 6.

**Batch order:** not a batch.

## Verdict and limitations

**Verdict: refutation-failed.** Every asserting sentence of the three
paragraphs was attacked, by the eight attacks above, and survived. Neither
paper justifies the step: the overwritten coloring need not be an assignment
from the lists $L^v_u$, and the paragraphs' run exhibits this at a step that
lies within Lemma 8's scope.

Limitations:

- This is a focused review. It carries no tier and does not ask whether
  Theorem 1 or Corollary 2 is true or whether the proof can be repaired.
- The journal edition of [Mo19] was not read (assumption 1).
- Lemma 6's proof was not verified. Only its consistency with the run was
  checked.
- The program checks one parameter point. The general claims rest on the
  derivations in this report, which hold for $0<\varepsilon<1$ and
  $\Delta\ge\Delta_0(\varepsilon)$.

Two optional clarifications are offered, neither needed for the argument: the
wording of S2.10 given above, and an explicit statement of the range of
$\varepsilon$ (W3).

## Assignment defects and notes

No defect blocked the review, and no consumed corpus claim was found. Notes:

- Sections 4.1 to 4.4 of the assignment are word-for-word copies of the
  corresponding sections of `docs/verification.md` at the commit. Section 4.5
  copies the named paragraphs. Checked by a whitespace-normalised comparison
  in scratch.
- Bibliographic discrepancy, outside the claim. The assignment, section 3.2,
  gives [Mo19]'s journal pages as 264–284. The 2021 paper's reference [11]
  (journal edition p. 8, v2 p. 8, v1 p. 10) gives 234–264. The allowed sources
  cannot settle it, and it does not affect the review.
- The assignment's summary in section 2 calls the run "a two-step run". The
  paragraphs do not. The call does not stop after two steps: $B_b$ and every
  $B_u$ hold within distance 2 of $v$ (W1). The summary is harmless if read as
  "the first two steps".
