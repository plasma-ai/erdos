---
name: arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review of the Problem 122 targets"
desc: |
  The reviewer's report of 2026-12-02 on whether the eight Lean targets of the
  Problem 122 formalization say what the claim page says: verdict
  refutation-failed, with a finding on each target and each Covers sentence,
  one of which it calls imprecise.
created: 2026-12-03T00:08:46Z
updated: 2026-12-03T00:08:46Z
---

# Statement-fidelity review of the Problem 122 targets

***

## Subject and independence

**Reviewer.** An independent statement-fidelity reviewer: a Claude Opus 5.5
model instance working in a fresh context, given only the assignment and
operating instructions that say where the files lie and how to compile a Lean
file. I took no part in writing the claim, the problem page or the Lean
development, and I have not seen the context in which they were written. I
contacted no one, used no network, made no web search, and ran no git command
on the corpus other than the `git show` reads of the three rule pages that the
assignment allows. A grader distinct from me and from the authors grades this
report.

**Date of examination.** 2026-12-02 (UTC).

**Frozen subject.** Frozen 2026-12-02T23:27:33Z, at these repository-relative
paths:

- `library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/assets/statement_fidelity/mathematical_subject.md`
  (the problem's Statement, modified Statement and Notes; the claim's Claim and
  Covers paragraphs);
- `library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/assets/statement_fidelity/Challenge.lean`
  (the external statement file).

**Claim scope and convention.** The claim is the text of the Claim and Covers
paragraphs in `mathematical_subject.md`, read against the problem's Statement
and modified Statement there. The question is whether the eight Lean targets
say what those sentences say. The conventions are the ones the Lean files fix
in their definitions and module documentation; the assignment adds none.
Proofs, priority and novelty are outside the review.

**External source.** The public repository `plasma-ai/erdos-122` at commit
`42262e6487c1194663435bba37e844311d397395`, on Lean and Mathlib `v4.35.0-rc4`,
read in an extracted, built copy supplied for this review. Its `Challenge.lean`
is byte-identical to the frozen copy (compared with `cmp`).

**Allowed material.** The assignment; the two subject files; in the external
tree only `Challenge.lean`, `Solution.lean`, `Erdos122/Statement.lean` and
`Erdos122/FinalAssembly.lean`; the source of Mathlib and Lean core at the
pinned revisions; and, at the corpus state of 2026-12-02T23:27:33Z,
`docs/verification.md` in full, `docs/anatomy.md` sections "Tiers" and
"Problems and claims", and `docs/lean_authoring.md` sections "Statement
fidelity and data discipline" and "Statement fidelity and validation".

**Material actually read.**

- The assignment, in full.
- `mathematical_subject.md` and `Challenge.lean` (frozen copy), in full.
- External tree, in full: `Solution.lean`, `Erdos122/Statement.lean`,
  `Erdos122/FinalAssembly.lean`. The tree's `Challenge.lean` only through the
  byte comparison above.
- Rule pages: `docs/verification.md` in full; the two `docs/anatomy.md`
  sections and the two `docs/lean_authoring.md` sections named above, plus the
  heading lists of those two pages, which I printed to find the sections.
