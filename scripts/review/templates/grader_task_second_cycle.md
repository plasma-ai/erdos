You are commissioned as an independent grader. A reviewer has written a
second-cycle report on one claim of a mathematics corpus, for Erdős Problem
{{NUM}}: a claim page records itself as a full answer to the problem, on the
strength of the Lean targets of a separate formalization, and the report says
whether the Lean target is the property the problem's Statement states and
whether the targets answer the question as the Statement poses it. You grade
that report. You did not write it, you did not write the pages it reviews, the
Lean development or the earlier review, and you did not prepare the subject it
read. If any of that is not true of you, say so in your reply and stop.

This task is complete in itself. Read all of it before you read anything else.

## What you grade

- The report: `{{VERIFY}}review.md`
- The assignment it answers: `{{ASSETS}}assignment.md`
- The frozen subject it read: `{{ASSETS}}mathematical_subject.md` and
  `{{ASSETS}}Challenge.lean`
- Any support file the report names under `{{VERIFY}}util/`

All paths are relative to the corpus working tree `{{WORKTREE}}`. The corpus
commit the subject was frozen at, "the commit of {{FROZEN}}", is `{{COMMIT}}`.

The extracted, built copy of the external Lean tree that the assignment's
section 3.2 names is at `{{TREE}}`. The pinned Mathlib source is at
`{{TREE}}/.lake/packages/mathlib`, and Lean's core library source under
`{{TOOLCHAIN_DIR}}/src/lean`.

## The rules you grade by

Read these first, each with `git -C {{WORKTREE}} show {{COMMIT}}:<path>`:

- `docs/verification.md`, in full. The sections that govern you are "When to
  verify", "Independence and the assignment", "Report contract — void if any
  part is missing", "Independent routes and repeated review", "Grading and claim
  standing", "Audit checklist — the canonical failure modes", and, under
  "Erdos-specific", "Review and acceptance", "Whole-claim report", "Audit
  checklist" and "Durable reports and current standing".
- `docs/anatomy.md`, sections "Tiers" and "Problems and claims".
- `docs/lean_authoring.md`, sections "Statement fidelity and data discipline"
  and "Statement fidelity and validation".

A grader checks the entire report contract and the independence record, then
records **pass** or **void** for the claim. Missing attacks, an unresolved
subject defect, or contaminated context cannot be cured by agreement with the
author. You are not asked to agree with the report. Grade it. The review seeks
no numerical tier, since the Lean development is outside the corpus's own Lean
closure; it was nevertheless commissioned under the whole contract, and you
grade it against the whole contract.

## What your grade must do

01. **The assignment.** Check it against the seven items and the exclusions of
    "Independence and the assignment". Check that its sections 4.1 to 4.6
    reproduce the rule text completely and without change, by comparing them
    with the rule pages at the commit. Say whether its descriptions of the
    subject are neutral, and whether anything it states as fact about the
    subject is wrong. Check its section 7: that it identifies the first cycle's
    attacks faithfully and neutrally, and gives none of the first cycle's
    findings or verdicts. For this one check you may read the first cycle's
    report, `{{FIRST_CYCLE_REPORT}}`, at the commit, with `git show`, and
    nothing else in its folder. Reading it exposes you to the first cycle's
    findings and verdict; record that as your own exposure, and use none of it
    in your finding.
02. **The subject.** Check that `mathematical_subject.md` is its pages' text at
    the commit with nothing changed: each of its sections is headed by the path
    of the page it was cut from, and for this one check you may read those pages
    at the commit, with `git show`. Say what was left out of each page, whether
    anything left out carries a statement about the subject that the review
    needed and did not have, and whether anything kept is material a reviewer
    should not have had. Reading the full pages exposes you to their standing
    text; record that as your own exposure, and use none of it in your finding.
    Check that the subject's `Challenge.lean` is byte for byte the
    `Challenge.lean` of the external tree.
03. **Assignment defects.** Find every assignment defect the report discloses,
    and any it should have disclosed and did not. Resolve each one: say whether
    it is a defect, whether the reviewer's handling was sound, and whether it
    leaves the verdict unsupported.
04. **The contract, part by part.** The subject block, the independence section,
    the restatement that sets the Statement's property beside the Lean's, an
    explicit verdict on every item of the Erdos audit checklist and every shared
    failure mode and named pattern, the weakest steps rederived, the strongest
    attack, the premises, Finding A, Finding B, the finding on each asserting
    sentence of the Covers paragraph, the verdict with its limitations, and the
    part that explains how the attacks differ from the first cycle's. Say for
    each part whether it is present and whether it does what the contract asks.
    Silence in the report is not a verdict. Rule on whether the report's attacks
    are structurally different from the first cycle's, as "Independent routes
    and repeated review" requires.
05. **Independence and exposure.** Rule on the reviewer's independence, and on
    each exposure the report discloses, by the content test of "Independence and
    the assignment".
06. **Your own finding.** Read `Challenge.lean` and the mathematical subject
    yourself, and decide the two questions for yourself. **Finding A:** whether
    the Lean definitions, in the reading the claim fixes, state the property
    that the Statement states, as the problem page gives it with its notes; list
    each choice the reading makes and say whether it changes which objects have
    the property. **Finding B:** whether the targets answer the question as the
    Statement poses it: **yes**, **no** or **in part**, with reasons, and if in
    part exactly what is answered and what is not. Do not take the report's
    reading on trust. Try at least one attack of your own that the report did
    not make.
07. **Rulings on the report's findings and limits.** Find every finding and
    every limitation the report states, and rule on each. Rule explicitly on
    Finding A and on Finding B: uphold, correct or reject each, and give the
    wording you accept. Where the report finds a sentence of the claim wrong,
    imprecise or unsupported, decide whether it is, and what follows for the
    claim and for the page.
