---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/grade
title: Grade of the statement-fidelity report on the five Alpöge Lean theorems
desc: |
  PASS for each of the five statements. The report meets the whole contract,
  its reviewer was independent, and the grader's own reading of the Lean and
  Mathlib sources finds every page's reading faithful at both commits. The
  card's Scope sentence on non-abelian and automorphic L-functions is
  overstated and takes the correction given here.
created: 2026-11-25T07:31:30Z
updated: 2026-11-25T07:31:30Z
---

***

## Subject and independence

**Grader.** A grader distinct from the pages' author, from the preparer of the
extraction and from the reviewer. It worked in a fresh context given only its
grading task. It wrote none of the pages, none of the extraction and none of
the report, and it took no part in the Lean development. Model: Claude Opus
5.5 (Anthropic), disclosed. The reviewer is a separate fresh-context instance
of the same model. The rules require separate roles and contexts, not separate
models.

**Examination.** 2026-11-25, from about 07:13Z to 07:45Z (UTC). The reviewed
pages and the report carry the same date, so times are given.

**What was graded.** The report
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/review.md`,
with its one support script
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/util/check_quotes.sh`.
The report answers the assignment
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/assignment.md`,
whose subject is the frozen extraction in
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/`
(the files `index.txt` and `00_card.txt` to
`05_l_function_eq_zero_re_of_is_primitive.txt`). These are the repository
paths at which the records are filed, as the filing notes at the end ask.

**The reviewed subject.** The text of these six pages as it stood at
2026-11-25T05:23:37Z, cut to a reviewer's subject:

- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`
  (the source card)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_zeta_eq_zero_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re_of_is_primitive.md`

Each claim is that the Lean declaration in its row, read at both commits below,
says what its page's reading says. The reading is the page's title, its
description and its Statement section.

| Claim | Declaration in `src/Main.lean`        | Type as written                     | Page                                       |
| ----- | ------------------------------------- | ----------------------------------- | ------------------------------------------ |
| F1    | `riemannHypothesis`                   | `RiemannHypothesis`                 | `riemann_hypothesis.md`                    |
| F2    | `riemannZeta_eq_zero_re`              | `RiemannZetaZerosOnLine`            | `riemann_zeta_eq_zero_re.md`               |
| F3    | `LFunction_ne_zero_of_half_lt_re`     | `DirichletLNonvanishingRightOfHalf` | `l_function_ne_zero_of_half_lt_re.md`      |
| F4    | `LFunction_eq_zero_re`                | `DirichletLZerosOnLine`             | `l_function_eq_zero_re.md`                 |
| F5    | `LFunction_eq_zero_re_of_isPrimitive` | `PrimitiveDirichletLZerosOnLine`    | `l_function_eq_zero_re_of_is_primitive.md` |

The card's kept text is also part of the subject, checked sentence by
sentence.

**External versions relied on.** These are the exact external contents the
grade relies on.

- <https://github.com/leanprover-community/riemann-hypothesis> at the archive
  commit `40e56bab026552e089d7afcfeff08d2defb9c005` (head of branch
  `original`, committed 2026-11-20T14:36:09Z; `lean-toolchain`
  `leanprover/lean4:v4.33.1`) and at the cleanup commit
  `fcb6eac7534875d32d68030967e2deae6d686151` (committed 2026-11-25T02:41:16Z;
  `lean-toolchain` `leanprover/lean4:v4.37.0-rc1`).
- Mathlib at revision `0df444a360eaa60ab8c11dca51a86af692955474`, which is
  Mathlib's tag `v4.33.1` (the archive pin), and at revision
  `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`, which is Mathlib's tag
  `v4.37.0-rc1` (the cleanup pin).
- Lean core at tags `v4.33.1` and `v4.37.0-rc1`.

**The grader's read set.**

- Rules: `docs/verification.md` in full; `docs/lean_authoring.md`, sections
  "Statement fidelity and data discipline" and "Statement fidelity and
  validation"; `docs/anatomy.md`, sections "Tiers", "Library cards", "Naming"
  and "Claim scrutiny", and part of "Problems and claims"; a search of the
  other rule pages for a convention on natural numbers (there is none); and
  one filed statement-fidelity grade elsewhere in the library, for its form.
- The assignment, the report, the script and the seven extraction files in
  full. The five other files in the extraction folder were searched only, to
  see whether they hold standing text (they do not).
- The six frozen pages in full, including the text cut from the reviewer's
  subject: standing, read status, the Source paragraphs, Authorship, Terms and
  the Bears-on rows. The grader is not blind. Nothing in the cut text is used
  in the finding below.
