---
name: additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/statement_fidelity/grade
title: "Problem 881 — grade of the statement fidelity review"
desc: |
  Grade for Problem 881. The counterexample suffices for the question. The
  targets omit the stronger claim about distinct witnesses.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 881 — grade of the statement fidelity review

***

**PASS** for the accompanying `report.md`. I accept **refutation-failed**
for the negative answer to Problem 881. The second target also covers the
order-17 Claim. I accept **refuted-as-stated** only for the proposed
identification with the full statements of `theorem_1_1` and
`corollary_1_2`. The report makes no disproof of either written result.

## Subject and independence

I graded the report on 2026-12-22 at 02:30 UTC. The subject frozen at
02:23 UTC that day is registry PALOMAR-2026-12-03-000121-v1, archive
member `Challenge.lean`, lines 24–43. I compared both targets and the
definitions `IsAsymptoticAddBasisOfOrder` and
`IsMinimalAsymptoticAddBasisOfOrder` in `Erdos881` with the supplied
Statement, Formulation, Claim and both result statements.

The independent reviewer (GPT-6) records a fresh context, no authorship
and no excluded exposure. I was the independent mathematical grader
(GPT-6), in a separate fresh context, with no role in writing the subject
or the report. The allowed and actual read set was `verification.md`,
`subject.md`, `Challenge.lean` and `report.md` for each of Problems 373,
881 and 887. Neither other comparison supplies a premise. I received no
prior grading, private argument or outside material. The independence
record is adequate.

## Target checks

Eventuality on the naturals puts a single threshold before the choice of
$n$ and a representation after it. The $r$ positions of a function on
`Fin r` can take repeated values. Write $E_r$ for this exact-length
condition and $U_r$ for the supplied at-most condition.

**`Erdos881.erdos_881_disproof`.** Classical negation gives one $k,A$
with $E_k(A)$ and failure of both $E_k$ and $E_{k+1}$ after every infinite
deletion. The order-$k$ failure comes from minimality. Neither $k=0$
nor finite $A$ can cover a tail. For $m=\min A$, the bijection $a\mapsto
a-m$ transports deletions, and for each remainder $X$ it shifts every
exact $r$-sum down by exactly $rm$. Thus tail coverage in either direction
survives translation even if $m$ was removed. This yields a witness
containing zero to which the next argument applies. The order is
unspecified.

**`Erdos881.erdos_881_counterexample`.** Here $k=17$ and $0\in A$.
Suppose some infinite $B\subseteq A$ leaves $U_{18}$. The infinite
deletion $B\setminus\{0\}$ leaves a superset of the remainder containing
zero. Padding gives $E_{18}$ there, contradicting the target. Failure of
$U_{18}$ implies failure of $U_{17}$, and $E_{17}(A)$ gives $U_{17}(A)$.
This establishes the claimed minimality and negative answer at the same
order. If the domain begins at one, dropping zero from the initial set
preserves all positive at-most representations and every successful
deletion would lift to the original set.

The report correctly rejects padding in an arbitrary remainder. The odd
positive integers satisfy $U_2$ but fail $E_2$ by parity. Conversely, a
witness to the written order-17 Claim under the at-most convention could
be enlarged by zero to give the second target. An infinite deletion
still removes infinitely many original members, and any exact sum in the
remainder reduces to an at-most sum there by dropping zeros. This checks
the strength of the existential Claim in both directions.

## Result boundaries and limits

The second target gives the initial threshold in Theorem 1.1. Its
deletion hypothesis excludes $B=\{a\}$. A value absent after deleting
infinitely many members need not stay absent on restoring all but $a$.
No target specifies distinct missing values for the individual nonzero
members. The report correctly distinguishes this gap from a disproof.

Given the written assignment $a\mapsto n_a$, every infinite deletion
contains infinitely many nonzero $a$. Their distinct values are unbounded.
For each such $a$, the singleton remainder contains zero and contains the
final remainder, so padding rules out even at-most-18 representations of
$n_a$ in the latter. This verifies the report's conditional derivation of
Corollary 1.2 for every such $A$. The registered existential witness gives
the conclusion for one set. The universal conditional is a separate
deduction.

The checklist and attacks address both conventions and the scope of both
results. The comparison assumes the supplied formulation and ordinary
meanings of the imported notation. No computational or external theorem
premise is needed. This grade assesses statement fidelity only and
certifies no proof, build, replay or tier.
