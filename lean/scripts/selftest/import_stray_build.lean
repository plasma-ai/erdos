-- EXPECT: module AuditSelfTestStray: a corpus module imports a module outside the corpus, the toolchain and the dependency packages
-- STRAY: .lake/build/lib/lean
-- A built module in the project's own build folder that no library owns.
-- Lake finds it on the search path, and neither the audit nor the kernel
-- replay checks its declarations, so the audit must refuse the import.
import AuditSelfTestStray
def Erdos.probeUsesStray : Nat := AuditSelfTestStray.value
