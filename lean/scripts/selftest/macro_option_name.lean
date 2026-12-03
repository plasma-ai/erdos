-- EXPECT: Erdos.termUnchecked_decide (Erdos.AuditSelfTestProbe): metaprogramming (references
-- EXPECT: Erdos._aux_Erdos_AuditSelfTestProbe___macroRules_Erdos_termUnchecked_decide_1 (Erdos.AuditSelfTestProbe): metaprogramming (references
-- A term macro builds the name of the option that switches the kernel check
-- off from two pieces, so no text rule of the launcher sees the name, and an
-- example uses it to prove False. The example leaves no declaration for the
-- kernel replay, so the audit must refuse the macro's constants.
import Mathlib.Data.Nat.Basic
namespace Erdos
open Lean in
macro "unchecked_decide" : term =>
  `(by set_option $(mkIdent (Name.mkStr2 "debug" ("skip" ++ "KernelTC"))) true in
      decide +kernel)
example : (1 : Nat) + 1 = 3 := unchecked_decide
example : False := absurd (unchecked_decide : (1 : Nat) + 1 = 3) (by decide)
end Erdos
