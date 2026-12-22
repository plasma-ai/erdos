---
name: factorials_binomials/guillabert_2026_crx_erdos_373/evidence/verify/statement_fidelity/grade
title: "Problem 373 — grade of the statement fidelity review"
desc: |
  Grade for Problem 373. The list represents a nonincreasing tuple. Every
  factor is at least two.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 373 — grade of the statement fidelity review

***

**PASS** for the accompanying `report.md`. I accept **refutation-failed** for
the identification of `Erdos373.erdos_373` with the full Problem 373
Statement, Claim and `erdos_373` result. The finiteness assertion covers
all tuple lengths together.

## Subject and independence

I graded the report on 2026-12-22 at 02:30 UTC. The subject frozen at
02:23 UTC that day is registry PALOMAR-2026-12-15-000036-v1, archive
member `Challenge.lean`, lines 23–31, including `Erdos373.S`.

The reviewer (GPT-6) records a fresh context separate from authorship,
the frozen inputs and no excluded exposure. I was the independent
mathematical grader (GPT-6), in a separate fresh context, with no role in
writing the subject or the report. The allowed and actual read set was
`verification.md`, `subject.md`, `Challenge.lean` and `report.md` for each of
Problems 373, 881 and 887. The other two comparisons are independent of
this one. No prior grading, private argument or outside source entered
the assessment. I find no breach of independence.

## Checks

An empty list has product one, forcing $n=0$ or $1$. In either case
natural subtraction gives $n-1=0$, and no natural head value can meet
the strict inequality. For every remaining list, the head is at least
two, so $n\ge4$ and subtraction agrees with integer subtraction.
A one-entry list would require $a_1!=n!$ with $2\le a_1\le n-2$,
which is impossible.

The report correctly reads the pairwise relation in list order. Adjacent
inequalities give every required comparison by transitivity, including
ties. The last entry is therefore minimal. Requiring each entry to exceed
one gives exactly the stated lower bound. The product retains each copy
of a repeated factorial. Taking the entries in order and recovering $k$
as the length gives inverse encodings without assuming any length bound.
Finiteness of the set of pairs is thus equivalent to finiteness of the
tuples.

Both endpoints matter even for the finiteness question. If equality at
the upper endpoint were allowed, every $t\ge3$ would give $n=t!$ with
$(a_1,a_2)=(n-1,t)$ and $(n-1)!\,t!=n!$. The strict head test excludes
that infinite family. At the other end, $16!=14!\,5!\,2!$ could be padded
with arbitrarily many units. The entry test in `S` forbids this despite
the omission in the theorem comment. The report's repeated-factor check
also holds since $9!/7!=72=3!\,3!\,2!$.

## Limits

The report covers the applicable checklist, explains its boundary tests
and needs no external theorem or computational premise. This grade uses
the ordinary meanings of the imported definitions. It assesses statement
fidelity only. It certifies no proof, build, replay or tier.
