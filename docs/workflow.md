---
name: workflow
desc: |
  The working procedure: a change from its task to its merge, with the checks
  in order and the two gate runs; filing a claim page and a native claim;
  running and filing a graded review; taking in an outside source; how
  results are worded; and the traps that cost a gate run.
tags: []
sources: []
created: 2026-12-04T02:00:48Z
updated: 2026-12-04T04:37:52Z
---

# workflow

***

This page is the working procedure of the repository: the steps that take a
change from a task to `main`, a graded review from its freeze to its filed
records, and a source from outside into the library. It gives the order of the
steps and their reasons. The rules the steps serve are stated once, in
`AGENTS.md` and the pages it cites, and are linked here rather than repeated.

## From task to merge

A change reaches `main` as one pull request on one topic, so that it can be read
whole and, if need be, reverted alone.

### Branch and environment

Start each change on its own branch from the current `main`. Branches are named
for their kind and topic: `docs/<topic>` for pages and guides, `tools/<topic>`
for the package and the scripts, and `test/<topic>` for a change to the tests
alone. When several changes are open at once, give each its own worktree
(`git worktree add <path> -b <branch> origin/main`), so that a gate running in
one never reads another's files.

Make the environment as `AGENTS.md` "Python tooling" gives it: the three
dependency groups `test`, `lint` and `type` and no others, then the pre-commit
hooks and one `wiki config` for each wiki root; "Traps" below says why no other
group is installed. A worktree that will run the Lean gate also needs the
Mathlib cache: run `lake exe cache get` in `lean/` first, since the launcher
refuses a cold cache rather than build Mathlib from source ([[tools]] "Gate
battery contract").

### The checks, in order

Each writer below regenerates what a later one reads, so run them in this order,
from the repository root and each under `uv run --no-sync`. Skip a step only
when the change cannot touch what it writes.

1. `erdos ledger`, after a change to a claim card under `wiki/theory/`, so that
   the ledger and the standing view carry the card's row.
2. `erdos problem-claims --write --problem E<nnnn>`, for each problem whose page
   or claim pages changed, so that its `status` and `claim` are derived from its
   claim pages.
3. `python scripts/build_problem_library_links.py --problem E<nnnn>`, for each
   problem that a changed library page links or stops linking, newly linked
   problems included (`AGENTS.md` "Incoming library links").
4. `python scripts/build_library_subjects.py`, after adding, moving or removing
   pages, or changing which problems a source links.
5. `python scripts/build_wiki_excludes.py`, after adding, moving or removing a
   library PDF.
6. `wiki update --path <root>` and then `wiki lint --path <root>`, for each of
   `wiki`, `library` and `docs` that the change touches, and for all three after
   a change to the shared layout.

Then commit, and run the gate on the commit. The gate's pre-commit leg may
rewrite the files it formats and stages nothing; with the change committed, its
rewrites show as a diff to review and commit before the gate runs again
([[tools]] "Repository gate").

### The gate

```sh
nice -n 19 uv run --no-sync erdos gate --strict --problem E<nnnn>
nice -n 19 uv run --no-sync erdos gate --strict --settled --problem E<nnnn>
```

Give the gate the same `--problem` selections as the writers, since its
incoming-library leg checks a newly linked problem only when it is selected. Add
`--lean` when the change touches `lean/` (convention 06). `--strict` fails a leg
whose tool is missing instead of skipping it.

Run the gate both ways and read both results. The plain run is the battery every
change must pass. The run with `--settled` puts the `problem claims` leg in its
release mode: a problem whose standing rests on no claim page, and a claim page
without `authors`, which the plain run only counts, become findings ([[tools]]
"Problem-claims scope"). A release needs that mode to pass, so its findings are
read with the change's own.

Run one gate at a time, at low priority, and leave the worktree alone while it
runs. The battery runs the test suite on several workers and pre-commit over
every file it covers, and pre-commit fails whichever hook is running when
another process writes a tracked file meanwhile ([[tools]] "Gate battery
contract"). A test that fails by a timeout while the machine is busy is rerun
alone, with `uv run --no-sync pytest -n 0 -p no:cacheprovider <test id>`, before
it is read as a failure; the pull request reports the failed run and the rerun
together. A failure in a part of the tree the change did not touch is reported
in the pull request and fixed by a pull request of its own; the change does not
grow to fix it.

Read the gate's result before anything leaves the worktree, and push in a
separate step: a push made in the same command as the gate sends a head whose
result nobody has read.

### The pull request

Push the branch and open a pull request against `main`. Its description says:

- what the change does, file by file where the list is short;
- each gate run, plain and settled, with its count of legs and every failure,
  and any test rerun alone with its result;
- what was read to make the change: for a correction of a statement, the source
  and the place in it (page, section, line);
- each misprint of a source kept on purpose, in a transcription or a quotation
  that copies the print: its page, what the print has, and what it should be.

Pull requests are merged with a merge commit, not squashed, so every commit of
the branch stays in the history of `main`: give each a message that says what it
does and why, and that reads on its own. When `main` moves before the merge,
bring it into the branch, rerun the writers and the gate, and push again. A
conflict in a generated file is resolved by rerunning its writer on the merged
tree, never by hand ([[math_authoring]]).

### After the merge

When the merge is confirmed on `main`, remove the worktree with
`git worktree remove <path>` and the branch with `git branch -d <branch>`. Use
no force: a refusal means that something is not on `main`, and it is read before
anything else is done. Run the removal from outside the worktree ("Traps").

### Filing a claim page

A claim page records one claimant's result on one problem ([[anatomy]] "Problems
and claims"). File it in this order.

1. Name it `wiki/problems/<subject>/E<nnnn>/claims/<YYYY_MM_DD>_<claimant>.md`.
   The date is the claim's date: the earliest day the result was public, or the
   filing day while it is not public. A claimant's second page of the same day
   takes the roman suffixes [[anatomy]] "Problems and claims" gives. The
   claimant is the name the publication prints as its author: the authors'
   surnames in the printed order, folded to lowercase ASCII and joined by
   underscores (`erdos_newman`); an organization or an AI system printed as the
   author, by its own name (`plasma_ai`, `openai`); and, for a post that prints
   no author, the name of the posting account. A long author list may be cut to
   its first surname and `_et_al`. `scripts/fill_claim_authors.py` reads the
   claimant the same way and counts a source only when its surnames spell it.
2. Write the frontmatter keys in the order [[anatomy]] "Problems and claims"
   gives them, and the body: the claim; a **Submission note.** directly after it
   when the claim was submitted to erdosproblems.com, erdosproblems.ai or the
   Palomar registry ([[anatomy]] "Mathematical status"); **Covers.** on a
   partial claim; and **Depends on.**. Match a recent claim page of the same
   kind for the rest of the layout.
3. Where the index of the `claims/` folder states its number of claim pages in
   its `desc`, correct the number; the `problem claims` leg checks it.
4. Run `erdos problem-claims --write --problem E<nnnn>`, which derives the
   problem's `status` and `claim`; then `wiki update --path wiki`,
   `wiki lint --path wiki`, and the gate with the same `--problem`.

### Creating a native claim

A precise proposition of the project's own is a claim card under `wiki/theory/`,
not a claim page ([[anatomy]] "Claims" and "Project claims"). Its id `L<n>` is
immutable and never reused, even after its card has left the tree, so a number
missing from the ledger may still be taken.

1. Get the id before writing the card. Allocation is coordinated with the
   maintainers (convention 07), who give parallel lines of work disjoint blocks
   of ids. The ledger, `wiki/lemmas.md`, lists the ids in the tree; while the
   history exists, this prints the highest id any card has carried:

   ```sh
   git log --format= --name-only -- '*/_index.md' | grep -oE '/L[0-9]+_' | sort -u -t L -k 2 -n | tail -1
   ```

2. Make the folder `wiki/theory/<area>/L<n>_<slug>/`, inside an organizing
   folder where one fits, with an `_index.md` carrying the frontmatter of
   [[anatomy]] "Project claims", and a `_proof.md` when a proof is recorded. A
   new card is author-recorded: `tier: 0` once it is proved or refuted, and no
   tier while it is open (convention 02).

3. Run `erdos ledger` and `erdos claim-check`, then `wiki update --path wiki`
   and `wiki lint --path wiki`, and the gate. The ledger refuses a duplicate id
   and a folder whose name and `id` disagree; it cannot see an id that was used
   and removed ([[tools]] "Native claim views and references").

## Running a graded review

[[verification]] states when a review is owed, what its assignment must hold,
and what its report and grade contain; [[anatomy]] "Tiers" states what a graded
review warrants. This section is the practical route that the filed records of
the tree followed. It needs no particular tool: the reviewer and the grader may
be people or AI agents, provided that each works in a fresh context, given only
its own task.

### Freeze the subject

Commit the pages under review. That commit is the freeze, and its UTC time is
the freeze time that every record names; the records never name the commit
itself (convention 9). Nothing under review changes afterwards without being
disclosed on the owning page ([[verification]] "Durable reports and current
standing").

### Prepare the subject and the assignment

Someone other than the reviewer cuts the subject as [[verification]]
"Independence and the assignment", item 3, prescribes, and writes the
assignment, which holds the seven items of that list and copies the report
contract and the checklist in full. Both are filed under the owner's
`evidence/assets/<record>/`, where `<record>` names the review's role
(`statement_fidelity`, then `statement_fidelity_2` for a second record of the
same owner; [[anatomy]] "Naming"). Commit them before the reviewer starts.

For the statement review of a separate Lean formalization ([[verification]] "A
separate Lean formalization", step 5), `scripts/review/prepare_review.py` does
both from a small spec. It cuts the pages at the freeze commit by paragraph
markers into `mathematical_subject.md`, copies the external tree's
`Challenge.lean` beside it, and writes `assignment.md` from
`scripts/review/templates/assignment_statement_fidelity.md`, copying the rule
sections from the rule pages at the freeze commit so that they are verbatim:

```sh
uv run --no-sync python scripts/review/prepare_review.py <commit> <freeze time> <spec.json> scripts/review/templates/assignment_statement_fidelity.md <extracted tree>
```

The script's docstring gives the spec's keys. It refuses, and writes nothing,
when a marker is missing or ambiguous or a field of the template is left
unfilled.

### The reviewer and the grader

The reviewer is given the assignment and operating instructions that say only
where things are on the machine: the working tree, the freeze commit's id (to
read the rule pages at it), the extracted tree, a scratch folder, and how to
compile a small Lean file of its own.
`scripts/review/templates/reviewer_prompt.md` holds those instructions; fill it
with `scripts/review/fill_template.py`, which refuses to write while a field is
left. The reviewer writes the report as `evidence/verify/<record>/review.md`,
with any code its verdict relies on under `util/` beside it.

When the report is in, a grader distinct from the author and the reviewer, in
another fresh context, grades it from a grader's task,
`scripts/review/templates/grader_task_statement_fidelity.md`, filled the same
way. The task names the report, the assignment, the subject and the rule pages
at the freeze commit, and what the grade must rule on; the grader writes
`grade.md` beside the report. The filled instructions and task name local paths
and a commit id, so they are kept outside the repository; only the assignment is
filed.

### File the records

Commit the report and the grade as they were returned, with their support files,
in a commit of their own. Then file them, in a second commit:

- `scripts/review/file_record.py <record folder> <review desc file> <grade desc file>`
  gives each file its page metadata: its name, its heading as its title, and its
  description. The report's description gives its date, its subject and its
  verdict; the grade's gives pass or void, the verdict it accepts, and the
  changes it orders.
- Write the record's index page, `evidence/verify/<record>/_index.md`. Below its
  separator it gives the custody of the subject (which files the reviewer read
  under `evidence/assets/<record>/` and what each holds, and any outside source
  the reviewer and the grader read, with its version); the exposures each record
  discloses and the grader's ruling on each; the defects of the assignment the
  grade resolves; every change the filing made to the two records; and what has
  changed on the reviewed page since the freeze.
- Say on the owner's `evidence/_index.md` and `evidence/verify/_index.md` what
  the record is; `wiki update` writes their link rows.

The filed records follow this layout:

```text
<owner>/evidence/
├── assets/<record>/
│   ├── assignment.md
│   └── mathematical_subject.md    # the cut subject, or an extraction/ folder
└── verify/<record>/
    ├── _index.md                  # the record's index page
    ├── review.md                  # the reviewer's report
    ├── grade.md                   # the grade
    └── util/                      # code the reviewer or the grader relied on
```

Some filed records name the report `report.md`; a new record uses `review.md`.

### Apply the grade

The grade governs. Make each change it orders on the page word for word, and say
on the owning page where its current text differs from the reviewed text
([[verification]] "Grading and claim standing"). Then set the standing the rules
derive, and no other: after the statement review of a separate formalization,
the claim page lists `formalized` and the claim is `accepted` ([[verification]]
"A separate Lean formalization"); after a whole-claim review under a refutation
charge, a pass with the verdict refutation-failed is the tier-1 acceptance,
which the card records with the grade cited ([[verification]] "Independence and
the assignment"). Write the verdict words in full.

### When a second review is owed

- The grade corrects the page's wording without saying that its verdict holds
  once the correction is made: the page takes the correction word for word and
  says in a line what happened, the claim keeps its standing, and a second
  review, by a fresh reviewer and a distinct grader, examines the corrected page
  ([[verification]] "Review and acceptance").
- A claim card's `statement:` field changes after its review: the repaired
  statement is a new subject, and it takes a tier only from a fresh blind review
  ([[verification]] "Grading and claim standing").
- The report is graded void, or excluded material reached the reviewer and the
  grader rules the exposure material: a fresh reviewer works from a repaired
  assignment ([[verification]] "Independence and the assignment").
- A second cycle is commissioned on the same subject, such as the question
  whether a claim first reviewed as a partial one answers the whole problem: its
  assignment gives the first cycle's attacks and none of its findings, and asks
  for structurally different attacks ([[verification]] "Independent routes and
  repeated review"). `scripts/review/templates/assignment_second_cycle.md` and
  `grader_task_second_cycle.md` are that pair; `prepare_review.py` fills the
  assignment from the spec keys `first_cycle_attacks` and `first_cycle_subject`.

## Taking in an outside source

A source enters the library as one folder holding its card, its result pages
and, under an open license, its file ([[anatomy]] "Library cards" and "Library";
`library/_index.md`). Take it in in this order.

1. **Check that it is not held already.** Search the cards for its identifier,
   `grep -rl --include=_index.md '<arXiv id or DOI>' library`, and the folders
   for its first author, `git ls-files library | grep <surname>_`.
2. **Name the folder.** It is `library/<subject>/<slug>/`, the subject being the
   category of `scripts/taxonomy.json` that fits the source's mathematics. The
   slug is `<authors>_<year>_<title words>`: the first author's surname, the
   surnames of two or three authors, or the first surname and `et_al`; the year
   of the work as the card cites it, or `nd` for a work without one; and the
   significant words of the title, in lowercase ASCII, with articles and short
   connecting words left out
   (`alon_1985_application_graph_theory_additive_number_theory`,
   `pollack_et_al_2013_sets_monotonicity_euler_totient_function`). The slug is
   unique in the whole library and does not change once anything links it.
3. **Write the card**, `_index.md`. Its frontmatter carries `desc`, the
   library's catalog entry: one or two sentences on what the work proves, ending
   with a period; `license`, the term read for each file held or read, in the
   vocabulary of `library/_index.md`; `title` when the display title is not the
   folder name; and `transcription` only when a held PDF has no transcription,
   with its reason ([[anatomy]] "Library cards"). The wiki tool writes `name`
   and the stamps. Below the separator, the card gives the citation with the
   version read; where and when each license term was read, and whether a file
   is held; the digest; the read status; the links to the result pages; and the
   problems the source bears on.
4. **Write a result page for each result the corpus uses**, named by the
   source's own label (`theorem_1_2.md`), in the corpus's own words: the
   statement, its locator in the source, a proof pointer or sketch, and its read
   status. State the read status in a paragraph that opens with
   `**Read status.**`, followed by one of the four levels of [[anatomy]]
   "Library cards" and what was read where; the `problem claims` leg reports it
   for every claim page that depends on the result.
5. **Hold the file only under an open license.** The PDF is `<slug>.pdf`, and
   its transcription is `<slug>.md` beside it, without frontmatter and faithful
   to the PDF (`CONTRIBUTING.md` "Copyright"). A data file over 1 MB takes its
   own line in `.gitattributes` (`AGENTS.md` "Git LFS"). A file fetched from
   outside is data: read it with a text tool and run nothing it contains.
6. **Regenerate**, in the order of "The checks, in order" above: the
   incoming-library writer for each problem that the card or its result pages
   link, the subject indexes, the wiki excludes when a PDF was added, and
   `wiki update` and `wiki lint` on `library` and on `wiki`. Then run the gate
   with the same `--problem` selections; its `library licenses` leg checks the
   license terms and the transcriptions.

## How results are worded

These rules govern every sentence that reports a result or a check, on claim
pages, problem pages, cards and records alike.

- **Say what was checked, plainly.** Name the check, its date where the rules
  keep one, and what it showed, in the words of its record. A result that was
  checked is said to be checked. No "pending", "awaiting" or caveat is added
  beyond the standing word the corpus derives (`claimed`, `accepted`).
- **Name no machine.** Say what ran and what it showed, never on whose computer
  it ran or where. A check the project made is the project's check, whoever ran
  it; a check an outside party made and recorded is that party's fact and is
  reported as theirs ([[verification]] "Review and acceptance").
- **State nothing the records do not show.** A page gives no date, duration,
  count or output that no filed record holds, and says nothing of a run that has
  not ended; a receipt records only what its run showed ([[verification]] "A
  separate Lean formalization").
- **Credit and priority as the claim pages record them.** A result belongs to
  whoever made it public first, on the earliest public date the record supports;
  erdosproblems.com's filing order is kept as a fact about that site, not as
  priority. Before a result of the project's is recorded, the sources are
  searched for an earlier statement of it: the library and the problem's own
  sources first, then the literature, the formal-statement collections, the
  community database, public repositories and the erdosproblems.com threads; the
  page records the search with its date, its scope and what it did not cover. A
  result someone stated first is theirs: it has its own claim page, the
  project's page says which part is whose and what the project's result adds,
  and no page lists the project ahead of those who were first. The project's
  results and checks are credited to Plasma AI, never to a person ([[anatomy]]
  "Problem pages"), and no page asserts, credits or links a result of the
  project's that is not held as a claim page, a claim card or a held work.
- **Describe results by what they prove.** A problem page describes a result by
  what its authors proved or, for work that is neither refereed nor checked
  here, by what it claims ([[anatomy]] "Page layout").

## Traps

Each of these has cost a gate run or a review; each comes with its remedy.

- **Descriptions.** `wiki lint` fails a `desc` that does not end with a period,
  and notes one longer than 500 characters. The gate lets the note pass, but a
  description is a catalog entry: keep it under that length.
- **Wrapped list markers.** A wrapped prose line that begins with `- `, `+ ` or
  `* `, such as a minus sign carried to a new line, reads as a list item, and
  lint fails it; so does a list that starts directly under a paragraph line, and
  a line break inside a hyphenated word. Rewrap so that the line begins with a
  word, and put a blank line before a real list. [[math_authoring]] gives the
  cases where a code span causes the same finding.
- **Line width.** The problem and claim pages, the library pages and the
  research and theory pages are wrapped by hand at 80 columns: the formatter
  stays off them and no check measures their width. Check the lines a change
  adds before pushing, with
  `git diff origin/main...HEAD -- '*.md' | grep '^+[^+]' | awk 'length($0) > 81'`.
- **Dependency groups.** Install only the three groups `AGENTS.md` names. An
  environment with every group can pass a test that imports a package the `test`
  group does not declare, and the same test then fails in a contributor's
  checkout.
- **A Lean file outside a built tree.** `lake -d <tree> env lean <file>` refuses
  a file that lies outside the tree unless Lean is given `--root=<its folder>`,
  and it refuses the tree's compiled files unless the tree's own toolchain is
  selected, as in `lake +<toolchain> -d <tree> env lean --root=<folder> <file>`.
- **A cold Lean cache.** A fresh worktree has no Mathlib cache, and the Lean
  gate refuses to start; run `lake exe cache get` in `lean/` first.
- **Rewrapping by script.** A script that rewraps "the paragraph that holds a
  match" rewraps the whole frontmatter when the match is in a `desc`, since the
  frontmatter has no blank lines. Edit frontmatter by exact replacement, and
  rewrap only body paragraphs.
- **A Depends on paragraph that says "none".** The claims check reads every
  wikilink in the **Depends on.** paragraph as a dependency, whatever the
  sentence says. A claim with no dependency links no page there; context goes in
  another paragraph.
- **Running `wiki update` in an open merge.** Before a merge is committed,
  `wiki update` stamps every page that came from `main` as updated that day.
  Commit the merge first, then run the writers and `wiki update`.
- **Removing the worktree you stand in.** A shell whose working folder is the
  worktree being removed is left in a folder that no longer exists, and its next
  commands fail. Remove a worktree from another folder, with
  `git -C <main checkout> worktree remove <path>`.
- **A leftover `__pycache__` folder.** After a folder is renamed or removed, an
  ignored `__pycache__` left in it fails the library and wiki legs ([[tools]]
  "Repository gate"); delete the leftover folder.

[[math_authoring]] lists the traps of page mechanics: prose placed among an
index's link rows, a heading wrapped onto two lines, and formatter damage to
wikilinks.
