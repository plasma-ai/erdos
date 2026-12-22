---
name: problems/set_theory/E0623/claims/evidence/verify/whole_claim/report
title: "Problem 623 — Review of the free-set equivalences and relative consistency"
desc: |
  Review for Problem 623. The proof gives both relative consistency results.
  Independence uses the consistency of ZFC with a measurable cardinal.
created: 2026-12-22T02:43:23Z
updated: 2026-12-22T02:43:23Z
---

# Problem 623 — Review of the free-set equivalences and relative consistency

***

## Subject and independence

An independent proof reviewer (GPT-6) examined the two consistency
equivalences and their application to Problem 623 on 2026-12-22 UTC.
The subject was frozen at 2026-12-22 02:32:00 UTC. The base theory is ZFC,
finite inputs include the empty set, and independence from ZFC is relative
to consistency with a measurable cardinal. The independent checks below
are mathematical. There is no computational input.

The allowed and actual file inputs were the frozen `subject.md` and
`verification.md` for each of Problems 623 and 514. Problem 514 supplies
no premise here. The 623 extraction contained the following sections.

- `wiki/problems/set_theory/E0623/_index.md`, lines 25–28, Statement.
- `wiki/problems/set_theory/E0623/claims/2026_06_04_lee.md`, lines 49–62, Claim.
- `library/set_theory/lee_2026_erdos_problem_623_free_subset_property/lee_2026_erdos_problem_623_free_subset_property.md`,
  lines 13–15, 29–300 and 314–316, Lee's 4 June 2026 Theorem 1.1,
  §§2–5 and the supplied references.
- `library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/theorem_2_2.md`,
  lines 15–26, definitions and Theorem 2.2.
- `library/set_theory/koepke_1984_consistency_strength_free_subset_property_omega/theorem_4_4.md`,
  lines 15–25, definitions and Theorem 4.4. The packet also states the
  Scott and Gödel inputs and the consistency assumption for independence.

I used the frozen text unchanged in a fresh context. I had no part in
writing or developing the proof. I saw no prior verdicts, private reasoning,
other working files, external searches or communications about the merits.
I did not consult the original publications outside the supplied excerpts.

## Restatement

Let $E$ assert that for every set $X$ of cardinality $\aleph_\omega$ and
every map $f:[X]^{<\omega}\to X$ avoiding its input, some infinite
$Y\subseteq X$ satisfies $f(B)\notin Y$ for every finite $B\subseteq Y$.

For a set-valued map $F$ on finite subsets of a cardinal $\kappa$, freedom
of $Y$ means that $F(A)$ misses $Y\setminus A$ for each finite $A\subseteq Y$.
The property $\mathrm{FS}_\mu(\kappa,\lambda)$ requires such a $Y$ of
size exactly $\lambda$ for every $F$ taking subsets of $\kappa$ of size
at most $\mu$. The property $\mathrm{Fr}_\mu(\kappa,\lambda)$ quantifies
over all structures containing every ordinal below $\kappa$ and having at
most $\mu$ finitary functions and relations. It requires a subset of
$\kappa$ of size at least $\lambda$ whose elements each lie outside the
function closure of the others.

The asserted ZFC equivalences, in order, are between $E$,
$\mathrm{FS}_1(\aleph_\omega,\omega)$,
$\mathrm{FS}_\omega(\aleph_\omega,\omega)$ and
$\mathrm{Fr}_\omega(\aleph_\omega,\omega)$. The middle equivalence is
claimed for every infinite $\kappa$ in place of $\aleph_\omega$, and
the final one for arbitrary infinite $\kappa,\mu,\lambda$ with matching
parameters. Writing $T$ for ZFC and $H$ for existence of a measurable
cardinal, the two conclusions are

$$
\mathrm{Con}(T+E)\iff\mathrm{Con}(T+H),\qquad
\mathrm{Con}(T+\neg E)\iff\mathrm{Con}(T).
$$

Hence under $\mathrm{Con}(T+H)$ neither $E$ nor its negation is provable
in $T$.

## Weakest steps

