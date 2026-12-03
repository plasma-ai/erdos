---
name: primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/review
title: "Statement-fidelity review: five Lean theorems on the Riemann zeta function and Dirichlet L-functions"
desc: |
  The reviewer's report of 2026-11-25 comparing the five Alpöge Lean theorems,
  at both pinned commits, with their result pages' readings and the card's
  scope text: verdict refutation-failed for each, with wording weaknesses P1
  and P2 on two result pages and the overstated card sentence C1.
created: 2026-11-25T08:28:26Z
updated: 2026-11-26T22:18:14Z
---

# Statement-fidelity review: five Lean theorems on the Riemann zeta function and Dirichlet L-functions

***

Verdicts, each on the claim that the Lean declaration at both commits says what
its page's reading says:

| Claim | Declaration                           | Verdict             |
| ----- | ------------------------------------- | ------------------- |
| F1    | `riemannHypothesis`                   | refutation-failed   |
| F2    | `riemannZeta_eq_zero_re`              | refutation-failed   |
| F3    | `LFunction_ne_zero_of_half_lt_re`     | refutation-failed   |
| F4    | `LFunction_eq_zero_re`                | refutation-failed   |
| F5    | `LFunction_eq_zero_re_of_isPrimitive` | refutation-failed   |

No attack refuted a statement's fidelity. The review found two wording
weaknesses on the result pages (F2, F3) and one overstated sentence in the
card's Scope paragraph; none changes what a statement says. Several card
sentences about the release could not be checked inside the permitted read set.
Section 8 lists every finding. The verdicts cover statement fidelity only. They
do not say that any theorem is proved: the proofs, the axioms they use and the
build were outside this review.

## 1. Subject and independence

### 1.1 Reviewer

- **Role.** Independent statement-fidelity reviewer under a refutation charge.
  The grading belongs to a separate grader.
- **Fresh context.** I began with only the assignment file. I took no part in
  writing the card, the result pages or the Lean development. I had not seen the
  context in which they were written.
- **Isolation.** I worked alone. I sent no message, posted nothing and contacted
  no one.
- **Model.** An AI model, Claude Opus 5.5 (Anthropic), disclosed.

### 1.2 Frozen subject

The corpus subject is the text of these six repository-relative paths, frozen at
2026-11-25T05:23:37Z (UTC):

- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index.md`
  (the source card)
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_zeta_eq_zero_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re.md`
- `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re_of_is_primitive.md`

I read this subject only through the supplied extraction,
`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction/`
(files `index.txt` and `00_card.txt` to
`05_l_function_eq_zero_re_of_is_primitive.txt`). The index says each file is its
page's text at the freeze, unchanged except for marked cuts. I did not compare
the extraction with the repository; the assignment forbids that read. What I
read is therefore the extraction's text of the six paths. I did not try to
recover any cut text.

### 1.3 Claims and conventions

Each claim is that the Lean declaration in its row, read at both commits of
section 1.4, says what the page's reading says. The reading is the page's title,
description and Statement section.

| Claim | Declaration in `src/Main.lean`        | Type as written                     | Page                                       |
| ----- | ------------------------------------- | ----------------------------------- | ------------------------------------------ |
| F1    | `riemannHypothesis`                   | `RiemannHypothesis`                 | `riemann_hypothesis.md`                    |
| F2    | `riemannZeta_eq_zero_re`              | `RiemannZetaZerosOnLine`            | `riemann_zeta_eq_zero_re.md`               |
| F3    | `LFunction_ne_zero_of_half_lt_re`     | `DirichletLNonvanishingRightOfHalf` | `l_function_ne_zero_of_half_lt_re.md`      |
| F4    | `LFunction_eq_zero_re`                | `DirichletLZerosOnLine`             | `l_function_eq_zero_re.md`                 |
| F5    | `LFunction_eq_zero_re_of_isPrimitive` | `PrimitiveDirichletLZerosOnLine`    | `l_function_eq_zero_re_of_is_primitive.md` |

The card's kept text (`00_card.txt`) is also part of the subject. Section 8
checks it sentence by sentence.

Conventions: the meaning of each Lean statement is fixed by Lean and by
Mathlib's definitions at the revision its commit pins. The readings use the
conventions the extraction states. The review adds none.

The independent reasoning is in sections 2 to 8. The only code is the quotation
check of section 1.8.

### 1.4 External revisions and modules read

These are the external versions the review relies on, as the assignment gives
them.