- From the development, at both commits: `src/Main.lean`,
  `src/Statements.lean`, `lean-toolchain`, `lake-manifest.json` and
  `lakefile.toml`; two sentences of `README.md` at the cleanup (on the
  `original` branch and on the unmodified copy); the branch refs and the
  ancestry of the two commits; and a text search of every `.lean` file under
  `src` (described under L1 below).
- Mathlib at both revisions, whole-file diffed between them:
  `NumberTheory/LSeries/RiemannZeta.lean`,
  `NumberTheory/Harmonic/ZetaAsymp.lean`,
  `NumberTheory/DirichletCharacter/Basic.lean`,
  `NumberTheory/MulChar/Basic.lean`,
  `NumberTheory/LSeries/DirichletContinuation.lean`,
  `NumberTheory/LSeries/ZMod.lean`, `NumberTheory/LSeries/Basic.lean`,
  `NumberTheory/LSeries/HurwitzZetaEven.lean`,
  `NumberTheory/LSeries/HurwitzZeta.lean` and `Data/Nat/Notation.lean`. Also
  the import headers of `NumberTheory/EulerProduct/DirichletLSeries.lean`,
  `NumberTheory/LSeries/Dirichlet.lean` and
  `NumberTheory/DirichletCharacter/Bounds.lean` at the cleanup revision; the
  `Complex` structure at both revisions; Mathlib's own `lean-toolchain` at
  both; the full file listing at the cleanup revision; and the commits of the
  tags `v4.33.1` and `v4.37.0-rc1`.
- Lean core at both tags: `src/Init/Notation.lean`, `src/Lean/Elab/App.lean`,
  `src/Lean/Elab/Extra.lean` and `src/Init/Data/NeZero.lean`.

**The grader's checks.** The finding rests on reading. These checks were run
in scratch storage and are not retained; each is described so that it can be
repeated.

1. **Extraction fidelity.** Each extraction file, with its cut-marker lines
   removed, was compared with its page at the freeze as a stream of
   whitespace-separated words. Every kept segment occurs unchanged and in
   order. Every removed span is what its marker says it is.
2. **The reviewer's script.** It was rerun with one change: a 3-second pause
   before each of its two fetches. The output matched the report: `found` for
   all 18 quoted lines at both commits, `identical (4 definitions)`, exit 0.
   On a copy of the extraction with one constant changed (`+ 1` to `+ 2` in
   F2's definition) and one theorem type changed (F4's header given F5's
   type), it printed `MISSING` for both lines at both commits and exited 1.
3. **Imports.** All 34 `Mathlib.*` imports of the cleanup's `src/Main.lean`,
   and the one import of its `src/Statements.lean`, are files in the cleanup
   revision's Mathlib file listing.
4. **Syntax search.** Described under L1 below.

## The assignment

The assignment was checked against the seven items and the exclusions of
`docs/verification.md` "Independence and the assignment".

1. **Refutation charge.** Present, for every statement and every card
   sentence. It says plainly that agreement is not the goal.
2. **Claims, conventions and consumed rows.** Present. The grader confirms
   from the frozen bytes that no corpus claim is consumed. The kept text links
   only to the card and its five pages. The Scope paragraph's factorization of
   abelian Dedekind zeta functions is a classical outside result, not a corpus
   claim. The cut Bears-on rows are consumers of the theorems, not premises.
3. **Exact subject.** Present: repository paths, the freeze time, and the
   pinned revision that a private commission names. A preparer distinct from
   the reviewer built the extraction. Check 1 shows it is faithful. The cuts
   are page metadata; the acceptance clause of the card's description; a
   navigation link; the sentences on publication form and holdings; the
   Authorship and Terms paragraphs; the archive digest sentence; the Standing
   and Read status text; each page's Source and Read status paragraphs; and
   the Bears-on sections. Two cuts carry claims about the subject:
   - Each page's Source paragraph says that the declaration and its definition
     are the same at both commits. The card's kept text says the same thing,
     and the report checked it there.
   - The Bears-on rows are consequence sentences about other pages, such as
     the F3 page's inference that Siegel zeros cannot exist. The commissioned
     question does not reach them, so this grade covers none of them.
4. **Contract.** Sections 4.1 to 4.5 of the assignment reproduce the rule text
   verbatim and completely (checked paragraph by paragraph). In section 4.6 the
   quoted rule paragraphs are verbatim; the surrounding lines are the
   assignment's own instructions.
5. **Durable home.** Named: the card's `evidence/verify/`.
6. **Dependency standing.** Correctly says there is none to check.
7. **Batch leg and second cycle.** No reproduction leg is needed, because no
   verdict rests on computation. The assignment is not a second cycle.

**Exclusions.** The assignment carries no plans, advocacy, sibling verdicts or
narrative. Its descriptions of the subject are neutral.