- Mathlib source (paths relative to the tree's Mathlib package folder), the
  definition or statement of each named declaration:
  - `Mathlib/Algebra/Order/Floor/Defs.lean`: `FloorSemiring` (its `ceil` field
    and `gc_ceil`), `Nat.ceil`;
  - `Mathlib/Algebra/Order/Floor/Semiring.lean`: `Nat.le_ceil`;
  - `Mathlib/Algebra/Order/Archimedean/Real/Basic.lean`: the `FloorRing ℝ`
    instance (located, not read beyond its header);
  - `Mathlib/Order/Interval/Finset/Defs.lean`: `Finset.mem_Icc`,
    `Finset.mem_Ico`;
  - `Mathlib/Order/Interval/Finset/Nat.lean`: `Nat.card_Ico`;
  - `Mathlib/Data/Finset/Range.lean`: `Finset.range`, `Finset.mem_range`;
  - `Mathlib/Data/Finset/Filter.lean`: `Finset.mem_filter`,
    `Finset.coe_filter`, `Finset.filter_true_of_mem`;
  - `Mathlib/Data/Finset/Card.lean`: `Finset.card_le_card`;
  - `Mathlib/Data/Set/Card.lean`: `Set.ncard_coe_finset`;
  - `Mathlib/Data/Set/Defs.lean`: `Set.ofPred` (what `{x | p x}` elaborates
    to); `Mathlib/Data/Set/Operations.lean`: `Set.mem_ofPred`;
  - `Mathlib/Order/Monotone/Defs.lean`: `Monotone`;
  - `Mathlib/Order/Lattice/Nat.lean`: `Nat.sInf_mem`; `Nat.sInf_le` there
    was only used by my checks, which fix its statement by type-checking;
  - `Mathlib/Data/Nat/PrimeFin.lean`: `Nat.primeFactors`;
  - `Mathlib/Data/Nat/Factors.lean`: `Nat.primeFactorsList`;
  - `Mathlib/Data/Nat/Totient.lean`: `Nat.totient`;
  - `Mathlib/NumberTheory/Divisors.lean`: `Nat.divisors`;
  - `Mathlib/NumberTheory/ArithmeticFunction/Defs.lean`: `ArithmeticFunction`
    (a `ZeroHom ℕ R`) and its `FunLike` instance;
  - `Mathlib/NumberTheory/ArithmeticFunction/Misc.lean`:
    `ArithmeticFunction.sigma`, `ArithmeticFunction.cardFactors`.
- Lean core source (relative to the Lean source root):
  `Init/Data/Nat/Coprime.lean`, `Nat.Coprime`.

**Independent checks.** Three Lean files of my own, kept in
`library/arithmetic_functions/plasma_ai_2026_density_criterion_growing_interval_widths/evidence/verify/statement_fidelity/util/`
(below, `<util>`). Each was compiled from its retained copy there on the date
of examination with

```
lake +leanprover/lean4:v4.35.0-rc4 -d <tree> env lean <util>/<file>
```

where `<tree>` is a built checkout of the external source at the commit above.

- `PrintChallenge.lean` imports `Challenge` and prints, with `pp.all`, the six
  definitions and the types of the eight targets. `PrintSolution.lean` imports
  `Solution` and prints the same list. Each run exits 0 and prints 158 lines;
  the two outputs are byte-identical (`cmp`). The output names every constant
  in full: `Nat.primeFactors`, `ArithmeticFunction.cardFactors`,
  `Nat.totient`, `ArithmeticFunction.sigma 1`, `Nat.divisors`, `Monotone`,
  `Nat.ceil`, `Finset.Icc`, `Finset.range`, `Finset.filter`, `Finset.card`,
  and every cast is `Nat.cast` into `ℝ` through `Real.instNatCast`.
- `Readings.lean` imports `Solution` and proves six lemmas about the targets'
  definitions (stated under Restatement and in the findings). It exits 0 with
  no output: no error, no warning, no `sorry`.

**Frozen subject unchanged.** I read the two subject files at their paths in
the corpus working tree on the date of examination and changed nothing in
them. `mathematical_subject.md` carries the line "Frozen
2026-12-02T23:27:33Z". The assignment allows `git show` only for the rule
pages, so I could not compare the subject files with the corpus state at the
freeze time; the byte identity of the two `Challenge.lean` copies ties that
file to the external source.

**Exposure.** At the start of the session the operating environment placed two
general agent-instruction files in my context, unrequested: the workspace's
organization-wide instructions and the corpus repository's root
agent-instruction file. The second is corpus text outside the allowed list. I
did not open either; they hold general repository, workflow and writing rules
and say nothing about Problem 122, its claim, the external development or any
review of them. The operating instructions also name the build folder as one
of four formalizations prepared that day; no content about the others reached
me. No other excluded material reached me. I did not follow the links that the
subject and the Lean module documentation carry.

## Restatement

### The definitions, unfolded to imported names

Write $\mathbb N=\{0,1,2,\dots\}$; Lean's `ℕ` is this set. Let
$f:\mathbb N\to\mathbb R$.

1. `DensityZero S`, for $S\subseteq\mathbb N$: for every $k\in\mathbb N$
   there is $N$ such that $k\cdot\#(S\cap[0,n))\le n$ for every $n\ge N$. The
   count is `Finset.card` of `Finset.filter (· ∈ S) (Finset.range n)`, with
   membership decided classically. For $k=0$ the condition is empty; for
   $k\ge1$ it says $\#(S\cap[0,n))\le n/k$ eventually. So `DensityZero S`
   holds exactly when $\#(S\cap[0,n))=o(n)$.
2. `hits f x h`, for real $x,h$: the number of $n\in\mathbb N$ with
   $1\le n\le\lceil x+h\rceil_+$ and $x<n+f(n)<x+h$. Here
   $\lceil y\rceil_+$ (`Nat.ceil`) is the least natural number $c$ with
   $y\le c$, by the Galois connection `gc_ceil`; it is $0$ when $y\le0$.
   `Finset.Icc 1 c` on `ℕ` is $\{1,\dots,c\}$.
3. `Admissible f F`, for $F:\mathbb R\to\mathbb R$: (i) $F(x)>0$ for every
   real $x>0$; (ii) for every $L\in\mathbb N$ there is $N\in\mathbb N$ with
   $F(x)\ge L$ for every real $x\ge N$; (iii) there is $S\subseteq\mathbb N$
   with `DensityZero S` such that for every $m\in\mathbb N$ there is $N$ with
   $m\,F(u)\le f(u)$ for every $u\in\mathbb N$ with $u\ge N$ and $u\notin S$.
4. `Clustering f`: for every $F$ with `Admissible f F` and all
   $C,N\in\mathbb N$ there is a real $x\ge N$ with
   $C\,F(x)<\texttt{hits}\,f\,x\,(F(x))$.
5. `obstructions f C L m`: the set of $u\in\mathbb N$ such that for every
   $w\in\mathbb N$ with $L\le w$ and $m\,w\le f(u)$ (in $\mathbb R$),
   $C\,w<\texttt{hits}\,f\,u\,w$ (in $\mathbb N$).
6. `Criterion f`: for every $C\in\mathbb N$ with $C\ge2$ there are
   $L,m\in\mathbb N$ with $L\ge1$, $m\ge1$ and
   $\neg\,$`DensityZero (obstructions f C L m)`.

The five functions, cast to $\mathbb R$ by `Nat.cast`:
$\omega(n)$ is the size of `Nat.primeFactors n`, the finset of the list
`Nat.primeFactorsList n` (the prime factorization, with multiplicity);
$\Omega(n)$ is `ArithmeticFunction.cardFactors n`, the length of that list;
$\phi(n)$ is `Nat.totient n`, the number of $a\in[0,n)$ with
$\gcd(n,a)=1$ (`Nat.Coprime`), so $\phi(1)=1$ through $a=0$;
$\sigma(n)$ is `ArithmeticFunction.sigma 1 n`, the sum of $d$ over
`Nat.divisors n`; $\tau(n)$ is the size of `Nat.divisors n`, the set of
$d\in[1,n]$ with $d\mid n$. For $n\ge1$ these are the usual $\omega$,
$\Omega$, $\phi$, $\sigma$, $\tau$; at $n=0$ all five are $0$, which has no
effect (fact F2 below).

### The eight targets in ordinary words

- `width_classification`: for every $f:\mathbb N\to\mathbb R$ with
  $f(n)\ge0$ for every $n\ge1$, $f$ is `Clustering` if and only if it
  satisfies `Criterion`.
- `omega_not_clustering`, `big_omega_not_clustering`,
  `totient_not_clustering`, `sigma_not_clustering`, `tau_not_clustering`:
  each of $\omega,\Omega,\phi,\sigma,\tau$ is not `Clustering`.
- `exists_clustering_below`: for every nondecreasing
  $B:\mathbb N\to\mathbb R$ such that each $L\in\mathbb N$ is at most $B(n)$
  for all large $n$, there is $f:\mathbb N\to\mathbb N$ with $f(n)\ge1$ for
  every $n$, $f(n)\to\infty$, $f(n)\le B(n)$ for all large $n$, and
  $n\mapsto f(n)$ `Clustering`.
- `monotone_not_clustering`: for every nondecreasing $f:\mathbb N\to\mathbb N$
  with $f(n)\ge1$ for $n\ge1$ and $f(n)\to\infty$, $n\mapsto f(n)$ is not
  `Clustering`.

### Facts used in the comparison

- **F1. `hits` is $Q_f$ for $f\ge0$.** If $n\ge1$, $f(n)\ge0$ and
  $n+f(n)<x+h$, then $n\le n+f(n)<x+h\le\lceil x+h\rceil_+$, so $n$ lies in
  the searched range. Hence for $f\ge0$ at positive indices, `hits f x h` is
  the number of all integers $n\ge1$ with $x<n+f(n)<x+h$, each counted once.
  Lean: `hits_eq_ncard` in `<util>/Readings.lean`. The hypothesis is needed:
  with $f(5)=-4.5$ and $f(n)=0$ otherwise, $x=0$, $h=1$, the index $5$ is a
  hit but $\lceil 1\rceil_+=1$, so `hits` is $0$ while $Q_f=1$. Every target
  has $f\ge0$ at positive indices.
- **F2. $f(0)$ has no effect.** `hits` uses indices $n\ge1$. In clause (iii)
  of `Admissible` the threshold $N$ can always be raised to $1$. The set
  `obstructions` depends on $f(0)$ only through whether $0$ belongs to it, and
  adding or removing one element does not change `DensityZero`. So every
  definition and every target depends only on $f$ at the positive integers,
  which is the claim's domain.
- **F3. Natural $C,N$ in `Clustering` are the same as real ones.** If the
  condition holds for natural $C,N$, then for real $C,N$ take
  $C'=\lceil C\rceil_+$ and $N'=\max(\lceil N\rceil_+,1)$; the $x\ge N'$ it
  gives has $F(x)>0$ by clause (i), so $C\,F(x)\le C'F(x)<$ the count. The
  converse is a special case. Lean: `not_clustering_iff` proves the negated
  form, which is item 2's unfolding with real $C$ and $N$.
- **F4. Unbounded on every tail is a limit along a sequence.** If for all $C$
  and $N$ some $x\ge N$ has ratio above $C$, picking $x_k\ge k$ with ratio
  above $k$ gives $x_k\to\infty$ with ratio $\to\infty$; the converse is
  immediate. This is the Notes' reading of "infinitely many $x$ such that the
  ratio tends to infinity".
- **F5. Two unlisted width conventions are immaterial for $f\ge0$.**
  (a) Positivity on all of $(0,\infty)$: given $F$ with $F\to\infty$ and
  clause (iii), replace $F$ by $1$ on $(0,X_0)$, where $F\ge1$ on
  $[X_0,\infty)$; clause (iii) and every tail beyond $X_0$ are unchanged, so
  the clustering condition for $F$ is unchanged. (b) $F\to\infty$ through the
  reals rather than through the integers: every real-admissible width is
  integer-admissible, and if an integer-admissible $F$ has
  $Q_f(x,F(x))\le C\,F(x)$ for $x\ge N$, then $F'$, equal to $F$ at integers
  and to $\max(F(x),x+1)$ elsewhere, is real-admissible and has ratio at most
  $\max(C,2)$ on the same tail, because $Q_f(x,H)\le x+H$ when $f\ge0$. So the
  two readings give the same property.
- **F6. The $m=0$ case of clause (iii)** asks $0\le f(u)$ off $S$ eventually,
  which holds for $f\ge0$; the claim quantifies over positive $m$ only.
- **F7. Statement module.** `Erdos122/Statement.lean` repeats the six
  definitions of `Challenge.lean` line for line (textual `diff` of the two
  blocks: empty), and `Solution.lean` repeats the eight theorem headers (empty
  `diff` after removing the proof terms). The `pp.all` outputs of
  `PrintChallenge.lean` and `PrintSolution.lean` are byte-identical, so in the
  environment of `Solution.lean` every name in the targets resolves to the same
  constants and instances as in `Challenge.lean`; in particular, no name such
  as `Nat.totient` or `Monotone` is captured by a declaration inside
  `namespace Erdos122`.

### The claim restated

For $f\ge0$ on the positive integers, with $Q_f$, admissible and clusters as
the Claim paragraph defines them and natural density zero meaning counts in
$[0,n)$ that are $o(n)$: (1) $f$ clusters iff for every integer $C\ge2$ there
are integers $L,m\ge1$ such that the set of $u\ge1$ at which every integer
$w$ with $L\le w\le f(u)/m$ has $Q_f(u,w)>Cw$, a $u$ with no such $w$
included, does not have natural density zero; (2) for each of
$\omega,\Omega,\phi,\sigma,\tau$ there are an admissible $F$ and $C$, $N$ with
$Q_f(x,F(x))\le C\,F(x)$ for all real $x\ge N$; (3) below every nondecreasing
$B\to\infty$ some positive integer-valued $f\to\infty$, at most $B$ for large
$n$, clusters; (4) no nondecreasing positive integer-valued $f\to\infty$
clusters. Covers places these in the modified Statement with real starts, one
exceptional set of density zero for every accuracy, and "ratio tends to
infinity for infinitely many $x$" read as unbounded on every tail.

## Findings on the claim table

| Part of the Claim paragraph | Lean target | Finding |
| --- | --- | --- |
| Definitions: $Q_f$, admissible, clusters, natural density zero | `hits`, `Admissible`, `Clustering`, `DensityZero` | Faithful. See below. |
| Item 1 | `width_classification`, `obstructions`, `Criterion` | Faithful. See below. |
| Item 2 for $\omega$ | `omega_not_clustering` | Faithful. |
| Item 2 for $\Omega$ | `big_omega_not_clustering` | Faithful. |
| Item 2 for $\phi$ | `totient_not_clustering` | Faithful. |
| Item 2 for $\sigma$ | `sigma_not_clustering` | Faithful. |
| Item 2 for $\tau$ | `tau_not_clustering` | Faithful. |
| Item 3 | `exists_clustering_below` | Faithful. See below. |
| Item 4 | `monotone_not_clustering` | Faithful. See below. |

**Definitions.** $Q_f$: `hits` equals it for every $f$ the claim allows (F1);
the interval is open at both ends in both; each $n\ge1$ is counted once in
both. Admissible: clause (i) is "$F(x)>0$ for $x>0$"; clause (ii) is
"$F(x)\to\infty$ as $x\to\infty$ through the reals" (natural $L$ and $N$
suffice by the Archimedean property); clause (iii) has the claim's order of
quantifiers, one $S$ first and then every $m$ with its own threshold, and the
inequality $mF(u)\le f(u)$ at integers $u\notin S$; the extra case $m=0$ is
automatic (F6). Clusters: `Clustering` has the claim's quantifiers, with
natural $C,N$ equivalent to real ones (F3) and the strict inequality
$Q_f>C\,F$ as in the claim. Natural density zero: `DensityZero` is "counts in
$[0,n)$ are $o(n)$" (Restatement, item 1). The claim's closing sentence
introduces this convention "In item 1", while the admissibility definition
also uses natural density zero; the Lean uses the same `DensityZero` in both
places, and both are the standard notion, so the targets and the claim agree.

**Item 1.** The hypothesis `0 < n → 0 ≤ f n` is the claim's standing
hypothesis on the positive integers, and $f(0)$ is irrelevant (F2). In
`Criterion`, $C$ ranges over naturals $\ge2$, which are the integers $\ge2$;
$L,m\ge1$ as in the claim, chosen after $C$. Every integer $w\ge L\ge1$ is a
natural number; since $m\ge1$, $m\,w\le f(u)$ is $w\le f(u)/m$; and
$C\,w<$ `hits f u w` is $Q_f(u,w)>Cw$ (F1). A $u$ for which no $w$ lies in the
range satisfies the universally quantified condition vacuously and so belongs
to `obstructions`, as the closing sentence says. The Lean set ranges over
$u\in\mathbb N$ and may contain $0$, which the claim's set (over $u\ge1$) does
not; that changes nothing about density zero. "Does not have natural density
zero" is `¬ DensityZero`. Consistency check: `criterion_of_bounded` and
`clustering_of_bounded` in `<util>/Readings.lean` show that a bounded $f$
satisfies both sides of the equivalence.

**Item 2.** Each target is `¬ Clustering` of the named function, and
`not_clustering_iff` proves that this is exactly the claim's unfolding: an
admissible $F$ and real $C$, $N$ with $Q_f(x,F(x))\le C\,F(x)$ for every real
$x\ge N$. So item 2's unfolding is the negation of the Lean definition. The
five functions are the ones named (Restatement). None of these targets can be
vacuous: `¬ Clustering` asserts that an admissible width exists.

**Item 3.** Hypotheses: `Monotone B` is "nondecreasing", and
`∀ L, ∃ N, ∀ n ≥ N, L ≤ B n` is $B(n)\to\infty$. Conclusion: $f$ is
positive integer-valued (the Lean asks $f(0)\ge1$ too, which is harmless in an
existential), tends to infinity, is at most $B$ for large $n$, and clusters.
The clustering conclusion has content: with $g(n)=\min_{k\ge n}f(k)$, which is
nondecreasing, positive and tends to infinity, the width
$F(x)=\sqrt{g(\lfloor x\rfloor_+)}$ is admissible for $f$ with $S=\emptyset$,
so `Clustering` is not satisfied vacuously.

**Item 4.** The Lean asks `Monotone f` on all of $\mathbb N$, including $0$.
That is no restriction: a claim $f$ on the positive integers extends with
$f(0)=0$, which keeps it nondecreasing and leaves the conclusion unchanged
(F2). Positivity is asked only for $n\ge1$, divergence as in item 3. The
hypotheses are satisfiable, for instance by $f(n)=n$.

**`Solution.lean` proves the statements `Challenge.lean` writes.** Fact F7.

## Findings on the Covers paragraph

1. "The modified Statement of Problem 122, which adds $F(n)\to\infty$, in
   this reading: the locations $x$ are real, "almost all" means outside one
   set of natural density zero that serves every accuracy, and "the ratio
   tends to infinity for infinitely many $x$" means that it is unbounded on
   every tail." **Accurate.** Real starts: `Clustering` takes $x\in\mathbb R$.
   One set for every accuracy: clause (iii) puts $\exists S$ before
   $\forall m$. Unbounded on every tail: `Clustering` is
   $\forall C\,\forall N\,\exists x\ge N$, equivalent to a sequence of starts
   along which the ratio tends to infinity (F4). The Lean also fixes $F>0$ on
   $(0,\infty)$ and $F\to\infty$ through the reals, which this sentence does
   not list; both are stated in the Claim paragraph and neither changes the
   property for $f\ge0$ (F5).
2. "In that reading item 1 characterizes the nonnegative $f$ with the
   property, item 2 says that the five named functions do not have it, and
   items 3 and 4 show that the property is not decided by the rate of growth
   of $f$ alone." The first two clauses are **accurate**:
   `width_classification` is an equivalence for every $f\ge0$, and the five
   targets negate `Clustering`. The third clause is a consequence sentence and
   **survives, but is imprecise**; see Strongest attack. It holds when "rate
   of growth" means how fast $f$ tends to infinity: `same_divergence_rate` in
   `<util>/Readings.lean` derives from items 3 and 4 a clustering $f$ and its
   nondecreasing running minimum $g$, which does not cluster, such that for
   every $L$ and $N$, $f(n)\ge L$ for all $n\ge N$ exactly when $g(n)\ge L$
   for all $n\ge N$. Items 3 and 4 do not give two functions of the same order
   of magnitude ($f\asymp g$) with different behaviour, which is another
   common meaning of "rate of growth". A replacement is proposed under Verdict
   and grading.
3. "The question asks which functions have the property, which is a request
   for a description; the criterion is one, and this page records the claim as
   partial, so the problem's standing stays open." **Not under review**
   (assignment, section 2, "What is not the claim"). The scope the page
   records is outside my subject. The inference from a partial claim to an
   open standing agrees with the derivation rule of `docs/anatomy.md`
   "Problems and claims".
4. "The claim does not address the erdosproblems.com wording, without
   $F\to\infty$; widths required to be monotone; or the intervals Erdős
   reported for $\tau$ and $\omega$, with which one admissible width with
   bounded ratios is compatible." **Accurate.** `Admissible` requires
   $F\to\infty$ and never asks $F$ to be monotone, and no target mentions
   intervals of Erdős. The compatibility clause is logically sound: item 2
   gives one admissible width whose normalized counts are bounded on a tail;
   that contradicts only a report that every admissible width has unbounded
   normalized counts, which is clustering itself, and not a report of large
   counts at other widths, such as the widths faster than the normal order
   that the Notes attribute to [Er97]. What Erdős reported is outside my read
   set, so I checked the clause only against the subject's own description. A
   remark, not a defect: since every admissible width is also a width the
   erdosproblems.com wording allows, items 2 and 4 also show failure under that
   wording in the same reading; the sentence correctly claims nothing there.
5. "A function with no admissible width, such as a bounded one, clusters
   vacuously." **Accurate.** `Clustering` is a universal statement over
   admissible widths. `not_admissible_of_bounded` shows that an $f$ bounded
   above has none: clause (ii) makes $F(u)>M$ for large $u$, so clause (iii)
   with $m=1$ puts every large $u$ into $S$, and a set containing a tail does
   not have density zero. `clustering_of_bounded` gives the vacuous
   clustering.

## Checklist

### Erdos audit checklist

- **Quantifiers and scope.** Pass. Almost all versus all: the exceptional set
  $S$ is kept in clause (iii), one set for every $m$, as the claim says.
  Eventual versus all: each $m$ has its own threshold; the conclusion of
  `Clustering` is on every tail; `Criterion` is $\forall C\,\exists L,m$.
  Limit inferior versus superior: "unbounded on every tail" is a lim sup
  statement, matching F4. Exceptional and boundary cases: index $0$ (F2),
  $u=0$ in `obstructions`, an empty range of $w$, $x+h\le0$ in `hits`
  ($\lceil\cdot\rceil_+=0$ and no positive index can hit), $m=0$ (F6).
- **Circularity.** Not applicable to the statements, which assume nothing
  equivalent to their conclusions: `width_classification` assumes only
  $f\ge0$, and `Clustering` does not mention `Criterion`. The proofs are not
  under review.
- **Model and convention changes.** Pass. Each Lean object was compared with
  the claim's object: `hits` with $Q_f$ (F1, proved), natural with real
  constants (F3, proved), `ℕ` with the positive integers (F2), the width
  conventions (F5), the five functions at source. The comparison was by
  entailment, not by similar wording.
- **Finite and statistical overreach.** Not applicable: neither the claim nor
  the targets rest on finite cases or statistics, and my checks are proofs.
- **Uniformity.** Pass. The claim's dependences match the Lean: $S$ is
  uniform in $m$; $L$ and $m$ depend on $C$; in item 2 the width, $C$ and $N$
  depend on the function; item 3's $f$ depends on $B$. No uniformity is
  claimed beyond these.
- **Extremal conclusions.** Not applicable as a claim surface: no infimum,
  supremum or sharpness is asserted. The only extremal objects are
  `Nat.ceil` in `hits`, checked in F1, and the minimum in my own
  `same_divergence_rate`, which `Nat.sInf_mem` shows is attained.
- **Consequences and composition.** Applied to every asserting Covers
  sentence separately. One finding: the growth sentence is imprecise
  (Covers finding 2). The others hold.
- **Computation.** The subject contains no computation. My Lean checks are
  exact and kernel-checked, with the rerun command above; each has an input
  that would make it fail (named-patterns list below).
- **Reproduction.** The Lean module documentation says that Comparator checks
  `Solution.lean` against `Challenge.lean`. I did not run Comparator; I
  reproduced the same conclusion by a different route (F7), rerunning my files
  from their retained copies. The build and kernel replay belong to the
  separate mechanical record.
- **Source and verdict fidelity.** The claim's description of the Lean targets
  ("these eight theorems are its claim") matches the eight theorems, with each
  part of the Claim paragraph carried by the target the assignment's table
  names. The Covers characterization of Erdős's reported intervals could not
  be checked against its source, which is outside the read set (Covers
  finding 4).

### Shared canonical failure modes

- "Almost all" quietly upgraded to "all": not found. Clause (iii) keeps $S$;
  `Criterion` asks for a set that is not of density zero, not for all $u$.
- Induction that presupposes termination: not applicable; the statements use
  no induction and the proofs are not under review.
- Probabilistic or averaging heuristics presented as proofs: not applicable.
- Circular use of a statement equivalent to the claim: not found at the level
  of statements.
- Exceptional sets dropped from density arguments: not found. $S$ is kept, and
  the elements $0$ of `obstructions` and $f(0)$ are shown immaterial (F2).
- Finite verification cited as more than base-case coverage: not applicable.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: not found. `hits` is the actual count (F1), not an approximation.

### Named patterns

- Model-class transport instead of entailment: not applicable; no axiom
  system or certificate class is classified. The analogous discipline was
  applied to the readings in F5, by entailment in both directions.
- Uniformity over an infinite family asserted from finitely many instances:
  not applicable; item 2 is five separate theorems and claims no uniformity.
- Extremal claims audited in the claim's own units: not applicable; the claim
  states no extremum. The docstring's "positive upper natural density" is
  exactly `¬ DensityZero`, since lower density is nonnegative.
- Consequence sentences are claim surfaces: applied to Covers sentences 2, 4
  and 5; finding on sentence 2.
- Carry hypotheses actually used by a quantified argument: pass. Nonnegativity
  is load-bearing for `hits` (F1, witness given) and is carried by every
  target; item 4's monotonicity, positivity and divergence and item 3's
  monotone divergent bound are all carried.
- A composition inherits its unproved premises: not applicable to the
  statements. My `same_divergence_rate` composes items 3 and 4 as stated and
  needs nothing else.
- Reproducibility notes are claims: the Comparator sentence is checked by F7.
  My rerun lines were rerun from the retained files.
- Verifier quotations are claims: not applicable to the reviewer; the subject
  excludes standing text.
- Verdict words spelled in full: complied with.
- Certified-bracket functions fail loudly: not applicable; no numeric
  routines.
- A harness leg with no failing input is decoration: each check can fail. The
  `pp.all` comparison fails on any difference in a constant, instance, binder
  or cast between the two statement files. `hits_eq_ncard` is false without
  nonnegativity (witness in F1). `clustering_of_bounded` is false if
  `Admissible` dropped $F\to\infty$: for $f\equiv1$ the width equal to $1/u$
  at each integer $u$ and to $x+1$ elsewhere would then be admissible, and it
  keeps the normalized counts at most $2$ on the tail $x\ge2$.
  `same_divergence_rate` would fail to compile if item 4 required more than
  item 3's running minimum provides.
- A gate that reads caches instead of re-running is defective: my Lean checks
  were compiled afresh, but they load the tree's built module files for
  `Challenge` and `Solution`, which I was told not to rebuild. The textual
  comparisons in F7 do not depend on those files. This is recorded under
  Premises.

## Weakest steps

1. **That `hits` is $Q_f$.** `hits` searches only indices up to
   $\lceil x+h\rceil_+$. Rederived in F1: for $f\ge0$ a hit $n$ has
   $n<x+h\le\lceil x+h\rceil_+$, so no hit is lost, and indices start at $1$
   in both. It composes with every target because each target's $f$ is
   nonnegative at positive indices. Proved as `hits_eq_ncard`.
2. **That item 2's unfolding is the negation of `Clustering`.** The claim
   unfolds failure with unspecified, presumably real, $C$ and $N$, while the
   Lean quantifies over naturals. Rederived in F3: rounding $C$ and $N$ up is
   harmless because clause (i) makes $F(x)>0$ at every $x\ge1$. Proved as
   `not_clustering_iff`.
3. **That the Lean's domain $\mathbb N$ and its width conventions do not change
   the claim's objects.** The Lean functions are defined at $0$, item 4 asks
   monotonicity from $0$, and admissible widths must be positive on
   $(0,\infty)$ and diverge through the reals. Rederived in F2 and F5: each
   difference is invisible to every definition, or changes the set of
   admissible widths without changing which $f$ cluster.

## Strongest attack

**The growth sentence of Covers.** The sentence "items 3 and 4 show that the
property is not decided by the rate of growth of $f$ alone" is a consequence
sentence, so I attacked it on its own. To show that a property is not decided
by growth, one needs two functions with the same growth, one with the property
and one without. Item 3 gives a clustering $f$ below a prescribed bound $B$,
but not of a prescribed growth; item 4 gives non-clustering functions of every
nondecreasing growth. If "rate of growth" means order of magnitude, the items
do not give a pair: nothing in them produces a clustering $f$ with
$f\asymp g$ for a nondecreasing $g$. The attack fails against the reading
"how fast $f$ tends to infinity". Let $f$ be a clustering function from item 3
and $g(n)=\min_{k\ge n}f(k)$. Then $g$ is nondecreasing, positive
integer-valued and at most $f$, and for every $L$ and $N$, $f(n)\ge L$ for all
$n\ge N$ exactly when $g(n)\ge L$ for all $n\ge N$. So $g$ tends to infinity,
by item 4 it does not cluster, and it tends to infinity at the same rate as
$f$. Taking $B$ arbitrary, such pairs exist below every nondecreasing bound
that tends to infinity. This is proved from the two targets as
`same_divergence_rate`. The sentence therefore survives, but its wording
allows a stronger reading than the items support, and I propose a precise
replacement.

**Other attacks attempted, all failed.**

- Name capture in `Solution.lean`: inside `namespace Erdos122`, a declaration
  such as `Erdos122.Nat.totient` in a module I may not read would silently
  change what `Nat.totient` means there. The `pp.all` outputs are identical
  and name the root Mathlib constants (F7).
- Degenerate admissibility: clause (iii) constrains $F$ only at integers off
  $S$, so an admissible width may be huge at non-integers and on $S$. This is
  the claim's own definition ("for all sufficiently large integers
  $u\notin S$"), so the Lean is faithful to it. It also does not empty the
  targets: admissible widths exist whenever $f\to\infty$ off a set of density
  zero (item 3 finding).
- Vacuous targets: `¬ Clustering` always asserts an admissible width, item 3's
  hypotheses hold for $B(n)=n$ and its conclusion has content, and item 4's
  hypotheses hold for $f(n)=n$.
- Coercions and order: every cast is `Nat.cast` into `ℝ`; the comparison
  $C\,w<$ `hits` in `obstructions` is in `ℕ`, which agrees with `ℝ`; the open
  interval and the strict inequality in `Clustering` match the claim.
- The density convention: `DensityZero` counts $[0,n)$ with a multiplier $k$
  that may be $0$; both are harmless (Restatement, item 1).

## Premises

- **Consumed corpus claims.** None. The Claim and Covers paragraphs name no
  native claim; their one link is to the problem page, the identification
  target. No dependency standing applies, and I did not read the ledger.
- **External source and interfaces.** `plasma-ai/erdos-122` at commit
  `42262e6487c1194663435bba37e844311d397395`, Lean and Mathlib `v4.35.0-rc4`.
  Read in full for statements and definitions: `Challenge.lean` (the six
  definitions and eight targets), `Erdos122/Statement.lean` (the same six
  definitions and `BadWidth`, which no target uses), `Solution.lean` (the
  eight theorem statements; its proof terms are names of theorems in
  `Erdos122/FinalAssembly.lean`), `Erdos122/FinalAssembly.lean` (the
  statements of those theorems, which are the targets' statements). Proofs:
  not read beyond what is visible in these files and not audited.
- **Mathlib and Lean core.** Each declaration listed under Material actually
  read was read at its definition (for the objects in the targets) or at its
  statement (for the lemmas my checks use). The kernel checked my uses.
- **Explicit assumptions.** (1) As the assignment states, the supplied Lean
  files are the files of the external repository at the named commit; a
  separate mechanical record compares them. (2) My `pp.all` comparison and
  `<util>/Readings.lean` load the built module files of the supplied tree,
  which I did not rebuild; I assume they were built from its sources. The
  textual comparisons of F7 do not rest on this assumption.
- **Batch order.** Not a batch.

## Verdict and grading

**Verdict: refutation-failed.** Every target states its part of the Claim
paragraph faithfully: the four definitions mean $Q_f$, admissible, clusters
and natural density zero as the claim defines them; `width_classification`
is item 1; the five non-clustering targets are item 2, whose unfolding is the
negation of `Clustering`; `exists_clustering_below` is item 3; and
`monotone_not_clustering` is item 4. `Solution.lean` proves the statements
that `Challenge.lean` writes. Every asserting sentence of the Covers paragraph
survives; one is imprecise.

**Proposed replacement.** In the Covers paragraph, replace

> In that reading item 1 characterizes the nonnegative $f$ with the property,
> item 2 says that the five named functions do not have it, and items 3 and 4
> show that the property is not decided by the rate of growth of $f$ alone.

with

> In that reading item 1 characterizes the nonnegative $f$ with the property,
> item 2 says that the five named functions do not have it, and items 3 and 4
> show that the property is not decided by how fast $f$ tends to infinity:
> below every nondecreasing bound that tends to infinity, item 3 gives an $f$
> with the property, and by item 4 its running minimum $\min_{k\ge n}f(k)$,
> which is nondecreasing and for every $L$ is at least $L$ from the same index
> on as $f$, does not have it.

The targets need no change.

**Limitations.** The proofs were not reviewed; the build and kernel replay are
the separate mechanical record's. The `pp.all` comparison trusts the supplied
built files (Premises, assumption 2). Covers sentence 3 is outside the review,
and the claim's recorded scope is outside my subject. Erdős's reported
intervals were not read, so the compatibility clause of Covers sentence 4 was
checked as logic against the subject's description only. I could not compare
the subject files with the corpus state at the freeze time.
