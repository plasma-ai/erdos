import OAI.Combinatorics.Sunflower.FixedBase

/-!
# Where the constants of the ported `erdosRadoSunflower` come from

A grader's check of the ported statement. It prints the ported theorem's
elaborated type with every implicit argument, instance and universe shown, for
a textual comparison with the same print of the challenge statement over
Mathlib alone. It prints the module that declares the theorem and the source
lines that the compiled module records for it. It then lists every constant in
the theorem's type with the module that declares it, and fails if any of them
is declared outside Lean's core library and Mathlib, as a definition, notation
target or instance of the vendored development would be.
-/

set_option pp.all true in
#check @OAI.Combinatorics.Sunflower.erdosRadoSunflower

open Lean in
#eval show CoreM Unit from do
  let env ← getEnv
  let name := `OAI.Combinatorics.Sunflower.erdosRadoSunflower
  let some info := env.find? name
    | throwError "ported theorem missing"
  let moduleOf (n : Name) : Name :=
    match env.getModuleIdxFor? n with
    | some idx => env.allImportedModuleNames[idx.toNat]!
    | none => `this_file
  IO.println s!"theorem declared in: {moduleOf name}"
  match ← findDeclarationRanges? name with
  | some ranges =>
    IO.println s!"recorded source lines: {ranges.range.pos.line}-{ranges.range.endPos.line}"
  | none => IO.println "recorded source lines: none"
  IO.println s!"universe parameters: {info.levelParams}"
  let consts := info.type.getUsedConstants.qsort (fun a b => a.toString < b.toString)
  let mut outside : Array Name := #[]
  for c in consts do
    let m := moduleOf c
    IO.println s!"  {c} : {m}"
    let root := m.getRoot
    unless root == `Init || root == `Mathlib do
      outside := outside.push c
  if outside.isEmpty then
    IO.println s!"all {consts.size} constants are declared in Init or Mathlib"
  else
    throwError "constants declared elsewhere: {outside}"
