---
name: integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_target
title: "Target record: the fixed-base sunflower theorem in the checked development"
desc: |
  The fixed-base sunflower theorem inside the built Problem 535 tree: its
  statement identical to the OpenAI release's challenge file, its dependency
  closure inside the closures Comparator checked, and the three standard
  axioms.
created: 2026-12-03T08:35:00Z
updated: 2026-12-03T10:58:58Z
---

***

**Examination date:** 2026-12-03 UTC. **Subject:** the declaration
`OAI.Combinatorics.Sunflower.erdosRadoSunflower` in the ported copy of the
OpenAI release's Lean development that the
[plasma-ai/erdos-535](https://github.com/plasma-ai/erdos-535) repository
vendors under `vendor/OAI/` at `f71f5b894d008b4ddafe13754b350b7fb3417692`, and
the release's own files for the theorem in
[openai/math](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/lean)
at `3344da59991ed94f9ba711217b29c1d760badfa6`. This page records mechanical
checks; the separate
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/grade|graded statement review]]
checks what the theorem means.

## The statement is the release's

The theorem's file in the ported copy,
`vendor/OAI/OAI/Combinatorics/Sunflower/FixedBase.lean`, was compared line by
line with the release's
[lean/OAI/Combinatorics/Sunflower/FixedBase.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Combinatorics/Sunflower/FixedBase.lean).
They differ only at the head of the file, in the lines the Lean module system
needs: the ported copy opens with `module`, a comment that it is modified,
`public import` for the two imports and `@[expose] public section`. The
statements and proofs of the file's two theorems are the same text.

The release keeps a challenge file for the theorem,
[lean/ComparatorChallenges/Sunflower.lean](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/ComparatorChallenges/Sunflower.lean),
which states it over Mathlib alone with a deliberate proof hole; a copy is
held as
[../assets/sunflower_fidelity/Challenge.lean](../assets/sunflower_fidelity/Challenge.lean),
under the release's Apache License 2.0. It was compiled over the Mathlib that
the built tree pins, and [TargetCheck.lean](../util/TargetCheck.lean) compared
it with the ported theorem in the built tree:

- the type of `OAI.Combinatorics.Sunflower.erdosRadoSunflower` in the challenge
  is identical to its type in the built development, with the same universe
  parameters;
- the 483 constants that the statement reaches are identical in the two
  environments.

## The closure is inside what was checked

In the built development `Solution` imports 1,037,797 constants. The
dependency closure of the sunflower theorem holds 178,233 of them: 132,257
theorems, 38,518 definitions, 2,736 inductive types with 3,985 constructors
and 675 recursors, 55 opaque constants, 4 quotient constants and 3 axioms. It
holds no unsafe or partial constant, and its axioms are exactly `propext`,
`Classical.choice` and `Quot.sound`.

The closure of each of the five Problem 535 theorems contains the sunflower
theorem, and so every constant it depends on:

| Declaration | Constants in its closure | Contains the sunflower theorem |
| --- | ---: | --- |
| `Erdos535.erdos_535` | 178,308 | yes |
| `Erdos535.erdos_535_sharp` | 178,570 | yes |
| `Erdos535.erdos_535.variants.sunflower_strong` | 178,437 | yes |
| `Erdos535.erdos_535_strong_sharp` | 178,698 | yes |
| `Erdos535.erdos_535_strong_explicit` | 178,442 | yes |

Comparator accepted those five theorems, and each was replayed in the kernel
from an empty environment, with the three standard axioms, as the
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/replay_receipt|build and replay receipt]]
records. Those checks therefore cover the sunflower theorem and every
declaration that theorem depends on.

## How it was run

From the corpus root, in the scratch folder that
[replay.sh](../util/replay.sh) has built the tree in:

```sh
bash library/integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/util/target_check.sh WORKDIR
```

[target_check.sh](../util/target_check.sh) compiles the challenge file and runs

```sh
lake env lean --run PATH_TO_TARGET_CHECK Solution ComparatorChallenges.Sunflower \
    OAI.Combinatorics.Sunflower.erdosRadoSunflower ROOT...
```

with the five theorems as roots, under the retained
[build sandbox](../util/build.sb) on macOS. The run exited zero with
`RESULT: PASS`. It replays nothing in the kernel.

## Scope

These checks establish that the theorem the built development proves is the
theorem the release's challenge file states, and that the kernel check of the
five Problem 535 theorems covers it. They concern the ported copy: the port
changes two proofs and no statement, by its own record, and the kernel checks
the proofs it is given. The release was not built at its own toolchain here.
They do not establish that the theorem says what Problem 20 asks: the separate
[[integer_sequences/plasma_ai_2026_sets_without_equal_pairwise_gcds/evidence/verify/sunflower_fidelity/grade|graded statement review]]
covers that. They give no numerical tier and no review of the release's
manuscript.
