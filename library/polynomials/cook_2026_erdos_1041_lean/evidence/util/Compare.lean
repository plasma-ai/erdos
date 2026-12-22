import Lean

/-!
# Definitions used by the Problem 1041 statements

The first two statements refer to the same expanded polynomial. Check each
direct reference in their common definitions, and the length or set named
in each of the three statements, on both sides of the comparison.
-/

open Lean

def baseName := "Erdos1041.Counterexample."

def constants : List (String × List String) :=
  [("f", ["ρ", "ε", "a", "b", "c"]),
   ("ρ", ["s"]), ("ε", ["s"]), ("a", ["A", "s"]), ("b", ["B", "s"]),
   ("c", ["Cconst", "s"]), ("A", ["t"]), ("B", ["t"]), ("Cconst", ["t"]),
   ("s", []), ("t", [])]

def targets :=
  ["erdos1041_counterexample", "erdos1041_counterexample_hausdorff",
   "erdos1041_hausdorff_answer_false"].map (baseName ++ ·)

def checkNames (e : Expr) (names : List String) : Bool :=
  names.all fun n => e.getUsedConstantsAsSet.contains (baseName ++ n).toName

unsafe def main (args : List String) : IO UInt32 := do
  let "1041" :: ts := args | return 2
  unless ts == targets do return 2
  initSearchPath (← findSysroot)
  let solution ← importModules #[{ module := `Solution }] {} (trustLevel := 0)
  let challenge ← importModules #[{ module := `Challenge }] {} (trustLevel := 0)
  let mut count := 0
  for target in ts do
    let some (.thmInfo x) := solution.find? target.toName | return 1
    let some (.thmInfo y) := challenge.find? target.toName | return 1
    unless x.levelParams == y.levelParams && x.type == y.type do return 1
    let isAnswer := target == baseName ++ "erdos1041_hausdorff_answer_false"
    let suffix := if isAnswer then "fcLength" else
        if target == baseName ++ "erdos1041_counterexample" then "pathLength" else "Omega"
    let roots := if isAnswer then [suffix] else ["f", suffix]
    unless checkNames x.type roots do return 1
    let pairs := if isAnswer then [] else constants
    for (field, children) in (suffix, []) :: pairs do
      let name := (baseName ++ field).toName
      let some (.defnInfo a) := solution.find? name | return 1
      let some (.defnInfo b) := challenge.find? name | return 1
      unless a.levelParams == b.levelParams && a.type == b.type && a.value == b.value &&
          checkNames a.value children do return 1
      IO.println s!"{target} reaches {name} with identical universe parameters, type and body"
      count := count + 1
  return if count == 25 then 0 else 1
