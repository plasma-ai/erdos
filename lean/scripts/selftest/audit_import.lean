-- EXPECT: module Audit.Sha256: a corpus module imports a module outside the corpus, the toolchain and the dependency packages
-- A corpus module that imports a module built in this project and outside
-- the corpus must fail the audit. Here it is the repository's own audit
-- library: the surface records such a constant by name and type only, so
-- an edit to it could pass the carry-forward check unseen. A stray built
-- module on the search path is refused by the same rule: neither the audit
-- nor the kernel replay checks its declarations.
import Audit.Sha256
def Erdos.probeImportsAudit : Nat := 0
