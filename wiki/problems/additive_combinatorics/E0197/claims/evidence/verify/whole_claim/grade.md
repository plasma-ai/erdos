---
name: problems/additive_combinatorics/E0197/claims/evidence/verify/whole_claim/grade
title: "Grade for the written proof of Problem 197"
desc: |
  PASS on 22 December 2026 for the review of the written negative answer,
  including the finite-part case.
created: 2026-12-22T05:17:08Z
updated: 2026-12-22T05:17:08Z
---

# Grade for the written proof of Problem 197

***

**PASS.** I accept the **refutation-failed** verdict in the adjacent
`report.md` for the written negative answer, including the finite-part
completion.

**Grader.** Independent mathematical grader, GPT-6. I examined the report and
its subject on 2026-12-22 at 05:07:40 UTC. I had a fresh grading context,
separate from the authors and the independent mathematical reviewer (GPT-6). I
took no part in writing the argument or its review. My entire mathematical read
set was the supplied `verification.md`, `subject.md`, `proof.md`,
`corrections.md` and `report.md`. I received no excluded mathematical material.
The report records its own refutation charge, fresh context, lack of author
involvement, unchanged read set and lack of outside exposure. I found no
conflict with that account or contamination in the assignment.

## Scope and contract

The local freeze of 2026-12-22 at 04:52:30 UTC names the Statement in
`wiki/problems/additive_combinatorics/E0197/_index.md` and the mathematical
assertion in the Claim in
`wiki/problems/additive_combinatorics/E0197/claims/2026_12_03_humanfia.md`. The
proof subject is the opening and §§1–11 of `proof.md` together with the
mathematical notes in `corrections.md` in the
[fixed 3 December 2026 edition](https://github.com/humanfia/math/tree/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference).
The review identifies these texts, their conventions and its examination time.

The restatement covers every partition and pair of enumerations of order type
ω, with an increasing or decreasing arithmetic progression in the values at
three strictly ordered indices. It requires no equal spacing of indices.
Translation handles the zero convention. When one part is finite, restrict the
other enumeration to an entire tail. Its first term and first subsequent larger
term force their still larger reflection to have occurred already. This proves
the required case of Fact 3 directly. The report discloses that the cited paper
was unread. I found no dependence on it, no consumed native claim, no pending
premise and no hidden conditional hypothesis.

The checklist covers quantifiers, null sets, circularity and termination,
transport between models, finite and statistical inference, uniformity,
extrema, composition and source fidelity. Computation and reproduction are
explicitly inapplicable. The finite grid and the path bounds are mathematical
arguments. There is no numerical or software result to rerun. The three
identified weakest steps have independent derivations. The strongest attack
tests a genuine risk in §4, the substitution of a reflection graph into a
product almost-everywhere assertion. The report checks the rest of the
deductions through the application to the original enumerations.

## Checks on the reasoning

- **Extraction and section tests (§§1–3).** Adjusting finite drifts is
  compatible with exact retention only on a subgroup with zero drift on its
  relations. The constant tests and the later diagonal choices meet that
  requirement. A persistent Fourier error either occurs at bounded rank in the
  coefficient list by Parseval or is within bounded scaled distance of a mode
  of a continuous approximation. Both reduce to a weak test with a real
  exponential. Reflection of the first coordinate at fixed midpoint preserves
  the integration measure. The four-point swap handles adjacent ties on
  diagonal sections where the selected field has atomless law. I also checked
  the independent grid argument. The largest power of two dividing a stride
  puts the two endpoint pairs on opposite parities of a common ladder.
  Odd-radius comparisons separate the intervals. Their integrated lengths would
  total at least $8192/1024^2=1/128$ on a box of area $1/256$. This route
  avoids the ambiguity about the conditional mean of a character in §2. In the
  varying array, the two adjacent anchors are chosen before the late scale in
  each row. Their two images balance the parity cosets, which gives the uniform
  lower proportions used below.
- **Two common ranks (§4).** The reversed-order inequalities squeeze all four
  weights to equalities. Conditional independence then gives zero variance in
  each good cell at the specified layer and moving coset. Each affine marginal
  is absolutely continuous there. On the original input cell a slope $s$
  restricts to a subcell of relative mass $1/s$, so the two bad fractions cost
  at most $3s\eta$ together. The strict comparison excludes a double occurrence
  of the tested colour on good outputs. Complementary marginals then exclude
  the other double occurrence. Reversing an edge preserves this event on the
  original sample. The report can therefore safely use the notes' larger
  $18\eta$ allowance per edge.
- **Marked tests (§4).** In the agreeing order, the second anchor differs by
  twice the displacement. In the reversed order, equality of the two
  expressions $4n-2f-g$ fixes the last anchor to $2f+g+4Md-2f'$. The required
  colour exists along the corresponding progression for either starting
  orientation. A pair of unmarked references of each colour supplies the two
  ranks for each role, including displaced endpoints. The sumset proof makes
  the number of displacements uniform even though their sizes can vary.
  Counting both orientations gives at most $4k_0\cdot4\cdot2\cdot2=64k_0$
  forms. Adding twice the translation cost for both marked entries gives
  exactly the reported $K$. Its choice of $\eta$ leaves strict slack for both
  the interior window and the final lower proportion before $M$ is chosen. In
  the enlargement step a run of length $h$ with $e$ marks satisfies
  $h\le4e+1\le5e$, including a run at an end. The count therefore applies on
  the full interval. The correction note alone supplies no such construction.
- **Packing and linked intervals (§§5–6).** The displacement truncation
  precedes the time average, so escaping images cannot invalidate the half
  bound. At equality the disjoint images exhaust the gaps. The normalized
  doubling equation forces the middle third and the adjacent gaps then fix a
  common tile width. For linked intervals, the two clipped ratios force
  $v+Pu=2b+o(a)$ at positive limiting left fraction. A returned interval
  strictly inside the original component must have limiting start factor one.
  For the factor $\tau(2-\tau^+)$ this forces a drop of at least $(P-1)^2$. The
  preliminary halvings leave room for the finitely many upward steps. The
  resulting comparable zero-fraction families allow the two distinct small
  anchors to propagate a pure interval to a forbidden ratio.
- **Stability and cuts (§§7–9).** Late row selection preserves divergence after
  shrinking. The common base marginal controls the approximation of a
  measurable stable rank graph, and atomlessness avoids the jumps of the
  limiting cumulative. This proves the graph restriction on the retained phase
  even after lifting. The diagonal upper bound for the chain preserves every
  earlier factor. The joint-stability argument uses positive real overlap near
  the reflected coordinate followed by the same-kernel tied test. For the
  stationary cut the two carries fill the two cosets of the doubled
  connected-fibre kernel. For an admissible carry and an anchor over the
  essential support, the tie argument makes the decrease strict almost
  everywhere on the eligible set. At a cut through zero, the small moving
  anchor tests both carries with the same limiting anchor rank in incompatible
  source ranges. For moving cuts, the two-class reflection argument makes each
  rational width superlevel null or conull. The centre equation then gives a
  locally multiplicative increment and an affine cut. Near-zero absence makes
  it stationary.
- **Average and final application (§§10–11).** The transfer-operator bound
  $1/(2A+t)<1/(A+t)$ gives a strictly positive multiplier. Equality would first
  force constant half weight and then extend the component by the tied
  comparison. Recurrence excludes tails off the global common-rank set. The
  dyadic change of both variables in the component average preserves
  logarithmic measure, so no uniform strict loss is needed. The common-rank
  comparison direction is invariant, allowing the average for almost every
  ordered pair. Both means must be half. The cases with two or zero common
  ranks are then covered by §§4 and 9. In the remaining case a character
  nontrivial on the connected projection kernel would give the entire
  nonconstant supported rank law over almost every retained phase,
  contradicting the positive stable domain. Once the character descends, the
  conditional product over moving cosets forces complementary indicators. The
  first Fourier modes imply width doubling. Invariance would give a positive
  finite variable the law of twice itself, impossible by its tail
  probabilities.

The grade relies on standard measure theory, compact abelian duality and
Fourier analysis at the interfaces stated in the report. It covers the supplied
written argument and its mathematical application only. It makes no finding
about a formal proof, a build, any project status or any other edition.
