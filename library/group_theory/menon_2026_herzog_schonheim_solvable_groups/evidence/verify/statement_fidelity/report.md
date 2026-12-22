---
name: group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/statement_fidelity/report
title: "Problem 274 · Whole-statement fidelity review"
desc: |
  Statement review for the solvable case of Problem 274.
created: 2026-12-22T06:44:49Z
updated: 2026-12-22T06:44:49Z
---

# Problem 274 · Whole-statement fidelity review

***

## Subject and independence

**Role.** Independent adversarial statement reviewer (GPT-6). I examined the
extraction frozen on 2026-12-22 UTC, at 06:23 UTC on that date. I had a fresh
context, had no part in constructing the claims or formalization, and had no
prior work on this subject in that context. I tried to find a mismatch in either
target, its hypotheses or its stated applications.

**Subject.** The comparison is with the following frozen text.

- `wiki/problems/covering_systems/E0274/_index.md`, Statement, lines 24–26,
  and the first two sentences of Formulation, lines 28–31. Exact means a
  finite partition by left cosets. Different sizes means pairwise unequal
  cardinalities.
- `wiki/problems/covering_systems/E0274/claims/2026_10_02_menon.md`,
  first sentence identified at lines 31–35, restricted to its mathematical
  claim for solvable groups.
- `library/group_theory/menon_2026_herzog_schonheim_solvable_groups/solvable_groups.md`,
  proposed result supplied in the extraction, including both conclusions
  and the consequence for cosets.
- Under that proposed library card, `evidence/assets/erdos_274_formalization.tar.gz`
  identifies the source snapshot. The subject is module `Challenge` in
  `Challenge.lean`, lines 3–7, 44–61 and 63–85, with the two targets selected
  by `comparator.json`. The supplied source version identifies Lean 4.35.0-rc2
  and a pinned Mathlib. The verification contract is `docs/verification.md`,
  especially “A separate Lean formalization”, item 5.

**Reading boundary.** I read exactly the four permitted files in full,
`subject.md`, `Challenge.lean`, `comparator.json` and `verification.md`.
These supplied the frozen extracts, including the proposed wording. I used
them unchanged. The stated isolation edit blanks an introductory comment
at lines 10–42. I have no independent comparison with the archive or live
pages. I received no private argument, other verdict or excluded search
material. All reasoning and witnesses are below. This review used no
computation, imports inspection, build or proof replay.

## Restatement

Write \(C_i=g_i H_i\). In **each** theorem take any group \(G\) with a finite
derived series ending in the trivial subgroup, finite or infinite, and any
finite label type \(I\) with at least two labels. Choose a subgroup \(H_i\le G\)
and representative \(g_i\in G\) for each label. Every element of \(G\) must
belong to exactly one \(C_i\). Lean also asks for more than one element of
\(G\) and a member of every \(H_i\). Both follow from these data.

1. **Index.** `Erdos274.Palomar.herzog_schonheim_solvable` (lines 67–71)
   requires some distinct labels \(i,j\) whose subgroups have equal
   natural-number indices. Below I check equivalence to equal numbers of
   left cosets even when \(G\) is infinite.
2. **Cardinality.** `Erdos274.Palomar.erdos_274_solvable` (lines 76–80)
   requires some distinct labels \(i,j\) such that the underlying sets of
   \(H_i,H_j\) are equinumerous. This rules out a partition in which every
   two different cosets have unequal cardinalities.

These are universal implications. Neither states the existence of a
partition. Each permits the witnesses to depend on the whole partition.

## Weakest steps and independent checks

### 1. Both targets use precisely the partition data

The public imports supply set cardinality, cosets, index, solvability and
finite cardinal operations. The open scopes are `Pointwise` and `Cardinal`.
The only local structure in the chain is `Group.ExactCovering` inside
`Erdos274`. I read the imported operations in their standard Mathlib meanings.

- The group and label types are polymorphic. Only the labels carry
  `Fintype`. An ordinary finite collection can be indexed and enumerated,
  and either order of the partition and label-count arguments gives the
  same hypotheses. `Group.IsSolvable` imposes solvability on the ambient
  group without a fixed derived length or a finiteness condition.
