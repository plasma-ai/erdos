---
name: extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap
title: Review and grade of the account of a gap in the proof of Theorem 1
desc: |
  The second-cycle review of 2026-11-29 of the three paragraphs of the Problem
  610 page that describe a gap in the published proof of Theorem 1, and its
  distinct grade: pass, with the verdict refutation-failed accepted and no
  change to the page required.
tags: []
sources: []
created: 2026-11-29T22:39:57Z
updated: 2026-11-29T22:39:57Z
---

# Review and grade of the account of a gap in the proof of Theorem 1

[[extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/_index|..]]

[[extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/grade|grade]]: Pass for the second-cycle report on the account of a gap in the proof of
Theorem 1, with the verdict refutation-failed accepted and no change to the
page required; four defects of the assignment are resolved.

[[extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/review|review]]: The reviewer's second-cycle report of 2026-11-29 on the three paragraphs of
the Problem 610 page that describe a gap in the published proof of Theorem 1:
verdict refutation-failed, with a finding on each asserting sentence and
three notes on its assignment.

***

This record assesses three paragraphs of one page as it stood at
2026-11-29T22:02:20Z, the freeze, named by its repository-relative path:

- `wiki/problems/extremal_graph_theory/E0610/_index.md`, the paragraphs that
  begin "**The gap in the proof of Theorem 1.**", "A run in which this
  happens" and "This is a gap in the proof".

The paragraphs say that the published proof of this card's Theorem 1 is
incomplete at its reconstruction step, describe a run of the proof's algorithm
on an explicit graph in which that step fails, and say what the run does and
does not show. The subject is the cut of the page that `docs/verification.md`
"Independence and the assignment" prescribes for a reviewer: the title, the
two reference entries the paragraphs cite, and the three paragraphs. The
page's paragraph on searches, on how the step was first checked, on where the
run comes from and on a forum thread is outside the subject.

The sources the review and the grade rely on are public: the journal edition
of the paper (Electron. J. Combin. 28(3) (2021), Paper P3.51, DOI
10.37236/9659), its arXiv versions 2006.11353v1 and 2006.11353v2, and
arXiv:1701.09133v2 of Molloy's paper, whose proof the paper adapts. The
reviewer and the grader each fetched them from the addresses the assignment
names. The journal edition of Molloy's paper was not read: the assignment
makes it an explicit assumption that the second arXiv version stands for it at
the pages read.

The one claim, G1: what the three paragraphs assert, taken together.

It is a second cycle. The first cycle was a focused review of the same step,
commissioned with a charge to defend the paper before judging. It had the run
in a statement written outside the corpus, not in the page's wording. It was
not graded, and its report is not filed. The assignment lists its attacks and
gives none of its findings.

The files filed here:
[[extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/review|review]],
the reviewer's report, verdict **refutation-failed**, with a finding on each
asserting sentence of the three paragraphs, an explicit verdict on every item
of the audit checklist and on every canonical failure mode and named pattern,
the weakest steps rederived, eight attacks set against the seven the
assignment lists, and three notes on the assignment;
[[extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/grade|grade]],
the distinct grade of that report, dated 2026-11-29: **pass**, verdict
**refutation-failed** accepted, the reviewer's independence upheld, four
defects of the assignment resolved, and four disagreements with the report,
none of them on the mathematics, on a sentence finding or on the verdict. Two
programs are kept under `util/`. `scripted_runs.py` is the reviewer's: it
scripts chosen runs on the graph at one parameter point and evaluates every
flaw from the definitions. `grader_probe_legs.py` is the grader's: it tests
one note of the report about that program. Each is rerun from the repository
root with `python3 -I` and its path. The assignment the review answered,
`assignment.md`, and the frozen extraction it read, `extraction/` (the index
`index.txt` and the file `01_e0610_problem.txt`), are retained under
[`../../assets/proof_gap/`](../../assets/proof_gap/assignment.md), outside the
wiki's pages. The extraction is a snapshot of the reviewed text: the page's
text at the freeze with every cut marked. Within the kept text the current
page differs from it in one place: in the second paragraph, "the same final
coloring" now reads "the same coloring after the second step". That is the
clarification the report offers and the grade allows; the grade says its
verdict holds with or without it.

