---
name: set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/evidence/verify/statement_fidelity/report
title: "Problem 592 · Whole-statement fidelity"
desc: |
  Review of statement fidelity for Problem 592.
created: 2026-12-22T10:38:05Z
updated: 2026-12-22T10:38:05Z
---

# Problem 592 · Whole-statement fidelity

***

## Subject and independence

**Reviewer.** Independent adversarial statement reviewer (GPT-6). Frozen
2026-12-22T06:14:01Z. Examined 2026-12-22T06:16:12Z. I tried to disprove
that the prescribed type gives the entire classification, including the
claimed application to the problem under its stated reading. All checks
and independent derivations are in this report.

**Frozen mathematical inputs.** I read the following excerpts in
`subject.md`, at the indicated corpus locations.

- `wiki/problems/set_theory/E0592/_index.md`, lines 25–27 and the supplied
  part of 29–31. The formulation uses $\alpha=\omega^\beta$ for the
  misprinted exponent.
- `wiki/problems/set_theory/E0592/claims/2026_12_15_sanchez_foschiatti.md`,
  lines 34–39. Both implications and the answer to the problem are in scope.
- `library/set_theory/sanchez_foschiatti_2026_classification_countable_partition_ordinals_triangles/theorem_1_1.md`,
  lines 18–29 through the convention on multiplicity.

**Formal input.** In `JoaFoschiatti/erdos-592-palomar` at external revision
`61f09883ff124fd1f89a752eedf6a4b7effb2203`, the supplied root module
`Challenge.lean` prescribes `Erdos592.erdos_592` at lines 62–64. Its
statement uses `OrdinalCardinalRamsey` at lines 37–43 and
`Erdos592.erdos_592.answer` at lines 52–58. Root `comparator.json` selects
exactly that theorem between modules `Challenge` and `Solution`. The
supplied toolchain identification is `leanprover/lean4:v4.37.0`.

**Isolation and reading depth.** I had a fresh review context, no role in
constructing the subject, no prior work relying on it and no exposure to
advocacy, earlier assessments or other reviewers' findings. The allowed
and actual reading was the frozen `subject.md`, `Challenge.lean`,
`comparator.json`, `LICENSE` and `verification.md` (the supplied copy of
`docs/verification.md`). I read the same supplied texts throughout, observed
no changes and did not compare them to a checkout. I used no outside search
or material. I take source locations and the freeze as supplied.

The named solution declaration in `Solution.lean`, lines 30–31, the answer
there and the predicate in `Ordinal592/Ramsey.lean` were outside the read
set. So were dependency sources, build pins and replay evidence. The review
is a mathematical reading of the target, using standard meanings of imported
operations. It does not establish elaboration, agreement of two compiled
environments, or a proof of the classification. No program or proof was run.

## (a) Restatement

In every universe, for each ordinal $\beta$ of cardinality at most
$\aleph_0$, set $\alpha=\omega^\beta$ using ordinal exponentiation.
For **every** two-colouring of the unordered pairs of distinct points
of a well-order of type $\alpha$, there must be a subset of inherited
order type $\alpha$ with all pairs red, or three distinct points with
all pairs blue. The assertion is that this universal property holds
**if and only if** one of the following holds.

1. $\beta$ is $0$, $1$ or $2$.
2. $\beta=\omega^\gamma$ and $\gamma$ is an ordinal sum of one or two
   powers of $\omega$ in nonincreasing order.
3. $\beta=\omega^\gamma$ and $\gamma$ is such a sum of three powers.
   Each summand independently is $1$ or a fixed point of
   $x\mapsto\omega^x$.

Equal summands occupy separate positions. The colouring determines which
alternative occurs and the witness may depend on it. In particular, failure
of the list for a countable $\beta$ means there exists a colouring avoiding
both targets. The assertion imposes no classification beyond countable
$\beta$.

## (c) Weakest steps and clause checks

### 1. From the graph predicate to the problem

Lines 20–25 import `Mathlib.Combinatorics.SimpleGraph.Clique` and
`Mathlib.SetTheory.Ordinal.Exponential` and open `Cardinal` and `Ordinal`.
In lines 37–43 the first two arguments are ordinals, the last a cardinal.
The local second argument of the predicate is the **red order type**.
Line 63 substitutes $\omega^\beta$ into *both* ordinal slots and the
cardinal $3$ into the last slot. The exponent in the theorem is the
problem's $\beta$. There is no second exponent or independent choice of
ambient order. Line 62 bounds its cardinal, allowing finite ordinals and
all countably infinite ordinals. Both directions of the equivalence lie
within that implication.

The well-ordered representative `α.ToType` has type $\alpha$. Transport
along an order isomorphism moves edges in both directions and restricts
to an order isomorphism on any vertex subset. Thus the representative
does not restrict the colourings or change either witness.

In the simple graph lattice the meet is common adjacency, the join is
adjacency in either graph, bottom has no edges and top has exactly the
distinct pairs. Hence `IsCompl red blue` says that no pair has both
colours and every distinct pair has one. Symmetry makes the pairs
unordered and looplessness excludes the diagonal. Conversely every
colouring defines this pair of graphs, including a colouring omitting one
colour. There is no requirement that the graphs be nonempty.