- `parts` and `reps` are total families on the same labels. The set acted
  on is the subgroup carrier. The pointwise group action sends \(h\) to
  \(g_i h\), giving a left coset even for a nonnormal subgroup. There is
  no requirement of normality, injectivity of the subgroup family, or a
  common subgroup.
- Pairwise disjointness on the universal set of **labels** prohibits any
  common element at two unequal labels. The indexed union equals the
  universal set of **group elements**, so each element has a label.
  Conversely, unique membership supplies both fields. The identity supplies
  the subgroup nonemptiness field. Each coset contains its representative.
  Thus equal coset sets at distinct labels are impossible.
- Two labels exist by the strict natural count bound. Their representatives
  must differ by disjointness. This discharges the extra group-size test.
  `ENat.card` gives the ordinary size for finite groups and infinity for
  infinite groups. A singleton group cannot supply two parts. A one-part
  cover would defeat both conclusions and is correctly excluded.

### 2. Index needs an actual finite-index argument

`Subgroup.index` counts the quotient type by `Nat.card`, which assigns
zero to an infinite type. Distinct infinite indices could therefore compare
equal. Here is a proof from the hypotheses that this cannot occur.

First, no group is covered by finitely many left cosets all of whose
subgroups have infinite index. Otherwise choose such a cover using the
fewest distinct subgroups. Choose one of them, \(H\). Some left coset
\(aH\) is absent from the finite list for \(H\), hence disjoint from all
listed cosets of \(H\). The remaining families cover \(aH\). For each
listed \(bH\), left translate those remaining families by \(ba^{-1}\).
They now cover \(bH\) and use exactly the same remaining subgroup types.
Keeping the originals and these finitely many translates gives a cover
using fewer subgroups, a contradiction. The empty list cannot cover the
identity.

Now suppose a part of the given partition has infinite index and take
\(x\) in that part. Intersect the finite-index subgroups in the list to
obtain \(K\), using \(G\) for an empty intersection. The map from left
\(K\)-cosets to tuples of the corresponding left cosets of these subgroups
is well-defined and injective by the intersection condition. Hence \(K\)
has finite index. Disjointness puts \(x\) outside all the listed finite-index
parts. If any such part met \(xK\), it would contain \(x\) since \(K\) lies
inside its subgroup. Thus the infinite-index parts cover \(xK\). Finitely
many left translates of \(xK\) cover \(G\). Translating its cover with it
contradicts the first paragraph. This proves finiteness for **every** label
without needing solvability or either target. The natural index now agrees
with the ordinary positive coset count in both directions.

### 3. Cardinality and the two consequences

The cardinal notation on each subgroup counts its elements via its
underlying type. It distinguishes infinite cardinalities. The second target
has its own existential pair. Syntactically it does not bind the first
target's pair.

To test the claim's stronger reading that the **same pair** works, take
any pair with common index \(n\). Step 2 gives \(0<n<\infty\). Choosing
one representative per left coset yields a bijection from \(n\) copies of
each subgroup onto \(G\), by left multiplication on each copy. For finite
\(G\) cancel the positive integer \(n\). For infinite \(G\) each subgroup
must be infinite and a positive finite number of copies has its original
cardinality. Explicitly, well-order an infinite set as an initial ordinal
\(\kappa\). Write each ordinal below it uniquely as \(\lambda+k\) for
\(\lambda\) zero or a limit and \(k\) finite. Send copy \(r<n\) of this
element to \(\lambda+nk+r\). This stays below the infinite limit ordinal
\(\kappa\) and division with remainder in each block inverts it. Thus both
subgroups have size \(|G|\). This uses ordinary choice.

Finally, \(h\mapsto g_i h\) has inverse \(y\mapsto g_i^{-1}y\) on \(C_i\).
It transfers equal subgroup cardinalities to equal coset cardinalities
and conversely. The two cosets are distinct by step 1. This refutes
pairwise difference directly, even without identifying the witnesses of
the two existential statements.

## Strongest attacks

**Index.** In the additive solvable group
\(\mathbb R\times\mathbb Z\), take the trivial subgroup and
\(\mathbb R\times\{0\}\). Their true indices are continuum and countable
infinity, yet both natural indices are zero. The singleton at \((0,1)\)
and the horizontal subgroup are even disjoint. Filling the remainder
with singletons would give an infinite partition. Step 2 excludes any
finite partition retaining these parts. Mere finite coverage without
disjointness would also fail the argument, since adding the whole group
would cover everything.