**A design limit, not a defect.** The assignment let the reviewer read only
four files of the development. That left open whether an unread import could
change how a type is parsed (the report's L1), and how `import Statements` maps
to a file (part of L2). The grader narrowed or closed both below.

## Contract, part by part

The report meets every part of the contract. Its parts are in identifiable
sections. It has one Subject and independence part for the batch, and the
mathematical parts separately for each statement.

- **Subject block** (sections 1.1 to 1.5). It gives the reviewer's role,
  fresh context, isolation and disclosed model. It names the six paths and the
  freeze time, the claims and the convention, the external versions and the
  modules read, and the examination date and time. It names no corpus commit,
  tree or blob id and no per-file hash. The only commit ids are the four
  external versions, which the external-version case allows.
- **Independence** (sections 1.6, 1.7 and 1.9). It lists the material allowed
  and the material actually read, and states that what was read is the
  extraction's text of the frozen paths. It reports no exposure, and it
  discloses the general working instructions in its context and the one folder
  listing it made.
- **Code** (section 1.8). It gives the path, what the script does, the input
  that fails it, its limit, the exact rerun command and the observed result.
  Check 2 reproduced the result and the failure. The report says plainly that
  the verdicts rest on reading and that the script only makes the quotation
  check repeatable. That matches the check to its coverage.
- **Shared groundwork** (section 2). Each Mathlib and core item relied on is
  listed with its file, line, revision and reading depth. The grader checked
  every line number cited against the fetched files.
- **For each of F1 to F5** (sections 3 to 7):
  - (a) a restatement with every quantifier, hypothesis and exceptional set;
  - (b) an explicit verdict with a reason on all ten Erdos checklist items,
    and on all seven canonical failure modes and twelve named patterns of the
    shared checklist (nineteen rows), with no item left silent;
  - (c) up to three weakest steps, re-derived;
  - (d) the strongest attack and why it failed;
  - (e) premises, giving the consumed corpus claims (none), the external
    interfaces at stated depth, the explicit assumptions, and the batch order
    if a page's "same statement" sentence is read as a citation (F1 before F2,
    F4 before F5);
  - a verdict, written in full, and its limitations.
- **The card** (section 8.2). Every kept sentence is checked, with the
  statements it concerns.
- **Verdict words.** `refutation-failed` is written in full everywhere. No
  abbreviation appears.

The report has small inaccuracies, listed under "Disagreements with the
report". None removes a contract part or touches a verdict.

## Independence and exposure ruling

**Reviewer.** The report records a fresh context, isolation and no contact
with anyone. The file times agree with its stated window (about 06:50Z to
07:15Z):

| Event                                    | UTC          |
| ---------------------------------------- | ------------ |
| extraction files written                 | 06:45Z–06:49Z |
| assignment created and last changed      | 06:50:37Z, 06:51:58Z |
| support script written                   | 07:02:44Z    |
| report written                           | 07:11:55Z    |

The assignment's last change falls within the first two minutes of the stated
window. The report's account of the assignment matches its final text, so
nothing suggests the reviewer worked from another version.

The report states that its one folder listing showed only the assignment and
the extraction folder. That matches the folder as it stood before the support
folder existed. The extraction folder also holds five older files that the
assignment told the reviewer not to open. The reviewer says it did not list
that folder, and its script reads only the numbered files. The grader searched
those five files: they hold no standing, acceptance or verification text.
Reading them would have exposed nothing excluded.

An earlier review and grade of this subject exist in the parent working
folder. The reviewer reports that it did not read them. This grader did not
read them either. This grade rests on this report alone and relies on no
second cycle.

**Content test.** Nothing in the report could only have come from excluded
material. It mentions none of the external verification records that the
card's cut standing text reports. Its attacks follow from the statements and
Mathlib's definitions.

**The development's authorship.** The cut Authorship paragraph quotes the
development's author as saying that he found the proof "working with Claude".
The reviewer and this grader are separate fresh-context instances of a Claude
model. Neither helped build the development, the pages or the extraction.
Independence here is by role and context, and the rules say that splitting
work between models does not create it and sharing a model does not remove
it. The fact is disclosed here and ruled immaterial.

**Ruling.** The reviewer's general working instructions carry nothing about
this subject and are immaterial. No excluded material reached the reviewer.
Independence holds.

**Grader's own exposure.** The grader read the full frozen pages, including
their standing text and its reports of external verification. It also read a
task text that summarized the report's verdicts and findings. A grader is not
blind, and the report is its required evidence. The finding below was formed
from the Lean files, Mathlib's sources and Lean's core sources, and uses none
of the standing text.

## The grader's own finding

### Shared facts

