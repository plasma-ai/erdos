-- EXPECT: module AuditSelfTestStray: its source is not tracked in the dependency package mathlib at the pinned commit
-- STRAY: .lake/packages/mathlib/.lake/build/lib/lean
-- The same built module planted in a dependency package's build folder,
-- where its place alone would admit it. The package tracks no source for it
-- at the pinned commit, so the audit must refuse the import.
import AuditSelfTestStray
def Erdos.probeUsesStray : Nat := AuditSelfTestStray.value
