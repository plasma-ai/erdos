---
name: diophantine_problems/guillabert_2026_erdos_problem_324_lean/evidence/verify/statement_fidelity/report
title: "Problem 324 — statement fidelity"
desc: |
  Review for Problem 324. This certifies the existence statement, without
  specifying the odd-power construction.
created: 2026-12-22T01:04:28Z
updated: 2026-12-22T01:04:28Z
---

# Problem 324 — statement fidelity

***

**Verdict — refutation-failed for the result statement and the full problem.**
The type of `Erdos324.erdos_324` answers the existence question affirmatively.

**Coverage of the specified witness — refuted-as-stated.** The claim also
identifies $(X+1)^n$ for a sufficiently large odd $n$. The type leaves that
assertion open. The defect concerns what the type states. The mathematical
claim about odd powers remains unassessed.

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the statement on
2026-12-22 at 00:49 UTC. The subject was frozen at 00:48 UTC. The formal input
was `Challenge.lean` in the held archive of `max-otc/crx-erdos-324`, registry
`PALOMAR-2026-12-09-000013-v2`, revision
`a148f3fc5e2266efb9165090f3c212a829d59a43`. The comparison used the following
extracts in `subject.md`.

- Statement of `wiki/problems/diophantine_problems/E0324/_index.md`
- Claim of `wiki/problems/diophantine_problems/E0324/claims/2026_12_12_guillabert.md`
- Statement of `library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324.md`

The reviewer had no role in writing the subject and worked in a fresh context
isolated from its authors. The allowed and actual reading comprised only the
frozen `subject.md`, `Challenge.lean` and `verification.md` for Problems 212,
324 and 885. Only the Problem 324 inputs bear on this finding. The files were
read as supplied, without changes. No outside search, proof, replay outcome,
prior judgment or author discussion entered the review.

## Restatement

There exists one integer-coefficient polynomial $f$ such that for all
$a,b,c,d\in\mathbb N$, including zero,

$$
a<b,\quad c<d,\quad f(a)+f(b)=f(c)+f(d)
\quad\Longrightarrow\quad a=c\text{ and }b=d.
$$

There are no hypotheses. Write $P(f)$ for this condition on $f$.

## Weakest steps

1. The set in `InjOn` consists of pairs of naturals in strict increasing
   order. The membership tests apply to both input pairs. Equality of the
   resulting ordered pairs means coordinatewise equality. Each two-element
   subset has exactly one such ordering, so distinct choices cannot collide.
   Conversely, if all sums indexed as in the question are distinct, equality
   of sums forces that same pair. The pairs may share an entry.
2. The scope `Polynomial` gives the ordinary ring $\mathbb Z[X]$.
   Each natural input is cast to an integer before evaluation, so the sum
   lies in $\mathbb Z$ even for negative coefficients. There is no truncation,
   reduction modulo a number or upper bound on inputs. The existential
   quantifier precedes the entire injectivity condition.

To test the boundary, $f=X^2$ gives equal sums on $(0,5)$ and $(3,4)$.
The type detects this collision. With $f=X$, the pairs $(0,3)$ and $(1,2)$
collide despite distinct values at every individual input. A test of
injectivity of $f$ alone would miss this. A reversed pair or a pair on the
diagonal cannot force a collision because it lies outside the domain.

## Strongest attack — the polynomial in the claim

The formal conclusion is $\exists f\in\mathbb Z[X],\ P(f)$. It has no
exponent variable, parity test, lower bound or equation specifying $f$.
In fact, from any witness $f$ construct

$$
g(X)=f(X)+2-f(0).
$$

Every pair sum changes by the same integer $2(2-f(0))$, so $P(g)$ follows.
Yet $g(0)=2$, whereas $(X+1)^n$ takes the value $1$ at zero for every natural
$n$. Thus even a successful witness need not have the proposed form.

The existence of one suitable odd power would suffice for the problem.
The target supplies no identification of such a power. The stronger reading
that every odd exponent beyond a threshold works also needs a separate
argument. The translation above defeats identification of an arbitrary
witness with the proposed family. It gives no counterexample to the family
itself. A proof might use that family internally.

## Scope and dependency checks

- **Quantifiers and conventions.** The unrestricted existence statement
  matches the result page and all pairs required by the problem. Removing
  zero, requiring disjoint pairs or allowing a different polynomial for each
  finite range would weaken it.
- **Consequences and uniformity.** Existence answers the entire problem.
  Coverage of the construction in the claim fails for the reason above.
  No estimate uniform in the exponent follows from the displayed type.
- **Premises and circularity.** The comparison uses only standard polynomial
  evaluation, integer arithmetic and set injectivity. The proposed family
  supplies no premise. No local claim or external source theorem is assumed.
- **Other checks.** No induction, density, statistical inference, extremum,
  numerical verification or rerun claim is involved. The sample collisions
  test the reading of the predicates only.

The challenge contains a proof placeholder. This review assesses neither
the proof nor agreement with the solution module cited by the result page.
It does not certify any particular choice of polynomial.
