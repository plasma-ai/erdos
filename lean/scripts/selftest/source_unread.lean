-- EXPECT: AuditSelfTestProbe.lean:11: Lean reports: unexpected token 'theorem'
-- EXPECT: read 1 of 1 sources in 1 import environments, 4 commands: SOURCES FAIL
-- MODE: sources
-- A file the parser cannot read to its end must be refused: what the
-- pass could not read, it has not checked.
import Mathlib.Tactic.Common

namespace Erdos

theorem probeBroken : True := by
  exact (((

theorem probeAfter : True := trivial

end Erdos
