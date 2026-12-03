-- EXPECT: AuditSelfTestProbe.lean:13: command `Lean.Parser.Command.example` is not on the list of allowed commands
-- EXPECT: AuditSelfTestProbe.lean:15: command `Lean.Parser.Command.example` is not on the list of allowed commands
-- EXPECT: AuditSelfTestProbe.lean:17: command `Lean.Parser.Command.example` is not on the list of allowed commands
-- EXPECT: read 1 of 1 sources in 1 import environments, 6 commands: SOURCES FAIL
-- MODE: sources
-- An `example` leaves no declaration for the audit or the kernel replay
-- to check, so the source pass must refuse each one however it is laid
-- out: plain, indented, after an attribute. The one inside the comment
-- is no command, and the pass must not count it.
import Mathlib.Tactic.Common

namespace Erdos
example : True := trivial

  example : (1 : Nat) = 1 := rfl

@[simp] example : True := trivial

/- a comment that holds a line
example : False := sorry
-/

theorem probeKept : True := trivial

end Erdos
