---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/statement_fidelity/grade
title: "Problem 18 statement fidelity grade"
desc: |
  Grade for Problem 18. The review finds that either bound answers all three
  parts of Problem 18 under the convention that each target may use a
  different set of divisors. For parts (a) and (c) the first target gives the
  strict fourth powers. The second gives strict sixth powers.
created: 2026-12-22T04:11:13Z
updated: 2026-12-22T04:11:13Z
---

# Problem 18 statement fidelity grade

***

Graded on 2026-12-22 UTC by the independent grader (GPT-6).

| Target | Grade for `report.md` | Statement fidelity verdict | Problem coverage |
| --- | --- | --- | --- |
| `Erdos18.erdos18_alpha3_loglog1` | **PASS** | refutation-failed | Full for (a), (b) and (c), including the strict fourth powers in (a) and (c). |
| `Erdos18.erdos18_alpha5` | **PASS** | refutation-failed | Full for (a), (b) and (c). The comparison gives strict sixth powers in (a) and (c). |

## Subject and independence

I graded the adjacent `report.md` against the extraction frozen at
2026-12-22 03:53:26 UTC. Its `subject.md` identifies the problem, convention,
claim excerpts, both result pages and source locators. The statements are
in `evidence/assets/comparator/Challenge.lean` lines 18–22 and 25–28,
selected by `evidence/assets/comparator/comparator.json` relative to the
formalization card. I applied the supplied `docs/verification.md`, in
particular “A separate Lean formalization” items 5 and 7.

The reviewer (GPT-6) records a fresh, isolated review, no part in authorship
or construction, unchanged inputs, the allowed and actual reading and no
excluded contact or search. The cited material and attacks agree with that
record. I found no evidence of excluded exposure. I graded in a separate
fresh context. I had no role in the source, comparison file or report and
read only the frozen packet, including its license.

## Grounds

Both headers quantify one real constant before every natural $n\ge2$ and
every natural $1\le t\le n!$. Those ranges exhaust the required integers.
The set may depend on both variables. Either factorial spelling has the
same meaning. Each member must be positive and divide $n!$, and the natural
sum of the distinct members must equal $t$. Each bound casts the cardinality
and $n$ to real numbers and uses natural logarithms. Neither statement
assumes practicality.
The challenge imports Mathlib and introduces no auxiliary definitions.

- **First target.** The non-strict bound is exactly
  $C(\log n)^3\log\log(n+16)$, with the shift inside both logarithms.
  The absent sign restriction cannot weaken Theorem 1.1. At $n=2,t=1$
  the only set is $\{1\}$ and the factor multiplying $C$ is positive,
  forcing $C>0$. Conversely the positive constant required there qualifies.
- **Second target.** The real witness and non-strict bound
  $C(\log n)^5$ agree with the second page. The same input forces a positive
  witness here too. No common constant across the two results is required.

The report tests the main potential quantifier error. One fixed set covering
all targets would need at least $n!+1$ subset sums including zero. The given
convention instead minimizes separately for each target. Taking a representing
subset can only reduce the size, and a representation is its own full subset
sum. Thus the minima agree. Each header ensures their existence and
practicality. The finite maximum is unchanged by including $n!$, which costs
one divisor just as the target 1 does.

For a separate check, put $L=\log n$. The first bound is $o(L^4)$ since
$n+16\le n^2$ eventually and $\log(2L)/L\to0$. The second is $o(L^6)$
since $C/L\to0$. This gives (c) separately, with strict inequalities for
sufficiently large $n$. For (a), $n!\ge2^{n-1}$ implies
$\log\log(n!)\ge L/2$ eventually, enough for the same strict powers along
infinitely many distinct factorials. For (b), each fixed power $L^k$ is
$o(n^\varepsilon)$ for every $\varepsilon>0$. The fifth-power estimate
alone does not give a fourth power by this argument.

## Contract and limits

The report preserves the hypotheses, derives the vulnerable steps, tests
alternative readings and checks the consequences separately. Its checklist
addresses every applicable Erdos item for each target. Computation and
reproduction are explicitly inapplicable. The result pages supply comparison
statements only. Neither implication consumes the other target or a local
claim requiring a standing check.

This grade covers the mathematical meaning of the frozen types under the
ordinary Mathlib semantics. The configuration names both targets and no
separate definitions. It supplies no evidence of actual axiom use or
definition equality. The challenge contains placeholder proofs. Source
correspondence, elaboration, proof checking and replay remain outside this
grade. It confers no tier or independent acceptance of the proofs.