`IsClique` on a vertex set requires adjacency of every distinct pair in
it. `typeLT s` takes the order type of the subtype with its inherited
strict order. An order embedding of the required ordinal gives just
such an image, and an equality of order types gives the embedding back
by inclusion. No initial segment, convexity, closedness or use of every
vertex is required. On the blue side `#s = c` counts vertices. Three
distinct vertices in a clique give a triangle and every triangle gives
such a set, even inside a larger clique. Every three-element well-order
also has type $3$. The two existentials are separate alternatives inside
the quantification over complementary graphs.

### 2. From ordinal sums to the expanded list

Write $f(x)=\omega^x$. This function is strictly increasing. At a
successor it multiplies a nonzero ordinal on the right by $\omega$,
strictly increasing it, and at a limit it takes the supremum of the
earlier values. Thus $f(0)=1$, $f(x)\ge x$ by transfinite induction
and the exponent of a given power is unique. Consequently any witness
$\gamma$ with $f(\gamma)=\beta$ is countable here. Each displayed
summand is at most the sum by monotonicity of ordinal addition in both
arguments, so its exponent too is countable. Unrestricted ordinal
witnesses in the same universe cannot import extra cases.

Lines 53–54 give $0$ and $2$ directly and $1$ through $\gamma=0$.
No positive $\gamma$ gives a finite power. In particular $\beta=0$
gives a singleton ambient order with a vacuous red clique of type $1$.
At $\beta=1$ the ambient type is $\omega$, and at $\beta=2$ it is
$\omega^2$. Nothing requires a positive exponent or an infinite vertex
set. The direct cases together with the empty sum exhaust the first
bullet of Theorem 1.1.

In lines 55–58 one, two and three powers are summed in the order written.
The inequalities $\eta\le\xi$ and, for three, $\zeta\le\eta$ ensure
nonincreasing powers, including ties. To see why the term count is exact,
take the leading equal run of $m$ terms $p=\omega^\xi$. The remaining
finite sum is below $p$ since each lower power is at most some common
$\omega^\delta$ with $\delta<\xi$, and every finite multiple of that power
is below $\omega^{\delta+1}\le p$. For an empty remainder this is immediate.
The sum is therefore in $[p\cdot m,p\cdot(m+1))$, with leading exponent
$\xi$ and coefficient $m$. Addition by the fixed prefix is strictly
increasing in the suffix, so the remainder is determined. Repeating
recovers the exact expanded form. Conversely expanding every finite
coefficient into that many equal summands produces exactly the ordered
witnesses of the corresponding length.

This prevents absorption such as $1+\omega=\omega$ being counted as two
terms. It also prevents disguising three terms as two. For instance
$\gamma=2$ has two terms, $\gamma=3$ has three admissible units and
$\gamma=4$ has four terms even though there is only one distinct power.
The last case cannot pass by choosing a different $\gamma$.

### 3. Fixed points and scope of the restriction

The three tests at lines 58 apply only inside the three-term disjunct.
The source tests the **summands**, whereas the expressions there test
their **exponents**. For $t=f(\xi)$, the equation $t=1$ is equivalent
to $\xi=0$ by strict increase. Also
$$
 f(t)=t \iff f(t)=f(\xi) \iff t=\xi \iff f(\xi)=\xi .
$$
Thus the apparent shift loses and adds no term. The same argument works
separately at each position. Distinct epsilon numbers may occur, and
nothing requires them to be distinct. For example $\gamma=\omega+1$
passes without a fixed-point test, but $\gamma=\omega+2$ fails because
$\omega$ is neither $1$ nor fixed. For a countable epsilon number
$\varepsilon$, $\gamma=\varepsilon+\varepsilon+1$ passes with three
terms. No test is applied to $\gamma$ as a whole.

These three checks match the full result page. They also match the
shorter claim, where the three-term alternative continues the condition
$\beta=\omega^\gamma$ and counts terms of $\gamma$. The two directions
of the equivalence classify all cases asked for in the problem under
the supplied correction and the ordinal partition convention.

## (d) Strongest attack — a different meaning of a red copy

If the isolated graph phrase $K_\alpha$ meant only cardinality, the
application would fail. Here is a separating test at the first excluded
finite exponent, $\beta=3$. Use the strictly increasing triples
$(i,j,k)$ of natural numbers in lexicographic order. Each fixed $(i,j)$
has a tail of type $\omega$, each $i$ has a block of type $\omega^2$,
and the whole order has type $\omega^3$. Colour an ordered pair of
vertices $x<y$ blue precisely when
$$
 i_x < j_x < i_y < k_x < j_y < k_y ,
$$
and otherwise red, using this rule for the unordered edge.