- **The archive.** <https://github.com/leanprover-community/riemann-hypothesis>
  at commit `40e56bab026552e089d7afcfeff08d2defb9c005` (head of branch
  `original`, committed 2026-11-20T14:36:09Z). `lean-toolchain` reads
  `leanprover/lean4:v4.33.1`. `lake-manifest.json` pins Mathlib
  (<https://github.com/leanprover-community/mathlib4>) at revision
  `0df444a360eaa60ab8c11dca51a86af692955474`.
- **The cleanup.** The same repository at commit
  `fcb6eac7534875d32d68030967e2deae6d686151` (committed 2026-11-25T02:41:16Z).
  `lean-toolchain` reads `leanprover/lean4:v4.37.0-rc1`. `lake-manifest.json`
  pins Mathlib at revision `31ce06eaadf4a200c0e1407c5f10953cf606b8f8`.
- **Lean core** at tags `v4.33.1` and `v4.37.0-rc1` of
  <https://github.com/leanprover/lean4>.

Lean modules read from the development, at both commits: `src/Main.lean` and
`src/Statements.lean`, plus `lean-toolchain` and `lake-manifest.json`. I read
each with `git -C <a clone of the development> show <commit>:<path>`
and confirmed both pins by reading the files. The Mathlib and core files read
are listed in section 2.4.

### 1.5 Date of examination

2026-11-25 (UTC), from about 06:50Z to 07:15Z. The frozen subject carries the
same date, so the time is given.

### 1.6 Material allowed and material read

Allowed (assignment section 3.3): the assignment; the extraction index and the
six extraction files; the four development files at the two commits; Mathlib
source at the two pinned revisions; Lean core source at the two tags; and three
rule pages of the corpus, each by one fixed `git show` command.

Read:

- The assignment, in full.
- `extraction/index.txt` and the six extraction files, in full.
- `src/Main.lean`, `src/Statements.lean`, `lean-toolchain` and
  `lake-manifest.json` at both commits, in full.
- The rule pages, each printed whole by its fixed command:
  `docs/verification.md` in full; `docs/lean_authoring.md`, section "Statement
  fidelity and validation"; `docs/anatomy.md`, section "Tiers". For the last
  two, the tool also showed me the first 2 KB of each page (front matter and
  opening paragraphs) and I listed each page's section headings to find the
  section. Those parts hold general rules only.
- Mathlib at both revisions, through `raw.githubusercontent.com` and the
  `gh api` tree listing: the files in section 2.4, read in the parts cited
  there, plus file-to-file diffs of each between the two revisions; the import
  headers of `Mathlib/NumberTheory/EulerProduct/DirichletLSeries.lean`,
  `Mathlib/NumberTheory/LSeries/Dirichlet.lean` and
  `Mathlib/NumberTheory/DirichletCharacter/Bounds.lean` at the cleanup revision;
  Mathlib's own `lean-toolchain` at both revisions; and the tree listing at the
  cleanup revision, to confirm that the 34 `Mathlib.*` imports of the cleanup's
  `src/Main.lean` are Mathlib files. I fetched `HurwitzZetaValues.lean` and
  `ZetaZeros.lean` but read them only to search for other definitions of the
  Riemann hypothesis (none).
- Lean core at both tags: the files in section 2.4, in the parts cited.

### 1.7 Exclusions and exposure

I read nothing excluded by assignment section 3.4. I ran no git command on the
corpus except the three permitted `git show` commands, and on the development
repository none except `git show <commit>:<path>` for the four permitted paths.
I followed no link in the extraction, made no web search, and read no README,
commit message, issue, pull request, announcement or discussion. I built and
elaborated nothing.

Two facts for completeness:

- I listed the assignment's folder once
  (`library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/`).
  The listing showed only `assignment.md` and the `extraction/` folder. I did
  not list the extraction folder.
- My context also held general working instructions supplied by the
  environment (coding style and communication guidance). They contain nothing
  about this subject, the development or its review.

No excluded material reached me.

### 1.8 Retained code

- **File:**
  `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/util/check_quotes.sh`
- **What it does:** For every line of Lean the five pages quote, it checks that
  the line occurs in the quoted source at each commit: `src/Main.lean` and
  `src/Statements.lean` by `git show`, and Mathlib's
  `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` at the pinned revision. A
  quoted `theorem` header, which the pages quote without its proof, also counts
  as found when the source line is that header followed by ` :=`. The script
  then checks that the four definitions in `src/Statements.lean` are identical
  between the commits. It exits 1 on any missing line or difference.
- **Failing input:** any quoted line absent from the source. The first run
  failed on exactly that input, the five proof-less theorem headers, before the
  header rule was added.
- **Limit:** a line counts as found wherever it occurs in the sources. I matched
  each quote to its declaration by reading (section 2.1).
- **Rerun:**

  ```sh
  sh library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/util/check_quotes.sh \
    library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/assets/statement_fidelity/extraction \
    <a clone of the development> "$(mktemp -d)"
  ```

  On 2026-11-25 it printed `found` for all 18 quoted lines at both commits and
  `identical (4 definitions)`, and exited 0.

The verdicts rest on reading, not on this script. The script makes the
quotation check repeatable.

### 1.9 Assignment defects and limits of the read set

- **No consumed corpus claim found.** The extraction names no L-number. The
  card's Scope paragraph relies on the classical factorization of Dedekind zeta
  functions of abelian fields, which is an external classical theorem, not a
  corpus claim. No assignment defect on this point.
- **Limit L1 (unread imports of `src/Main.lean`).** Each theorem's type is a
  bare identifier resolved in `src/Main.lean`'s environment. That environment
  also contains modules I may not read: `Supplements.Kernels.MainTheoremsAll`
  at the archive, and
  `Development.AutomorphicArithmetic.CharacterBoxes.ClaimStrip` and
  `.MainConclusion` at the cleanup. A notation, macro or token declared there
  could in principle capture one of the five type identifiers, so that the
  elaborated type differs from the written one. Name clashes cannot do this
  (section 2.2), but syntax capture can, and only an elaboration or a read of
  those modules can rule it out. Both are outside this assignment. Every verdict
  below is about the types as written, read through Lean's and Mathlib's
  definitions.
- **Limit L2 (no build).** I did not check that the declarations elaborate, nor
  which axioms their proofs use. That `import Statements` resolves to
  `src/Statements.lean` rests on the Lake configuration, which is outside the
  read set.
- **Limit L3 (release facts).** Several card sentences report facts about the
  release (module count, README wording, announcement, Mathlib tag). The
  permitted read set cannot confirm them (section 8).

## 2. Shared groundwork

The five claims share the facts below. Each claim's sections cite them by
number.

### 2.1 The Lean text at both commits (G1)

`src/Main.lean` declares the five theorems with these types as written:

| Theorem                               | Archive line | Cleanup line | Type                                |
| ------------------------------------- | ------------ | ------------ | ----------------------------------- |
| `riemannHypothesis`                   | 4            | 46           | `RiemannHypothesis`                 |
| `riemannZeta_eq_zero_re`              | 6            | 49           | `RiemannZetaZerosOnLine`            |
| `LFunction_ne_zero_of_half_lt_re`     | 8            | 43           | `DirichletLNonvanishingRightOfHalf` |
| `LFunction_eq_zero_re`                | 10           | 51           | `DirichletLZerosOnLine`             |
| `LFunction_eq_zero_re_of_isPrimitive` | 12           | 54           | `PrimitiveDirichletLZerosOnLine`    |

Neither file has a `namespace`, `open`, `variable` or `set_option` line at
either commit. The cleanup adds the module-system header (`module`,
`public import`, `@[expose] public section`). That header controls which
declarations other modules can see and unfold. It does not change what a
definition says.

`src/Statements.lean` holds the four definitions at archive lines 3–4, 6–8,
10–12 and 14–16, and cleanup lines 7–8, 10–12, 14–16 and 18–20. Their text is
byte-identical between the commits (section 1.8). The files differ only in their
headers: `import Mathlib` at the archive, and
`public import Mathlib.NumberTheory.LSeries.DirichletContinuation` at the
cleanup. Each page quotes its declaration and definition exactly (section 1.8).

The four definitions are `RiemannZetaZerosOnLine`,
`DirichletLNonvanishingRightOfHalf`, `DirichletLZerosOnLine` and
`PrimitiveDirichletLZerosOnLine`, in `src/Statements.lean` of the
development at the pinned commit `fcb6eac7534875d32d68030967e2deae6d686151`, with the
same text at the archive commit; the full text of each is to be read at the
source. In ordinary mathematics, with ζ Mathlib's `riemannZeta`, N ≥ 1, χ a
Dirichlet character modulo N with complex values and L(s, χ) Mathlib's
`DirichletCharacter.LFunction χ s`:
`RiemannZetaZerosOnLine` says that every complex s with ζ(s) = 0, s ≠ −2(n + 1)
for every integer n ≥ 0, and s ≠ 1 has Re s = 1/2;
`DirichletLNonvanishingRightOfHalf`, that L(s, χ) ≠ 0 for every χ and every s
with Re s > 1/2, unless χ is the trivial character and s = 1;
`DirichletLZerosOnLine`, that every s with 0 < Re s < 1 and L(s, χ) = 0 has
Re s = 1/2, for every χ; and `PrimitiveDirichletLZerosOnLine`, the same for
every primitive χ. Their header lines, quoted from `src/Statements.lean`, read:

```lean
def RiemannZetaZerosOnLine : Prop :=

def DirichletLNonvanishingRightOfHalf : Prop :=

def DirichletLZerosOnLine : Prop :=

def PrimitiveDirichletLZerosOnLine : Prop :=
```

and Mathlib's definition, quoted from
`Mathlib/NumberTheory/LSeries/RiemannZeta.lean` lines 185–186, the same at both
revisions:

```lean
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

### 2.2 Name resolution and elaboration (G2)

- **Identifiers in `src/Main.lean`.** With no `namespace` or `open`, each type
  identifier names a root declaration. A root name exists at most once in an
  environment, so an imported module cannot redefine it. Mathlib's
  `RiemannHypothesis` is in the import closure at both commits. At the archive
  it comes through `src/Statements.lean`'s `import Mathlib`. At the cleanup it
  comes through the public chain `Statements` → `DirichletContinuation` →
  `LSeries.ZMod` (line 9) → `LSeries.RiemannZeta` (ZMod.lean line 10). The 34
  `Mathlib.*` imports of the cleanup's `src/Main.lean` are all Mathlib files at
  the pinned revision. Syntax capture by unread modules is limit L1.
- **Identifiers in `src/Statements.lean`.** This file imports only Mathlib, so
  its four definitions are elaborated against Mathlib alone at each commit. The
  development's own modules cannot affect them.
- **`χ.IsPrimitive`.** `χ` has type `DirichletCharacter ℂ N`, an `abbrev` for
  `MulChar (ZMod N) ℂ`. Lean resolves dot notation by the head constant of the
  type as written, `DirichletCharacter`, and finds
  `DirichletCharacter.IsPrimitive`. It unfolds the `abbrev` to `MulChar` only if
  that lookup fails (core `src/Lean/Elab/App.lean`: `findMethod?` line 1453,
  `resolveLValAux` lines 1552–1569, `resolveLValLoop` lines 1678–1694; the
  region 1440–1700 is identical at both tags). At the cleanup,
  `DirichletCharacter.IsPrimitive` is in the public import closure: the chain
  `DirichletContinuation` → `EulerProduct.DirichletLSeries` →
  `LSeries.Dirichlet` → `DirichletCharacter.Bounds` → `DirichletCharacter.Basic`
  is public at every step, and `DirichletContinuation.lean` itself uses
  `IsPrimitive χ` at line 291. So `χ.IsPrimitive` is
  `DirichletCharacter.IsPrimitive χ` at both commits.
- **Numerals and operators.** `-` is `prefix:75` (core `src/Init/Notation.lean`
  line 293) and `*` is `infixl:70` (line 286). So `-2 * x` parses as
  `(-2) * x`. `+`, `*`, `/`, `=` and `<` expand to `binop%`/`binrel%` (lines
  305–308, 390–393). That elaborator finds one type for the whole tree and
  inserts coercions at the leaves (`src/Lean/Elab/Extra.lean`, lines 83–124 at
  `v4.33.1`, lines 111–152 at `v4.37.0-rc1`). Hence:
  - In `s.re = 1 / 2` and `1 / 2 < s.re`, the tree's type is `ℝ`, so `1 / 2` is
    the real number 0.5, not natural-number division.
  - In `s = -2 * (n + 1)` with `n : ℕ`, the tree's type is `ℂ` and the leaf `n`
    is cast, giving `-2 * ((n : ℂ) + 1)`. This is exactly what
    `RiemannZetaZerosOnLine` writes.
  - `ℕ` is Mathlib notation for core `Nat` (`Mathlib/Data/Nat/Notation.lean`
    line 16 / 19), whose first constructor is `zero` (core
    `src/Init/Prelude.lean` lines 1239–1253 at `v4.33.1`, 1365–1379 at
    `v4.37.0-rc1`). So `n` ranges over 0, 1, 2, ….
- **`[NeZero N]`.** `NeZero N` is the class `out : N ≠ 0`, a `Prop` (core
  `src/Init/Data/NeZero.lean` lines 29–31, both tags). Quantifying over it is
  the hypothesis N ≠ 0, that is N ≥ 1.

### 2.3 What the Mathlib objects are (G3 to G7)

**G3. Mathlib is unchanged in substance between the two revisions.** For every
file in section 2.4 I compared the two revisions: by whole-file diff, except
for `ZetaAsymp.lean`, where I compared the two lemma statements, and
`Complex`, where I compared the structure declaration across its move. The
changes are to imports, `open` and `set_option` lines, attributes and proof
scripts. Four lemmas were added at the
cleanup (`IsPrimitive.inv`, `even_one`, `gammaFactor_eq_zero_iff_of_even` and
`gammaFactor_eq_zero_iff_of_odd`), and `Complex` moved to
`Mathlib/Basic/Complex/Basic.lean`, leaving the old path as a deprecated
re-export. No definition that the five statements reach changed its text,
including `hurwitzZetaEven` and `hurwitzZeta`. G4 and G6 also make the meaning
on the relevant sets independent of those deeper definitions.

**G4. `riemannZeta` is the classical ζ on ℂ \ {1}, with a nonzero value at 1.**

- `riemannZeta := hurwitzZetaEven 0` (RiemannZeta.lean line 121).
- It is differentiable at every s ≠ 1 (`differentiableAt_riemannZeta`, line
  139).
- For Re s > 1 it equals `∑' n : ℕ, 1 / n ^ s` (`zeta_eq_tsum_one_div_nat_cpow`,
  line 207). The n = 0 term is 0, so this is Σ_{n≥1} n^{-s}.