1. **Point avoidance and countable forbidden sets.** In Proposition 2.2
   the subset sign must allow equality, as in the surrounding use of
   inclusion. A singleton outside $A$ prescribes the value of $f(A)$.
   In every other case $F(A)\setminus A$ is empty, including $F(A)=A$,
   and the least ordinal outside $A$ is available. Every violation of
   freedom therefore violates independence. Independence is hereditary,
   so a countably infinite subset suffices. Conversely, transfer by any
   bijection from $X$ to the initial ordinal. For $F(A)=\{f(A)\}$,
   exclusion from $A$ makes a hit in $Y$ precisely a hit in $Y\setminus A$.
   Both arguments cover $A=\varnothing$.

   I tried to defeat Proposition 3.1 with a countable free set $Y$ of
   order type $\omega+1$, taking $A$ to contain its last point. Such an
   $A$ cannot be extended by larger elements. Taking the first $\omega$
   elements as $Z$ removes the obstruction. For each nonempty finite
   $A\subseteq Z$, infinitely many later elements remain even after
   omitting one specified $y\in Z\setminus A$. By choice, the sequences
   $e_i(A)$ cover all $F(A)$, allowing repetitions and extra elements.
   If $e_i(A)=y$ with $k=|A|$, the integer $n=2^i(2k+1)$ uniquely
   determines $(i,k)$ by its power of two and odd part, and $n>k$.
   Add exactly $n-k$ later points avoiding $y$. The initial $k$ elements
   of this new $B$ recover $A$ even if $y$ lies below or between its
   elements. Then $G(B)=\{y\}$ contradicts freedom of $Y$. For $k=0$,
   take any $2^i$ points of $Y$ other than $y$. The decoded prefix is
   empty. There is no need for $G(\varnothing)$ to enforce that case.
   Extra enumeration values cannot hide any violation. The reverse
   implication follows by inclusion of the map classes.

2. **Closure in a possibly larger universe.** For Proposition 4.3 take
   all finite terms with parameters from $A$ before restricting their
   values to $\kappa$. There are at most
   $\sum_{n<\omega}\mu^n=\mu$ such terms for infinite $\mu$ and finite
   $A$. The set of term values contains the generators, includes any
   constants and is closed under each finitary operation. Every closed
   superset contains these values by induction on term depth. Thus a
   derivation of $y$ from $Y\setminus\{y\}$ has finite support even if
   intermediate values leave $\kappa$. Relations generate no terms.
   Empty support is allowed, with empty closure when there are no ground
   terms. The resulting $F(A)$ catches the final $y$.

   Conversely the functions on $\kappa$ indexed by positive finite arity
   and $i<\mu$, together with the unary constant functions, total at most
   $\omega\cdot\mu+\mu=\mu$. Repeated arguments still specify a finite
   set. Thinning a free $X$ to size $\lambda$ preserves freedom by
   monotonicity of closure. A violation on a nonempty input generates
   the missing point with one application to that input. A violation on
   the empty input generates it with a unary constant applied to any
   other point, available since $\lambda$ is infinite. These deductions
   use no regularity of the cardinals. For $\lambda>\kappa$ both existence
   properties fail already for the empty map values and empty signature.
   For the application, the parameter $\mu$ reaches $\omega$ before this
   equivalence is used.

3. **Consistency in both directions.** In $T+E$ the equivalences give
   Koepke's hypothesis. His inner model satisfies ZFC and has a measurable
   cardinal there. This gives consistency of $T+H$ by relativizing any
   putative finite contradiction to that inner model. In the opposite
   direction Koepke's forcing gives a ZFC extension satisfying the
   free-subset property. Corollary 5.1 holds inside the extension, yielding
   $E$ there. The model issue in this step is addressed below.

   For the negative side, work first in $T+V=L$. Any inner model with
   all ordinals contains the constructible hierarchy of this universe,
   so it is the whole universe. By Scott's theorem it cannot have a
   measurable cardinal. Contraposition of Theorem 2.2 and the equivalences
   give $\neg E$. Gödel's constructible universe therefore transfers
   consistency from $T$ to $T+\neg E$. The reverse follows by taking the
   subtheory. All these applications use the cardinals computed in the
   universe where the corresponding statement is asserted.

## Strongest attack

I challenged the step in Corollary 5.3 from consistency to a generic
extension. Consistency alone does not provide a transitive model. An
arbitrary given model also need not have a generic filter in its ambient
universe. Reading the display $M[G]$ as requiring this for every $M$ would
introduce an unjustified demand.