A blue path $x<y<z$ gives $k_x<j_y<i_z$, precluding the blue edge
$xz$. A subset of type $\omega^3$ must have infinitely many first
coordinates with a fibre of type $\omega^2$. Otherwise the finitely
many full fibres and intervening intervals, each a sum of at most
$\omega$ many smaller fibres, have total type below $\omega^3$.
Indeed a finite sum of ordinals below $\omega^2$ remains below it,
so the supremum of the finite partial sums is at most $\omega^2$.
Within each full fibre infinitely many second coordinates must likewise
have infinitely many third coordinates, by the same argument with
bound $\omega$.

Choose such an $i_x$ and a good $j_x$, then a full $i_y>j_x$, then
$k_x>i_y$ from the chosen pair, a good $j_y>k_x$ in the second fibre
and finally any available $k_y$. These vertices form a blue edge.
Thus no red subset has type $\omega^3$, although even a fixed first
coordinate gives a countably infinite red clique.

In fact the cardinal version at this exponent holds for every colouring.
Repeatedly choose a vertex from an infinite remainder and retain an
infinite single-colour neighbourhood in that remainder. Infinitely many
chosen vertices use the same colour, and all edges among those vertices
have that colour. This gives either an infinite red clique or a blue
triangle. Hence the two interpretations differ even as universal
statements. The attack fails against the frozen classification because
both mathematical result excerpts specify the ordinal arrow, and the
red `typeLT` test makes precisely that distinction. The claim of a full
answer is confined to this reading of the problem.

## (b) Checklist verdicts

| Check | Finding for the statement comparison |
| --- | --- |
| Quantifiers and scope, almost all versus all | Matches. Every countable ordinal and every colouring are covered. There is no eventual, limit or density qualifier. |
| Exceptional sets | Inapplicable. No exceptions by density or size occur within the countable domain. The singleton case is covered. |
| Circularity and equivalent assumptions | Clear. The definition of the answer uses only ordinal arithmetic and order. The correspondence uses neither direction of the classification as a premise. |
| Induction assuming termination | Clear. The ordinal bound uses well-founded induction, and stripping leading runs decreases a finite list. No solution proof was assessed. |
| Model and convention changes, model-class transport | Matches in both directions by order transport and the complement and clique checks. The cardinal alternative fails the explicit triples test. No axiom-extension classification is involved. |
| Relaxation or averaged convergence | Inapplicable. All distinct pairs are coloured and the exact subtype order is tested. |
| Finite verification overreach | Clear. Examples challenge boundaries. The comparisons use arbitrary ordinals and arbitrary colourings. |
| Probability, averages and correlated samples | Inapplicable. No statistical inference is used. |
| Uniformity over infinite families | Clear. The ordinal identities are general. No inferred uniform constants, error bounds or interchanged limiting operations are needed. |
| Extremal conclusions in their own units | No optimum or attainment assertion. The exact order type, cardinal three and expanded term counts were checked directly. |
| Consequences and composition | Matches. The equivalence gives both inclusion and exclusion, hence a complete determination under the stated reading. The graph shorthand alone could admit the different reading tested above. |
| Quantified hypotheses and inventories | Clear. The only antecedent is countability. No unbounded witness can enlarge the list, and no bound on the available colourings was imposed. |
| Inherited premises | Clear within scope. The two local definitions give the entire application interface. The independent proof obligation remains outside this comparison. |
| Computation, certified brackets and caps | Inapplicable. No numerical enclosures, computations, coverage ranges or iteration caps support this finding. |
| Harness failure cases and exits | Inapplicable. No executable test supports the verdict. Replacing the red type by cardinality would fail the triples check. |
| Reproduction, rerun claims and cache gates | Inapplicable. This report relies on no run or stored success. There is no computational leg to reproduce. |
| Source and verdict fidelity, verifier quotations | Matches the supplied excerpts and configuration. There was no verifier ruling to quote or depend on. Prior standing and source history were excluded. |
| Verdict wording | The finding below is spelled out and confined to statement fidelity. |

## (e) Premises and limits

There are no local claim ledger rows consumed, no pending premise,
no batch order and no external classification theorem used to establish
this comparison. The problem, claim and Theorem 1.1 are comparison texts.
I checked their supplied statements only. The ordinal arithmetic facts
used above follow from ordinal sum, successor multiplication and limit
suprema. I assume the usual Mathlib interfaces for ordinal powers, cardinal
size, well-ordered representatives, subtype order type, simple graphs,
cliques and lattice complements, as detailed above. Their implementations
were outside the extraction.

The challenge has `sorry` at line 64. Its role here is to prescribe a type.
The configuration names `propext`, `Quot.sound` and `Classical.choice` as
permitted axioms and has an empty `definition_names` list. Neither fact
establishes what axioms the proof uses or whether the solution has
identical definitions. Those are separate checks of the proof and its
dependency closure.

## Verdict and grading

**refutation-failed** for the whole prescribed statement. It matches both
classification excerpts and fully answers the corrected ordinal reading of
Problem 592, conditional on a proof of that target. No conclusion about
proof validity, kernel replay, or agreement with the unseen solution is
part of this verdict. Grading is reserved for a distinct reviewer of this
report.
