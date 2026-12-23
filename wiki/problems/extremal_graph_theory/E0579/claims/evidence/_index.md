---
name: problems/extremal_graph_theory/E0579/claims/evidence
desc: Replay instructions for Patil's claimed lower bound.
tags: []
sources: []
created: 2026-12-23T04:29:36Z
updated: 2026-12-23T06:49:13Z
---

# problems/extremal_graph_theory/E0579/claims/evidence

[[problems/extremal_graph_theory/E0579/claims/_index|..]]

***

## Replaying the octahedron construction

Tanmay Patil published
[Proof579.lean](https://github.com/TanmayPatil-1/math-research-records/blob/b9f583c3ba90285ac3721f2c5a0bfaa626dab18d/records/erdos-579-octahedron/Proof579.lean)
under Apache-2.0 on 20 December 2026 for
[[problems/extremal_graph_theory/E0579/claims/2026_12_20_patil|his claimed lower bound]].
It imports the
[Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/579.lean)
at the revision used by the proof. That project pins Lean 4.33.1 and its
Mathlib dependencies. This file is an external proof, separate from the native
Lean project.

Run the following in a POSIX shell with Git, curl and Elan installed. The
commands download the proof and its dependencies into a fresh folder. The
checkout, cache and build require network access and several gigabytes of
disk space.

```sh
set -eu
fc=$(mktemp -d)
git init -q "$fc"
git -C "$fc" fetch --depth=1 https://github.com/google-deepmind/formal-conjectures.git \
  9097e2f90e66d2f6244209cb1c07f7120d17ec53
git -C "$fc" checkout -q --detach FETCH_HEAD
curl -fsSL -o "$fc/Proof579.lean" \
  https://raw.githubusercontent.com/TanmayPatil-1/math-research-records/b9f583c3ba90285ac3721f2c5a0bfaa626dab18d/records/erdos-579-octahedron/Proof579.lean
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
