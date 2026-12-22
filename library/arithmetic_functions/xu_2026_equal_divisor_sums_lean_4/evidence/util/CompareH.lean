import Lean

/-!
# The body of Erdos824.h

Check the named definition separately in addition to the full statement closure.
-/

open Lean

unsafe def main : IO UInt32 := do
  initSearchPath (← findSysroot)
  let solution ← importModules #[{ module := `Erdos824 }] {} (trustLevel := 0)
  let challenge ← importModules #[{ module := `Challenge }] {} (trustLevel := 0)
  let some (.defnInfo a) := solution.find? `Erdos824.h | return 1
  let some (.defnInfo b) := challenge.find? `Erdos824.h | return 1
  let some goal := challenge.find? `Erdos824.erdos_824 | return 1
  unless goal.type.getUsedConstantsAsSet.contains `Erdos824.h do return 1
  unless a.levelParams == b.levelParams && a.type == b.type && a.value == b.value do
    return 1
  IO.println "Erdos824.h occurs in the statement and its universe parameters, type and body agree"
  return 0
