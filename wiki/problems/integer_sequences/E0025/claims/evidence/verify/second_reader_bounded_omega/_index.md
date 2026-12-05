---
name: problems/integer_sequences/E0025/claims/evidence/verify/second_reader_bounded_omega
desc: |
  A second reader's examination of 2026-12-05 of Plasma AI's theorem that the
  sifted set of Problem 25 has natural density when a bounded number of primes
  divide each modulus exactly once: the theorem and its proof stand, with one
  definition to correct.
tags: []
sources: []
created: 2026-12-05T03:53:20Z
updated: 2026-12-05T03:53:20Z
---

# problems/integer_sequences/E0025/claims/evidence/verify/second_reader_bounded_omega

[[problems/integer_sequences/E0025/claims/evidence/verify/_index|..]]

[[problems/integer_sequences/E0025/claims/evidence/verify/second_reader_bounded_omega/report|report]]: The report of 2026-12-05 of a second reader on Plasma AI's theorem that the
sifted set of Problem 25 has natural density when a bounded number of primes
divide each modulus exactly once: verdict stands, with one definition of
logarithmic density to correct before filing.

***

## What was examined

The theorem filed as
[[problems/integer_sequences/E0025/claims/2026_12_05_plasma_ai|Plasma AI's claim on Problem 25]]:
for every integer $r\ge0$, every finite or infinite set $Q$ of distinct
positive integers with $\lambda(q)\le r$ for all $q\in Q$, where $\lambda(q)$
is the number of primes dividing $q$ exactly once, and every choice of one
integer $a_q$ for each $q\in Q$, the set $B$ of integers $n\ge1$ with $q\le n$
and $n\equiv a_q\pmod q$ for some $q\in Q$ has natural density $\mu(U)$, the
Haar measure of the union $U$ of the full classes $[a_q]_q$ in
$\widehat{\mathbb Z}$, and its complement $A$ has natural density and
logarithmic density $1-\mu(U)$.

Its proof is in two research notes of this repository, read as they stood on
2026-12-05: the theorem and its whole proof in
`wiki/research/erdos_25/squarefull_kernel_truncation.md`, lines 15--293, and
the finite counting inequality (1) that the proof uses, with its proof, in
`wiki/research/erdos_25/bounded_prime_rank.md`, section "A finite counting and
harmonic estimate", lines 37--105. The examination was made on 2026-12-05.

[The entry put to the reader](../../assets/second_reader_bounded_omega/entry.md.txt)
is kept as it was put, verbatim, with the wording the report corrects; it
holds no private path, so nothing in it is changed. The reader received the
entry after a preamble of ten lines of working instructions, which is not
filed, so the report's line numbers in the entry run ten ahead of the filed
copy's: its "lines 56–59" (section 2) are lines 46--49 here, and its "lines
172–206" (heading of section 12) are lines 162--196 here. The report's line
numbers in the research notes and other repository files are those of the
files as they stood on 2026-12-05.

## Who read it

A second reader: GPT-6.2 Astra at reasoning effort max, in a fresh context on
2026-12-05 that could read only this repository and the entry, with no network.
It wrote and ran a program of its own, filed as `util/verify.py`.

## The verdict

In the [report](report.md)'s own words: "VERDICT: STANDS", and "The theorem
and its proof in the research note stand." Its section 1 gives the statement
the corpus may file, which the claim page states. Sections 3 to 10 check the
finite counting inequality, the estimates (2)--(7), the moving cutoff and the
large powerful kernels, the refinement on a fiber, the cost of the changed
activation and the final approximation, and find each correct. Section 11
reports the program: "All checks passed." Section 12 says: "File this as a
partial result of Plasma AI on Problem 25." It puts outside the filing a rate
of convergence for $d(B)$, a growing bound $r$, and several residues per
original modulus.

The report orders one correction, in section 2: lines 46--49 of the filed
entry define logarithmic density $\delta$ by
$\sum_{n\in S,\,n\le X}1/n\sim\delta\log X$, which is undefined at
$\delta=0$; the report replaces it with
$H_A(X)=\delta\log X+o(\log X)$ for all $\delta\in[0,1]$, the normalized limit
of its section 1, and gives a family with $\mu(U)=1$ whose survivor set is
$\{1,11\}$. The claim page states the logarithmic density in that form. The
two research notes do not define logarithmic density with $\sim$ and needed
no change. Section 12 also qualifies two remarks of the entry: the theorem
includes only the one-residue part of the earlier bounded-$\Omega$ result,
which allows several residues per modulus, and the entry's example of the
moduli $2p$ already has $\Omega(q)=2$.

## What the reader did not check

In the report's words: "I did not referee the separate product obstruction,
growing-rank estimates (21)–(23), the bounded-$\Omega$ density proof using the
zero–one law, or the prior-art proofs." It did not verify the search result
for Araújo's *Sarnak's Program for Erdős Sieves, Part I* that the entry
reports, and it did not establish publication priority. "The limiting
assertions above follow from the proof, with the program checking finite
instances."

## What this record is

One reader's examination of the statement and its proof. It is not a graded
review and not a sign-off, and it confers no tier: the research notes stay
author-recorded. The claim is `claimed` until Plasma AI signs off.

## The program

`util/verify.py` is the reader's own program, copied byte for byte. It uses
only the Python standard library and reads and writes no file. The report says
it was run as `python3 -I -S -B verify.py`. It is not an entry point of this
repository's evidence command.

## Edits at filing

The report is filed as returned except for these edits; no statement, check,
date or verdict changed.

1. Page metadata (`title`, `desc`) and the separator `***` are added above the
   report.
2. In the heading of section 2, the path of the reader's copy of the entry is
   replaced by "the entry put to the reader".
3. In section 2, the link "Submission", to the same copy at line 56, now reads
   "Submission: the entry put to the reader, line 56".
4. Eight links that gave a local path of a file of this repository with a line
   number now give the file's repository path and the line number as plain
   text: "Kernel note" and "Problem 25" (section 1), "Corpus definition"
   (section 2), "Rank note" (section 3), and "Recorded claims", "Earlier
   theorem", "Held Theorem 1" and "Araújo, Definition 2.5" (section 12).
5. In section 11, the link to the program names `util/verify.py`.
6. The last link, to the reader's working copy of the report, now reads
   "Referee report: this report".
