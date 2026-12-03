-- EXPECT: `open Nat` may mean `Erdos.Nat`, which the corpus may declare
-- EXPECT: `open` in an `… in` that ends in `Lean.Parser.Command.namespace`
-- MODE: sources
-- The pass parses a file as the compiler does only while it opens the
-- namespaces the compiler opens. Inside `namespace Erdos`, the
-- declaration below makes `Erdos.Nat` a namespace, so the compiler
-- takes `open Nat` as that one and leaves the library's factorial
-- notation off; the pass, which does not know corpus namespaces, would
-- turn it on and read the next theorem differently. It must refuse the
-- `open`. It must also refuse an `open … in` before a command that
-- changes how later text parses, which it does not apply.
import Mathlib.Data.Nat.Factorial.Basic

namespace Erdos

def Nat.probeShadow : Nat := 0

open Nat

theorem probeUses : 3 ! = 6 := rfl

open Finset in
namespace Probe

end Erdos
