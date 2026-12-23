---
name: problems/extremal_graph_theory/E0579/claims/evidence
desc: Lean source and replay instructions for Patil's claimed lower bound.
tags: []
sources: []
created: 2026-12-23T04:29:36Z
updated: 2026-12-23T04:46:17Z
---

# problems/extremal_graph_theory/E0579/claims/evidence

[[problems/extremal_graph_theory/E0579/claims/_index|..]]

***

## Replaying the octahedron construction

[Proof579.lean](assets/patil/Proof579.lean) is the Apache-2.0
[source published on 20 December 2026](https://github.com/TanmayPatil-1/math-research-records/blob/b9f583c3ba90285ac3721f2c5a0bfaa626dab18d/records/erdos-579-octahedron/Proof579.lean)
for [[problems/extremal_graph_theory/E0579/claims/2026_12_20_patil|Patil's claim]].
It imports the
[Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/579.lean)
at the revision used by the proof. That project pins Lean 4.33.1 and its
Mathlib dependencies. This file is an external proof, separate from the native
Lean project.

Run the following from the root of this repository in a POSIX shell with Git
and Elan installed. The checkout, cache and build require network access and
several gigabytes of disk space. The commands put the build in a fresh folder.

```sh
set -eu
src=wiki/problems/extremal_graph_theory/E0579/claims/evidence/assets/patil
fc=$(mktemp -d)
git init -q "$fc"
git -C "$fc" fetch --depth=1 https://github.com/google-deepmind/formal-conjectures.git \
  9097e2f90e66d2f6244209cb1c07f7120d17ec53
git -C "$fc" checkout -q --detach FETCH_HEAD
cp "$src/Proof579.lean" "$fc/"
cd "$fc"
lake exe cache get
lake build 'FormalConjectures.ErdosProblems.«579»'
lib=$(lake env printenv LEAN_PATH)
export LEAN_PATH="$lib:$PWD"
lean -j1 -DwarningAsError=true -Dlinter.style.moduleDocstring=false \
  -o Proof579.olean Proof579.lean
"$(lean --print-prefix)/bin/leanchecker" --verbose Proof579
cat > Audit579.lean <<'LEAN'
import Proof579
/-! Check the dependencies of the two conclusions. -/
#print axioms Octa.octahedron_density
#print axioms OMA.disproof
LEAN
lean -j1 Audit579.lean
```

Look for `replaying Proof579` and a successful exit. Each declaration should
depend only on `propext`, `Classical.choice` and `Quot.sound`. In particular,
neither should depend on `sorryAx` from the imported catalogue. This checks
the compiled module against its imports. It does not independently establish
that the formal statement captures the mathematical question.
