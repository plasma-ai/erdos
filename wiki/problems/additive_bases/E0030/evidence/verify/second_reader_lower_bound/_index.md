---
name: problems/additive_bases/E0030/evidence/verify/second_reader_lower_bound
title: A second reader's examination of the explicit lower bound
desc: |
  A second reader, Claude Opus in a fresh context, examined on 2026-12-05 the
  derivation of h(N) >= sqrt(N+1) - (11/25)(N+1)^(1/4) log(N+1) for N >= 120
  and found the statement to hold as written, with two repairs to the
  derivation's text and the Riemann hypothesis taken as given.
created: 2026-12-05T03:57:55Z
updated: 2026-12-05T03:57:55Z
---

# A second reader's examination of the explicit lower bound

[[problems/additive_bases/E0030/evidence/verify/_index|..]]

[[problems/additive_bases/E0030/evidence/verify/second_reader_lower_bound/report|report]]: The report of 2026-12-05 of a second reader on the derivation of
h(N) >= sqrt(N+1) - (11/25)(N+1)^(1/4) log(N+1) for N >= 120: verdict
repaired, the statement holding as written with the Riemann hypothesis
taken as given.

***

**What was examined.** The statement that, with the Riemann hypothesis for the
zeta function, every integer $N\ge120$ has

$$h(N)\ \ge\ \sqrt{N+1}-\tfrac{11}{25}\,(N+1)^{1/4}\log(N+1),$$

where $h(N)$ is the largest size of a Sidon set in $\{1,\ldots,N\}$ and $\log$
is the natural logarithm, with its derivation in four steps from Theorem 5 of
Carneiro, Milinovich and Soundararajan and from Bose's construction. The
[entry put to the reader](../../assets/second_reader_lower_bound/entry.md.txt)
is kept as it was put, the two slips the report repairs included. The
examination was made on 2026-12-05. The derivation now stands on the
[problem page](../../../_index.md) with the repairs made.

**Who read it.** A second reader: Claude Opus, started afresh, with the entry
and the paper (arXiv:1708.04122v2) as its only inputs beside this repository.
It is one reader's examination. It is not a graded review, and it does not
make the bound a claim of this project.

**The verdict**, in the [report](report.md)'s words: "VERDICT: REPAIRED. The
statement holds exactly as written, given the Riemann hypothesis for the zeta
function, which this report takes as given as the entry asks." The two
repairs, neither to the statement:

- the value of $x$ at $N=120$ is $4.00143\ldots$, where the entry printed
  $4.0013\ldots$;
- the entry's reason for passing from Bose's property modulo $q^2-1$ to
  integers needs more than the survey it cites prints; the report closes it
  with two short arguments (its finding 3) and notes that the survey gives the
  set's size $p$ in its annotation of its reference [6].

The report also finds that Theorem 5 is quoted correctly and that, for
$x\le4\cdot10^{18}$, it rests on a published prime-gap computation; that the
inequality fails at $N=1$ and, by a computation that uses neither the Riemann
hypothesis nor Theorem 5, holds for every $N$ from $2$ to about $10^{22}$, so
that $120$ is where the derivation starts and not where the inequality starts;
and that the bound implies the one of the outside note recorded on the problem
page for every $N\ge2$. It lists what may be stated and what must not: no
"$N\ge1$", no logarithm of another base, no claim that the bound is new, that
it advances the problem's question or that it is unconditional in the
published literature.

**What the reader did not check:** the Riemann hypothesis and its Lean proof,
which it took as given; the proof of Theorem 5 line by line; the prime-gap
computation of Oliveira e Silva, Herzog and Pardi and the two unconditional
results that the proof of Theorem 5 uses; the journal version of that paper;
Bose's paper of 1942, which is not held; and the sources of the page's context
sentences.

**The programs** `util/check_small.py` and `util/check_gaps.c` are the
reader's own, kept as it wrote them. They are not entry points of this
repository's evidence command.

**Edits at filing.** In the report, the path of the entry is replaced by the
path it has here; the sentence that lists the programs says that they are in
`util/` and that the four output files it names are not held; and where the
report gave the path of the text of O'Bryant's survey that the reader read,
it says that no file of the survey is held, with the line numbers kept. In
the entry, the same path is replaced by the same words. Nothing else is
changed: no statement, check, date or verdict. Three blank lines are added
before lists that followed a line of text directly.
