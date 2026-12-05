---
name: problems/set_systems/E0644/claims/evidence/verify/second_reader_p9_bound
title: A second reader's examination of the nine-edge bound
desc: |
  A second reader examined on 2026-12-05 the theorem of Plasma AI that a
  family of sets of size at most $k$ with $\tau>\lceil3k/4\rceil+1$ has at
  most nine members with no two-point transversal, and its corollary
  $f(k,r)\le\max\{\lceil3k/4\rceil+1,r-1\}$ for $r\ge9$ on Problem 644, and
  found that both stand. One reader's examination, not a graded review and
  not a sign-off.
tags: []
sources: []
created: 2026-12-05T07:25:23Z
updated: 2026-12-05T07:25:23Z
---

# A second reader's examination of the nine-edge bound

[[problems/set_systems/E0644/claims/evidence/verify/_index|..]]

[[problems/set_systems/E0644/claims/evidence/verify/second_reader_p9_bound/report|report]]: The report of 2026-12-05 of a second reader on a theorem of Plasma AI on
Problem 644, that a family of sets of size at most $k$ with
$\tau>\lceil3k/4\rceil+1$ has at most nine members with no two-point
transversal, and on its corollary for $f(k,r)$: verdict STANDS for each,
with the statements the corpus may state and what may not be said.

***

**What was examined.** The two results of the
[[problems/set_systems/E0644/claims/2026_10_19_plasma_ai|Plasma AI claim page]],
put to the reader before that page was written, as two statements about
[[problems/set_systems/E0644/_index|Problem 644]]. For a family $\mathcal H$
of nonempty sets, $\tau(\mathcal H)$ is the least size of a set meeting every
member, and $P_r$ says that every subfamily of at most $r$ members has a
transversal of at most two points.

- **Nine-edge theorem.** For every $k\ge1$, every family of nonempty sets of
  size at most $k$ with $\tau(\mathcal H)>\lceil3k/4\rceil+1$ has a subfamily
  of at most nine members with no two-point transversal; equivalently, $P_9$
  implies $\tau(\mathcal H)\le\lceil3k/4\rceil+1$.
- **Corollary.** For every $r\ge9$ and $k\ge1$,
  $f(k,r)\le\max\{\lceil3k/4\rceil+1,r-1\}$.

The proof examined is the research note
`wiki/research/erdos_644/degree_bounded_selections.md`, lines 15 to 19 and 90
to 256, with the finite-witness argument of
`wiki/research/erdos_644/structural_reductions.md`, lines 21 to 35, which the
note cites for infinite families. Lines 28 to 88 and 258 to 358 of the note
are not part of the result. The examination was made on 2026-12-05. The
[entry put to the reader](../../assets/second_reader_p9_bound/entry.md.txt)
is a copy of the entry as it was put, with the one edit listed under Edits at
filing.

**The entry and the claim page.** Two statements of the entry are not this
filing's.

- The entry told the reader that the result would be stated on the problem's
  page "not as a claim page", and the report says that it "belongs on the
  problem page as an upper bound". It is filed as a claim page because the
  guide (`docs/anatomy.md`, "Problem pages") gives the project a claim page
  for a result on a problem's own question, whether or not the result settles
  the problem.
- The entry says that the bound improves the published record "for $r$ from 9
  up to the unstated point where Kostochka's theorem takes over". As
  Kostochka's paper shows, that is wrong: the point is $r=16$, set by the 1992
  theorem of Erdős, Fon-Der-Flaass, Kostochka and Tuza that the paper quotes
  as its
  [[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/theorem_a|Theorem A]],
  not by Kostochka's own Theorem 1. The claim page states the range
  correctly: an improvement of the explicit published record for
  $9\le r\le15$ only. The reader had only the paper's zbMATH review; the
  paper itself was read for its
  [[../library/set_systems/kostochka_2002_transversals_uniform_hypergraphs_property_p_2/_index|library card]]
  after the examination.

**Who read it.** A second reader: GPT-6.2 Astra at reasoning effort max, in a
fresh context on 2026-12-05 that could read only the repository's checkout,
the entry and one source file the entry supplied, with no web search. That
file is a saved copy of the MaRDI portal page for Kostochka (2002), item
Q1848148,
carrying the zbMATH Open review 0997.05068, saved on 2026-12-05; the
repository does not hold it.

**The verdict**, in the [report](report.md)'s words: "VERDICT: STANDS
STANDS", one word for the theorem and one for the corollary. The statements
the report says the corpus may state, the corollary's display set inline:

