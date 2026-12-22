---
name: group_theory/menon_2026_herzog_schonheim_solvable_groups/evidence/verify/statement_fidelity/grade
title: "Problem 274 whole-statement fidelity grade"
desc: |
  Grade for both solvable-group statements in Problem 274.
created: 2026-12-22T06:44:49Z
updated: 2026-12-22T06:44:49Z
---

# Problem 274 whole-statement fidelity grade

***

**PASS for both targets.** I accept the report's **refutation-failed**
verdict for each statement comparison. The two statements match the proposed
solvable-group result, including the consequence for coset sizes. They cover
only the solvable case of the question about arbitrary groups.

## Record and independence

I am the independent mathematical grader (GPT-6). I examined `report.md`
beside this grade on 2026-12-22 at 06:26 UTC. The intended record location
is `evidence/verify/statement_fidelity/report.md` under
`library/group_theory/menon_2026_herzog_schonheim_solvable_groups/`.
I used the statement-review rule in `docs/verification.md`, “A separate
Lean formalization”, item 5, and checked the report against the complete
Erdos checklist and independence rules.

I worked in a fresh grading context, separate from both construction and
review. I had no part in either. My entire subject reading was the five
permitted files `subject.md`, `verification.md`, `Challenge.lean`,
`comparator.json` and `report.md`, in full. I received no outside argument,
prior ruling or sibling assessment. I examined the statements before reading
the report. No search, build, code execution of the subject or replay supplied
a premise.

The independent statement reviewer (GPT-6) records a fresh context, no
participation in construction or earlier work on the subject, and an
attempt to refute both correspondences on 2026-12-22 at 06:23 UTC. The
declared read set is exactly the first four files above, unchanged, with
the introductory comment blanked as the extraction specifies. The reviewer
reports no excluded exposure. The attacks can all be derived from those
inputs and ordinary mathematics. I find no sign of advocacy, reliance on
other verdicts or unreported access. I accept independence on that record
and the supplied extraction. I cannot independently observe the earlier
context or authenticate the extraction against a live tree.

## Subject and coverage

The freeze is 2026-12-22 UTC. I matched the report to all supplied clauses
of the following texts.

- `wiki/problems/covering_systems/E0274/_index.md`, Statement lines 24–26
  and the first two Formulation sentences at lines 28–31. A finite family
  of at least two left cosets partitions the group. The question asks for
  pairwise different cardinalities.
- `wiki/problems/covering_systems/E0274/claims/2026_10_02_menon.md`,
  first sentence at lines 31–35. The mathematical assertion includes
  solvable groups of any size and the equal-index pair's equal cardinality.
  Whether a development proves it is separate.
- `solvable_groups.md` on the proposed library card above, including both
  existential statements and the resulting exclusion of pairwise different
  coset sizes.
- That card's specified snapshot `evidence/assets/erdos_274_formalization.tar.gz`,
  represented here by `Challenge.lean` and `comparator.json`. The latter
  selects exactly the two declarations graded below in module `Challenge`.
  The reported toolchain is Lean 4.35.0-rc2. The imports at lines 3–7 and
  scopes at line 46 are consistent with the standard Mathlib interfaces
  used in this reading.

## Independent checks

### The common domain

Lines 53–61 define `Erdos274.Group.ExactCovering`. The two families give
one subgroup and one representative per label. With the pointwise action,
membership in the indexed set means \(g_i^{-1}x\in H_i\), even for a
nonnormal subgroup. The union supplies a label for each \(x\) and pairwise
disjointness over all labels gives uniqueness. Conversely those two fields
follow from unique membership. The identity witnesses subgroup nonemptiness,
so each representative belongs to its coset. Distinct labels therefore have
different representatives and different coset sets. They may use the same
subgroup, as the two parity classes of the integers show.

In both signatures the label type alone has a finite enumeration and the
strict count bound requires at least two labels. This forces two elements
of the group, so \(1 < \mathrm{ENat.card}\,G\) drops no case. It also
holds for every infinite group. A singleton group cannot have such a
partition. Solvability imposes no fixed derived length. Exchanging the
order of the last two hypotheses changes neither implication.

