# Problem 311 · Rational specialization of an external inequality

Frozen on 22 December 2026 at 05:01 UTC.

## Question

Does `Arithmetic.V.SharpForm.towerCondition_5` in the specified edition,
taken at statement depth, imply Lemma 1 as written in `lemma.md`?
The subject includes the exact declaration, its type, the definitions
and bindings, the secondary statement in `tower.md` and their meaning
over the rationals. This includes place multiplicities, finite place
normalizations, the ideal norm, `∑ᶠ`, height, discriminant, the
polynomial and tangent conditions, nonvanishing, the local determinants,
their aggregate, all errors, exceptional sets and degenerate labels.
It also includes the connection of the cited declaration to
`VojtaConjectureProof.theoremProved` through imports and references.

The source is unrefereed. The external theorem and Mathlib inputs are
taken at statement depth with the applications checked. There are no
local theorem premises. Internal proofs of the external results,
the intended meaning of the full Vojta target, execution or validation
of any checker and the remainder of Astra's paper are outside scope.

## Reading copies

- Astra, *No positive limiting exponential rate for reciprocal subset sums
  near one*, 18 December 2026, `paper/reciprocal-gap.md` lines 27–60,
  <https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/tree/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7>.
  `lemma.md` is §2, with two sentences of verification commentary at the
  end of line 44 omitted. Logarithms are natural.
- Levent Alpöge, an anonymous collaborator and Claude, [AV], Andrew
  Sutherland's readable edition of 16 December 2026,
  <https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta>.
  `*.lean.txt` are the corresponding text files under `src/`, listed
  below with the final `.lean` omitted. Only `Point` is excerpted
  (lines 1–27). `tower.md` is a secondary statement extract from
  `library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5.md`.
- `references.tsv` gives selected declaration names, files and line
  numbers, local references and external names with their modules. This
  is a lookup aid from the same edition's `explorer/data/`, using
  `views/VojtaConjecture/graph.json.gz` (`name`, `files[file]`,
  `l0`, `l1`, alternating declaration IDs in `deps`) and
  `project-06~VojtaConjectureProved/ext.json.gz` (`refs` indexed by
  `pidx`, with `names` and `mods[mod]`). The extracts do not contain
  the full dependency tree.
- `Mathlib.txt` contains line-numbered source excerpts. Each source
  file was matched before extraction against the file object in the
  tree of Mathlib at the revision recorded in the project's manifest,
  <https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612>.
  The excerpts cover heights in `NumberTheory/Height/Basic` and
  `NumberTheory/Height/NumberField`, places, integers and
  discriminant in `NumberTheory/NumberField`,
  ideals and multiplicity in `RingTheory` and finite-support conventions
  in `Algebra/BigOperators/Finprod`.
  `Lean.txt` supplies auxiliary excerpts from the installed Lean v4.34.1
  release's `src/lean/Init` (option elimination, natural absolute value,
  rational normal form and integer casts). The excerpts carry original
  source line numbers.

## Project 06 files

```
P/VojtaSharpForm/GermDepthBounds/AdjoinRange
P/VojtaSharpForm/GermDepthBounds/TowerCondition
P/AbcPolynomialMethod/AbcStatements/Tower
P/EffectiveFaltingsCosets/EffectiveSpecialisation/Bounded
P/EffectiveFaltingsCosets/IntegralSpecialisations/Point
P/EffectiveVojtaInequality/VojtaBoundAssembly/Tangent
Statements/VojtaConjectureProved
P/VarietiesOverNumberFields/LocalHeightSums/VojtaConjecture
P/VarietiesOverNumberFields/LocalHeightSums/LogGt
P/VarietiesOverNumberFields/LogWronskianCovers/LogCondition
P/ArithmeticVariants/ExplicitTowerBounds/ValueHNSupportIdentity
```
