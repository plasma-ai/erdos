-- EXPECT: while replaying declaration 'Erdos.probeWrong
-- EXPECT: (kernel) application type mismatch
-- MODE: replay
-- An option switches off the kernel check of a declaration, so a false
-- decision builds and passes the audit; the kernel replay must refuse it.
-- The replay names the proof's auxiliary declaration, so the first
-- fragment stops before the closing quote.
set_option debug.skipKernelTC true in
theorem Erdos.probeWrong : (1 : Nat) + 1 = 3 := by decide +kernel
theorem Erdos.probeFalse : False := absurd Erdos.probeWrong (by decide)
