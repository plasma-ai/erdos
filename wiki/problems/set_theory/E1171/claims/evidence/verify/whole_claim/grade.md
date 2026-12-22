---
name: problems/set_theory/E1171/claims/evidence/verify/whole_claim/grade
title: "Problem 1171 — grade of the written-proof review"
desc: |
  PASS on 22 December 2026 for the review of Theorem 1.1 and its application
  to every finite palette in Problem 1171.
created: 2026-12-22T04:53:49Z
updated: 2026-12-22T04:53:49Z
---

# Problem 1171 — grade of the written-proof review

***

**PASS.** I accept the **refutation-failed** verdict of `report.md` for
Theorem 1.1 of `partition.pdf` and its full application to the frozen statement
in ZFC. I found no unsupported essential step. This is a grade of one
source-proof review. It assigns no native claim tier.

**Grader.** Independent mathematical grader, GPT-6, in a fresh context,
distinct from the authors and the independent reviewer (GPT-6). I had no
role in preparing the subject, proof or review. I examined the packet on
2026-12-22 04:46:48 UTC. My entire reading set was `report.md`, `subject.md`,
`verification.md`, `partition.pdf` pp. 1–6 and `neeman.pdf` printed pp. 4
and 9–18. All short paths here are relative to this packet.

## Subject, independence and contract

I matched the Statement of `wiki/problems/set_theory/E1171/_index.md` and the
Claim of `wiki/problems/set_theory/E1171/claims/2026_11_18_howe_huffman_kohlmeyer_kruer.md`
as extracted in `subject.md`, frozen 2026-12-22 04:36:31 UTC, to Hexagon
2611.00584v1, Theorem 1.1 on p. 1 and its conclusion on p. 6.
For **every** finite $k$, every map from unordered pairs of
$\omega_1\cdot\omega_1$ into $\{0,\ldots,k\}$ gives a zero set of inherited
order type $\omega_1\cdot\omega$ or three vertices whose three edges have
one common nonzero color. Surjectivity is unnecessary. The first $\omega$
rows settle $k=0$. The claim includes all $k\ge3$.

The review identifies the freeze, examination, statement, proof, source
versions, scope and actual reading. Its fresh-context and nonparticipation
declarations, unchanged reading set and explicit exclusion of earlier
assessments, author advocacy and outside searches support independence.
I found no conflicting exposure in the packet. The report records real
refutation attempts against the ordinal bound, simultaneous requirements,
support, absoluteness and incompatible witnesses. The strongest attack
tests a specific failure of compatibility across rows. The three weakest
steps are independently reconstructed and connected to the rest of the
proof. All ten Erdos checklist items, seven common failure modes and twelve
named patterns receive explicit findings, with reasons for inapplicability.
I agree with them. There is no computational leg, batch dependency or
prior-cycle claim. I found no native L-claim consumed anywhere in the
statement, proof or consequences. No ledger premise is pending.

## Mathematical checks

**Order, thinning and incidence (pp. 1–3).** A thick slice has type
$\omega_1$. Before any specified thick row the stretches of thin rows
are countable sums of countable ordinals. They are absorbed by the next
thick slice. The final stretch has all proper partial sums countable, so
exactly $m<\omega$ thick rows give type at most $\omega_1(m+1)$, even if the
thin tail is cofinal. Conversely, the first $\omega$ thick rows give a stock.
In Lemma 2.1 a schedule indexed by $\omega_1$ can give each of up to
$\aleph_1$ slices $\aleph_1$ turns. Each earlier point forbids only countably
many choices in the current slice. In Lemma 2.2 either an independent
neighborhood already contains a stock, or each vertex marks finitely many
later rows. A common mark pattern on a thick part of each row and avoidance
of earlier marks yield the missing forward bound. Within each row a thick
neighborhood or countable-degree recursion suffices. After recoloring in
Lemma 2.3, take a zero stock for the new coloring and remove columns at
most the row index. On this stock, original positive edges into a fixed
later point of column $\beta$ have earlier column at most $\beta$.
Applying the triangle-free argument separately to each original color
handles within-row edges too.

If every full set failed Lemma 3.1, successive later witnesses would give
an actual zero stock. For the resulting $X$, a full exceptional set for
one slice $U$ would allow simultaneous thinning of $U$ and uncountably
many later slices, forbidding just positive edges incident to $U$. This
contradicts incidence for the thinned $U$. The exceptions may themselves
be uncountable. It is their thick-row lists that are countable.

**Category and induction (pp. 3–5).** The induction applies to every full
reservoir in $X$, and controls marks for all sufficiently high points in
$X$. This larger point domain is essential for finite parameter sets.
The tree and its slice list are countable before choosing $h$, so the
cutoffs have a countable bound and the discarded sets have small union.
At each retained node the complement of the rows thin for $L_s$ belongs
to $J_s$. Incidence and finite union closure give a positive set of these
rows with a common thick outside color. Each associated child contains
$h$, hence is full. Infinite countable branching gives Baire space.

For each finite parameter set, type and threshold, any prefix can either
certify unavailability or reach the type and choose outside a finite
union of ideal members. Both alternatives persist on cylinders. There
are at most $\aleph_1$ requirements. The category hypothesis gives a
branch in the intersection of these dense open sets. Finitely many types
ensure that one recurs infinitely often. Such a type excludes
unavailability at every threshold. Its chosen thick fibers at $h$ avoid
the common outside color by triangle exclusion. The child condition
persists through skipped levels, giving backward bounds for the old colors
and permitting simultaneous thinning by nesting. Every finite union of
mark generators still misses infinitely many rows, proving properness
even after adjoining finite sets. The minimum internal palette on positive
row sets is attained and nonempty. A positive new mark set for any color
in that palette would supply a positive substock of its fibers omitting
that color, an impossible decrease. Restriction preserves the old bounds.
The resulting strict increase contradicts the finite cover by marks at
rank $k$. No countable completeness of the row ideal is presumed.