> **Nine-edge theorem (Plasma AI, proof in the research note).** For every
> integer $k\ge1$, every finite or infinite family $\mathcal H$ of nonempty
> sets of size at most $k$ with $\tau(\mathcal H)>\lceil3k/4\rceil+1$
> contains a subfamily $\mathcal G$ with $|\mathcal G|\le9$ and
> $\tau(\mathcal G)>2$. Equivalently, for every integer $k\ge1$ and every
> family $\mathcal H$ of nonempty edges of rank at most $k$, $P_9$ implies
> $\tau(\mathcal H)\le\lceil3k/4\rceil+1$. This rests on (1), the six
> covering sets, edge avoidance and private padding.
>
> **Corollary for Problem 644.** For every pair of integers $k\ge1$, $r\ge9$,
> every $k$-uniform family in which each collection of exactly $r$ distinct
> members has a two-point transversal has a transversal of size at most
> $\max\{\lceil3k/4\rceil+1,\ r-1\}$. Consequently $f(k,r)$ is at most this
> maximum.

They are items 1 and 2 of the claim page.

The report finds that the uniform proof works directly for infinite families,
including those with no finite transversal, and that the finite reduction the
note cites also works. It finds that the floor $r-1$ is needed: eight
disjoint pairs, at $(k,r)=(2,9)$, satisfy the hypothesis vacuously and need
eight points, against $\lceil3k/4\rceil+1=3$. It finds that the theorems of
Fon-Der-Flaass, Kostochka and Woodall are not premises, that their Theorem 2
gives $\max\{\lceil7k/8\rceil,r-1\}$ for $k\ge8$ and $r\ge7$, and that for
fixed $r\ge9$ the bound improves that coefficient $7/8$. It finds that the
entry's sketch of an eight-member obstruction in their parity family is
correct. It finds that the upper bound $2k$ of Bucić, Korándi and Sudakov
holds for exactly $r$ members and every $k$ only as $\max\{2k,r-1\}$. On
priority it finds that the zbMATH review of Kostochka (2002) "rules out
claiming an improvement throughout $r\ge9$ and leaves open whether there is
an improvement even at $r=9$". In its words, "Neither question in Problem 644
is settled by it. Priority and sharpness remain unestablished."

**What the reader did not check.** In the report's words: "I did not check
the unused parts of the proof note (lines 28–88 and 258–358), independently
reprove the published FKW and Bucić–Korándi–Sudakov theorems, read
Kostochka’s full 2002 paper, or conduct a wider literature search. I did not
run the $\lambda_9$ optimization or determine the complete-family lower bound
in the task, lines 243–262."

**What the report is not.** It is one reader's examination. It is not a graded
review and not a sign-off: the claim stays `claimed`, and no tier changes.

**The program.** `util/check_referee.py` is the reader's own program. It uses
only the Python standard library and reads no file. It checks the rounding
identities for every $k\le100{,}000$ and at $k=10^{30},\ldots,10^{30}+7$; the
selection lemma (1) on all 2,109 nonempty uniform families on a five-point
ground set; every sorted profile of the six-set certificate for $k\le96$ and
1,456 profiles near the case boundaries at $k=10^{30}$; the sets and the
nine-member witness, built for 4,539 profiles, every one with $k\le24$ and
five with $k=256$; the theorem for every family of
rank at most 1, 2, 3 and 4 on five points; padding on the subfamilies of the
nonempty subsets of a four-point set; the entry's parity-family obstruction
for $q=2,\ldots,32,43,100$; and the arithmetic of the published comparisons.
Run it from the repository root:

```sh
python3 -I wiki/problems/set_systems/E0644/claims/evidence/verify/second_reader_p9_bound/util/check_referee.py
```

Its checks are `assert` statements, so it checks nothing under `python -O`. It
is not an entry point of this repository's evidence command. At filing, on
2026-12-05, the program as filed was rerun with Python 3.14.7; it printed the
counts the report gives and exited 0.

**Edits at filing.**

- `report.md`: page metadata added at its top. In its text, ten links and two
  mentions of the task changed, and nothing else. Three links named files of
  this repository by machine-local paths of the checkout the reader read;
  each now gives the file's repository-relative path, with the reader's line
  number kept. Four named the texts of Fon-Der-Flaass, Kostochka and
  Woodall's paper and of Bucić, Korándi and Sudakov's paper that the reader
  read, two each; the library holds no file of either source, and each now
  says so in words, with the line number kept. One named the saved MaRDI
  page by a machine-local path; it now says in words that no file of the page
  is held, with the line number kept. The link to the reader's program names
  `util/check_referee.py`. The link to the report's own working copy names
  `report.md`. The two mentions named the task by a path in the reader's
  working folder; each now reads "the task".
- `util/check_referee.py`: copied byte for byte.
- `entry.md.txt`: one edit, on line 79. The entry named the supplied source
  file by a path in the working folders of this examination; that path now
  reads "a saved web page (MaRDI item Q1848148, not held here)". No line was
  added or removed.

No sentence was removed, and no statement, check, date or verdict changed. The
report's line numbers are those of the files as the reader read them on
2026-12-05. Its "task line" numbers count the task as the reader received it,
a ten-line preamble followed by the entry, so task line $N$ is line $N-10$ of
the filed entry.