**Cardinality.** In \(\mathbb Z^2\) the trivial subgroup and the horizontal
axis both have countably infinite index but have different sizes. Even
genuine equality of general indices would leave the claim's inference
unsupported. Step 2 excludes those indices, and step 3 proves the exact
same-pair inference needed. In the opposite direction, partition
\(\mathbb Z\) by the even integers and the two odd residue classes modulo
four. All sizes agree although the indices are \(2,4,4\). Thus the second
target alone does not identify which pair has equal index.

**Both.** The two parity classes in \(\mathbb Z\) use one subgroup twice.
They defeat a reading that requires distinct subgroup objects. The
proposed result explicitly requires distinct labels, which is precisely
what the targets require. A pairwise-different-size counterexample in a
nonsolvable group would lie outside both targets.

## Checklist

Each column assesses statement fidelity and the inferences above. Proof
internals are outside the assigned subject.

| Check | Index | Cardinality |
| --- | --- | --- |
| Quantifiers, scope and exceptional cases | Matches every qualifying group and partition, including infinite groups and two labels. | Matches the same domain and distinct-label quantifier. No exceptions. |
| Circularity and termination | Clear. The finite-index argument minimizes a natural count and assumes neither conclusion. | Clear. The same-pair implication takes equality of indices as its explicit antecedent. |
| Model, convention and entailment | Clear by steps 1–2. No relaxed cover or quotient-group assumption. | Clear by steps 1 and 3. Actual cardinal equality transfers by bijections. |
| Finite or statistical overreach | None. The examples test failure modes only. | None. No sampling, averaging or density claim. |
| Uniformity and limits | No uniform bound, asymptotic or limit asserted. Finiteness holds per partition. | No uniform bound or limit asserted. The argument works for each positive finite index. |
| Extremal conclusions | Inapplicable. No optimum or sharp bound. | Inapplicable. No optimum or sharp bound. |
| Consequences, composition and carried hypotheses | Clear. Finiteness and disjointness supply the index bridge, and step 3 checks the same pair. | Clear. Translation and distinct labels supply the coset consequence. No converse to index equality assumed. |
| Computation, failing inputs and certified brackets | Inapplicable. No numerical procedure, harness or enclosure. | Inapplicable. No numerical procedure, harness or enclosure. |
| Reproduction and cached gates | Inapplicable. No rerun or gate result used. | Inapplicable. No rerun or gate result used. |
| Source and verdict fidelity | Matches the supplied index clause and selected name. No verifier quotation. | Matches the supplied cardinality clause and selected name. No verifier quotation. |

Neither claim involves induction on an unproved termination assertion,
a classification by axiom syntax, an exceptional density set, a relaxed
limit or a probabilistic proof. No stronger universality follows from the
examples. The verdict words below refer only to this review.

## Premises and proof obligations

Neither correspondence consumes a local claim-ledger row or a literature
theorem. There is no pending dependency or batch promotion order. Both
comparisons use step 1. The same-pair application uses step 2 before
step 3. The cardinality target can be read independently of the index
target. The argument above supplies the required group-theoretic bridges.

The imported operations are read by their standard interfaces as identified
above. The Mathlib sources, elaborated terms, toolchain files, original
repository, archive contents beyond the supplied extracts and module
`Solution` were unread. The two `sorry` bodies at lines 71 and 80 leave
the proof obligations open in `Challenge`. The configuration selects both
theorems, lists no separate definition targets, and permits `propext`,
`Quot.sound` and `Classical.choice`. That configuration by itself gives no
evidence that solution types, the covering definition and the rest of the
statement closures agree or that proofs satisfy the axiom restrictions.
Those facts require separate comparison and kernel replay. The historical
assertion that a development proves the result is outside this verdict.

## Verdict and grading

- **Index — refutation-failed** for statement fidelity.
- **Cardinality — refutation-failed** for statement fidelity, including the
  consequence for the cosets.

Together they match the proposed solvable-group result. This is a **partial**
answer to Problem 274, whose Statement allows arbitrary groups. I make no
proof-acceptance or grading decision. An independent grader must assess the
report and independence record.