- The classical ζ is holomorphic on the connected open set U = ℂ \ {1} and
  equals the same series on Re s > 1. Two holomorphic functions on a connected
  open set that agree on a nonempty open subset agree everywhere on it. So
  `riemannZeta` = ζ on U.
- At s = 1, where ζ has a pole, Mathlib assigns `riemannZeta 1 = (γ − log 4π)/2`
  (`riemannZeta_one`, ZetaAsymp.lean line 418 / 420) and proves it nonzero
  (`riemannZeta_one_ne_zero`, line 441 / 443). Hand check: γ < 0.58 and
  4π > 12 > e, so log 4π > 1 > γ and the value is negative.
- `riemannZeta 0 = -1/2` (line 151), so 0 is not a zero. The trivial zeros are
  `riemannZeta (-2 * (n + 1)) = 0` for every n : ℕ (line 173), that is
  −2, −4, −6, ….

**G5. `DirichletCharacter ℂ N` is the set of classical Dirichlet characters
mod N.**

- `DirichletCharacter R n := MulChar (ZMod n) R` (DirichletCharacter/Basic.lean
  line 40 / 39).
- A `MulChar` is a monoid homomorphism that sends non-units to 0
  (MulChar/Basic.lean lines 72–73 / 73–74). Restriction to units is a bijection
  with homomorphisms (ZMod N)ˣ → ℂˣ (`equivToUnitHom`). This is the classical
  notion: χ(n) = 0 exactly when gcd(n, N) > 1.
- `1 : DirichletCharacter ℂ N` is `MulChar.trivial` (`hasOne`, line 249 / 254;
  `trivial`, line 104 / 106): 1 on units, 0 elsewhere. This is the principal
  character mod N, which the pages and Mathlib call the trivial character. The
  `CommGroup` instance (line 334 / 339) takes its unit from `hasOne`.
- For N = 1 there is exactly one character, `1`, with value 1 at the single
  element of `ZMod 1` (`level_one`, line 202 / 201).

**G6. `DirichletCharacter.LFunction χ` is the classical L(s, χ) wherever the
statements use it.**

- `LFunction χ s := ZMod.LFunction χ s` (DirichletContinuation.lean line
  61 / 60). In turn
  `ZMod.LFunction Φ s = N ^ (-s) * Σ_j Φ j * hurwitzZeta (toAddCircle j) s`
  (ZMod.lean line 83 / 85).
- For Re s > 1, `LFunction χ s = LSeries (χ ·) s` (`LFunction_eq_LSeries`, line
  75 / 74). `LSeries f s = ∑' n, term f s n` with `term f s 0 = 0` and
  `term f s n = f n / n ^ s` otherwise (LSeries/Basic.lean lines 74 and 164).
  The series converges absolutely there, so this is Σ_{n≥1} χ(n) n^{-s}.
- `LFunction χ` is differentiable at s whenever s ≠ 1 or χ ≠ 1
  (`differentiableAt_LFunction`, line 92 / 91).
- The same identity-theorem argument as in G4 gives: for χ ≠ 1, `LFunction χ` is
  the entire classical L(s, χ). For χ = 1 it is the classical L(s, χ) on
  ℂ \ {1}. The single point where Mathlib's value is not the classical one is
  (χ = 1, s = 1), where the classical function has a pole.
- For N = 1, `LFunction χ = riemannZeta` (`LFunction_modOne_eq`, line 67 / 66).
- For imprimitive χ, `LFunction` is the L-function of χ itself, not of the
  primitive character χ* inducing it. `LFunction_changeLevel` (line 150 / 149)
  shows that the two differ by the factor Π_{p | N} (1 − χ*(p) p^{-s}). Each
  factor with χ*(p) ≠ 0 vanishes only where |p^{-s}| = 1, that is on
  Re s = 0.

**G7. `IsPrimitive` is the classical primitivity.**

- `IsPrimitive χ := conductor χ = n` (DirichletCharacter/Basic.lean line
  292 / 291).
- `conductor χ := sInf (conductorSet χ)` (line 246 / 245), where
  `conductorSet χ = {d | FactorsThrough χ d}` (line 234 / 233) and
  `FactorsThrough χ d` means d ∣ n and χ = `changeLevel` of a character mod d
  (line 115 / 114). The set contains n, so the infimum is its least element:
  the least modulus d ∣ n from which χ is induced. This is the classical
  conductor.
- The trivial character mod 1 is primitive (`isPrimitive_one_level_one`, line
  296 / 295). The trivial character mod N > 1 is not (`conductor_one`, line
  259 / 258).

### 2.4 Mathlib and core definitions relied on

Mathlib, revision `0df444a360eaa60ab8c11dca51a86af692955474` (archive pin) and
revision `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` (cleanup pin). Lines are
archive / cleanup. Reading depth: "definition read" means the full definition
text was read at both revisions and diffed. "Statement read" means the lemma's
statement was read at both revisions; its proof was not checked, and I rely on
Mathlib having proved it.