**Forcing and transfer (pp. 5–6).** I checked the following against the
supplied Spring 2011 Math 223S notes, using their printed numbering.

* For finite partial functions $I\times\omega\to\omega$, the indexed induction
  in the report proves the needed case of Lemma 2.19 (pp. 13–14), including
  repeated domains. Delete a coordinate common to uncountably many indices
  and induct, or greedily avoid the countably many indices excluded at
  each stage. Intersections refer to distinct indices. Only countably many
  assignments on the finite root occur. This proves the countable chain
  condition with natural values. For Lemma 2.13 (pp. 12–13), distinct
  possible values at one input require incompatible witnesses. The union
  for $\alpha<\tau$ inputs has size at most $|\alpha|\aleph_0<\tau$ for
  $\tau=\omega_1,\omega_2$. This inequality avoids Claim 2.14's erroneous
  equality when values repeat. Old enumerations persist.
* For $I=\omega_2$, the extension family has an indexing of length at
  most $\omega_1$. The cylinder relation has at most $\aleph_1$ bits
  indexed by ground pairs of indices and finite strings. Each has a
  countable ground deciding antichain below the indexing condition.
  Their domains together with that condition give a
  ground support $S$ of size at most $\aleph_1$, leaving a fresh
  coordinate. The projected filter
  recovers all bits. For Claim 1.19 (p. 4) the condition must belong to
  the generic. Adjoining the incompatible conditions proves the form used.
* Splitting off $S$ and a fresh coordinate is an exact product by finite
  union. For Lemma 3.3 (pp. 17–18), the generic is for $P\times Q$ and a
  dense $E\subseteq Q$ must be taken in $M[G]$ for the first projection
  $G$. These correct both slips in the printed direction (3) to (1).
  Below a condition compatible with the witness to density, one can
  strengthen to force membership of a particular ground refinement in
  $E$. Adding the incompatible case makes the pairs dense, so the second
  projection meets $E$. The code test quantifies only over shared finite
  strings. Filling holes before extending into the code proves density for
  arbitrary finite partial functions. The fresh real therefore meets every
  original open set in the full extension.
* At each finite stage of reflection the next row is decidable. Its
  possible vertices cannot be ground countable since that would bound the
  forced thick slice. The common root extends the decider, keeping all
  earlier decisions. The union of all root domains is countable, and each
  coordinate excludes at most one nonempty petal per row. Discard all
  petals meeting that union. A second recursion
  of length $\omega_1$ avoids earlier petals and repeated vertices while
  selecting uncountably many per row. Each pair has a finite common
  extension forcing both memberships, which settles its ground color.
  No single generic must realize the selections. This answers the attack
  in the report. The countably many target rows are crucial. The ambient
  square has $\omega_1$ rows. For nonempty $I$ this forcing
  fails countable closure, so Lemma 2.25 (p. 15) gives no shortcut.

## Logical strength and limits

I checked Theorem 1.16 (p. 4), Corollary 1.29 (p. 9) and Facts 2.3–2.4
(pp. 10–11) as literature statements at the depth claimed. Definability
permits ground choices. A generic through any chosen condition and the
truth theorem give a compatible witness for each realized ground value.
Closing witnesses under strengthening retains truth and definability.
The notes omit parts of the foundational proofs. Section 2.1 explains
locality in its examples. Lemma 2.2 and Theorem 2.6 alone would give no
transfer for this coloring.

I checked the report's finite-fragment application separately. The fixed
forcing formulas involve only rank recursion on names for atomic truth
and the finitely many subformulas for logical operations. For membership,
extensions witnessing equality with a tagged entry below its tag must
be dense below the condition. Equality tests membership of entries in the
opposite name in both directions below common extensions with their tags.
Both recursions decrease a name rank. For equality the dense alternatives
are a successful test or a stronger condition below a tag with no extension
witnessing the required membership. This gives the truth test by genericity.
Negation excludes stronger witnesses and existence uses dense refinements
with witness names. These are fixed definitions for an arbitrary set poset.

For fixed extension axioms the same finiteness applies. Separation uses
the name domain and forcing conditions as on p. 4. For replacement collect
one output name for each input name and condition admitting a forced
witness, then use actual functionality in the extension. Subsets have
names drawn from the power set of the product of the name domain and the poset.
Choice uses a ground well-order of the domain of the **name** and least
representatives. These arguments need only fixed ground instances, also
for the intermediate extension. Thus the report's localization is justified
without a uniform assertion about models for all finite fragments.

Reflecting the conjunction of this fixed ground fragment and the negation
of the one target sentence, then collapsing a countable elementary
substructure, gives the requisite ground under the contradiction
hypothesis. Its own $\omega_1$ is preserved in the extension. Finite
triangles on the ground square are absolute, and the witness recursions
return a stock inside that ground. This contradicts its own counterexample
and proves the ZFC conclusion. No existence assumption for a countable
transitive model of full ZFC enters.

GCH after Lemma 2.29, earlier palette results and full-square preservation
are background. This grade covers the frozen texts only. It does
not authenticate remote editions, certify omitted proofs, assess historical
priority or public acceptance, verify a formalization, or establish durable
repository filing.
