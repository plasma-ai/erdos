---
name: problems/ramsey_theory/E1198/claims/evidence/verify/second_reader_hindman_1980
title: A second reader's examination of the substitution from Hindman's Theorem 2.14
desc: |
  A second reader examined on 2026-12-05 the derivation of Plasma AI that
  Hindman's 1980 Theorem 2.14, applied to the products $a_{2i}a_{2i+1}$,
  answers Problem 1198 no, and found that it stands. One reader's
  examination, not a graded review and not a sign-off.
tags: []
sources: []
created: 2026-12-05T07:35:06Z
updated: 2026-12-05T07:35:06Z
---

# A second reader's examination of the substitution from Hindman's Theorem 2.14

[[problems/ramsey_theory/E1198/claims/evidence/verify/_index|..]]

[[problems/ramsey_theory/E1198/claims/evidence/verify/second_reader_hindman_1980/report|report]]: The report of 2026-12-05 of a second reader on the derivation that Hindman's
1980 Theorem 2.14, applied to the products $a_{2i}a_{2i+1}$, answers Problem
1198 no: verdict STANDS, with the statement that may be filed, what the
erdosproblems.com thread's first comment overlooked, and what may not be
said.

***

**What was examined.** The derivation on the
[[problems/ramsey_theory/E1198/claims/1980_07_01_hindman|Hindman claim page]],
put to the reader before that page was filed: Hindman's Theorem 2.14
(J. Combin. Theory Ser. A 29 (1980), p. 117), that for his two-cell partition
$\{J_0,J_1\}$ of the positive integers no infinite $A\subseteq J_t$ has
$FP(A)\cup PS(A)\subseteq J_t$, applied to the products
$b_i=a_{2i}a_{2i+1}$ of an infinite $A=\{a_1<a_2<\cdots\}$, answers
[[problems/ramsey_theory/E1198/_index|Problem 1198]] no. The reader was also
asked whether the first comment of the erdosproblems.com thread, which judged
that the theorem does not settle the problem, is right. The examination was
made on 2026-12-05. The
[entry put to the reader](../../assets/second_reader_hindman_1980/entry.md.txt)
is a verbatim copy of the entry as it was put; nothing in it is changed. The
claim page gives the entry's section "The derivation" in the same words, in
American spelling.

**Who read it.** A second reader: GPT-6.2 Astra at reasoning effort max, in a
fresh context on 2026-12-05, told to read only the repository's checkout and
the entry and to rely on programs of its own.

**The verdict**, in the [report](report.md)'s words: "VERDICT: STANDS". The
statement the report says may be filed, its finding 1:

> Let $N=\{1,2,\ldots\}$ and fix the colouring $\chi(n)=t$ for $n\in J_t$
> from Hindman's Definition 2.3(j). For every infinite
> $A=\{a_1<a_2<\cdots\}\subseteq N$ and every $t\in\{0,1\}$, there exist an
> integer $k\ge1$ and pairwise disjoint nonempty finite index sets
> $S_1,\ldots,S_k\subseteq N$, with $k\ge2$ or $|S_1|\ge2$, such that
>
> $$
> \chi\!\left(\sum_{j=1}^{k}\prod_{i\in S_j}a_i\right)=1-t.
> $$

The report says that "The corpus may file finding 1 as a corollary of
Hindman's 1980 theorem with the substitution verified here, alongside the
existing 1995 claim", and it is filed so, on the Hindman claim page beside
Smith's.

The report checks Theorem 2.14 and Definition 2.1(a) against the print
(finding 2), finds from the printed formulas of Definition 2.3(j) that
$\{J_0,J_1\}$ gives each positive integer exactly one cell (finding 3), and
finds each of the four steps correct (findings 4 to 7). It finds that the
derivation holds also when $\mathbb{N}$ is read with $0$, since every index
it uses is at least $2$ (finding 8). Of the thread's first comment it says:
"Its conclusion is wrong for the stated problem. The comment correctly
observed that the problem allows the original $A$ to meet both cells. It
overlooked the freedom to apply the theorem to $B$, whose elements, finite
products and pairwise sums are all values of permitted expressions of the
original $A$" (finding 9). It notes that a finite set can have all its
permitted expressions in one cell, and, in its words, "A uniform finite
bound, a two-colour obstruction using only pairwise sums and pairwise
products, or a historical priority claim would require separate evidence"
(finding 11).

**What the reader did not check.** In the report's words: "This audit takes
Theorem 2.14 as a published premise. Its internal proof and lemmas, Smith's
1995 paper and its historical remark, and the live forum thread were outside
the audit."

**What the report is not.** It is one reader's examination. It is not a
graded review and not a sign-off: the claim stays `claimed`.

**The program.** `util/check.py` is the reader's own program. It evaluates
both unions of Definition 2.3(j) for $1\le x\le2^{18}$ and near the ends of
larger binary ranges; it checks, for every increasing list of one to seven
numbers from $\{0,\ldots,10\}$, that each block product and pair sum of the
substitution is one of the list's allowed expressions; and it checks the
supports and the arithmetic of the substitution on two longer sequences. It
reads no file:

```sh
python3 -I wiki/problems/ramsey_theory/E1198/claims/evidence/verify/second_reader_hindman_1980/util/check.py
```

Its checks are `assert` statements, so it checks nothing under `python -O`.
It is not an entry point of this repository's evidence command. At filing,
on 2026-12-05, the program as filed was rerun with Python 3.14.7; it printed
the counts the report gives and exited 0.

**Edits at filing.**

- `report.md`: page metadata added at its top. In its text, nine links
  changed and nothing else. Seven named files by machine-local paths: four
  files of this repository in the checkout the reader read, each now giving
  the file's repository-relative path with the reader's line number kept;
  the task as the reader received it, now the filed entry's
  repository-relative path with the reader's line number kept; the reader's
  program, now `util/check.py`; and the report's own working copy, now
  `report.md`. Two named the scan and the text of Hindman's paper that the
  reader read; the library holds no file of the paper, and each now says so
  in words, with the line number kept where there was one.
- `util/check.py`: copied byte for byte except line 1, whose docstring named
  the task by its path in the reader's working folder; it now says "the
  entry put to the reader". No check changed.
- `entry.md.txt`: one edit, on line 56. The entry pointed the reader to the
  text of Hindman's paper beside the theorem page; the library holds no file
  of the paper, and the sentence now says that the paper's text as read for
  that page was available to the reader. No line was added or removed.

No mathematical statement, check, date or verdict changed, and no sentence
was removed.
The report's "lines" and "task lines" count the task as the reader received
it, a ten-line preamble followed by the entry, so its task line $N$ is line
$N-10$ of the filed entry. Its other line numbers are those of the files as
the reader read them on 2026-12-05. The problem page and Smith's claim page
have changed since: the report's line 25 of the problem page is the first
line of the Statement, its line 142 the first line of the account of the
thread's first comment, and its line 33 of Smith's claim page the first line
of the Claim.