| Item                                           | File                                                     | Lines            | Depth            |
| ---------------------------------------------- | -------------------------------------------------------- | ---------------- | ---------------- |
| `RiemannHypothesis`                            | `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`          | 185–186 / same   | definition read  |
| `riemannZeta`                                  | same                                                     | 121 / same       | definition read  |
| `differentiableAt_riemannZeta`                 | same                                                     | 139 / same       | statement read   |
| `riemannZeta_zero`                             | same                                                     | 151 / same       | statement read   |
| `riemannZeta_neg_two_mul_nat_add_one`          | same                                                     | 173 / same       | statement read   |
| `zeta_eq_tsum_one_div_nat_cpow`                | same                                                     | 207 / same       | statement read   |
| `riemannZeta_one`                              | `Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean`           | 418 / 420        | statement read   |
| `riemannZeta_one_ne_zero`                      | same                                                     | 441 / 443        | statement read   |
| `DirichletCharacter`                           | `Mathlib/NumberTheory/DirichletCharacter/Basic.lean`     | 40 / 39          | definition read  |
| `DirichletCharacter.changeLevel`               | same                                                     | 66 / 65          | definition read  |
| `DirichletCharacter.FactorsThrough`            | same                                                     | 115 / 114        | definition read  |
| `DirichletCharacter.level_one`                 | same                                                     | 202 / 201        | statement read   |
| `DirichletCharacter.conductorSet`              | same                                                     | 234 / 233        | definition read  |
| `DirichletCharacter.conductor`                 | same                                                     | 246 / 245        | definition read  |
| `DirichletCharacter.conductor_one`             | same                                                     | 259 / 258        | statement read   |
| `DirichletCharacter.IsPrimitive`               | same                                                     | 292 / 291        | definition read  |
| `DirichletCharacter.isPrimitive_one_level_one` | same                                                     | 296 / 295        | statement read   |
| `MulChar`                                      | `Mathlib/NumberTheory/MulChar/Basic.lean`                | 72–73 / 73–74    | definition read  |
| `MulChar.trivial`                              | same                                                     | 104 / 106        | definition read  |
| `MulChar.hasOne`                               | same                                                     | 249 / 254        | definition read  |
| `MulChar.commGroup`                            | same                                                     | 334 / 339        | definition read  |
| `DirichletCharacter.LFunction`                 | `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean` | 61 / 60          | definition read  |
| `LFunction_modOne_eq`                          | same                                                     | 67 / 66          | statement read   |
| `LFunction_eq_LSeries`                         | same                                                     | 75 / 74          | statement read   |
| `differentiableAt_LFunction`                   | same                                                     | 92 / 91          | statement read   |
| `LFunction_changeLevel`                        | same                                                     | 150 / 149        | statement read   |
| `ZMod.LFunction`                               | `Mathlib/NumberTheory/LSeries/ZMod.lean`                 | 83 / 85          | definition read  |
| `LSeries.term`, `LSeries`                      | `Mathlib/NumberTheory/LSeries/Basic.lean`                | 74, 164 / same   | definition read  |
| `Complex` (field `re`)                         | `Mathlib/Data/Complex/Basic.lean` / `Mathlib/Basic/Complex/Basic.lean` | 35–39 / 35–39 | definition read |
| `ℕ` notation                                   | `Mathlib/Data/Nat/Notation.lean`                         | 16 / 19          | definition read  |
| `hurwitzZetaEven`, `hurwitzZeta`               | `Mathlib/NumberTheory/LSeries/HurwitzZetaEven.lean`, `HurwitzZeta.lean` | —    | diffed only: definitions unchanged |

Lean core, tags `v4.33.1` / `v4.37.0-rc1`:

| Item                                    | File                         | Lines                          |
| --------------------------------------- | ---------------------------- | ------------------------------ |
| `NeZero`                                | `src/Init/Data/NeZero.lean`  | 29–31 / 29–31                  |
| `Nat`                                   | `src/Init/Prelude.lean`      | 1239–1253 / 1365–1379          |
| `-`, `+`, `*`, `/`, `=`, `<` notation   | `src/Init/Notation.lean`     | 284–313, 376–393 / same        |
| `binop%` and `binrel%` elaborator       | `src/Lean/Elab/Extra.lean`   | 83–124 / 111–152 (doc comment) |
| dot-notation resolution                 | `src/Lean/Elab/App.lean`     | 1453, 1517–1578, 1678–1694 / same |

## 3. F1: `riemannHypothesis`

### 3.1 Restatement

For every complex number s: if Mathlib's `riemannZeta s` equals 0, and s is not
−2(n+1) for any natural number n ≥ 0 (so s is none of −2, −4, −6, …), and
s ≠ 1, then the real part of s is exactly 1/2. By G4 the hypothesis s ≠ 1 can
be dropped without changing the proposition, and on s ≠ 1 the function is the
classical ζ. So the statement is: every zero of ζ other than the trivial zeros
has real part 1/2.

The page's reading: "For every complex s with ζ(s)=0 that is not one of
−2,−4,−6,…, Re s=1/2". The title and description say the same, and the
description adds "Mathlib's RiemannHypothesis, proved".

### 3.2 Checklist

Reason codes used below:

- **NP:** the review compares statements; the proof is outside the subject
  (assignment section 1), so no proof step is examined.
- **NC:** the subject makes no computational claim and supplies no code, data
  or rerun instruction.

Erdos audit checklist:

| Item                              | Verdict          | Reason |
| --------------------------------- | ---------------- | ------ |
| Quantifiers and scope             | Checked, no defect | Lean quantifies over every s ∈ ℂ, as the reading does. The exceptional set is the same: the trivial zeros −2, −4, … (n = 0 gives −2; G2) and the point s = 1. Boundary points: s = 1 is not a zero of `riemannZeta` (G4) and is a pole in the classical reading; s = 0 is excluded by neither and is not a zero (G4). No almost-all or eventual quantifier appears. |
| Circularity                       | Not applicable to the proof (NP); statement checked | No hypothesis is equivalent to the conclusion. The reading states the classical Riemann hypothesis in its own words; it is not defined by the Lean text. |
| Model and convention changes      | Checked, no defect | Mathlib's total function `riemannZeta` stands for the meromorphic ζ. The transfer is proved: equal on ℂ \ {1} (G4); the value at 1 is excluded by `s ≠ 1` and is nonzero anyway. `1 / 2` is real (G2). |
| Finite and statistical overreach  | Not applicable   | The statement is a single universal proposition. The page cites no finite check or heuristic, and the proof is outside scope (NP). |
| Uniformity                        | Not applicable   | No constant, error term, bound or exchange of limits appears in the statement. |
| Extremal conclusions              | Not applicable   | No infimum, supremum, attained value or sharpness claim. |
| Consequences and composition      | Checked, no defect | "The hypothesis s≠1 in Mathlib's definition only excludes the pole, where Mathlib gives `riemannZeta` a finite value": true (G4). "Mathlib's RiemannHypothesis": true at both commits (G1). "proved": a claim about the proof, outside this review; neither certified nor refuted. |
| Computation                       | Not applicable (NC) | My own quotation check is described in section 1.8. |
| Reproduction                      | Not applicable (NC) | The subject states no rerun command. My check's command is given and was rerun. |
| Source and verdict fidelity       | Checked, no defect | The theorem header matches `src/Main.lean` at both commits. The definition matches `RiemannZeta.lean` lines 185–186 exactly at both revisions, as the page says. The quote leaves out the docstring and the `@[wikidata Q205966]` attribute; neither affects meaning. The page's verifier and standing text was cut from the subject. |

Shared canonical failure modes and named patterns:

| Item | Verdict |
| ---- | ------- |
| "almost all" upgraded to "all" | Not present: the statement and the reading are both universal in s, with the same named exceptions. |
| Induction presupposing termination | Not applicable: no induction in the statement or reading (NP). |
| Probabilistic or averaging heuristics as proofs | Not applicable: none in the subject (NP). |
| Circular use of an equivalent statement | Not present (see Circularity). |
| Exceptional sets dropped from density arguments | Not applicable: no density argument. The exceptional points (trivial zeros, s = 1) are carried in both. |
| Finite verification as more than base case | Not applicable: no finite verification in the subject. |
| Relaxed system standing in for the actual objects | Checked, not present: `riemannZeta` stands for ζ with a proved transfer (G4). |
| Model-class transport instead of entailment | Not applicable: no axiom system or certificate class. The F1–F2 equivalence is checked by unfolding (section 4), not by likeness of form. |
| Uniformity from finitely many instances | Not applicable: no family constant. |
| Extremal claims in the claim's own units | Not applicable: no extremal claim. |
| Consequence sentences are claim surfaces | Checked: see Consequences and composition. |
| Carry hypotheses actually used | Checked: every hypothesis of the Lean statement (`riemannZeta s = 0`, non-trivial, `s ≠ 1`) is carried or shown redundant in the reading. |
| A composition inherits its unproved premises | Not applicable: the reading asserts no composition. |
| Reproducibility notes are claims | Not applicable: the subject has none. |
| Verifier quotations are claims | Not applicable to this reviewer: standing text was cut; the grader makes this check. |
| Verdict words spelled in full | Complied. |
| Certified-bracket functions fail loudly | Not applicable: no numeric routine. The one numeric fact, ζ(1) ≠ 0 in Mathlib, was also checked by hand (G4). |
| A harness leg with no failing input | Not applicable to the subject. My check's failing input is named in section 1.8. |
| A gate that reads caches | Not applicable: no gate. My check re-reads its sources on every run. |

### 3.3 Weakest steps

1. **Mathlib's `riemannZeta` is the classical ζ off s = 1.** `riemannZeta` is
   differentiable at every s ≠ 1, so it is holomorphic on U = ℂ \ {1}, which is
   open and connected. On the open half-plane Re s > 1 it equals
   Σ_{n≥1} n^{-s}, as the classical ζ does. By the identity theorem the two
   agree on U. The statement's hypotheses already confine s to U, so its zero
   set is the classical one. This step rests on two Mathlib lemmas read at
   statement depth.
