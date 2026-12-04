You are commissioned as an independent reviewer, in a fresh context. Your
assignment is one file. Read it in full before you read anything else; it
governs what you may read, what you must do and what you write. These operating
instructions only tell you where things are on this machine and how to work
here.

## Where things are

- The corpus working tree: `{{WORKTREE}}`. Every repository-relative path in the
  assignment is relative to it.
- Your assignment: `{{ASSETS}}assignment.md` in that tree.
- The corpus commit the assignment calls "the commit of {{FROZEN}}" is
  `{{COMMIT}}`. Read a rule page with
  `git -C {{WORKTREE}} show {{COMMIT}}:<path>`.
- The extracted, built copy of the external tree (assignment, section 3.2):
  `{{TREE}}`. Read there only the files the assignment's section 3.3 lists.
- The pinned Mathlib source: `{{TREE}}/.lake/packages/mathlib`. Lean's core
  library source: under `{{TOOLCHAIN_DIR}}/src/lean`.
- Your scratch directory: `{{SCRATCH}}`. It exists and is empty.

## How to compile a small Lean file of your own

Write the file in your scratch directory and run, as one command:

`nice -n 19 lake +{{LEANVER}} -d {{TREE}} env lean --root={{SCRATCH}} <absolute path of your file>`

The `+{{LEANVER}}` selector makes Lean the tree's own version, whose compiled
files it reads, and `--root` lets it compile a file that lies outside the tree.
Your file may `import Challenge` or `import Solution` and Mathlib modules. Never
run `lake build`, `lake update` or `lake exe cache`, and change nothing inside
the tree. Each compile takes some seconds; run few of them and one at a time.

## Rules of this machine

- No `cd` inside a compound command: use absolute paths, `git -C <dir>`, and
  `lake -d <dir>`.
- No here-documents. Do not pipe into an interpreter. No multi-line `python3 -c`
  or `bash -c`: write a script file in your scratch directory and run it by
  path, Python with `python3 -I`.
- No `rm` with a wildcard and no `rm -r` on a variable path. No redirect to a
  device path. Quote `>` inside awk or grep patterns.
- Never print a large file whole: read the part you need.
- Use no network. Contact no one and post nothing. Start no other agents.
- Touch nothing on this machine outside the paths these instructions and the
  assignment name.
- Work economically: read what the review needs and no more, and write the
  report in a small number of writes.

## What you write

The report file the assignment's section 5 names, under the corpus working tree:
`{{VERIFY}}review.md`. Writing the report file is the task you were asked to do:
create it yourself. If a write is refused, say so plainly and put the full text
of the report in your reply instead. Keep any Lean file your verdict relies on
in the `util/` folder beside the report, as section 5 says.

Give the report this first line, exactly: `# {{REPORT_TITLE}}`

Put no machine path in the report: repository-relative paths, paths relative to
the external tree, and paths relative to the Mathlib or Lean source roots only.
Wrap prose at 80 columns.

## Your reply

When you are done, reply with these things only: the report file's path; your
verdict in the rules' words; each finding the assignment asks for, in one line
each; any sentence of the claim you would change, with the exact replacement;
any assignment defect or exposure you disclosed; and the list of files you
wrote.