- **S1. The Lean text.** In `src/Main.lean` the five theorems are at archive
  lines 4, 6, 8, 10 and 12, and at cleanup lines 46, 49, 43, 51 and 54, in the
  order F1 to F5. Their types are the five identifiers in the table at both
  commits. Neither file has a `namespace`, `open`, `variable` or `set_option`
  line. The four definitions in `src/Statements.lean` (archive lines 3–16,
  cleanup lines 7–20) are byte-identical between the commits. The files
  differ only in their headers: `import Mathlib` at the archive, and
  `public import Mathlib.NumberTheory.LSeries.DirichletContinuation` with
  `@[expose] public section` at the cleanup. Every page quotes its header and
  definition exactly. F1 quotes Mathlib's definition without its docstring and
  its `@[wikidata Q205966]` attribute, neither of which affects meaning.
- **S2. Module mapping.** At both commits `lakefile.toml` sets
  `srcDir = "src"` and a library `Main` with roots `Statements` and `Main`. So
  `import Statements` is `src/Statements.lean`. No library of the development
  claims a `Mathlib.*` module, and check 3 found every `Mathlib.*` import in
  Mathlib. `src/Statements.lean` imports only Mathlib at both commits, so its
  four definitions are elaborated against Mathlib alone.
- **S3. Mathlib unchanged in substance.** Between the two Mathlib revisions,
  the whole-file diffs show changes only to imports, `open` and `set_option`
  lines, attributes and proof scripts, plus additions: in
  `DirichletCharacter/Basic.lean` the lemmas `IsPrimitive.inv` and `even_one`;
  in `DirichletContinuation.lean` `gammaFactor_eq_zero_iff_of_even` and
  `gammaFactor_eq_zero_iff_of_odd`; in `ZetaAsymp.lean`
  `completedRiemannZeta_conj` and `inv_riemannZeta_eq_sub_mul_of_ne_one`; in
  `MulChar/Basic.lean` an `IsLocalHom` instance for characters into a
  nontrivial monoid (cleanup lines 223–224). `Complex` moved to
  `Mathlib/Basic/Complex/Basic.lean` with the same fields `re` and `im`. No
  definition the five statements reach changed its text.
- **S4. ζ.** `riemannZeta := hurwitzZetaEven 0` (`RiemannZeta.lean` line 121
  at both revisions). It is differentiable at every s ≠ 1 (line 139). It
  equals `∑' n : ℕ, 1 / n ^ s` for Re s > 1 (line 207), and the n = 0 term is
  0. The classical ζ is holomorphic on the connected open set ℂ \ {1} and
  equals the same series on Re s > 1. By the identity theorem the two agree on
  ℂ \ {1}. At s = 1, Mathlib proves `riemannZeta 1 = (γ − log (4π)) / 2`
  (`ZetaAsymp.lean` line 418 / 420) and `riemannZeta 1 ≠ 0` (line 441 / 443).
  Numerically the value is about (0.577 − 2.531)/2 ≈ −0.98. Mathlib's trivial
  zeros are `riemannZeta (-2 * (n + 1)) = 0` for n : ℕ (line 173), and
  `riemannZeta 0 = -1/2` (line 151).
- **S5. Characters.** `DirichletCharacter R n := MulChar (ZMod n) R`, an
  `abbrev` (`DirichletCharacter/Basic.lean` line 40 / 39). A `MulChar` is a
  monoid homomorphism that sends non-units to 0 (`MulChar/Basic.lean` lines
  72–73 / 73–74). That is the classical Dirichlet character mod N: units go to
  nonzero values, and χ(n) = 0 exactly when gcd(n, N) > 1. The `1` of
  `DirichletCharacter ℂ N` is `MulChar.trivial` through `hasOne` (lines
  249–250 / 254–255): 1 on units and 0 elsewhere, the principal character.
  `NeZero N` is the proposition N ≠ 0 (core `Init/Data/NeZero.lean` lines
  29–31 at both tags).
- **S6. Conductor and primitivity.** `FactorsThrough χ d` means d ∣ n and χ
  is `changeLevel` of a character mod d (line 115 / 114), that is, χ is
  induced from mod d. `conductor χ := sInf (conductorSet χ)` (line 246 / 245)
  is the least such d, since n is in the set. `IsPrimitive χ := conductor χ =
  n` (line 292 / 291). This is the classical conductor and primitivity. The
  character mod 1 is primitive (line 296 / 295). The principal character
  mod N > 1 has conductor 1 (line 259 / 258), so it is not primitive.
