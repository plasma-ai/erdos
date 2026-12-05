---
name: problems/factorials_binomials/E0699/claims/evidence/verify/second_reader_row_exclusions
title: A second reader's examination of the row exclusions at indices four and five
desc: |
  A second reader examined on 2026-12-05 the two results of Plasma AI that a
  bad triple of Problem 699 has $4\mid n$ or $9\mid n$ at $i=4$, and
  $8\mid n$ or $9\mid n$ at $i=5$, and found that both stand. One reader's
  examination, not a graded review and not a sign-off.
tags: []
sources: []
created: 2026-12-05T03:53:20Z
updated: 2026-12-05T03:53:20Z
---

# A second reader's examination of the row exclusions at indices four and five

[[problems/factorials_binomials/E0699/claims/evidence/verify/_index|..]]

[[problems/factorials_binomials/E0699/claims/evidence/verify/second_reader_row_exclusions/report|report]]: The report of 2026-12-05 of a second reader on two results of Plasma AI on
Problem 699, that every bad triple has $4\mid n$ or $9\mid n$ at $i=4$ and
$8\mid n$ or $9\mid n$ at $i=5$: verdict STANDS for each, with the
statements that may be filed and what may not be said.

***

**What was examined.** The result of the
[[problems/factorials_binomials/E0699/claims/2026_12_05_plasma_ai|Plasma AI claim page for indices four and five]],
put to the reader as a planned item 3 of the
[[problems/factorials_binomials/E0699/claims/2026_10_19_plasma_ai|earlier Plasma AI claim page]],
before either page stated it, as two statements about
[[problems/factorials_binomials/E0699/_index|Problem 699]]. A triple
$1\le i<j\le n/2$ is bad when no prime $p\ge i$ divides both $\binom ni$ and
$\binom nj$.

- **Index 4.** Every bad triple with $i=4$ has $4\mid n$ or $9\mid n$.
- **Index 5.** Every bad triple with $i=5$ has $8\mid n$ or $9\mid n$.

The proof examined is the research note
`wiki/research/erdos_699/remaining/details/indices_4_5_row_zero.md`, lines 33
to 142, and, for the index-five part, its program
`wiki/research/erdos_699/computations/erdos_699_indices_4_5_row_zero.py` with
the certificate `erdos_699_indices_4_5_row_zero.json` beside it. Lines 144 to
183 of the note are not part of the result. The examination was made on
2026-12-05. The
[entry put to the reader](../../assets/second_reader_row_exclusions/entry.md.txt)
is a verbatim copy of the entry as it was put; nothing in it is changed.

**Who read it.** A second reader: GPT-6.2 Astra at reasoning effort max, in a
fresh context on 2026-12-05 that could read only the repository's checkout and
the entry, with no network.

**The verdict**, in the [report](report.md)'s words: "VERDICT: STANDS
STANDS", one word for index 4 and one for index 5, and "Both statements are
correct as written in the note, lines 16–31." The statements the report says
may be filed:

> **Index 4.** For every integer $n\ge10$ with $4\nmid n$ and $9\nmid n$, and
> every integer $5\le j\le\lfloor n/2\rfloor$, there exists a prime $p\ge4$
> dividing both $\binom n4$ and $\binom nj$.
>
> **Index 5.** For every integer $n\ge12$ with $8\nmid n$ and $9\nmid n$, and
> every integer $6\le j\le\lfloor n/2\rfloor$, there exists a prime $p\ge5$
> dividing both $\binom n5$ and $\binom nj$.

The report says that they "may be stated together as item 3 on the pending
Plasma AI claim page". They are filed instead on a claim page of their own,
because they were not public on the earlier page's date.

The report finds that index 4 rests on Lucas's theorem and elementary
divisibility, and index 5 also on the exhaustive finite calculation and the
three prime witnesses, and that Price's cases, van Doorn and Rocca's
fixed-index finiteness and the earlier claim page's items 1 and 2 supply no
premise.
It also finds that the converse fails, even for whole rows, at $n=12$ and
$n=16$; that the index-5 statement with the strict threshold $p>i$ is false at
$(n,j)=(28,14)$; and that, though the library has no card of Lucas's theorem
alone, its card for Granville's paper prints the theorem and its digit
criterion. In its words, "A last row for either entire index, a resolution of
Problem 699, or a claim of priority would exceed this review."

**What the reader did not check.** In the report's words: "I did not check
the further criterion or discussion in note lines 144–183, the proofs of the
earlier claims, or literature priority."

**What the report is not.** It is one reader's examination. It is not a graded
review and not a sign-off: the claim stays `claimed`, and no tier changes.

**The program.** `util/referee_check.py` is the reader's own program. It
enumerates the 61 cases and the three witnesses on its own, compares them with
the author's certificate, tests every admissible column of the covered rows
through $n=2048$, and tests the steps of the proof at larger rows. It reads the
certificate by its path from the repository root, so it is run from there:

```sh
python3 -I wiki/problems/factorials_binomials/E0699/claims/evidence/verify/second_reader_row_exclusions/util/referee_check.py
```

Its checks are `assert` statements, so it checks nothing under `python -O`. It
is not an entry point of this repository's evidence command. At filing, on
2026-12-05, the program as filed was rerun with Python 3.14.7, reading a copy
of the certificate laid out at its repository path; it printed the counts the
report gives and exited 0.

**Edits at filing.**

- `report.md`: page metadata added at its top. In its text, twelve links
  changed and nothing else. Seven named files of this repository by
  machine-local paths of the checkout the reader read; each now gives the
  file's repository-relative path, with the reader's line number kept. Two
  named the texts of Pomerance's paper and of Erdős and Szekeres's paper that
  the reader read; the library holds no file of either source, and each now
  says so in words, with the line number kept. The two links to the reader's
  program name `util/referee_check.py`. The link to the report's own working
  copy names `report.md`.
- `util/referee_check.py`: copied byte for byte except line 9, where the
  certificate's path started from a machine-local path of the checkout; it
  now starts from `.`, the folder the program is run from. No check changed.
- `entry.md.txt`: no edit.

No statement, check, date or verdict changed. The report's line numbers are
those of the files as the reader read them on 2026-12-05. The claim page it
cites, for its items 1 and 2, is the earlier one, not the page on which the
examined result is filed. Its "task line"
numbers count the task as the reader received it, a ten-line preamble followed
by the entry, so task line $N$ is line $N-10$ of the filed entry.
