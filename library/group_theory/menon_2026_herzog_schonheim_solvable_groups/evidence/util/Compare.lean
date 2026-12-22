import Lean

/-!
# Check the two wrappers and the covering structure for Problem 274
-/

open Lean

unsafe def main : IO UInt32 := do
  initSearchPath (← findSysroot)
  let solution ← importModules #[{ module := `Solution }] {} (trustLevel := 0)
  let challenge ← importModules #[{ module := `Challenge }] {} (trustLevel := 0)
  let cover := `Erdos274.Group.ExactCovering
  let some (.inductInfo c) := challenge.find? cover | return 1
  let some (.inductInfo s) := solution.find? cover | return 1
  unless c == s && c.ctors == [`Erdos274.Group.ExactCovering.mk] do return 1
  for name in c.ctors do
    let some (.ctorInfo a) := challenge.find? name | return 1
    let some (.ctorInfo b) := solution.find? name | return 1
    unless a == b && a.numFields == 5 do return 1
  IO.println "Identical ExactCovering and five-field constructor"
  for (name, lemmaName) in [(`Erdos274.Palomar.herzog_schonheim_solvable,
      `Erdos274.herzog_schonheim.variants.solvable),
      (`Erdos274.Palomar.erdos_274_solvable, `Erdos274.erdos_274.variants.solvable)] do
    let some (.thmInfo a) := challenge.find? name | return 1
    let some (.thmInfo b) := solution.find? name | return 1
    let some (.thmInfo _) := solution.find? lemmaName | return 1
    unless a.type == b.type && a.levelParams == b.levelParams &&
        a.type.getUsedConstantsAsSet.contains cover &&
        b.value.getUsedConstantsAsSet.contains lemmaName do return 1
    IO.println s!"{name} has matching type and level parameters and uses {lemmaName}"
  return 0
