-- EXPECT: AuditSelfTestProbe.lean:16: option `debug.skipKernelTC` is not on the list of allowed options
-- EXPECT: AuditSelfTestProbe.lean:19: option `warn.sorry` is not on the list of allowed options
-- EXPECT: AuditSelfTestProbe.lean:22: option `debug.skipKernelTC` is not on the list of allowed options
-- EXPECT: AuditSelfTestProbe.lean:26: option `debug.skipKernelTC` is not on the list of allowed options
-- EXPECT: read 1 of 1 sources in 1 import environments, 7 commands: SOURCES FAIL
-- MODE: sources
-- An option that is not on the list of allowed options must be refused
-- wherever it is set: before a command, alone, inside a tactic block and
-- inside a term. The first switches the build's kernel check off; the
-- second hides the warning a `sorry` leaves. The listed option on the
-- last theorem must pass.
import Mathlib.Tactic.Common

namespace Erdos

set_option debug.skipKernelTC true in
theorem probeUnchecked : True := trivial

set_option warn.sorry false

theorem probeTactic : True := by
  set_option debug.skipKernelTC true in
  trivial

theorem probeTerm : True :=
  set_option debug.skipKernelTC true in trivial

set_option maxHeartbeats 400000 in
theorem probeAllowed : True := trivial

end Erdos
