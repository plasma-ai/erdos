---
name: factorials_binomials/kosters_2026_formal_conjectures_proofs/verified_erdos_393
title: "Bridge.verified_erdos_393: f(n) tends to infinity via an abc challenge"
desc: |
  States in Lean, with no hypothesis, that the least spread f(n) of Problem
  393 tends to infinity, by applying the conditional theorem erdos_393 to the
  explicit abc bound as OpenAI's challenge file declares it. That file proves
  it by sorry, so with the imports as written the theorem rests on sorry, not
  on OpenAI's proof.
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

***

## Statement

**`Bridge.verified_erdos_393`** (`bridge/Bridge.lean`). With $f$ as on
[[factorials_binomials/kosters_2026_formal_conjectures_proofs/erdos_393|the page of erdos_393]],
$f(n)\to\infty$ as $n\to\infty$. The statement has no hypothesis. It is
obtained from `Bridge.explicitABCBound_bridge`, in the same file, which
asserts the explicit abc bound `EffectiveRoth.OAI.ExplicitABCBound` by naming
OpenAI's declaration. Both are quoted in full from the file:

```lean
theorem explicitABCBound_bridge : EffectiveRoth.OAI.ExplicitABCBound :=
  OAI.NumberTheory.ABC.Effective.explicit_abc_bound

theorem verified_erdos_393 :
    Filter.Tendsto Erdos393.f Filter.atTop Filter.atTop :=
  Erdos393.erdos_393 explicitABCBound_bridge
```

The statement is the formal-conjectures statement `erdos_393` of
[[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]], with the
same definition of $f$; it answers the part of the problem's question that
asks whether $f(n)\to\infty$.

**Source.** M. Kosters, the Lean 4 repository
<https://github.com/michielkosters/lean>, at the commit the
[[factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|card]]
names; `bridge/Bridge.lean`, a separate Lake package in the folder `bridge/`,
whose OpenAI files are fetched by a script and are not in the repository.

**Read status.** Claims checked: both declarations were read in the Lean
source at the card's commit, with the bridge's lakefile, `.gitignore`, README
and `oai_manifest.json`, and the declaration they name was read in OpenAI's
challenge file at the commit the manifest pins. Nothing was built here, so no
axiom report exists for either declaration; the dependence on `sorry` stated
below is a reading of the import structure.

## Proof pointer

`explicitABCBound_bridge` is a single name. The bridge package imports
`ComparatorChallenges.EffectiveABC`, OpenAI's
`lean/ComparatorChallenges/EffectiveABC.lean` at
[openai/math](https://github.com/openai/math) commit
`0a7d702ba75db81ba09de7600adeefcd637588c1` (dated 12 December 2026, 17:28
UTC), fetched into an ignored folder and checked against the SHA-256 digest
of `oai_manifest.json`, which matches that file. In that file
`OAI.NumberTheory.ABC.Effective.explicit_abc_bound` is stated and proved by
`sorry`. Neither the bridge nor the main package imports OpenAI's proof, the
module `OAI.NumberTheory.ABC.Effective.Main`, which declares the same name
with a proof and which OpenAI's `EffectiveABC.json` pairs with the challenge.
So in the bridge's build the name is the challenge's declaration: the
bridge checks that the repository's hypothesis is OpenAI's challenge
statement, and `verified_erdos_393` would depend on `sorryAx`. Resting it on
OpenAI's proof would need the bridge built against `Main` in place of the
challenge, with both on one Lean version; OpenAI's development pins Lean
`v4.34.1` and the repository `v4.36.0`, and the repository does not do this.

## Dependencies

`Erdos393.erdos_393`
([[factorials_binomials/kosters_2026_formal_conjectures_proofs/erdos_393|its page]]).
The declaration `explicit_abc_bound` of OpenAI's challenge file, which
carries `sorry`; its proved counterpart in OpenAI's development is on
[[diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound|its result page]].
Mathlib at `v4.36.0`.

## Bears on

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: the
  theorem states $f(n)\to\infty$ with no hypothesis, but with the imports as
  written the abc bound it uses is a statement proved by `sorry`, so it
  gives no more than
  [[factorials_binomials/kosters_2026_formal_conjectures_proofs/erdos_393|the conditional theorem]].
