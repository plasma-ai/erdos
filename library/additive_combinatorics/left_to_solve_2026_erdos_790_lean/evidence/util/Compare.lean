import Lean

/-!
# Named definitions used by the selected theorems

A path starts at the theorem's type. Each later name must occur in the
preceding definition's value. Check these paths in addition to full replay.
-/

open Lean

def paths : String → List (List Name)
  | "790" => [[`Erdos790.l, `Erdos790.Guarantees, `Erdos790.DistinctSubsetSumFree]]
  | _ => []

unsafe def main (args : List String) : IO UInt32 := do
  let number :: targets := args | return 2
  if (paths number).isEmpty || targets.isEmpty then return 2
  initSearchPath (← findSysroot)
  let solution ← importModules #[{ module := `Solution }] {} (trustLevel := 0)
  let challenge ← importModules #[{ module := `Challenge }] {} (trustLevel := 0)
  for target in targets do
    let some (.thmInfo x) := solution.find? target.toName | return 1
    let some (.thmInfo y) := challenge.find? target.toName | return 1
    unless x.levelParams == y.levelParams && x.type == y.type do return 1
    for chain in paths number do
      let mut parent := x.type
      for name in chain do
        unless parent.getUsedConstantsAsSet.contains name do return 1
        let some (.defnInfo a) := solution.find? name | return 1
        let some (.defnInfo b) := challenge.find? name | return 1
        unless a.levelParams == b.levelParams && a.type == b.type && a.value == b.value do
          return 1
        IO.println s!"{target} reaches {name} with identical universe parameters, type and body"
        parent := a.value
  return 0