2. **The hypothesis s ≠ 1 removes nothing.** `riemannZeta 1 ≠ 0`, so no s with
   `riemannZeta s = 0` equals 1. Lean's proposition is therefore equivalent to
   the same proposition without `s ≠ 1`, which is the reading.
3. **The written type is the elaborated type.** `RiemannHypothesis` resolves to
   Mathlib's definition in `src/Main.lean` at both commits (G2). The remaining
   gap is limit L1.

### 3.4 Strongest attack

Attack: "Lean's statement is weaker than the reading, because it adds the
hypothesis s ≠ 1 and Mathlib's ζ is a total function with an arbitrary value at
1." If `riemannZeta 1` were 0, the hypothesis would be load-bearing. A reading
in terms of Mathlib's function would then include the zero s = 1 with real part
1, which the reading claims is 1/2 and Lean does not. The attack fails because
Mathlib proves `riemannZeta 1 = (γ − log 4π)/2 ≠ 0` at both revisions (G4). In
the classical reading s = 1 is a pole, not a zero. Either way the exceptional
sets agree.

A second attack targeted the trivial zeros: if n started at 1, −2 would not be
excluded and the statement would be false and different. It fails because `n`
ranges over Lean's `ℕ`, which contains 0 (G2), so −2 is excluded.

### 3.5 Premises

- Consumed corpus claims: none.
- External interfaces: the Mathlib and core items of section 2.4 used by G2,
  G3 and G4, at the depths stated there.
- Explicit assumptions: the declaration elaborates at each commit (L2); no
  unread import captures the identifier `RiemannHypothesis` (L1); the Mathlib
  lemmas read at statement depth are proved at their revisions.
- Batch order: none needed; F1 cites no other claim.

### 3.6 Verdict and grading

**F1: refutation-failed.** At both commits, `riemannHypothesis : RiemannHypothesis`
says what the page's reading says: every zero of ζ other than −2, −4, −6, … has
real part 1/2.

Limitations: L1 and L2 (section 1.9). The word "proved" in the description is
not assessed. Grading is left to the grader.

## 4. F2: `riemannZeta_eq_zero_re`

### 4.1 Restatement

For every complex number s: if `riemannZeta s = 0`, and there is no natural
number n ≥ 0 with s = −2(n + 1) computed in ℂ, and s ≠ 1, then Re s = 1/2.

The page's reading: "For every complex s with ζ(s)=0, s≠−2(n+1) for every
natural number n, and s≠1: Re s=1/2". It adds that this is "the same statement
as riemannHypothesis with Mathlib's definition of `RiemannHypothesis` unfolded",
and that `s ≠ 1` only excludes the pole.

### 4.2 Checklist

Reason codes NP and NC as in section 3.2.

Erdos audit checklist:

| Item                              | Verdict          | Reason |
| --------------------------------- | ---------------- | ------ |
| Quantifiers and scope             | Checked; wording weakness, no defect | The quantifiers and the three hypotheses match the reading clause for clause. Boundary case: the reading says "for every natural number n" without saying that n starts at 0. If n started at 1, −2 would not be excluded and the reading would claim Re(−2) = 1/2, which is false since ζ(−2) = 0. The page's own Statement section fixes n ≥ 0: it quotes the Lean with `n : ℕ`, and identifies the statement with F1, whose reading lists −2 first. Finding P1 in section 8. |
| Circularity                       | Not applicable to the proof (NP); statement checked | No hypothesis is equivalent to the conclusion. |
| Model and convention changes      | Checked, no defect | As for F1 (G4). The explicit cast `(n : ℂ)` gives the same term that Mathlib's `-2 * (n + 1)` elaborates to (G2). |
| Finite and statistical overreach  | Not applicable   | Universal proposition; no finite check or heuristic cited (NP). |
| Uniformity                        | Not applicable   | No constant, bound or limit exchange. |
| Extremal conclusions              | Not applicable   | No extremal claim. |
| Consequences and composition      | Checked, no defect | "This is the same statement as riemannHypothesis with Mathlib's definition unfolded": true. `∀ (s : ℂ) (_ : P) …` and `∀ s : ℂ, P → …` are the same dependent function type up to binder names, and the cast placement is identical (G2). "As in Mathlib's definition, the hypothesis s≠1 only excludes the pole": true (G4). |
| Computation                       | Not applicable (NC) | — |
| Reproduction                      | Not applicable (NC) | — |
| Source and verdict fidelity       | Checked, no defect | Header and definition quoted exactly at both commits (section 1.8). |

Shared canonical failure modes and named patterns:

| Item | Verdict |
| ---- | ------- |
| "almost all" upgraded to "all" | Not present: universal in s with the same named exceptions. |
| Induction presupposing termination | Not applicable (NP). |
| Probabilistic or averaging heuristics as proofs | Not applicable (NP). |
| Circular use of an equivalent statement | Not present. |
| Exceptional sets dropped from density arguments | Not applicable: no density argument; exceptions carried. |
| Finite verification as more than base case | Not applicable. |
| Relaxed system standing in for the actual objects | Checked, not present (G4). |
| Model-class transport instead of entailment | Not applicable: no axiom system. Equivalence with F1 checked by entailment both ways (section 4.4). |
| Uniformity from finitely many instances | Not applicable. |
| Extremal claims in the claim's own units | Not applicable. |
| Consequence sentences are claim surfaces | Checked (see above). |
| Carry hypotheses actually used | Checked: all three hypotheses appear in the reading. |
| A composition inherits its unproved premises | Not applicable. |
| Reproducibility notes are claims | Not applicable: none in the subject. |
| Verifier quotations are claims | Not applicable to this reviewer. |
| Verdict words spelled in full | Complied. |
| Certified-bracket functions fail loudly | Not applicable. |
| A harness leg with no failing input | Not applicable to the subject; see section 1.8. |
| A gate that reads caches | Not applicable. |

### 4.3 Weakest steps

1. **The range of n.** The reading's "natural number n" is safe only with
   n ≥ 0. Lean's `ℕ` contains 0 (G2), and the page fixes the same range through
   its quoted Lean and its identification with F1. A reader who takes natural
   numbers to start at 1 and reads the prose alone would get a false statement
   that Lean does not make.
2. **Identity with F1.** Both sides elaborate to `s = -2 * ((n : ℂ) + 1)` (G2).
   Each binder `(_ : P)` is the non-dependent arrow `P →`. So the two
   propositions are equal up to binder names, and each implies the other.
3. **Meaning of ζ and of s ≠ 1.** As in F1, steps 1 and 2 (G4).

### 4.4 Strongest attack

