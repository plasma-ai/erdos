-- EXPECT: Erdos.termProbeNotation (Erdos.AuditSelfTestProbe): metaprogramming (references
-- EXPECT: Erdos_termProbeNotation_1 (Erdos.AuditSelfTestProbe): metaprogramming (references
-- A term-level notation leaves a parser descriptor, an expansion rule and an
-- unexpander, and each reaches the Lean.* compiler API. A term macro leaves
-- constants of the same shape, so the audit cannot admit the one and refuse
-- the other: it must refuse the notation.
import Mathlib.Data.Nat.Basic
namespace Erdos
local notation "probeNotation" => (1 : Nat)
theorem probeNotation_eq : probeNotation = 1 := rfl
end Erdos
