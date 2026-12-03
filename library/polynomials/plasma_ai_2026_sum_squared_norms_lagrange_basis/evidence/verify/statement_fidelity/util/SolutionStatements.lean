import Solution

/-!
# The Problem 1131 statements as `Solution.lean` proves them

The command `#dump_targets` is the one of `ChallengeFidelity.lean`, run in the
environment of `Solution.lean`. It prints, for the three definitions and the
five target theorems, the module that declares each one, its type and, for a
definition, its value, all under `pp.all`, and then every constant those terms
mention that is not declared in a `Mathlib`, `Init`, `Std` or `Lean` module,
with its module. Its output differs from that of `ChallengeFidelity.lean` only
in the module lines when the proved statements are the statements
`Challenge.lean` writes.
-/

open Lean Elab Command Meta

elab "#dump_targets" : command => do
  let names : List Name :=
    [`Erdos1131.nodeSets, `Erdos1131.lagrangeIntegral, `Erdos1131.minI,
      `Erdos1131.erdos_1131, `Erdos1131.minI_upper_bound,
      `Erdos1131.minI_lower_bound, `Erdos1131.not_tendsto_one,
      `Erdos1131.lagrangeIntegral_explicit_lower_bound]
  let env ← getEnv
  let modOf (n : Name) : Name :=
    match env.getModuleIdxFor? n with
    | some idx => env.header.moduleNames[idx.toNat]!
    | none => `this_file
  for n in names do
    match env.find? n with
    | none => IO.println s!"MISSING {n}"
    | some ci =>
      IO.println s!"== {n}"
      IO.println s!"module: {modOf n}"
      let ty ← liftTermElabM <| ppExpr ci.type
      IO.println s!"type: {ty.pretty 1000000}"
      let mut consts := ci.type.getUsedConstants
      if let .defnInfo d := ci then
        let v ← liftTermElabM <| ppExpr d.value
        IO.println s!"value: {v.pretty 1000000}"
        consts := consts ++ d.value.getUsedConstants
      for c in consts.toList.eraseDups do
        let root := (modOf c).getRoot
        unless root == `Mathlib || root == `Init || root == `Std || root == `Lean do
          IO.println s!"constant: {c} from module {modOf c}"

set_option pp.all true in
#dump_targets