### PASS — `Erdos274.Palomar.herzog_schonheim_solvable`, lines 67–71

The conclusion equates natural indices at two unequal labels. The report
correctly attacks the zero assigned by `Nat.card` to infinite quotient
types. In \(\mathbb R\times\mathbb Z\) the horizontal subgroup has countably
many cosets and the trivial subgroup has uncountably many. The two natural
indices coincide. Thus identifying the two notions of equality requires a
proof on this domain.

I checked the required finiteness as follows. A group cannot be covered by
finitely many left cosets of infinite-index subgroups. In a counterexample
minimize the number of different subgroups. For one subgroup \(H\), a
missing coset \(aH\) is covered by cosets of the others. Translating that
subcover by \(ba^{-1}\) for every listed \(bH\) eliminates \(H\) while
preserving coverage and the other subgroup types. This decreases a positive
integer, and zero types cannot cover the identity.

To check the stronger assertion about every part, intersect all finite-index
subgroups of the partition to get \(K\), taking \(G\) if there are none.
The map \(gK\mapsto(gH_i)_i\) over these labels is injective, so \(K\)
has finite index. For \(x\) in a putative infinite-index part, \(xK\)
misses all finite-index parts by disjointness and \(K\subseteq H_i\)
for those labels. Translate \(xK\) back to \(K\). Each remaining coset
that meets it cuts out a left coset in \(K\) of \(K\cap H_j\). That
intersection has infinite index in \(K\), since otherwise finitely many
cosets in \(K\) and finitely many translates of \(K\) would give finite
index for \(H_j\) in \(G\). This contradicts the preceding result applied
to \(K\). The report's alternative of translating the cover of \(xK\)
to cover \(G\) also works. Thus every index is a positive finite coset
count. Neither the target conclusion nor normality was used.

### PASS — `Erdos274.Palomar.erdos_274_solvable`, lines 76–80

The cardinal notation counts the entire subgroup carrier. Equality gives
equinumerosity even for infinite carriers. Left multiplication carries each
carrier bijectively to its coset, with inverse left multiplication by the
inverse representative. The distinct labels therefore witness two distinct
cosets of equal size, precisely excluding pairwise different sizes.

The two existential pairs are independently bound. For the claim's
same-pair inference, a common finite index \(n>0\) gives a decomposition
of \(G\) into \(n\) disjoint copies of either subgroup. Finite cardinalities
allow cancellation. For infinite \(G\) both subgroups are infinite. The
report's choice-based argument for \(n\kappa=\kappa\) is valid. Below an
infinite initial ordinal every element has a unique finite tail after zero
or a limit ordinal. Replacing that tail \(k\) by \(nk+r\), \(0\le r<n\),
stays below the initial ordinal, and quotient and remainder recover both
inputs. Thus each subgroup has size \(|G|\). The horizontal and trivial
subgroups of \(\mathbb Z^2\) show why equal infinite indices alone would
fail. The partition of \(\mathbb Z\) into the even class and the two odd
classes modulo four confirms that equal size need not identify an
equal-index pair.

## Contract and limits

The report restates both implications, derives the three vulnerable
correspondences, gives genuine failure examples and explains why they do
not refute the stated results. Its two checklist columns address all ten
governing items. The scope, circularity, convention and consequence tests
hold by the checks above. Examples serve only as attacks. No statistical
inference, uniform estimate, extremum, computation or rerun claim needs
support. The source comparison and full verdict words stay within scope.
No local ledger claim or external proof is consumed. The same-pair deduction
uses the independently derived finite-index fact and ordinary choice.

This is a source-level statement reading under the standard meanings of
the imported operations. I did not inspect Mathlib sources, elaboration,
toolchain files, the archive itself, `Solution` or any receipt. The two
`sorry` bodies leave the obligations open in `Challenge`. The configuration
lists no separate definition targets and permits `propext`, `Quot.sound`
and `Classical.choice`. It establishes no actual axiom usage, agreement of
definition closures, proof validity or replay outcome. This grade makes
no finding on those matters or the historical attribution of a proof.