- **S7. L-functions.** `DirichletCharacter.LFunction χ s := ZMod.LFunction χ
  s` (`DirichletContinuation.lean` line 61 / 60), which is
  `N ^ (-s) * ∑ j, χ j * hurwitzZeta (toAddCircle j) s` (`ZMod.lean` line 83 /
  85). For Re s > 1 it equals `LSeries (χ ·) s` (line 75 / 74), whose n-th
  term is χ(n)/n^s for n ≥ 1 and 0 at n = 0 (`LSeries/Basic.lean` lines 74 and
  164). It is differentiable at s whenever s ≠ 1 or χ ≠ 1 (line 92 / 91). The
  identity theorem then makes it the classical L(s, χ) of χ itself on all of ℂ
  when χ ≠ 1, and on ℂ \ {1} when χ = 1. The one point where its value is not
  the classical one is (χ = 1, s = 1), a pole. For N = 1 it is `riemannZeta`
  (line 67 / 66). For imprimitive χ, `LFunction_changeLevel` (line 150 / 149)
  shows that it differs from the primitive character's function by
  ∏_{p ∣ N} (1 − χ*(p) p^{−s}). A factor with χ*(p) ≠ 0 vanishes only where
  |p^{−s}| = 1, that is on Re s = 0.
- **S8. Parsing and coercion.** At both tags, `-` is `prefix:75` and expands
  to `unop% Neg.neg`; `*` is `infixl:70`; `+`, `*` and `/` expand to `binop%`;
  `=` and `<` expand to `binrel%` (core `Init/Notation.lean` lines 284–313 and
  390–393). The elaborator for these trees finds one type for all leaves and
  inserts coercions at the leaves (`Lean/Elab/Extra.lean` lines 83–124 at
  `v4.33.1`, the same text at 111–152 at `v4.37.0-rc1`). So `-2 * x` is
  `(-2) * x`. In Mathlib's `s = -2 * (n + 1)` with `s : ℂ`, the leaf `n` is
  cast to ℂ, which is exactly `-2 * ((n : ℂ) + 1)`. Every `1 / 2` compared with
  `s.re` is the real number 0.5. `ℕ` is notation for `Nat`, which contains 0,
  so n = 0 gives −2.
- **S9. `χ.IsPrimitive`.** Lean resolves `χ.f` by the head constant of χ's
  type as written, here `DirichletCharacter`. It unfolds the type only if that
  lookup fails (`Lean/Elab/App.lean`, `resolveLValAux` from line 1517 and
  `resolveLValLoop` lines 1678–1694; lines 1440–1700 are identical at both
  tags). `DirichletCharacter.IsPrimitive` exists at both revisions, with χ as
  its explicit argument. At the cleanup both development files are modules
  whose definitions are elaborated in public scope, where only public
  declarations are found. The grader checked that
  `DirichletCharacter/Basic.lean`, `MulChar/Basic.lean`, `ZMod.lean`,
  `LSeries/Basic.lean`, `RiemannZeta.lean` and `DirichletContinuation.lean`
  each place their declarations in an `@[expose] public section` at both
  revisions. The public import chain from `DirichletContinuation` through
  `EulerProduct.DirichletLSeries`, `LSeries.Dirichlet` and
  `DirichletCharacter.Bounds` reaches `DirichletCharacter.Basic`, and through
  `LSeries.ZMod` reaches `LSeries.RiemannZeta`. So `χ.IsPrimitive` is
  `DirichletCharacter.IsPrimitive χ` at both commits.

### F1: `riemannHypothesis : RiemannHypothesis`

**What Lean says, at both commits.** For every s ∈ ℂ, if `riemannZeta s = 0`,
s is not −2(n+1) for any n ∈ {0, 1, 2, …}, and s ≠ 1, then Re s = 1/2.

**Comparison.** The reading says: every complex s with ζ(s) = 0 other than
−2, −4, −6, … has real part 1/2. The exceptional sets agree (S8). The extra
hypothesis s ≠ 1 removes nothing, because `riemannZeta 1 ≠ 0` (S4). On
ℂ \ {1}, `riemannZeta` is the classical ζ (S4), so the zero sets agree. The
sentence that s ≠ 1 "only excludes the pole, where Mathlib gives
`riemannZeta` a finite value" is true (S4). The quote is exact at both
revisions (S1).

**Attacks tried.** That s ≠ 1 is load-bearing: it fails, because ζ(1) is
nonzero in Mathlib. That n starts at 1, leaving −2 unexcluded: it fails (S8).
That s = 0 is treated differently: it is not a zero (S4). That the identifier
is captured by an import: see L1.

**Own finding: faithful.** The word "proved" in the description is a claim
about the proof, which this review does not assess.

### F2: `riemannZeta_eq_zero_re : RiemannZetaZerosOnLine`

**What Lean says, at both commits.** The same proposition as F1, written with
arrows and an explicit cast `(n : ℂ)`.