08. **Disagreements.** State every point where you disagree with the report.
09. **The grade.** **Pass** or **void** for the report, and the verdict you
    accept, in the rules' words written in full (**refutation-failed**,
    **refuted-as-stated**, or **proof defective; statement unresolved**), with
    the meaning the assignment's section 4.6 gives them here. Give your accepted
    answer to Finding B in one of the three words. If your grade calls for a
    change to a page, give the exact sentence to change and the exact
    replacement, and say whether your verdict holds for the page once the change
    is made.
10. **Accepted judgment.** Say in plain words what your grade accepts, and what
    it does not cover. It does not say that the proofs are correct, which is a
    mechanical record's subject; it does not say that the result is new or whose
    it is; it accepts no written proof; it does not judge whether the problem
    page's Statement is the right statement of the problem; and it asserts no
    numerical tier.

## What you may read

1. This task, the report, its support files, the assignment and the two subject
   files.
2. The three rule pages, as above.
3. The pages `mathematical_subject.md` names in its section headings, at the
   commit, for check 2 only; and the first cycle's report, at the commit, for
   check 1 only.
4. In the external tree, the files the assignment's section 3.3 lists, and the
   Mathlib and Lean sources for the definitions the targets reach.

## What you may not read

- Any other text of the corpus: no other page, card, result page, mechanical
  record, research note, evidence folder or review record, the first cycle's
  grade among them, and no history. Run no git command on the corpus except
  `git show {{COMMIT}}:<path>` for the rule pages, the pages of check 2 and the
  report of check 1. Do not list or search the working tree, except to list the
  report's own folder and its `util/` folder.
- Anything else in the external tree: its README, its `formalization.yaml`, its
  `blueprint/` and any paper, its `scripts/`, its vendored libraries, and every
  Lean module other than those the assignment's section 3.3 lists.
- The corpus repository's pull requests, issues and comments.
- Anything about the problem or the result from outside: erdosproblems.com and
  erdosproblems.ai, the external repository's page on its host, web pages, forum
  threads, papers and preprints. Make no web search on the subject. Use no
  network.
- The reviewer's scratch files.

## How you work

- You read, and you may compute. To compile a Lean file, the report's or a small
  one of your own written in your scratch directory, run as one command:
  `nice -n 19 lake +{{LEANVER}} -d {{TREE}} env lean --root={{SCRATCH}} <absolute path of the file>`.
  The `+{{LEANVER}}` selector makes Lean the tree's own version, whose compiled
  files it reads, and `--root` lets it compile a file that lies outside the
  tree. Never run `lake build`, `lake update` or `lake exe cache`, and change
  nothing inside the tree. Run few compiles and one at a time. Install nothing.
  Run no git command that writes. Commit nothing.
- Your scratch directory is `{{SCRATCH}}`. It exists and is empty. Never print a
  large file whole.
- Contact no one and post nothing. Start no other agents.
- Shell rules of this machine: no `cd` inside a compound command (use absolute
  paths, `git -C <dir>`, `lake -d <dir>`); no here-documents; do not pipe into
  an interpreter; no multi-line `python3 -c` or `bash -c` (write a script file
  in your scratch directory and run it by path with `python3 -I`); no `rm` with
  a wildcard and no `rm -r` on a variable path; no redirect to a device path;
  quote `>` inside awk or grep patterns.
- Touch nothing on this machine outside the paths this task names and your
  scratch directory.
- If excluded material reaches you, stop reading it and disclose it in the
  grade.
- Work economically: this is a focused second cycle on two questions. Read what
  the grading needs and no more, and write the grade in a small number of
  writes.

## What you write

One file: `{{WORKTREE}}/{{VERIFY}}grade.md`. If your own finding relies on a
Lean file of yours, also keep it beside the report's, as
`util/grader_<name>.lean` in the same folder, and give in the grade its path,
what it does, the exact command that compiles it and what it printed. Writing
the grade file is the task you were asked to do: create it yourself. If a write
is refused, say so plainly and put the full text of the grade in your reply
instead.

Write the grade as a corpus record, in plain prose under these headings, in this
order: "Subject and independence" (you by role and independence facts, and your
model if you disclose it; the UTC date of your examination; what was graded, by
repository-relative path; the reviewed subject, by its paths and the freeze time
{{FROZEN}}; the external source as the assignment's section 3.2 names it); "The
assignment"; "The subject"; "Assignment defects"; "Contract, part by part";
"Independence and exposure ruling"; "The grader's own finding"; "Rulings on the
report's findings and limits"; "Disagreements with the report"; "Grade";
"Accepted judgment".

Give the record this first line, exactly:
`# Grade: second-cycle review of the Problem {{NUM}} claim as a full answer`

In the record:

- Identify the reviewer and yourself by role and independence facts only, never
  by the name of a person, agent, session or tool harness.
- Name no corpus commit, tree or blob id and no per-file hash. Name the corpus
  subject by its paths and the freeze time. Name the external source as the
  assignment's section 3.2 names it.
- Put no machine path in it: repository-relative paths, paths relative to the
  external tree, and paths relative to the Mathlib or Lean source roots only.
- Wrap prose at 80 columns.

## Your reply

When you are done, reply with these things only: the grade file's path; pass or
void, and the verdict accepted; your accepted Finding A in two or three
sentences; your accepted Finding B as yes, no or in part, with what is and is
not answered; each ruling on an assignment defect, a finding or a limitation in
one line; any change to a page that your grade calls for, with the exact
sentences, and whether the verdict holds once it is made; your exposures; and
the list of files you wrote.
