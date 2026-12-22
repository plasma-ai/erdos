---
name: extremal_graph_theory/hong_2026_erdos_611_lean/evidence/verify/statement_fidelity/grade
title: "Problem 611 — Grade of the statement-fidelity review"
desc: |
  Grade for Problem 611. The growth statement uses a fixed parameter strictly
  between zero and one.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 611 — Grade of the statement-fidelity review

***

**PASS** for [report.md](report.md), examined 2026-12-22 02:30 UTC. I accept
**refutation-failed** for all four registered targets on statement fidelity.
They give the full Claim, a negative answer to the first question and
the order of the threshold for each fixed $0<c<1$ in the second.

## Subject and independence

I was the independent grader (GPT-6), distinct from the author and the
independent reviewer (GPT-6). I had no part in producing the subject or
report. I worked in a fresh, isolated context. The allowed and actual
reading comprised only `verification.md`, `subject.md`, `Challenge.lean`
and `report.md` for Problems 611, 670 and 708. Only the 611 materials enter
this grade. I received no proofs, private arguments, earlier grades or
outside material. The reviewer records a separate fresh context, the
three supplied inputs per problem and no excluded exposure. I find no
independence defect.

The subject was frozen 2026-12-22 at 02:23 UTC. I compared
`src/JSP496/Challenge.lean` in `PALOMAR-2026-12-19-000234-v1` with the
supplied sections of

- `wiki/problems/extremal_graph_theory/E0611/_index.md` (Statement and Formulation),
- `wiki/problems/extremal_graph_theory/E0611/claims/2026_12_11_davis.md` (Claim),
- `library/extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets.md`
  (Statement).

## Checks on the verdict

In a simple graph on `Fin n`, maximality of a finite clique is by
inclusion. There is at least one such clique, even at $n=0$. Thus the
real lower bound on every size tests the minimum $q$ without rounding
down. The transversal predicate tests only maximal cliques of size at
least two and permits a different meeting vertex for each. All vertices
together suffice, so its natural infimum $T$ is attained.

- `JSP496.R01_neg` negates a uniform tail bound over graphs. It fixes
  some $c,\varepsilon>0$ for which every cutoff admits an order and a
  graph with $q\ge cn$ and $T>\varepsilon n$. This is precisely the
  negative answer to the universal sublinearity question.
- `JSP496.R01_strong` gives every sufficiently large order for each
  $0<c<1$, with $\delta>0$ fixed before the order and graph. Taking
  $\varepsilon=\delta/2$ gives strict violations at positive orders.
- `JSP496.R02_theta` uses the least natural sufficient threshold $K_c(n)$.
  The choice $n+1$ always works since $q\le n$. The two norm comparisons
  with $n$ therefore compare actual nonnegative minima and yield eventual
  positive linear bounds with constants depending on $c$. Failure at
  $K_c(n)-1$ alone permits equality in $T\ge(1-c)n$. The report correctly
  uses $K_{c/2}(n)\ge an$ instead. For $an\ge2$, failure one step below
  this minimum yields $q\ge an/2$ and $T\ge(1-c/2)n>(1-c)n$, as the
  Claim requires.
- `JSP496.erdos_611_all_targets` conjoins exactly those three clauses.
  The two constructions need no common graph, parameter or cutoff.

I tested the convention change on a single edge with $r>0$ isolates.
The paper's minimum among big cliques is two, but $q=1$. Removing the
isolates and replacing one endpoint by $r+1$ pairwise adjacent copies
turns this example into a complete graph with the same $T=1$. In general
this replacement cannot introduce a new kind of maximal clique. A clique
using any copy can add all the other copies, and one avoiding them can
extend into the block exactly when it could add the original vertex.
Thus big maximal cliques correspond, sizes never decrease and a hitting
set projects or lifts without increasing size. This verifies the report's
transfer at fixed order. Edgeless graphs have $T=0$ and cannot violate
either bound for $n>0$ and $0<c<1$.

## Coverage and limits

The report covers the definitions, quantifiers, weakest implications,
checklist, failed attack and assumptions. Its boundary qualifications
matter. For $c\ge1$ and positive order the paper's edgeless graph defeats
every strict threshold, whereas the formal minimum is $n+1$. At order
zero the formal threshold is one. The growth target makes no assertion
outside $0<c<1$ or about the best linear coefficient. The negative
answer to the first question needs only one admissible $c$.

I found no missing premise in these statement comparisons. They use
ordinary finite graph, order and asymptotic conventions. No computation
or external theorem is needed. This grade makes no finding on proofs,
builds, replay or claim tier.