The second-cycle requirement. The assignment lists seven attacks of the first
cycle. The grade finds each of them in the first cycle's report and stated
neutrally, and finds the list incomplete: the first cycle also checked its own
statement's account of the two papers at the passages the paragraphs cite,
raised the order of the root calls, and assessed the consequences (the budget
of the log line at the step, the graph's clique chromatic number, Corollary
2's route through Theorem 1, and consistency with the probability lemma). So
the assignment's sentence that the page's wording was a surface the first
cycle had not attacked is wrong in substance. The reviewer could not have
known this. The grade resolves it by its own ruling on which of the report's
attacks differ structurally from the first cycle's. It counts as different:
the comparison of the three editions, the first arXiv version among them,
which the first cycle had not read; the reading of the second algorithm of
Molloy's paper; the proof that the mechanism the paragraphs name is the only
one; the run's parameter range; two further runs, one with the root calls in
flaw order and one continued to $2n$ steps; and the route of the computation.
It counts as the first cycle's checks made again: most of the checks of
source fidelity, the argument on the root order, the point on the log line's
budget, and most of the checks of the side statements. It rules the
requirement met, and adds that an argument which relies on both cycles may
count as distinct coverage only the attacks it lists as structurally
different.

Exposures. The review reports no exposure to excluded material about the
subject and discloses two things: general working instructions that reached
its context automatically and say nothing about the subject, and a
one-sentence description of the subject in the message that commissioned it,
which repeats the assignment. The grade rules both immaterial and
independence upheld. It also rules immaterial one phrase of the assignment's
list that leans toward the first cycle's result. The grader's own exposures
are recorded as well: the same working instructions; the full page with its
standing, search and provenance text, which its task allowed for the one check
of the extraction; and the first cycle's report with its verdict, which its
task allowed for the one check of the assignment's list. It uses none of them
in its finding, which rests on the four source files read directly. Outside
their assignments, the reviewer and the grader received the location of the
working tree, the commit behind the freeze time and working rules for the
machine. The grader's task named none of the report's verdicts, findings,
defects or limits. It asked, for any change to the page that the grade might
call for, for the exact sentence and its replacement and for whether the
verdict holds once the change is made. None of this concerns the subject.

Roles. Reviewer: in a fresh context, given only its assignment, charged to
refute, with no part in the page, the two papers or the first review (model:
Claude Opus 5.5). Grader: a distinct grader in a fresh context, given only its
grading task, who wrote none of the page, the assignment, the extraction or
the report and took no part in the first review (model: Claude Opus 5.5).
Neither is the reviewer of the first cycle. Commissioner and extraction
preparer: the author of the three paragraphs, distinct from the reviewer and
the grader; the extraction's index names the source path and the cut. Filing:
the integrator of this record, who adds page metadata and asserts nothing of
its own. Author, reviewer and grader are three distinct roles.

## What the grade accepts

The grade accepts that the three paragraphs are right. The paper's proof of
Theorem 1 adapts Molloy's algorithm and checks that the new lists do not
change during a recoloring step. It does not check that the coloring a step
erases is an assignment from those lists, and that coloring need not be one.
The run on the explicit graph is a run of the paper's algorithm with the
stated properties. In it the log cannot record what the second step erases, so
the reconstruction lemma, the paper's Lemma 7, fails for that run, and the
count of its Lemma 8 is not justified as written. Both arXiv versions have the
same step. The run's graph has clique chromatic number 2, so the run is not a
counterexample to Theorem 1, and it does not contradict the paper's Lemma 6 or
the fact that every recoloring leaves a partial clique coloring. The paper
proves Corollary 2 only through Theorem 1. So the verdict the grade accepts is
**refutation-failed**: the paragraphs survived the commissioned attacks, no
asserting sentence was shown false, and neither paper was shown to justify the
step.

The pass depends on no change to the page.

The judgment concerns one step of one published proof, as the three
paragraphs describe it. It does not say that Theorem 1 or Corollary 2 is true
or false, that the rest of the proof is sound (the proof of Lemma 6 and the
completion lemma were not verified), or that the proof cannot be repaired. It
does not cover the page's other text, such as its status, search and
provenance paragraphs, the bibliographic details of its reference entries, or
the journal edition of Molloy's paper. It is a focused review and warrants no
tier.

## The assignment's defects

The grade finds four defects of the assignment. None leaves the verdict
unsupported.

- The list of the first cycle's attacks is incomplete, as "The second-cycle
  requirement" above records. The report does not disclose it and could not.
  The grade resolves it by its own ruling on the attacks.
- One item of that list, "three ways one might try to repair the proof",
  leans toward the first cycle's result. The report says nothing about
  repair. Immaterial.
- The assignment's summary calls the run "a two-step run", though the call
  does not stop after two steps. The report discloses it and checks that the
  call continues. Harmless.
- The assignment gives the journal pages of Molloy's paper as 264--284, and
  the 2021 paper's reference list prints 234--264. The report discloses it.
  The four sources cannot settle it, and reference details are outside the
  claim.

The grade also confirms that the assignment's copies of the rules are exact
and that the subject consumes no claim of the corpus's ledger. It records
three faults of the report that do not void it: some of its attacks are not
new against the first cycle's report, which the first defect caused; one note
on its program names an input that does not make the named checks fail, though
each check has a failing input; and it opens with a verdict paragraph before
its subject block.

## Filing edits

The reviewer and the grader wrote the report and the grade at their filed
paths, with repository-relative paths and no commit of this repository. In
filing, `review.md` and `grade.md` each gained page metadata before the first
heading, which is kept, and the wiki separator `***` after that heading. No
other byte, date, path, scope or verdict changed. The assignment, the
extraction and the two programs are as their writers left them. The record
names no commit, tree or blob id of this repository and no per-file hash.

This is the first review record for the card. It warrants no tier and by
itself changes no claim's standing; the pending standing of the Problem 610
claim is recorded on its claim page.
