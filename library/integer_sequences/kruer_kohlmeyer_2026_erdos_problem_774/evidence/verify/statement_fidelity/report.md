---
name: integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/statement_fidelity/report
title: "Problem 774 statement fidelity"
desc: |
  Review for Problem 774. The review covers the finite union for infinite sets
  and a common bound on the number of colors for all sets at each fixed
  positive proportion.
created: 2026-12-22T03:40:24Z
updated: 2026-12-22T03:40:24Z
---

# Problem 774 statement fidelity

***

## Subject and independence

Frozen 2026-12-22 03:30:49 UTC. Examined 2026-12-22 03:31:30 UTC.
The question is whether the two selected declarations state the claimed
uniform coloring and the full finite-union answer. The source card is
`library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/`.
The frozen inputs were

- `evidence/assets/comparator/Challenge.lean` under that card, module
  `Challenge`, lines 28–38, 44–57 and 62–64, and the adjacent
  `comparator.json` selecting both declarations below.
- `erdos774_uniform.md` under that card, Statement, lines 13–22.
- `wiki/problems/integer_sequences/E0774/_index.md`, Statement,
  lines 25–33, and
  `wiki/problems/integer_sequences/E0774/claims/2026_12_12_kruer_kohlmeyer.md`,
  Claim, lines 28–33.
- The supplied source metadata type for `Erdos774.erdos_774`. The
  extraction locates the uniform and main declarations at lines 5424
  and 5434 respectively of the unwrapped submission.

I was the independent statement reviewer (GPT-6), in a fresh context
without authorship, collaboration or prior work on this subject. The
assignment allowed two isolated problem packets. For this review I read
the unchanged excerpts listed above, the challenge, the selector and
the supplied `docs/verification.md` contract. The license was allowed and
unused. I used no mathematical input from the other packet and saw no
working tree, advocacy, sibling verdict or outside search result.

## Definitions and attempted refutations

**Finite sums.** Both `Set.IsDissociated` and
`Bounty.Erdos774.Dissociated` restrict the same natural-number sum map
to all finite subsets of the given set. Injectivity there says equal
sums force equality of subsets. A finset forgets order and has no
repetitions. The empty subset, the whole set when finite, and overlapping
pairs are all included. For instance, $\{1,2,3\}$ fails because
$\{1,2\}$ and $\{3\}$ collide. I read the problem's subset notation
inclusively, as in the result's requirement on all finite subsets.

**Size and dependence.** Unfolding `Set.IsProportionatelyDissociated`
requires exactly that there exist a real $c>0$ with
`Bounty.Erdos774.Extracts c A`. The same $c$ works for every finite
$B\subseteq A$. The witness can vary with $B$ and must lie inside it.
Both comparisons use real cardinality casts and the inclusive bound
$|D|\ge c|B|$. For $|B|=3$ and $c=1/2$ this requires at least two
elements. Neither definition rounds the threshold down. The global
constant is the problem's proportional lower bound for a fixed $A$.

**Zero and small sets.** Although Lean includes zero in the naturals,
$B=\{0\}$ would require the singleton itself for any positive proportion
if a witness exists. It has the same sum as the empty subset, so no
eligible set contains zero. Restricting the problem to positive naturals
therefore gives the same eligible sets. Empty $B$ admits the empty
witness. For $c>1$ the singleton test excludes every nonempty set.

## Bounty.Erdos774.erdos774_uniform

Under `Uniform`, each real $c>0$ gets one natural number $m$ before
quantifying over any set $A$ of naturals. For every such $A$, finite
or infinite, satisfying `Extracts c A`, `Colourable A m` supplies a
map on all naturals to the $m$ labels from zero through $m-1$. The map
may depend on $A$. Each label's fiber intersected with $A$ must be
dissociated. Values outside $A$ impose no constraints on those sums.
The empty set satisfies extraction for every $c$, yet there is no
function from the naturals to `Fin 0`. Thus $m=0$ cannot trivialize
the conclusion, even for $c>1$. Unused labels give harmless empty fibers.

**Verdict.** This matches the uniform result and the claim in full.
It also suffices for the entire problem. Given an eligible infinite $A$,
choose a positive constant that works for every finite subset and apply
the uniform statement to it. Take the image of the finite label set under
$i\mapsto\{t\in A:\chi(t)=i\}$. Each member is dissociated. Every
point of $A$ belongs to the fiber of its own label, and no outside point
is in any restricted fiber. The finite family therefore has union
exactly $A$.

## Bounty.target

The forward direction of `True ↔ P` gives $P$ outright and the reverse
direction is automatic. Here $P$ quantifies over every infinite set of
naturals satisfying the proportional condition. It requires a finite
set of sets, every member dissociated, whose union equals the given
set. Equality prevents extraneous points. Repeated pieces in a finite
list can be discarded, and a finite set of sets can be enumerated.
Disjointness is unnecessary. Infinitude is imposed on the input alone.

**Verdict.** This matches the supplied main type and gives the full
affirmative finite-union answer. The family can depend on the input.
The target itself supplies no common bound at fixed $c$. The separate
uniform declaration carries that part of the claim.

## Limits

This focused comparison assumes the usual Mathlib meanings of the imported
notation. The metadata type names the set predicates without their bodies.
I assessed the definitions in the challenge. I did not inspect a solution,
establish equality with external definitions, check a proof, build or
replay Lean, grade the report or assign a tier.
