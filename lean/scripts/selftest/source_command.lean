-- EXPECT: command `Lean.runCmd` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.eval` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.macro` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.syntax` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.notation` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.elab` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.initialize` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.axiom` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.opaque` is not on the list of allowed commands
-- EXPECT: command `Lean.guardMsgsCmd` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.check` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.export` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.mutual` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.deriving` is not on the list of allowed commands
-- EXPECT: command `Lean.Parser.Command.exit` is not on the list of allowed commands
-- MODE: sources
-- A command that is not on the list of allowed commands must be refused
-- by its kind: the ones that run code as the file is compiled, the ones
-- that declare syntax, the ones the audit refuses after a build, and
-- `#exit`, which ends what the compiler reads.
import Mathlib.Tactic.Common

namespace Erdos

run_cmd Lean.logInfo "ran"

#eval 1 + 1

macro "probe_tac" : tactic => `(tactic| trivial)

syntax "probe_term" : term

notation "probe_notation" => True

elab "probe_elab" : command => pure ()

initialize probeRef : IO.Ref Nat ← IO.mkRef 0

axiom probeAxiom : False

opaque probeOpaque : Nat

#guard_msgs in
theorem probeQuiet : True := trivial

#check Nat

export Nat (succ)

mutual
theorem probeA : True := trivial
theorem probeB : True := trivial
end

deriving instance Repr for Nat

theorem probeKept : True := trivial

#exit

run_cmd Lean.logInfo "after the exit"