Attack: "The reading is stronger than Lean, because 'natural number' may start
at 1." Under that convention the reading excludes only −4, −6, …. With
ζ(−2) = 0 (Mathlib's `riemannZeta_neg_two_mul_nat_add_one 0`), the reading
would then assert Re(−2) = 1/2. That is false, and Lean does not assert it,
since its `ℕ` includes 0 and so excludes −2. The attack fails as a refutation
because the Statement section, which is part of the reading, pins the
convention: it quotes `n : ℕ` and calls the statement Mathlib's definition
unfolded. It succeeds as a wording weakness. Writing "for every integer n ≥ 0",
or listing −2, −4, −6, …, would remove it.

Second attack: "unfolded" might hide a different cast. It fails; see weakest
step 2.

### 4.5 Premises

- Consumed corpus claims: none.
- External interfaces: section 2.4 items used by G2 and G4.
- Explicit assumptions: as for F1, with `RiemannZetaZerosOnLine` in place of
  `RiemannHypothesis`.
- Batch order: the page names F1 as "the same statement". I checked that
  identity directly, so F2's verdict does not consume F1's. If the grader
  treats the sentence as a citation, the acyclic order is F1 before F2, and F1
  passes in this report.

### 4.6 Verdict and grading

**F2: refutation-failed.** At both commits,
`riemannZeta_eq_zero_re : RiemannZetaZerosOnLine` says what the page's reading
says, with n ranging over 0, 1, 2, … as the page's quoted Lean fixes it.

Limitations: L1, L2. Wording weakness P1 (section 8). Grading is left to the
grader.

## 5. F3: `LFunction_ne_zero_of_half_lt_re`

### 5.1 Restatement

For every natural number N ≥ 1, every ℂ-valued Dirichlet character χ mod N and
every complex s with Re s > 1/2: if χ is not the trivial (principal) character
mod N or s ≠ 1, then `LFunction χ s` ≠ 0. By G6 the function is the classical
L(s, χ) at every point the statement covers. Equivalently: no Dirichlet
L-function has a zero in the half-plane Re s > 1/2, the only excluded point
being the pole of each principal character at s = 1.

The page's reading: "For every integer N≥1, every Dirichlet character χ modulo
N with complex values and every complex s with Re s>1/2, L(s,χ)≠0 unless χ is
the trivial character and s=1", with a description of `LFunction` and the
consequence "In particular no Dirichlet L-function has a real zero in (1/2,1)".

### 5.2 Checklist

Reason codes NP and NC as in section 3.2.

Erdos audit checklist:

| Item                              | Verdict          | Reason |
| --------------------------------- | ---------------- | ------ |
| Quantifiers and scope             | Checked, no defect | All N ≥ 1 (G2), all characters (G5), all s with Re s > 1/2. The excluded set is exactly the pair (χ = 1, s = 1): the hypothesis `χ ≠ 1 ∨ s ≠ 1` is "not (χ trivial and s = 1)", which is the reading's "unless". For N = 1, χ = 1 is forced (G5), so the statement says ζ(s) ≠ 0 for Re s > 1/2, s ≠ 1, as the reading implies. |
| Circularity                       | Not applicable to the proof (NP); statement checked | No hypothesis is equivalent to the conclusion. |
| Model and convention changes      | Checked; wording weakness, no defect | `LFunction` is the classical L(s, χ) everywhere except (χ = 1, s = 1), and the statement excludes exactly that point (G6). "Trivial character" means `1`, the principal character mod N (G5), the sense the page gives by naming Mathlib's object; the description's "its pole s = 1" confirms it. The page's sentence that `LFunction` "continues [the series] elsewhere" is loose at that one point, where Mathlib's value is not a continuation. The point is excluded, so meaning is unaffected. Finding P2 in section 8. |
| Finite and statistical overreach  | Not applicable   | Universal proposition; none cited (NP). |
| Uniformity                        | Not applicable   | No constants or bounds; the family is quantified universally. |
| Extremal conclusions              | Not applicable   | The half-plane boundary Re s = 1/2 is a hypothesis, not a sharpness claim. |
| Consequences and composition      | Checked, no defect | "In particular no Dirichlet L-function has a real zero in (1/2,1)": for real s in (1/2, 1), s ≠ 1, so the hypothesis holds and L(s, χ) ≠ 0. "For an imprimitive χ it is the L-function of χ itself": true (G6). "For N=1 it is the Riemann zeta function": true (G6). "Equals Σ_{n≥1} χ(n) n^{-s} for Re s>1": true (G6). |
| Computation                       | Not applicable (NC) | — |
| Reproduction                      | Not applicable (NC) | — |
| Source and verdict fidelity       | Checked, no defect | Header and definition quoted exactly at both commits. |

Shared canonical failure modes and named patterns:

| Item | Verdict |
| ---- | ------- |
| "almost all" upgraded to "all" | Not present. |
| Induction presupposing termination | Not applicable (NP). |
| Probabilistic or averaging heuristics as proofs | Not applicable (NP). |
| Circular use of an equivalent statement | Not present. |
| Exceptional sets dropped from density arguments | Not applicable: no density argument; the one exceptional pair is carried. |
| Finite verification as more than base case | Not applicable. |
| Relaxed system standing in for the actual objects | Checked, not present: `LFunction` stands for L(s, χ) with a proved transfer on the covered set (G6). |
| Model-class transport instead of entailment | Not applicable. |
| Uniformity from finitely many instances | Not applicable: the statement is universal in N and χ, with no constant. |
| Extremal claims in the claim's own units | Not applicable. |
| Consequence sentences are claim surfaces | Checked: the "in particular" sentence follows (above). |
| Carry hypotheses actually used | Checked: `NeZero N`, `1/2 < Re s` and `χ ≠ 1 ∨ s ≠ 1` all appear in the reading. |
| A composition inherits its unproved premises | Not applicable. |
| Reproducibility notes are claims | Not applicable. |
| Verifier quotations are claims | Not applicable to this reviewer. |
| Verdict words spelled in full | Complied. |
| Certified-bracket functions fail loudly | Not applicable. |
| A harness leg with no failing input | Not applicable to the subject; see section 1.8. |
| A gate that reads caches | Not applicable. |

### 5.3 Weakest steps

1. **`LFunction` is the classical L(s, χ) on the covered set.** For χ ≠ 1 it is
   entire and agrees with the series on Re s > 1, so it is the entire classical
   L(s, χ). For χ = 1 the same holds on ℂ \ {1}. The covered set is
   {Re s > 1/2} minus (χ = 1, s = 1), which lies inside the domain of agreement
   in both cases (G6).
2. **The exceptional pair.** `χ ≠ 1 ∨ s ≠ 1` fails only when χ = 1 and s = 1.
   So the statement makes no claim there, and the reading's "unless χ is the
   trivial character and s = 1" says the same.
3. **The "in particular" consequence.** It uses only the case s real in
   (1/2, 1), where s ≠ 1, and needs nothing beyond the statement.

### 5.4 Strongest attack

Attack: "Lean and the reading disagree at the principal character's pole, or
for imprimitive characters." At (χ = 1, s = 1), Mathlib's `LFunction` returns a
value that is not a continuation; if the statement covered that point it would
assert something about an arbitrary number. It does not, since the hypothesis
`χ ≠ 1 ∨ s ≠ 1` excludes exactly that point. For an imprimitive χ, `LFunction`
carries the extra Euler factors Π (1 − χ(p) p^{-s}) over primes p dividing N but
not the conductor. Their zeros lie on Re s = 0 (G6), outside Re s > 1/2, so
they create no disagreement. The reading also says plainly that the function is
the L-function of χ itself. A third angle: "trivial character" might be read as
only the character mod 1. Under that reading the page would assert
L(1, χ₀) ≠ 0 for the principal character mod N > 1, which is a pole. The page
names Mathlib's `1` and "its pole", which rules that reading out. The attack
fails on all three angles.

### 5.5 Premises

- Consumed corpus claims: none.
- External interfaces: section 2.4 items used by G2, G5 and G6.
- Explicit assumptions: as for F1, with `DirichletLNonvanishingRightOfHalf`.
- Batch order: none needed.

### 5.6 Verdict and grading

**F3: refutation-failed.** At both commits,
`LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf` says what
the page's reading says, and the page's consequence sentence follows from it.

Limitations: L1, L2. Wording weakness P2 (section 8). Grading is left to the
grader.

## 6. F4: `LFunction_eq_zero_re`

### 6.1 Restatement

For every natural number N ≥ 1, every ℂ-valued Dirichlet character χ mod N,
primitive or not, and every complex s with 0 < Re s < 1: if `LFunction χ s` = 0,
then Re s = 1/2. On the open strip, `LFunction χ` is the classical L(s, χ) for
every χ, since s = 1 is not in the strip (G6).

The page's reading: "For every integer N≥1, every Dirichlet character χ modulo
N with complex values and every complex s with 0<Re s<1 and L(s,χ)=0,
Re s=1/2", with "so the statement covers every character, primitive or not, and
for N=1 the Riemann zeta function". Title: "the Riemann hypothesis for every
Dirichlet L-function".

### 6.2 Checklist

Reason codes NP and NC as in section 3.2.

Erdos audit checklist:

| Item                              | Verdict          | Reason |
| --------------------------------- | ---------------- | ------ |
| Quantifiers and scope             | Checked, no defect | All N ≥ 1, all characters, all s in the open strip, which is the reading's scope. Zeros with Re s ≤ 0 or Re s ≥ 1 are outside both. Boundary: imprimitive χ have zeros on Re s = 0 (G6); the open strip excludes them in both, so the statement is not falsified by them and the reading does not claim them. |
| Circularity                       | Not applicable to the proof (NP); statement checked | No hypothesis is equivalent to the conclusion. |
| Model and convention changes      | Checked, no defect | `LFunction` equals the classical L(s, χ) on the strip for every χ (G6). `0 < s.re`, `s.re < 1` and `1 / 2` are real comparisons (G2). |
| Finite and statistical overreach  | Not applicable   | Universal proposition; none cited (NP). |
| Uniformity                        | Not applicable   | No constants or bounds. |
| Extremal conclusions              | Not applicable   | No extremal claim. |
| Consequences and composition      | Checked, no defect | "covers every character, primitive or not": χ ranges over all of `DirichletCharacter ℂ N` (G5). "for N=1 the Riemann zeta function": at N = 1, χ = 1 and `LFunction 1 = riemannZeta` (G5, G6), so the statement gives the critical-strip form of the Riemann hypothesis. The title's "Riemann hypothesis for every Dirichlet L-function" is the standard open-strip form of the generalized Riemann hypothesis for Dirichlet L-functions, which is what Lean states. |
| Computation                       | Not applicable (NC) | — |
| Reproduction                      | Not applicable (NC) | — |
| Source and verdict fidelity       | Checked, no defect | Header and definition quoted exactly at both commits. |

Shared canonical failure modes and named patterns:

| Item | Verdict |
| ---- | ------- |
| "almost all" upgraded to "all" | Not present. |
| Induction presupposing termination | Not applicable (NP). |
| Probabilistic or averaging heuristics as proofs | Not applicable (NP). |
| Circular use of an equivalent statement | Not present. |
| Exceptional sets dropped from density arguments | Not applicable: no density argument. The Euler-factor zeros on Re s = 0 are outside the stated strip in both statement and reading. |
| Finite verification as more than base case | Not applicable. |
| Relaxed system standing in for the actual objects | Checked, not present (G6). |
| Model-class transport instead of entailment | Not applicable. |
| Uniformity from finitely many instances | Not applicable. |
| Extremal claims in the claim's own units | Not applicable. |
| Consequence sentences are claim surfaces | Checked (above). |
| Carry hypotheses actually used | Checked: `NeZero N` and both strip bounds appear in the reading. |
| A composition inherits its unproved premises | Not applicable. |
| Reproducibility notes are claims | Not applicable. |
| Verifier quotations are claims | Not applicable to this reviewer. |
| Verdict words spelled in full | Complied. |
| Certified-bracket functions fail loudly | Not applicable. |
| A harness leg with no failing input | Not applicable to the subject; see section 1.8. |
| A gate that reads caches | Not applicable. |

### 6.3 Weakest steps

1. **`LFunction` is the classical L(s, χ) on the strip.** The strip excludes
   s = 1, so by G6 the identification holds for every χ, trivial or not.
2. **Imprimitive characters.** `LFunction` is the L-function of χ itself, not of
   its primitive inducing character. Its extra zeros come from
   Π (1 − χ(p) p^{-s}) and satisfy |p^{-s}| = 1, so Re s = 0. They are not in
   the open strip, so the statement and its reading treat them alike.
3. **The N = 1 consequence.** `DirichletCharacter ℂ 1` has one element and its
   L-function is `riemannZeta` (G5, G6).

### 6.4 Strongest attack

Attack: "For imprimitive characters, 'every zero has real part 1/2' is false,
so either Lean or the reading must restrict the zeros." The extra zeros on
Re s = 0 would falsify an unrestricted form. Both Lean and the reading restrict
to the open strip 0 < Re s < 1, which excludes them. The reading's own phrase
"primitive or not" is therefore consistent with the Lean statement, and the
title's "every Dirichlet L-function" means the open-strip form. A second attack
looked for a point in the strip where Mathlib's value is not the classical one;
there is none, since the only such point is (χ = 1, s = 1) and Re 1 = 1 is not
less than 1. The attack fails.

### 6.5 Premises

- Consumed corpus claims: none.
- External interfaces: section 2.4 items used by G2, G5 and G6.
- Explicit assumptions: as for F1, with `DirichletLZerosOnLine`.
- Batch order: none needed.

### 6.6 Verdict and grading

**F4: refutation-failed.** At both commits,
`LFunction_eq_zero_re : DirichletLZerosOnLine` says what the page's reading
says: every zero of every Dirichlet L-function in the open critical strip has
real part 1/2.

Limitations: L1, L2. Grading is left to the grader.

## 7. F5: `LFunction_eq_zero_re_of_isPrimitive`

### 7.1 Restatement

For every natural number N ≥ 1 and every ℂ-valued Dirichlet character χ mod N
whose conductor equals N, and for every complex s with 0 < Re s < 1: if
`LFunction χ s` = 0, then Re s = 1/2.

The page's reading: "For every integer N≥1, every primitive Dirichlet character
χ modulo N with complex values and every complex s with 0<Re s<1 and
L(s,χ)=0, Re s=1/2", with "A character is primitive in Mathlib's sense,
`DirichletCharacter.IsPrimitive`, when its conductor equals its modulus" and
"This is the case of primitive χ of LFunction_eq_zero_re".

### 7.2 Checklist

Reason codes NP and NC as in section 3.2.

Erdos audit checklist:

| Item                              | Verdict          | Reason |
| --------------------------------- | ---------------- | ------ |
| Quantifiers and scope             | Checked, no defect | All N ≥ 1, all primitive χ, all s in the open strip. Boundary: for N = 1 the only character is primitive (G7), so ζ is covered; for N > 1 the principal character is not primitive (G7), as classically. |
| Circularity                       | Not applicable to the proof (NP); statement checked | No hypothesis is equivalent to the conclusion. |
| Model and convention changes      | Checked, no defect | `χ.IsPrimitive` resolves to `DirichletCharacter.IsPrimitive` at both commits (G2), defined as conductor = modulus with Mathlib's conductor equal to the classical one (G7). `LFunction` as in F4. |
| Finite and statistical overreach  | Not applicable   | Universal proposition; none cited (NP). |
| Uniformity                        | Not applicable   | No constants or bounds. |
| Extremal conclusions              | Not applicable   | The conductor is a minimum in its definition, but the statement makes no extremal claim; I checked that the minimum is the classical conductor (G7). |
| Consequences and composition      | Checked, no defect | "This is the case of primitive χ of LFunction_eq_zero_re": `PrimitiveDirichletLZerosOnLine` is `DirichletLZerosOnLine` with the added hypothesis `χ.IsPrimitive` placed before `s`; the binder order does not change the proposition. So F4 implies F5. "Primitive in Mathlib's sense … when its conductor equals its modulus": true (G7). |
| Computation                       | Not applicable (NC) | — |
| Reproduction                      | Not applicable (NC) | — |
| Source and verdict fidelity       | Checked, no defect | Header and definition quoted exactly at both commits. |

Shared canonical failure modes and named patterns:

| Item | Verdict |
| ---- | ------- |
| "almost all" upgraded to "all" | Not present. |
| Induction presupposing termination | Not applicable (NP). |
| Probabilistic or averaging heuristics as proofs | Not applicable (NP). |
| Circular use of an equivalent statement | Not present. |
| Exceptional sets dropped from density arguments | Not applicable. |
| Finite verification as more than base case | Not applicable. |
| Relaxed system standing in for the actual objects | Checked, not present (G6, G7). |
| Model-class transport instead of entailment | Not applicable: no axiom system. The F4 ⇒ F5 relation is checked by entailment, not by likeness of form. |
| Uniformity from finitely many instances | Not applicable. |
| Extremal claims in the claim's own units | Not applicable (see Extremal conclusions). |
| Consequence sentences are claim surfaces | Checked (above). |
| Carry hypotheses actually used | Checked: `NeZero N`, `χ.IsPrimitive` and both strip bounds appear in the reading. |
| A composition inherits its unproved premises | Not applicable. |
| Reproducibility notes are claims | Not applicable. |
| Verifier quotations are claims | Not applicable to this reviewer. |
| Verdict words spelled in full | Complied. |
| Certified-bracket functions fail loudly | Not applicable. |
| A harness leg with no failing input | Not applicable to the subject; see section 1.8. |
| A gate that reads caches | Not applicable. |

### 7.3 Weakest steps

1. **Which `IsPrimitive`.** `DirichletCharacter` is an `abbrev` for `MulChar`,
   so a `MulChar.IsPrimitive`, if one existed, could in principle be chosen.
   Lean looks up the head constant as written first and unfolds only on
   failure, and `DirichletCharacter.IsPrimitive` is in the import closure at
   both commits (G2). So the primitivity used is the Dirichlet-character one.
2. **Mathlib's conductor is the classical conductor.** `conductor` is the least
   d in `conductorSet`, the set of moduli d ∣ N from which χ is induced by
   `changeLevel`. That set contains N, so the least element exists (G7).
3. **Relation to F4.** Adding the hypothesis `χ.IsPrimitive` between `χ` and
   `s` gives a special case of `DirichletLZerosOnLine`.

### 7.4 Strongest attack

Attack: "`χ.IsPrimitive` might not mean conductor = modulus at one of the
commits." At the archive, `src/Statements.lean` imports all of Mathlib, so any
other `IsPrimitive` in Mathlib is visible. At the cleanup, it imports one
module, so `DirichletCharacter.IsPrimitive` might be missing and the lookup
might fall through to `MulChar`. Both fail: the core resolution code tries
`DirichletCharacter.IsPrimitive` first and finds it at the archive. At the
cleanup, the public import chain reaches `DirichletCharacter/Basic.lean`, and
`DirichletContinuation.lean` itself uses `IsPrimitive χ` in a public statement
(G2). The definition is the same text at both revisions (G3, G7).

### 7.5 Premises

- Consumed corpus claims: none.
- External interfaces: section 2.4 items used by G2, G5, G6 and G7.
- Explicit assumptions: as for F1, with `PrimitiveDirichletLZerosOnLine`.
- Batch order: the page calls the statement "the case of primitive χ of
  LFunction_eq_zero_re". I checked the relation directly, so F5's verdict does
  not consume F4's. If the grader treats the sentence as a citation, the
  acyclic order is F4 before F5, and F4 passes in this report.

### 7.6 Verdict and grading

**F5: refutation-failed.** At both commits,
`LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine` says
what the page's reading says.

Limitations: L1, L2. Grading is left to the grader.

## 8. The card's kept text and the findings

### 8.1 Findings on the result pages

- **P1 (F2, wording weakness).** The reading says "s≠−2(n+1) for every natural
  number n" (also in the description and in the card's summary line for F2)
  without saying that n starts at 0. With n starting at 1 the prose would
  exclude only −4, −6, …, and would assert Re(−2) = 1/2, which is false. The
  page's quoted Lean and its identification with F1 fix n ≥ 0, so the claim is
  not refuted. Suggested wording: "for every integer n ≥ 0", or "s ∉
  {−2, −4, −6, …}".
- **P2 (F3, wording weakness).** The Statement section describes `LFunction` as
  the function that equals the series for Re s > 1 "and continues it
  elsewhere". At (χ trivial, s = 1) Mathlib's value is not a continuation (G6).
  The statement excludes that point, so meaning is unaffected. Suggested
  wording: "and continues it to all of ℂ, except at s = 1 for the trivial
  character, where Mathlib assigns a value that is not a continuation".

### 8.2 The card, sentence by sentence

| Card text (`00_card.txt`) | Concerns | Finding |
| ------------------------- | -------- | ------- |
| Title: "Lean proof of the Riemann hypothesis and of GRH for Dirichlet L-functions" | F1, F4 | The mathematical content named (RH; GRH for Dirichlet L-functions) is what F1 and F4 state. "Proof" is a claim about the proofs, outside this review. |
| Description: "…proving the Riemann hypothesis and the generalized Riemann hypothesis for every Dirichlet L-function." | F1, F4 | Statements: as for the title. "Proving": not assessed. Release date, "short untitled announcement", "no paper": outside the read set, not checked. |
| Description, after a cut: "it covers no other L-functions." | F1–F5 | The subject of "it" was cut, so the sentence cannot be fully read. Read as "the statements concern no other L-functions", it is true: they name only `riemannZeta` and `DirichletCharacter.LFunction`. It sits beside the Scope paragraph's claim about Dedekind zeta functions of abelian fields, which are not Dirichlet L-functions but products of them; the two agree if "covers" means "states". No defect found. |
| Summary lines for the five pages (lines 17–34) | F1–F5 | Each repeats its page's description, checked in sections 3 to 7. The F2 line carries P1. The F1 line's "proved" is not assessed. |
| Bibliographic paragraph (author, archive parts, announcement, release date) | none | Outside the read set (links not followed). Not checked. Its "proving …" is as for the title. |
| "Name of this card … so that its name claims nothing beyond the five theorems below." | F1–F5 | True of the name's mathematical content (see the title row). |
| "The unmodified archive. Commit [the archive commit of section 1.4] … the head of its branch `original` (20 November 2026), holds the submission's 175,187 Lean modules … pinned to Lean `v4.33.1` and Mathlib `v4.33.1`; the repository's README calls it the unmodified copy of the submission." | none (versions) | Lean `v4.33.1`: confirmed (`lean-toolchain`). Mathlib `v4.33.1`: the manifest pins a Mathlib commit (section 1.4), not a tag name; its `inputRev` is the same commit id. That commit's own `lean-toolchain` reads `leanprover/lean4:v4.33.1`, which is consistent with the tag; that the commit carries the tag is outside the read set. Branch head and date: consistent with the assignment, not checked independently. Module count and README wording: outside the read set, not checked. |
| "The cleanup. … commit [the cleanup commit of section 1.4] (25 November 2026) is a community cleanup on Lean `v4.37.0-rc1` that merges and renames files." | none (versions) | `v4.37.0-rc1`: confirmed. Date: consistent with the assignment. "Merges and renames files": consistent with the changed import paths of `src/Main.lean` (`Supplements.Kernels.MainTheoremsAll` at the archive; `Development.AutomorphicArithmetic.CharacterBoxes.*` at the cleanup); not otherwise checked. "Community": not checked. |
| "The five theorems keep their names and types, and the four definitions in `src/Statements.lean` that state them are unchanged from the archive." | F1–F5 | Confirmed. The five names and the five type identifiers are the same at both commits (G1). The four definitions are byte-identical (section 1.8). The Mathlib definitions they reach are unchanged in text between the pinned revisions (G3), so the types have the same meaning at both commits. Limit L1 applies to "types" as elaborated. |
| "Declaration names and paths cited in this library are read at this commit; since paths differ between the two commits, every citation names a declaration." | none | A citation policy. `src/Main.lean` and `src/Statements.lean` have the same paths at both commits; the changed import paths show that other module paths differ. No defect. |
| Scope: "The theorems concern the Riemann zeta function and the Dirichlet L-functions L(s,χ) of every modulus and every character, primitive or not, and nothing else." | F1–F5 | True (G1, G5). |
| Scope: "Through the classical factorization of the Dedekind zeta function of an abelian number field into Dirichlet L-functions, they also place the zeros of those zeta functions in the critical strip on Re s=1/2." | F4, F5 | Follows, given the classical factorization, which the sentence names as an outside input. For an abelian field K, ζ_K is a finite product of L(s, χ) over primitive characters χ (the trivial one giving ζ). In the open strip every factor is holomorphic, so a zero of ζ_K there is a zero of some factor, and F5 (or F4) puts it on Re s = 1/2. The factorization is not among the five Lean statements. |
| Scope: "They say nothing about Dedekind zeta functions of non-abelian number fields, Hecke L-functions of number fields other than Q, or Artin, Hasse–Weil and other automorphic L-functions, except where such a function is a product of Dirichlet L-functions." | F1–F5 | **C1, overstated.** The theorems do say something about such a function whenever it has a Dirichlet L-function as a factor, even when it is not a product of them. Witness: K = ℚ(∛2, e^{2πi/3}), Galois with group S₃. Then ζ_K(s) = ζ(s) · L(s, χ₋₃) · L(s, ρ)², where χ₋₃ is the quadratic Dirichlet character of conductor 3 and ρ is the 2-dimensional irreducible representation of S₃. ζ_K is not a product of Dirichlet L-functions, yet F4 places every strip zero of the factor ζ(s) · L(s, χ₋₃) on Re s = 1/2. So every strip zero of ζ_K off the line must be a zero of L(s, ρ). Suggested wording: "They do not place the zeros of …, beyond the zeros of any Dirichlet L-function factor such a function has." This does not affect any of the five verdicts. |
| Scope: "A result whose hypothesis concerns one of those stays conditional." | none | A policy sentence; consistent with the statements' coverage. |
| "All five are declared in `src/Main.lean`, with the propositions they prove defined in `src/Statements.lean` or, for the first, in Mathlib." | F1–F5 | Confirmed at both commits (G1). "Prove" refers to the proofs, outside this review. |
| The five list items under "The five theorems" | F1–F5 | Each matches its page and the Lean statement (sections 3 to 7). F1: "every zero of ζ other than −2,−4,−6,… has real part 1/2". F2: "the same statement with Mathlib's definition written out". F3: "no Dirichlet L-function vanishes in Re s>1/2, apart from the pole of the trivial character at s=1". F4: "every zero of a Dirichlet L-function with 0<Re s<1 has real part 1/2". F5: "the same for primitive characters". |

### 8.3 Summary of findings

| Id | Concerns | Kind                         | Effect on verdicts |
| -- | -------- | ---------------------------- | ------------------ |
| P1 | F2       | Wording weakness (range of n) | None               |
| P2 | F3       | Wording weakness (definition description at an excluded point) | None |
| C1 | F1–F5 (card Scope) | Overstated negative sentence; witness above | None |
| L1 | F1–F5    | Read-set limit: syntax capture by unread imports of `src/Main.lean` not ruled out | Verdicts are about the types as written |
| L2 | F1–F5    | No build: elaboration, axioms and the module-to-file mapping not checked | "Proved" not assessed |
| L3 | card     | Release facts outside the read set | None |

No attack refuted the fidelity of any of the five statements. All five verdicts
are **refutation-failed**.