**Comparison.** `∀ (s : ℂ) (_ : P) …` and `∀ s : ℂ, P → …` are the same type
up to binder names, and the cast is the one Mathlib's text elaborates to (S8).
So "this is the same statement as riemannHypothesis with Mathlib's definition
unfolded" is true. The reading "s ≠ −2(n+1) for every natural number n, and
s ≠ 1" matches clause for clause when the natural numbers include 0. The page
fixes that range: it quotes `n : ℕ`, and it names F1, whose reading lists −2
first. The second s ≠ 1 sentence is true as for F1.

**Attacks tried.** That "natural number" starts at 1 (the report's P1): the
prose alone would then claim Re(−2) = 1/2, which is false, while Lean
excludes −2. No corpus rule fixes the convention. The page's own quoted Lean
and its identification with F1 pin n ≥ 0, so the reading is not refuted. The
phrase is a real wording weakness. That a different cast hides behind
"unfolded": it fails (S8).

**Own finding: faithful**, with the wording weakness P1.

### F3: `LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf`

**What Lean says, at both commits.** For every N ≥ 1, every χ :
`DirichletCharacter ℂ N` and every s with Re s > 1/2: if χ ≠ 1 or s ≠ 1, then
`LFunction χ s ≠ 0`.

**Comparison.** "L(s, χ) ≠ 0 unless χ is the trivial character and s = 1"
excludes exactly the pair that `χ ≠ 1 ∨ s ≠ 1` excludes. "Trivial character"
is Mathlib's `1`, the principal character mod N (S5); "its pole s = 1" in the
description confirms that sense. On every point the statement covers,
`LFunction` is the classical L(s, χ) (S7). The page's description of
`LFunction` is true: it is the series for Re s > 1, it is the L-function of χ
itself for imprimitive χ, and for N = 1 it is ζ. "In particular no Dirichlet
L-function has a real zero in (1/2, 1)" follows: real s in that interval has
s ≠ 1. It holds for the L-function of χ itself and for that of its primitive
inducing character, since the extra factors are nonzero off Re s = 0.

**Attacks tried.** That "unless" asserts L = 0 at the excluded point: ordinary
usage, and the description's "its pole", say it makes no claim there. That
Mathlib's value at (χ = 1, s = 1) enters: it is excluded. That imprimitive
characters disagree: their extra zeros lie on Re s = 0 (S7). That "trivial
character" means only the character mod 1: the page's naming of Mathlib's `1`
and "its pole" rule that out. "Continues it elsewhere" is loose at the one
excluded point (the report's P2). Meaning is unaffected.

**Own finding: faithful**, with the wording weakness P2.

### F4: `LFunction_eq_zero_re : DirichletLZerosOnLine`

**What Lean says, at both commits.** For every N ≥ 1, every χ and every s
with 0 < Re s < 1: if `LFunction χ s = 0` then Re s = 1/2.

**Comparison.** The reading states the same, for every character, primitive
or not. The open strip excludes s = 1, so `LFunction` is the classical
L(s, χ) there for every χ (S7). For N = 1 the only character is `1`
(`level_one`, line 202 / 201), and its function is ζ (S7). So "for N = 1 the
Riemann zeta function" is true. The title "the Riemann hypothesis for every
Dirichlet L-function" names the open-strip form for all characters, which the
description and Statement section state exactly.

**Attacks tried.** That imprimitive characters have zeros off the line: they
lie on Re s = 0, outside the open strip in both Lean and the reading. That a
point of the strip has a non-classical value: the only such point is
(1, s = 1), and Re 1 = 1 is not in the strip.

**Own finding: faithful.**

### F5: `LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine`

**What Lean says, at both commits.** For every N ≥ 1 and every χ whose
conductor equals N, and every s with 0 < Re s < 1: if `LFunction χ s = 0`
then Re s = 1/2.

**Comparison.** `χ.IsPrimitive` is `DirichletCharacter.IsPrimitive χ` at both
commits (S9), which is conductor = modulus, the classical primitivity (S6). So
the page's sentence on Mathlib's sense of primitive is true. The proposition
is `DirichletLZerosOnLine` with one added hypothesis placed before s, so it is
the primitive case of F4, as the page says. For N = 1 the only character is
primitive (S6), so ζ is covered. For N > 1 the principal character is not
primitive, as classically.

**Attacks tried.** That the lookup falls through to a `MulChar` definition at
the cleanup, where `src/Statements.lean` imports one module and definitions
are elaborated in public scope: it fails (S9).

**Own finding: faithful.**

## Rulings on the report's findings and limits

- **P1 (F2): confirmed, a wording weakness, not a refutation.** The prose
  "for every natural number n" (Statement section; "for any natural number n"
  in the description and in the card's summary line) does not say that n
  starts at 0. No corpus convention supplies it. The page's quoted Lean and
  its identification with F1 fix it.
- **P2 (F3): confirmed, a wording weakness, not a refutation.** "Continues it
  elsewhere" is not true at (trivial character, s = 1). The statement excludes
  that point.
- **C1 (card Scope): confirmed, an overstated sentence.** The sentence "They
  say nothing about Dedekind zeta functions of non-abelian number fields,
  Hecke L-functions of number fields other than ℚ, or Artin, Hasse–Weil and
  other automorphic L-functions, except where such a function is a product of
  Dirichlet L-functions" is false as written. The report's witness is sound.
  For K = ℚ(∛2, e^{2πi/3}), with Galois group S₃, the Artin factorization is
  ζ_K = ζ · L(s, χ₋₃) · L(s, ρ)², where χ₋₃ is the Dirichlet character of
  conductor 3 and ρ is the two-dimensional irreducible representation. ζ_K is
  not a product of Dirichlet L-functions. Yet F4 places every strip zero of
  the factor ζ · L(s, χ₋₃) on the line, so any strip zero of ζ_K off the line
  must be a zero of L(s, ρ). The theorems therefore say something about ζ_K.
  The sentence lies outside all five readings, so it changes no verdict. The
  correction is under "Accepted judgment".
- **L1: narrowed, with a small residue.** The report could not rule out that
  an unread import of `src/Main.lean` captures a type identifier through
  syntax. The grader searched every `.lean` file under `src` at both commits.
  - `git grep -n -w -F` for the five identifiers finds them only as theorem
    types, in proof terms and in definition bodies. None is declared as a
    syntax atom, notation, macro or alias.
  - A search for syntax-extension declarations (`macro`, `macro_rules`,
    `syntax`, `notation`, the infix and prefix forms, `elab`, `elab_rules`,
    elaborator and macro attributes, `export`, `initialize`) finds only these
    global ones (neither `local` nor `scoped`):
    - at the archive: 22 tactic macros and 4 `elab` declarations (two tactics
      and two commands), each with its own keyword, and 38 `export` lines;
    - at the cleanup: 98 `export` lines and one term macro, `kc%`, with its own
      token.
  - A second, wider search finds no further global extension. It covered
    precedence-annotated forms such as `syntax:max`, declarations behind
    `open … in`, `private` forms, and `attribute [...]` lines.
  - None of the keywords equals any of the five identifiers. No `export` line
    names any of them.
  - The only environment-changing metaprograms (`run_cmd`, archive only) add
    entries to the library-suggestion deny list.

  `src/Main.lean` opens no namespace, so scoped extensions are inactive there.
  The remaining risk is that a text search is not an elaboration. It is small.

- **L2: partly closed.** The module mapping is settled by `lakefile.toml`
  (S2). Elaboration, the proofs and their axioms remain outside this review.
  The word "proved" is not assessed.
- **L3: mostly closed.** These facts are confirmed:
  - The archive's Mathlib pin is Mathlib's tag `v4.33.1`, as the card says.
    The cleanup's pin is the tag `v4.37.0-rc1`.
  - The archive holds 175,187 `.lean` files under `src`, as the card says.
  - The archive commit is the head of `origin/original`.
  - The archive commit is an ancestor of the cleanup commit, and the cleanup
    commit is an ancestor of `origin/main`.
  - The README at the cleanup says "Commit `40e56bab` is the unmodified copy."

  Still unchecked: the announcement's facts (release date, length, absence of
  a paper, the fourteen-part archive) and the word "community".

## Disagreements with the report

None on any verdict, finding or limit. The grader differs from the report on
these details. None touches a verdict.

1. **Mathlib inventory (G3).** The report says the changes between the two
   Mathlib revisions are to imports, `open` and `set_option` lines,
   attributes and proofs, plus four added lemmas. The whole-file diff of
   `MulChar/Basic.lean`, which the report says it made, also adds an
   `IsLocalHom` instance (cleanup lines 223–224). `ZetaAsymp.lean`, which the
   report compared only at two lemmas, adds two more lemmas. The conclusion
   that no reached definition changed its text stands.
2. **Operators (G2).** The report lists `+`, `*`, `/`, `=` and `<` as
   expanding to `binop%` or `binrel%`. Unary `-` also expands, to
   `unop% Neg.neg` (core `Init/Notation.lean` line 313 at both tags), and joins
   the same coercion tree. The conclusion about the cast stands.
3. **Limits L1 to L3.** They are narrower than the report could show inside
   its read set, as ruled above. This is extra evidence, not a correction.

## Grade

| Claim | Grade | Own finding                   | Report's verdict  |
| ----- | ----- | ----------------------------- | ----------------- |
| F1    | PASS  | faithful                      | refutation-failed |
| F2    | PASS  | faithful (wording weakness P1) | refutation-failed |
| F3    | PASS  | faithful (wording weakness P2) | refutation-failed |
| F4    | PASS  | faithful                      | refutation-failed |
| F5    | PASS  | faithful                      | refutation-failed |

- **F1: PASS.** The report's part for F1 is complete. Its attacks on the extra
  hypothesis s ≠ 1 and on the range of n are serious and correctly resolved.
  The reviewer was independent. The grader's own reading finds the reading
  faithful at both commits.
- **F2: PASS.** Complete. The report found and correctly scoped the one real
  weakness, P1. The identity with F1 is established by unfolding, not by
  likeness of form. Own finding: faithful.
- **F3: PASS.** Complete. The excluded pair, the imprimitive case and the
  consequence sentence are each correctly attacked and resolved. P2 is
  correctly scoped. Own finding: faithful.
- **F4: PASS.** Complete. The strongest attack, from the Euler-factor zeros of
  imprimitive characters, is correctly resolved by the open strip. Own
  finding: faithful.
- **F5: PASS.** Complete. The name resolution of `χ.IsPrimitive` is correctly
  argued at both commits. The grader adds the public-scope check of S9. Own
  finding: faithful.

The verdict for each statement is **refutation-failed**, and this grade
accepts it.

## Accepted judgment

At the archive commit `40e56bab026552e089d7afcfeff08d2defb9c005` (Mathlib
`v4.33.1`) and at the cleanup commit
`fcb6eac7534875d32d68030967e2deae6d686151` (Mathlib `v4.37.0-rc1`), each of
the five declarations says what its page's reading says, as the six pages stood
at 2026-11-25T05:23:37Z:

- `riemannHypothesis`: every zero of ζ other than −2, −4, −6, … has real part
  1/2.
- `riemannZeta_eq_zero_re`: the same statement, with Mathlib's definition
  written out and n ranging over 0, 1, 2, ….
- `LFunction_ne_zero_of_half_lt_re`: no Dirichlet L-function of any modulus
  N ≥ 1 vanishes in Re s > 1/2, apart from the principal character's pole at
  s = 1.
- `LFunction_eq_zero_re`: every zero of every Dirichlet L-function, primitive
  or not, with 0 < Re s < 1 has real part 1/2.
- `LFunction_eq_zero_re_of_isPrimitive`: the same for primitive characters.

**What this judgment does not cover.**

- It concerns statements only. It does not say that any theorem is proved, and
  it assesses no build, kernel check or axiom report.
- It warrants no tier: the subject is a library card's result pages, not a
  native claim.
- Under `docs/anatomy.md` "Tiers", it supplies only the graded fresh-context
  fidelity finding. Documented independent acceptance of an external formal
  proof also needs a local rebuild and kernel replay, which this record does
  not supply.
- It covers none of the Bears-on rows.
- It covers none of the release facts listed as unchecked under L3.

**Correction to the card (C1).** In the Scope paragraph of
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`,
replace the sentence beginning "They say nothing about Dedekind zeta functions
of non-abelian number fields" with:

> For Dedekind zeta functions of non-abelian number fields, Hecke
> $L$-functions of number fields other than $\mathbb Q$, and Artin,
> Hasse--Weil and other automorphic $L$-functions, they place on
> $\operatorname{Re}s=1/2$ only the zeros in the critical strip of such a
> function's Dirichlet $L$-function factors, and so all its zeros there where
> it is a product of Dirichlet $L$-functions.

The sentence is outside all five readings. Made exactly as given and disclosed
on the card as the place where the current text differs from the reviewed
text, it leaves this grade in force.

**P1 and P2 need no correction for this grade.** A rewording of a page's
title, description or Statement section is a change to the examined reading.
The page would disclose that change, and this grade would not cover the
reworded text. If the wording is improved, these forms state exactly what this
grade found:

- for P1, "for every integer n ≥ 0";
- for P2, "and continues it to all of ℂ, except at s = 1 for the trivial
  character".

**How the card records this grade.** No sentence at the freeze characterizes
this review. When the integrator adds one, it should give:

- the scope: statement fidelity at both commits, with no proof, build or
  axiom assessed;
- the verdict, refutation-failed, written in full;
- the reviewer and the grader by role, each a fresh-context instance of
  Claude Opus 5.5;
- the findings P1, P2 and C1.

It should not strengthen any of these.

## Filing notes

- **Paths.** The report, the assignment, the script's rerun command and this
  grade name working-storage absolute paths. On filing into
  `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/`,
  replace them with repository-relative paths, and list each edit on the
  record's index page. This also removes a machine-local user name from the
  filed text.
- **The extraction.** The script reads the extraction files. File them, or a
  snapshot of them, under the card's `evidence/assets/`, and give the script's
  rerun command the filed path. If the reviewed text was never on the default
  branch, the snapshot is required.
- **Fetches.** The script also needs a clone of the development and network
  access to Mathlib's raw files. Its two fetches run back to back.