The required conclusion is relative consistency. In the ordinary forcing
meaning of Theorem 4.4, take a countable model of $T+H$ by completeness
and downward Löwenheim–Skolem. The two stages can be treated as an
iteration. Below a condition forcing the conclusion, meet in succession
the countably many dense sets in the model, using a descending sequence
and taking the generated filter. For a possibly externally ill-founded
model, interpret names by the quotient that identifies two names when
some condition in the filter forces them equal. Interpret membership by
forced membership in the same way. The forcing theorem for each standard
formula gives ZFC and the forced assertion in this structure, without
recursive evaluation along an externally ill-founded membership relation.
Equivalently a finite derivation of contradiction from the extension
axioms would force a contradiction below the same condition. Thus the
generic-extension wording suffices for the consistency inference. The
inner-model arguments likewise use internal relativization of the
relevant axioms, with no assumption of external well-foundedness.

## Checklist

- **Quantifiers and scope.** All eligible functions, structures, and
  finite inputs are covered. No exceptional or density set is dropped.
  The independence inference uses $\mathrm{Con}(T+H)$, which also gives
  $\mathrm{Con}(T)$. Consistency of $T$ alone supplies the negative side.
- **Circularity.** Each encoding uses only the property assumed in its
  own direction. Removing finitely many least elements always leaves an
  infinite remainder. The consistency transfers assume neither conclusion.
- **Models and conventions.** The bijection, closure and coding checks
  establish actual implications. Here $\omega_\omega$ denotes the initial
  ordinal of $\aleph_\omega$. No preservation of the ground model's
  $\aleph_\omega$ by forcing or passage to $L$ is assumed.
- **Finite and statistical overreach.** The padding and term arguments
  apply to arbitrary finite sizes and depths. No samples, averages or
  empirical tests are used.
- **Uniformity.** The same injection codes all pairs, though the added
  points may depend on the proposed violation. Choice supplies simultaneous
  enumerations. The signature and term bounds hold for every infinite
  $\mu$, independently of the size of the ambient structure.
- **Extrema.** Least unused ordinals exist by well-ordering. A maximum
  is used only for nonempty finite $A$. Exact size versus a lower bound is
  handled by hereditary freedom. No optimal cardinal bound is claimed.
- **Consequences and composition.** The three equivalences compose at
  precisely the indicated parameters. Both consistency biconditionals
  follow. No inference that $E$ produces a measurable in the ambient
  universe is used.
- **Computation.** Inapplicable. No finite search, certified numerical
  enclosure, capped routine or test harness occurs.
- **Reproduction.** Inapplicable. There are no rerun commands, cached
  results or claimed computational coverage.
- **Source and verdict fidelity.** The claim matches the supplied Lee
  theorem under the packet's explicit independence qualification.
  The two clauses of Theorem 5.2 match the supplied Koepke statements.
  No earlier verifier's verdict was supplied or used.

## Premises

I checked Lee's Propositions 2.2, 3.1 and 4.3, then Corollary 5.1, the
interfaces in Theorem 5.2, Corollaries 5.3 and 5.4 and their consequence
Theorem 1.1. There are no native claim dependencies or dependencies on the
other problem. The following external inputs have distinct limits.

- Koepke, *The consistency strength of the free-subset property for*
  $\omega_\omega$, JSL 49 (1984), 1198–1204, DOI 10.2307/2274272.
  I checked the supplied definitions on p. 1198 and the quoted statements
  of Theorem 2.2 on p. 1201 and Theorem 4.4 on p. 1204. The former takes
  $\mathrm{Fr}_\omega(\omega_\omega,\omega)$ to an inner model with a
  measurable cardinal at most $\omega_\omega$. Only existence is needed.
  The latter takes a measurable $\kappa$ to a two-stage generic extension
  satisfying that same free-subset assertion. I use the usual ZFC forcing
  interpretation. Neither theorem's proof was supplied or reviewed.
- Scott, *Measurable cardinals and constructible sets* (1961), pp. 521–524,
  Lee [5] and the packet's standard inputs. I checked the supplied implication
  that a measurable cardinal implies $V\ne L$, applied in the universe
  satisfying $V=L$. The version of Gödel's constructibility theorem in
  the same paragraph says that $L$ is an inner model of ZFC satisfying
  $V=L$ and is contained in every inner model with all ordinals. These are
  statement-level inputs. I did not inspect their original proofs. No
  separate edition or locator for Gödel is given.
- The logical transfers use ordinary first-order model theory, inner-model
  relativization and the forcing theorem in the sense detailed above.
  These are standard background results. The review does not reconstruct
  the forcing or inner-model theory behind Koepke's theorems.

## Verdict

**refutation-failed** for the supplied ZFC equivalences, the two relative
consistency conclusions on the stated literature premises and their
application to Problem 623. The independence conclusion assumes consistency
of ZFC with a measurable cardinal. The review does not establish that
consistency or independently authenticate the source transcriptions.
